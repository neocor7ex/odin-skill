# Changelog

## v0.2

- **Scaffold** (SKILL.md §3b): `scripts/scaffold.py` creates a project folder tree from a profile: `app`, `library`, `cli`, `web`, `content`, `agents-workspace`. Dry run by default, never overwrites, refuses a non-empty folder unless `--adopt`. Profiles are documented in `references/layouts.md`; `--selftest` checks the two stay in step.
- **Restructure mode** (SKILL.md §6b, `references/restructure.md`): agree the move list, back up, inventory what is running, find every reference (data files included), rehearse on a copy, cut over in a quiet window, verify one scheduled cycle, then remove aliases.
- **Several agents**: `install.sh` and `install.ps1` install for Claude Code, Antigravity, OpenCode and Hermes (`ODIN_AGENTS` / `-Agents`), keeping one clone and linking the rest. Default `claude,antigravity`.
- Mode table, proposal checklist and the `04.project_structure.md` template point to the layout profiles.
- Not yet tested: `install.ps1` (no Windows or PowerShell available when it was written).

## v0.1

Workflow, templates, install scripts.
