# Changelog

## v0.3

- **Whole lifecycle** (SKILL.md §0b, `references/lifecycle.md`): nine phases from initiation to handover, each with a checklist and a "done when"; work that runs across all phases (change requests, living docs, risks); the traceability rule PRD → ERD → step → test; a minimum set for small projects; a glossary for beginners. Release and handover become the last phases in `03`, with `51.release_guide.md` and `52.operations_guide.md`.
- **PRD** (`references/prd.md`, new core doc `07.prd.md`): user stories with IDs `F1…`, pass/fail acceptance criteria, MoSCoW, non-functional targets, out of scope, versions and change history, one-page form, online-store example. Discovery (§1) gathers it; the proposal (§2) lists the features; `07` wins on requirements (§7), `01` on decisions.
- **ERD** (`references/erd.md`, `10.data_model.md` required when data is stored): parts, cardinality, crow's foot notation, three levels, ten steps from PRD to ERD, Mermaid example with feature coverage, rules of thumb, changing the schema only through migrations.
- Step loop: each step names the F-IDs it serves; their acceptance criteria are test cases; data changes are recorded in `10`. Done checklist, `02` and `03` templates follow. Scope changes (§6) bump the PRD version and check the ERD.
- Projects started with v0.2 keep working without `07`; the skill offers it once instead of creating it silently.

## v0.2

- **Scaffold** (SKILL.md §3b): `scripts/scaffold.py` creates a project folder tree from a profile: `app`, `library`, `cli`, `web`, `content`, `agents-workspace`. Dry run by default, never overwrites, refuses a non-empty folder unless `--adopt`. Profiles are documented in `references/layouts.md`; `--selftest` checks the two stay in step.
- **Restructure mode** (SKILL.md §6b, `references/restructure.md`): agree the move list, back up, inventory what is running, find every reference (data files included), rehearse on a copy, cut over in a quiet window, verify one scheduled cycle, then remove aliases.
- **Several agents**: `install.sh` and `install.ps1` install for Claude Code, Antigravity, OpenCode and Hermes (`ODIN_AGENTS` / `-Agents`), keeping one clone and linking the rest. Default `claude,antigravity`.
- Mode table, proposal checklist and the `04.project_structure.md` template point to the layout profiles.
- Not yet tested: `install.ps1` (no Windows or PowerShell available when it was written).

## v0.1

Workflow, templates, install scripts.
