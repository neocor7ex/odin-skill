#!/usr/bin/env python3
"""Create a project folder layout from a named profile (odin-skill, step 3b).

  python3 scripts/scaffold.py --list
  python3 scripts/scaffold.py PROFILE TARGET [--name NAME] [--apply] [--adopt]
  python3 scripts/scaffold.py --selftest

Dry run by default: prints the plan and writes nothing. --apply creates it.
Never overwrites a file: anything that already exists is listed as "keep".
A target folder that already holds project files is refused unless --adopt is given
(then only the missing parts are added). Standard library only; Linux, macOS, Windows.
The profiles are explained in references/layouts.md (the selftest checks both stay in step).
"""
import argparse
import os
import re
import sys
import tempfile
from pathlib import Path

IGNORE_BASE = """# secrets and local config never go in git
.env
.env.*
!.env.example
*.pem
*.key
token*.json
credentials*.json

# generated and local
node_modules/
.venv/
__pycache__/
*.pyc
dist/
build/
.DS_Store
"""

ENV_EXAMPLE = """# Copy to .env (never commit .env). Real keys live outside the repo when the project is shared.
# EXAMPLE_API_KEY=<your key>
"""

CHECK_SH = """#!/bin/sh
# The one check script: build, tests and lint in one command. Replace the echo with the real commands.
set -e
echo "check_all: nothing to check yet"
"""

README = """# {name}

<one line: what this project is and who it is for>

## Start

<how to build and run; replace this>

## Layout

See `design/04.project_structure.md` (if the project uses odin-skill) or the folder list in this README.
"""

AGENTS_MD = """# {name}

All coding agents read this file. `CLAUDE.md` and `GEMINI.md` only point here.

## Layout

| Folder | What it holds |
|---|---|
| `rules/` | Written policies and the scripts that check them |
| `skills/` | Our own skills (`SKILL.md` folders); linked per agent |
| `toolkits/` | `toolkits.lock.json` (pinned third-party toolkits); clones are fetched, not committed |
| `shared-system/` | Helpers shared by every toolkit |
| `scripts/` | Install, link and check scripts |
| `docs/` | Documentation |
| `private/` | Local data and notes; never committed |

## Rules

- Keys, tokens and logins live outside the repo (for example `~/.config/{name}/`); never write them into a project file.
- Third-party code is listed in `toolkits/toolkits.lock.json` and fetched, never copied in.
- Generated files and anything in `private/` are ignored by git.
"""

CLAUDE_MD = """# Claude Code

@AGENTS.md
"""

GEMINI_MD = """# Antigravity

All instructions for this project are in `AGENTS.md` in this folder. Read it first and follow it.
"""

PROFILES = {
    "app": {
        "about": "Application with source, tests and a check script",
        "dirs": ["src", "tests", "docs", "scripts", "config"],
        "files": {"README.md": README, ".gitignore": IGNORE_BASE, ".env.example": ENV_EXAMPLE, "scripts/check_all.sh": CHECK_SH},
    },
    "library": {
        "about": "Reusable library with examples",
        "dirs": ["src/{pkg}", "tests", "docs", "examples", "scripts"],
        "files": {"README.md": README, ".gitignore": IGNORE_BASE, "src/{pkg}/__init__.py": '"""{name}."""\n', "scripts/check_all.sh": CHECK_SH},
    },
    "cli": {
        "about": "Command-line tool",
        "dirs": ["src/{pkg}", "tests", "docs", "scripts"],
        "files": {
            "README.md": README, ".gitignore": IGNORE_BASE, ".env.example": ENV_EXAMPLE,
            "src/{pkg}/__init__.py": '"""{name}."""\n',
            "src/{pkg}/__main__.py": '"""python -m {pkg}"""\n\n\ndef main() -> int:\n    print("{name}")\n    return 0\n\n\nif __name__ == "__main__":\n    raise SystemExit(main())\n',
            "scripts/check_all.sh": CHECK_SH,
        },
    },
    "web": {
        "about": "Web application with separate frontend and backend",
        "dirs": ["frontend", "backend", "tests", "docs", "scripts", "deploy"],
        "files": {"README.md": README, ".gitignore": IGNORE_BASE, ".env.example": ENV_EXAMPLE, "scripts/check_all.sh": CHECK_SH},
    },
    "content": {
        "about": "Media or writing pipeline: briefs, source assets with licences, scripts, generated output",
        "dirs": ["briefs", "assets/source", "assets/licenses", "scripts", "docs", "output", "private"],
        "files": {
            "README.md": README,
            ".gitignore": IGNORE_BASE + "\n# generated media and private notes\noutput/\nprivate/\n*.mp4\n*.mov\n*.mkv\n*.wav\n*.mp3\n",
            ".env.example": ENV_EXAMPLE,
            "assets/licenses/README.md": "# Asset licences\n\nOne line per source asset: file, author, licence, link. Nothing is used without a line here.\n",
        },
        "ignored_dirs": ["output", "private"],
    },
    "agents-workspace": {
        "about": "Workspace shared by several coding agents: one AGENTS.md, rules, skills, pinned toolkits",
        "dirs": ["rules", "skills", "toolkits", "shared-system", "scripts", "docs", "private"],
        "files": {
            "AGENTS.md": AGENTS_MD, "CLAUDE.md": CLAUDE_MD, "GEMINI.md": GEMINI_MD,
            "README.md": README,
            ".gitignore": IGNORE_BASE + "\n# local data and per-agent skill links (made by a link script)\nprivate/\n.claude/\n.agents/\n.opencode/\n*.local.md\n",
            ".env.example": ENV_EXAMPLE,
            "toolkits/toolkits.lock.json": '{\n  "toolkits": {}\n}\n',
            "toolkits/README.md": "# Toolkits\n\nThird-party toolkits are listed in `toolkits.lock.json` (url, pinned commit, licence, mode) and fetched, not copied here.\n",
        },
        "ignored_dirs": ["private"],
    },
}

# files that count as "an existing project" only if they are anything but these
NEUTRAL = {".git", "design", ".claude", ".agents", ".agent", ".opencode", ".gitignore", ".gitattributes"}


def fill(text, name, pkg):
    return text.replace("{name}", name).replace("{pkg}", pkg)


def make_pkg(name):
    pkg = re.sub(r"[^0-9a-zA-Z_]", "_", name.lower()).strip("_") or "app"
    return pkg if not pkg[0].isdigit() else "p_" + pkg


def plan(profile, target, name):
    """Return [(kind, relpath, content_or_None, state)] with state new|keep."""
    spec = PROFILES[profile]
    pkg = make_pkg(name)
    files = {fill(p, name, pkg): fill(c, name, pkg) for p, c in spec["files"].items()}
    dirs = [fill(d, name, pkg) for d in spec["dirs"]]
    for d in list(dirs):                                   # parents of nested dirs count as dirs too
        parts = Path(d).parts
        for i in range(1, len(parts)):
            dirs.append("/".join(parts[:i]))
    dirs = sorted(set(dirs))
    for d in dirs:                                         # empty leaf folders get a .gitkeep so git keeps them
        if not any(f.startswith(d + "/") for f in files) and not any(o != d and o.startswith(d + "/") for o in dirs):
            files[d + "/.gitkeep"] = ""
    items = []
    for d in dirs:
        items.append(("dir", d, None, "keep" if (target / d).is_dir() else "new"))
    for f in sorted(files):
        items.append(("file", f, files[f], "keep" if (target / f).exists() else "new"))
    return items


def project_files(target):
    return [p.name for p in target.iterdir() if p.name not in NEUTRAL] if target.is_dir() else []


def show(items, target):
    print(f"Target: {target}")
    for kind, rel, _, state in items:
        mark = "  (exists, kept)" if state == "keep" else ""
        print(f"  {rel}{'/' if kind == 'dir' else ''}{mark}")
    new = sum(1 for k, _, _, s in items if s == "new")
    print(f"{new} new, {len(items) - new} kept")


def apply(items, target):
    made = 0
    for kind, rel, content, state in items:
        path = target / rel
        if kind == "dir":
            path.mkdir(parents=True, exist_ok=True)
            continue
        if state == "keep":
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(path, "x", encoding="utf-8", newline="\n") as fh:     # "x": never overwrite, even in a race
                fh.write(content)
            made += 1
            if rel.endswith(".sh") and os.name != "nt":
                os.chmod(path, 0o755)
        except FileExistsError:
            pass
    return made


def selftest():
    here = Path(__file__).resolve().parent.parent / "references" / "layouts.md"
    doc = here.read_text(encoding="utf-8") if here.is_file() else ""
    for prof in PROFILES:
        assert f"### `{prof}`" in doc, f"profile {prof} is not documented in references/layouts.md"
        with tempfile.TemporaryDirectory() as t:
            tgt = Path(t) / "my-proj"
            items = plan(prof, tgt, "my-proj")
            assert not tgt.exists(), "dry run must write nothing"
            assert apply(items, tgt) > 0
            for kind, rel, _, _ in items:
                assert (tgt / rel).exists(), (prof, rel)
            assert all(s == "new" for _, _, _, s in items)
            again = plan(prof, tgt, "my-proj")
            assert all(s == "keep" for _, _, _, s in again), "second run must find everything present"
            assert apply(again, tgt) == 0
            (tgt / "README.md").write_text("mine", encoding="utf-8")
            apply(plan(prof, tgt, "my-proj"), tgt)
            assert (tgt / "README.md").read_text(encoding="utf-8") == "mine", "an existing file was overwritten"
            gi = (tgt / ".gitignore").read_text(encoding="utf-8")
            assert ".env" in gi and "!.env.example" in gi
    assert make_pkg("My-Proj 2") == "my_proj_2" and make_pkg("9lives") == "p_9lives"
    print("selftest ok:", ", ".join(PROFILES))


def main():
    ap = argparse.ArgumentParser(description="Create a project folder layout from a named profile.")
    ap.add_argument("profile", nargs="?")
    ap.add_argument("target", nargs="?")
    ap.add_argument("--name")
    ap.add_argument("--apply", action="store_true", help="create the folders and files (default: dry run)")
    ap.add_argument("--adopt", action="store_true", help="allow a target that already holds files; only missing parts are added")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest(); return 0
    if a.list or not a.profile:
        for k, v in PROFILES.items():
            print(f"{k:18} {v['about']}")
        return 0
    if a.profile not in PROFILES:
        print(f"unknown profile '{a.profile}'. Known: {', '.join(PROFILES)}", file=sys.stderr); return 2
    if not a.target:
        print("TARGET is required", file=sys.stderr); return 2
    target = Path(a.target).expanduser().resolve()
    if target.exists() and not target.is_dir():
        print(f"{target} is not a folder", file=sys.stderr); return 2
    name = a.name or target.name
    if not re.fullmatch(r"[A-Za-z0-9._ -]+", name):
        print("name may only hold letters, digits, space, dot, dash and underscore", file=sys.stderr); return 2
    busy = project_files(target)
    if busy and not a.adopt:
        print(f"{target} already holds: {', '.join(sorted(busy)[:6])}. Use --adopt to add only the missing parts.", file=sys.stderr); return 3
    items = plan(a.profile, target, name)
    show(items, target)
    if not a.apply:
        print("Dry run: nothing written. Add --apply to create it.")
        return 0
    print(f"Created {apply(items, target)} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
