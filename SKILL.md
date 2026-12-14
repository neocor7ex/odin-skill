---
name: odin-skill
description: Structured, documented, token-efficient development workflow for any software project, shared by humans and AI. Use when starting a new project or feature ("buat aplikasi", "new project", "design first"), when resuming work in a project that has a numbered design/ folder ("lanjutkan", "resume", "continue"), or when the user asks for design docs, a progress board, a step-by-step build process, a structured folder layout for a new project, or to tidy the folders of an existing one. Also use when the user asks for a PRD (requirements), an ERD (data model), or what a professional software project needs from start to finish (requirements, design, environment, testing, release, operations, handover). Runs discovery, gets the design agreed, writes numbered .md files in design/, then builds in small verified, recorded steps.
license: Apache-2.0
---

# Odin Skill — design first, small verified steps, always recorded

Goal: every project follows the same flow and the same document set, so any human or AI can pick it up, work fast, and spend few tokens.

Core loop in one line: **small step → build → test → record → report → ask when unsure.**

## 0. Pick the mode (always first)

Check the project root for `design/`:

| Situation | Mode | Go to |
|---|---|---|
| `design/` exists with `03.progress.md` | **Resume** | §4, then §5 |
| No `design/`, little or no code | **New** | §1 → §2 → §3 → §3b |
| No `design/`, code already exists | **Adopt** | §1 (read the code first, ask only what code cannot tell) → §2 → §3 |
| User asks to change an agreed design | **Change** | §6 |
| User asks to tidy or move the folders of a project that already runs | **Restructure** | §6b |

Never recreate or overwrite an existing `design/` folder. Talk to the user in their language; code, file names and commit messages may be English.

## 0b. The whole project, start to finish

Every project passes nine phases, whether it is a personal tool or a client system. [references/lifecycle.md](references/lifecycle.md) holds the checklist and "done when" of each phase, the traceability rule, and a glossary for beginners. Read only the phase you are in.

| # | Phase | Where in this skill | Main output |
|---|---|---|---|
| 1 | Initiation and discovery | §1 | Goal, KPIs, stakeholders, scope, budget, legal, risks (chat only) |
| 2 | Requirements | §1 → §3 | `07.prd.md`, the PRD ([references/prd.md](references/prd.md)) |
| 3 | Design | §2 → §3 | `01`, `04`, `05`, `10.data_model.md` with the ERD ([references/erd.md](references/erd.md)), API, UI |
| 4 | Working environment | §3, §3b | Repo, folders, check script, CI, environments, `02`, `06` |
| 5 | Implementation | §5 | Steps in `03`, each serving F-IDs of `07` |
| 6 | Testing | §5 stage 5 | Automated, smoke and human tests; UAT from the acceptance criteria in `07` |
| 7 | Release | Last phase in `03` | `51.release_guide.md`: go-live, migration, rollback |
| 8 | Operations | After release | `52.operations_guide.md`: monitoring, backups, incidents |
| 9 | Closing and handover | Final phase in `03` | Handover package, signed acceptance, retrospective |

Scale the paperwork to the project (a one-page PRD and a logical ERD for a small tool), but never skip a phase: shrink it. Every Must feature must be traceable PRD → ERD → step → test.

## 1. Discovery (chat only, write no files)

Ask short questions in small batches (max 4 per batch), each with a recommended default. Skip what the user or the code already answered. Cover:

1. Goal: what problem, for whom, what does "done" look like (acceptance criteria).
2. Scope: must-have now vs later; explicit non-goals.
3. Environment: target platforms/OS/hardware, deployment, offline/online.
4. Stack: language, framework, build tool, storage (propose one, with reason).
5. Integrations: other systems, APIs, devices; who starts connections.
6. Constraints: license policy (default: permissive only — MIT/BSD/Apache-2.0), security, performance budget, data privacy.
7. Invariants: rules that must never break (e.g. "on any failure the result is NG/rejected, never silently OK", "old files must keep loading").
8. Way of working: test levels available, who does human testing, git (local only or remote), doc language.

Discovery also gathers the PRD content (phase 2): users, KPIs, features as user stories with acceptance criteria, MoSCoW priorities, non-functional targets with numbers, assumptions and risks. Propose a feature list from the goal and let the user cross items out. How to ask and what a good answer looks like: [references/prd.md](references/prd.md). For a client project add stakeholders, budget, timeline and legal (contract, code ownership, data-protection law).

## 2. Design proposal (chat only)

Present one compact proposal (aim ≤ 80 lines):

- Summary (3 lines), architecture sketch (ASCII), stack with reasons
- Features `F1…` with MoSCoW priority and their key acceptance criterion (the full PRD is written in §3)
- Data model, if the project stores data: conceptual ERD (entities and relations, ASCII or Mermaid) per [references/erd.md](references/erd.md)
- Folder layout (nearest profile in [references/layouts.md](references/layouts.md)), invariants, risks and how to reduce them
- Phases as lettered milestones (A, B, C…) with 3–8 steps each; first phase = walking skeleton that builds and runs; last phases = Release, and Handover for a client ([references/lifecycle.md](references/lifecycle.md) phases 7–9)
- Open questions, each with a recommended answer
- The list of design files that will be created (§3)

Mark each item **[Fixed]** (user decided) or **[Proposed]** (your suggestion). Iterate until the user explicitly agrees ("setuju", "OK", "approved", "lanjut"). Silence or a vague reply is not agreement.

## 3. Write the design folder (only after agreement)

Create `design/` in the project root with numbered files. Templates: [references/templates.md](references/templates.md).

### Numbering bands (fixed — never renumber)

| Band | Content | Read when |
|---|---|---|
| `00–09` | **Core**: always present | every session (targeted) |
| `10–49` | Design detail per area (data, API, UI, modules) | only when the step touches that area |
| `50–69` | Guides: build, deploy, operate, test on other platforms | when needed |
| `70–89` | Reports and measurements (benchmarks, audits, parity) | when needed |
| `90–99` | History: journal, handoff snapshots, superseded docs | only when asked |

Core files (always):

| File | Purpose |
|---|---|
| `01.global_design.md` | **Source of truth** for decisions, constraints, invariants, glossary, document map |
| `02.workflow.md` | How we work in this project: commands, test levels, when to ask, done checklist |
| `03.progress.md` | Progress board: next step, in progress, pending confirmation, open issues (kept short) |
| `04.project_structure.md` | Folder rules, architecture layers, runtime flow |
| `05.decisions.md` | Decision log `D-001…`: what, why, status (the "why" lives here, the "what" in 01) |
| `06.dependencies.md` | Third-party: name, version, license, location (if the project has dependencies) |
| `07.prd.md` | **Requirements (PRD)**: goal, KPIs, users, features `F-xx` with acceptance criteria, non-functional, out of scope, change history ([references/prd.md](references/prd.md)) |

Optional files: create only what the project needs, e.g. `10.data_model.md` (the ERD; **required when the project stores data**, see [references/erd.md](references/erd.md)), `11.api_contract.md`, `12.ui_design.md`, `13.ui_structure.md`, `14.<module>_design.md`, `50.build_guide.md`, `51.release_guide.md`, `52.operations_guide.md`, `70.<topic>_report.md`, `90.journal.md`.

Rules:
- Name: `NN.lower_snake_case.md`. A number, once given, never changes (links stay valid). New doc → next free number in its band.
- A doc that becomes obsolete is not moved or renamed: set its header `Status: historical` and update the map in `01`.
- Supporting files (scripts, images, raw data) go in `design/<NN>_<topic>/`.
- Every doc starts with the header block from the templates (purpose, truth rule, last verified).
- `01` is the only place a decision is stated; other docs link to it (`see 01 §4`, `D-012`) instead of copying. Likewise `07` is the only place a requirement is stated; `01` §1 summarises and links to it.
- **Adopt** mode: rebuild `07` from what the code does and `10` from the schema or migrations; mark items **[Proposed]** until the user confirms.
- A project started before `07` existed in this skill keeps working without it: offer it once when a scope question comes up, never create it silently.

Then: create the folders from `04`, a root `README.md` that points to `design/`, a single check script (§5 stage 4–5), and initialise git if the user agreed. First commit: `A0: design agreed`.

## 3b. Scaffold the folders (new projects, after §3)

Create the folder tree from the layout agreed in §2, so every project starts structured and in the same way.

1. Pick the nearest profile in [references/layouts.md](references/layouts.md) (`app`, `library`, `cli`, `web`, `content`, `agents-workspace`); change only what the proposal changed.
2. Dry run: `python3 scripts/scaffold.py <profile> <project-dir> --name <name>`. Show the tree and wait for agreement.
3. Apply with `--apply`. The script never overwrites a file and refuses a folder that already holds project files. In **Adopt** mode do not scaffold over existing code: add only the missing parts with `--adopt` if the user asks, or use Restructure (§6b) to move things.
4. Paste the final tree into `04.project_structure.md` and record any non-default choice in `05`.

## 4. Resume (start of every session) — cheap reading

Read in this order, and stop as soon as you know enough:

1. `design/03.progress.md` → sections "Next step", "In progress", "Pending confirmation".
2. `design/02.workflow.md` → only "Commands" and "When to ask" (if not already known this session).
3. `design/01.global_design.md` → list headings (`grep -n '^#' …`), read only sections the step touches.
4. `design/07.prd.md` → only the rows of the F-IDs the step serves.
5. Band `10–49` docs only for the area being changed (`10` when the step touches stored data). Never read `90–99` unless asked.

If "In progress" is not empty, finish or cleanly roll back that step first. Then tell the user in ≤ 5 lines where things stand and what you will do next; start once the next step is clear and needs no decision.

## 5. The step loop (seven stages, same for humans and AI)

A **step** = one verifiable outcome, with an ID from the progress board (`C1`, `E4b`) and the F-ID(s) of `07` it serves (none for pure set-up steps). If a step needs more than ~1 hour of work or touches more than ~5 files, split it.

| # | Stage | What to do |
|---|---|---|
| 1 | **Read** | §4. Know where we are and which rules apply |
| 2 | **Plan** | 3–5 lines: what changes, which F-IDs it serves, which files, how it will be tested. Set the step to 🔄 and fill "In progress" in `03` |
| 3 | **Implement** | Change only what the step needs. No drive-by refactors; note them as new steps instead |
| 4 | **Build** | Must be clean per project policy (default: 0 errors, 0 warnings) |
| 5 | **Test** | Run the one check script (e.g. `scripts/check_all.sh`), then smoke test, then list the human tests needed (see below). The acceptance criteria of the served F-IDs are test cases |
| 6 | **Record** | Update `03` (status, what was tested, what was not), affected docs, `05` if a decision was taken, `06` if a dependency was added, `10` and its migration table if stored data changed (only ever through a migration), the feature status in `07` when all its steps are ✅. Clear "In progress". Commit: `<ID>: <summary>` |
| 7 | **Report** | ≤ 15 lines: done, not tested, decisions needed. End with the compact "Pending confirmation" list (ID + one line + status). Wait if there is a question |

### Test levels
1. **Automated** — unit/self tests, no UI or hardware. New logic adds new checks. One script runs all of them and prints PASS/FAIL per suite.
2. **Smoke** — start the app for a few seconds: no crash, no error output. Never point it at real production systems (PLC, servers, customer data); use local/mock targets.
3. **Human** — screens, touch, real hardware, real networks. Only a human can do this; say exactly what to try.

Status legend (use everywhere): ✅ done and tested · 🟨 code done, waiting for human/real-environment test · ⬜ not started · ⛔ blocked on the user · 🔄 in progress.
A step touching UI or hardware is ✅ only after the human test. Untested things are written as "not tested", never implied.

### When to stop and ask
- Several reasonable options (stack, library, UX, data format)
- Changing the meaning of results, thresholds, or business rules
- Deleting or overwriting files/data, discarding changes (`git reset`, `git restore`), pushing to a remote
- Large or external downloads, admin rights (`sudo`), new dependency (check license first)
- Touching systems you do not own (servers, devices, other repos)
- Editing `01` beyond recording a decision the user made
- A risk to performance, security or safety you discovered

Do not ask for: typos, adding tests, fixing warnings, updating progress notes.
How to ask: short question, clear options, your recommendation first with one reason.

### When something fails
Stop → read the actual error → find the cause, do not guess → if not found quickly, propose returning to the last commit (ask before discarding) → write it under "Open issues" in `03` (symptom, suspicion, tried) → tell the user plainly.

### Done checklist (every step)
- [ ] Build clean · automated checks pass (and grew if logic was added) · smoke test passes
- [ ] Acceptance criteria of the served F-IDs checked, or listed as human tests
- [ ] Data model changed only by a migration, and `10` updated
- [ ] Project invariants from `01` still hold
- [ ] `03` updated, "In progress" cleared · affected docs updated and consistent with `01`
- [ ] New dependency recorded in `06` · decision recorded in `05`
- [ ] Untested items written as "not tested" · open questions asked · commit made

## 6. Changing an agreed design

Propose the change (what, why, impact, alternatives) → wait for agreement → add `D-xxx` to `05` (mark the old one `Superseded by D-xxx`) → update the affected sections of `01` → fix any doc that now contradicts `01` → add or re-plan steps in `03`.

A **scope change** (change request: a feature added, changed or dropped) also: bumps the version of `07` with a row in its change history, checks the impact on `10` (a new migration if stored data changes), and re-estimates the remaining steps. Get explicit agreement (for a client: in writing) before building it.

## 6b. Restructure (tidy the folders of a project that already runs)

A move is risky when anything runs on its own (scheduled jobs, services, queues). Follow [references/restructure.md](references/restructure.md): agree the move list → back up → inventory what is alive → find every reference, data files included → rehearse on a copy → cut over in a quiet window → verify one full cycle → remove the aliases. Never move a folder the user is editing. Record the work as a step in `03` and a decision `D-xxx` in `05`, and update `04`.

## 7. Truth rules (resolve conflicts the same way every time)

1. **Decisions:** `01.global_design.md` wins over every other doc. **Requirements** (features, acceptance criteria, scope): `07.prd.md` wins. A conflicting doc is fixed.
2. **Description of current implementation** (structure, UI sizes, data model in `10`): the **code** wins; update the doc to match.
3. **Code contradicts a decision in `01`:** that is a bug or an unrecorded change. Mark it **[Code drift]** in `01`, add a step or ask the user. Do not silently change either.
4. Status of work lives only in `03`. The "why" of decisions lives only in `05`.

## 8. Token discipline

- Read targeted (§4); grep headings before reading a long doc; never read the whole `design/` folder.
- Keep `03.progress.md` under ~200 lines: when a phase is fully ✅, collapse it to one line and move its table to `90.journal.md`.
- Keep any core doc under ~400 lines; split detail into a band `10–49` doc.
- Link, do not copy. Refer to decisions by ID.
- Edit docs with small targeted edits, not full rewrites.
- One check script instead of many commands. Summarise its output; do not paste logs.
- Reports ≤ 15 lines. No handoff/summary files unless the user asks (`03` is the handoff). If asked, write `9N.handoff_YYMMDD.md`.

## 9. Resuming in a new session

With this skill installed, the user only needs to say: **"odin-skill: resume"** (or "lanjutkan"). Without the skill installed, paste:

> Read `design/03.progress.md`, then only the needed parts of `design/02.workflow.md` and `design/01.global_design.md`. Continue from "Next step" using the seven-stage loop in `02`. Ask me before taking decisions.

This works only because every step ends with: `03` updated, the build passing, and any interrupted work described under "In progress".
