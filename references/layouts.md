# Folder layout profiles

Used by SKILL.md §3b. A profile is a starting folder tree, not a cage: pick the nearest one, adjust in the design proposal (§2), then create it with `scripts/scaffold.py` and record the final tree in `design/04.project_structure.md`.

```bash
python3 scripts/scaffold.py --list
python3 scripts/scaffold.py <profile> <target-folder> --name <project-name>            # dry run: shows the tree
python3 scripts/scaffold.py <profile> <target-folder> --name <project-name> --apply    # creates it
```

The script never overwrites a file, refuses a folder that already holds project files (use `--adopt` to add only what is missing), and needs only Python 3.

## Rules for every profile

1. **Secrets stay out of the repo.** `.env`, keys and tokens are ignored by `.gitignore`; only `.env.example` is committed. When a project is shared or public, real keys live outside the folder (for example `~/.config/<project>/`).
2. **Generated output is ignored.** Builds, renders and caches are rebuilt from sources, never committed.
3. **Third-party code is listed, not copied.** Use a manifest with url, pinned commit and licence, and fetch it with a script. Anything with a licence you cannot ship (non-commercial, copyleft) is "reference only".
4. **One instruction file for agents.** `AGENTS.md` holds the project instructions; `CLAUDE.md` and `GEMINI.md` only point to it. Skills are written once as `SKILL.md` folders and linked per agent.
5. **Depth ≤ 3** for source folders, lowercase names with hyphens, one purpose per folder.
6. **Scripts find their own root** from their own location, never from an absolute path.

## Profiles

### `app`
Application with source, tests and a check script. Use for most software projects.

```
src/  tests/  docs/  scripts/check_all.sh  config/
README.md  .gitignore  .env.example
```

### `library`
Reusable library with examples.

```
src/<pkg>/  tests/  docs/  examples/  scripts/check_all.sh
README.md  .gitignore
```

### `cli`
Command-line tool, runnable with `python -m <pkg>`.

```
src/<pkg>/__main__.py  tests/  docs/  scripts/check_all.sh
README.md  .gitignore  .env.example
```

### `web`
Web application with a separate frontend and backend.

```
frontend/  backend/  tests/  docs/  scripts/check_all.sh  deploy/
README.md  .gitignore  .env.example
```

### `content`
Media or writing pipeline: briefs and scripts go in git; large or generated media does not.

```
briefs/  assets/source/  assets/licenses/README.md  scripts/  docs/
output/ (ignored)  private/ (ignored)
README.md  .gitignore (also ignores *.mp4 *.mov *.mkv *.wav *.mp3)  .env.example
```

Every source asset gets a line in `assets/licenses/README.md` (file, author, licence, link).

### `agents-workspace`
A workspace shared by several coding agents (Claude Code, Antigravity, OpenCode, Hermes): one instruction file, written rules, own skills, pinned third-party toolkits.

```
AGENTS.md  CLAUDE.md (@AGENTS.md)  GEMINI.md (points to AGENTS.md)
rules/  skills/  toolkits/toolkits.lock.json  shared-system/  scripts/  docs/
private/ (ignored)
README.md  .gitignore  .env.example
```

Where each agent looks for skills (link or copy the same `SKILL.md` folders there):

| Agent | Instructions | Skills (project) |
|---|---|---|
| Claude Code | `CLAUDE.md` | `.claude/skills/` |
| Antigravity | `GEMINI.md` | `.agents/skills/` (`.agent/skills/` still read) |
| OpenCode | `AGENTS.md` | `.opencode/skills/`; also reads `.claude/skills/` and `.agents/skills/` |
| Hermes | `AGENTS.md` | `~/.hermes/skills/` (home folder; `HERMES_OPTIONAL_SKILLS_DIR` adds another) |

These locations were taken from each agent's documentation in December 2026; check them again when an agent updates. Slash commands and hooks are agent-specific: keep their behaviour in a skill so every agent can follow it.

## Recording the layout

Paste the final tree into `design/04.project_structure.md` (§1) with one line per folder, and write the folder rules above that apply (§0). If a layout later changes for a tidy-up, use the Restructure mode (SKILL.md §6b).
