# odin-skill

An [Agent Skill](https://agentskills.io/specification) for a structured, documented, token-efficient development workflow that humans and AI share.

**Flow:** discovery → design proposal → agreement → numbered docs in `design/` → small verified steps (build → test → record → report), resumable in any new session.

## What it gives every project

- The same document set in `design/`: `01.global_design` (source of truth), `02.workflow`, `03.progress`, `04.project_structure`, `05.decisions`, `06.dependencies`, plus optional area docs.
- Fixed numbering bands (`00–09` core, `10–49` design, `50–69` guides, `70–89` reports, `90–99` history), so numbers never change and links never break.
- A seven-stage step loop with three test levels and an honest status legend (✅ 🟨 ⬜ ⛔ 🔄).
- Clear rules for when the AI must stop and ask, and how conflicts between docs and code are resolved.
- Token discipline: targeted reading, a short progress board, link-don't-copy, one check script.
- **Structured folders from day one** (v0.2): `scripts/scaffold.py` creates the project tree from a profile (`app`, `library`, `cli`, `web`, `content`, `agents-workspace`), dry run first, never overwriting.
- **A safe way to tidy a running project** (v0.2): the Restructure mode, a rehearsed procedure for moving folders without breaking scheduled jobs, ledgers or links.
- **Several coding agents**: one skill folder works in Claude Code, Antigravity, OpenCode and Hermes.

## Install

Claude Code (personal, all projects; other agents: see "Other agents" below):

```bash
mkdir -p ~/.claude/skills
cp -r odin-skill ~/.claude/skills/odin-skill
```

Per project: copy the folder to `<project>/.claude/skills/odin-skill`, or use the install script (clones the repo, or updates it with `git pull` when run again):

```bash
# Linux/macOS
scripts/install.sh <project-dir> [source]
```
```powershell
# Windows
powershell -ExecutionPolicy Bypass -File scripts\install.ps1 -Project "C:\path\project" [-Source <source>]
```

`source` is any git URL or path, e.g. a fork or a local clone. Default: `$ODIN_SRC`, else `https://github.com/neocor7ex/odin-skill.git`.

### Other agents

The skill is a plain `SKILL.md` folder, so the same clone serves every agent. Choose agents with `ODIN_AGENTS` (Linux/macOS) or `-Agents` (Windows); the default is `claude,antigravity`.

| Agent | Skills folder | Notes |
|---|---|---|
| `claude` | `<project>/.claude/skills/` | Claude Code; OpenCode also reads it |
| `antigravity` | `<project>/.agents/skills/` | Antigravity; OpenCode also reads it |
| `opencode` | `<project>/.opencode/skills/` | only needed if neither of the two above is listed |
| `hermes` | `~/.hermes/skills/` | home folder; `HERMES_HOME` overrides |

```bash
ODIN_AGENTS=claude,antigravity,hermes scripts/install.sh <project-dir>
```

One real clone is kept (an existing one, else the first project-level agent listed); the other places are links to it. Locations follow each agent's documentation as of December 2026. `install.ps1` uses junctions and has not been run on Windows yet.

## Use

- New project: "Use odin-skill to start a new project: <idea>"
- Existing code without docs: "odin-skill: adopt this project"
- Next session: "odin-skill: resume"
- Structured folders for a new project: after the design is agreed, the skill proposes a profile and runs `python3 scripts/scaffold.py <profile> <dir> --name <name>` (dry run, then `--apply`). See `references/layouts.md`.
- Tidy an existing project: "odin-skill: restructure the folders". It follows `references/restructure.md`.

## Files

```
odin-skill/
├── SKILL.md                 # the workflow (loaded when the skill triggers)
├── references/templates.md  # doc templates (loaded only when writing design/)
├── references/layouts.md    # folder layout profiles (loaded when scaffolding)
├── references/restructure.md # how to move folders of a running project safely
└── scripts/
    ├── install.sh|.ps1      # install or update in a project, for one or more agents
    └── scaffold.py          # create a project folder tree from a profile
```

## License

[Apache License 2.0](LICENSE)
