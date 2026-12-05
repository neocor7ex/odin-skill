# odin-skill

An [Agent Skill](https://agentskills.io/specification) for a structured, documented, token-efficient development workflow that humans and AI share.

**Flow:** discovery → design proposal → agreement → numbered docs in `design/` → small verified steps (build → test → record → report), resumable in any new session.

## What it gives every project

- The same document set in `design/`: `01.global_design` (source of truth), `02.workflow`, `03.progress`, `04.project_structure`, `05.decisions`, `06.dependencies`, plus optional area docs.
- Fixed numbering bands (`00–09` core, `10–49` design, `50–69` guides, `70–89` reports, `90–99` history), so numbers never change and links never break.
- A seven-stage step loop with three test levels and an honest status legend (✅ 🟨 ⬜ ⛔ 🔄).
- Clear rules for when the AI must stop and ask, and how conflicts between docs and code are resolved.
- Token discipline: targeted reading, a short progress board, link-don't-copy, one check script.

## Install

Claude Code (personal, all projects):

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

## Use

- New project: "Use odin-skill to start a new project: <idea>"
- Existing code without docs: "odin-skill: adopt this project"
- Next session: "odin-skill: resume"

## Files

```
odin-skill/
├── SKILL.md                 # the workflow (loaded when the skill triggers)
├── references/templates.md  # doc templates (loaded only when writing design/)
└── scripts/install.sh|.ps1  # install or update in a project
```

## License

[Apache License 2.0](LICENSE)
