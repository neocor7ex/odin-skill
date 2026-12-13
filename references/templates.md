# Odin Skill — design file templates

Write the docs in the user's language. Replace `<…>`. Delete sections that do not apply; do not leave empty placeholders.

## Header block (top of every design doc)

```markdown
# <Title> — <Project>

> Purpose: <one line>. Source of truth: [01.global_design.md](01.global_design.md) (decisions win over this doc).
> <For descriptive docs:> Describes the code; if the code differs, the code is right and this doc is updated.
> Status: active | historical · Last verified: <YYYY-MM-DD>
```

---

## 01.global_design.md

```markdown
# Global Design — <Project>

> **Source of truth.** If another doc or README conflicts with this one, this one wins and the other is fixed.
> Markers: **[Fixed]** decided by the owner · **[Proposed]** suggestion not yet confirmed · **[Code drift]** decision not yet matched by the code.
> Last synced: <YYYY-MM-DD>

## 1. Goal and scope
- Problem / users: <…>
- Done means: <acceptance criteria>
- Non-goals: <…>

## 2. Environment and hardware
| Item | Value | Status |
|---|---|---|

## 3. Stack
| Aspect | Decision | Status |
|---|---|---|
| Language | <…> | [Fixed] (D-001) |

## 4. Supported platforms
| OS | Architecture | Status |
|---|---|---|

## 5. License policy
- Allowed: MIT, BSD, Apache-2.0 (plus ISC, zlib, public domain). Forbidden: <GPL/LGPL/AGPL, non-commercial>.
- Every dependency is recorded in [06.dependencies.md](06.dependencies.md) before use.

## 6. Architecture
<ASCII diagram + 3–6 bullets: components, who connects to whom, data formats>

## 7. Invariants (must never break)
1. <e.g. Any failure → result NG/rejected, never silently OK>
2. <e.g. Old saved files keep loading; new fields only add>
3. <e.g. No secrets (IPs, PINs, tokens) in shared files; machine config is git-ignored>

## 8. Area decisions
### 8.1 <Area> [Fixed]
- <decision> (D-0xx)

## 9. Document map
| Doc | Content | Status |
|---|---|---|
| 01.global_design.md | Source of truth | active |
| 02.workflow.md | How we work | active |
| 03.progress.md | Progress board | active |
| 04.project_structure.md | Folders and architecture | active |
| 05.decisions.md | Decision log | active |
| 06.dependencies.md | Third-party list | active |

Numbering bands: 00–09 core · 10–49 design detail · 50–69 guides · 70–89 reports · 90–99 history. Numbers never change.

## 10. Glossary
| Use | Do not use | Note |
|---|---|---|
```

---

## 02.workflow.md

```markdown
# Workflow — <Project>

> How we work. Follows odin-skill. Source of truth: [01.global_design.md](01.global_design.md). Board: [03.progress.md](03.progress.md).

## 1. In one sentence
Small step → build → test → record → report → ask when unsure. Like building a house: one wall at a time, checked, written down, and the owner decides the important choices.

## 2. Golden rules
1. One step, one goal.
2. Always buildable: every step ends with a clean build (<0 errors, 0 warnings>).
3. Done = tested. If it cannot be tested yet, write "not tested".
4. Record every step in 03.progress.md, and keep docs consistent with 01.
5. Ask, do not guess.
<+ project invariant reminder, e.g. "failure = NG, never OK">

## 3. Commands
| Purpose | Command |
|---|---|
| Build | `<…>` |
| All automated checks | `<scripts/check_all.sh>` |
| Smoke test | `<timeout 6 ./bin/app>` (local/mock targets only) |
| Run | `<…>` |

## 4. Seven stages per step
| # | Stage | Meaning |
|---|---|---|
| 1 | Read | 03 (next step) + needed parts of 01 |
| 2 | Plan | 3–5 lines: change, files, test. Split if > ~1 h or > ~5 files |
| 3 | Implement | Only what the step needs |
| 4 | Build | Clean |
| 5 | Test | Automated → smoke → list human tests |
| 6 | Record | 03, affected docs, 05/06 if needed, commit `<ID>: <summary>` |
| 7 | Report | Done / not tested / decisions needed + pending-confirmation list |

## 5. Test levels
1. Automated: <suites and what they cover>
2. Smoke: <how>
3. Human: <what only the owner can test: screens, hardware, real network>
A UI/hardware step is ✅ only after the human test; before that it is 🟨.

## 6. When to ask
<project list: options, result meaning, delete/overwrite, downloads, sudo, other systems, new dependency, editing 01, risks>
Not needed for: typos, tests, warnings, notes.

## 7. Safety rules
- <folders never deleted, git local/remote policy, files not in git, systems never touched, how large changes are split>

## 8. When something fails
Stop → read the error → find the cause → propose rollback to last commit (ask first) → log in 03 "Open issues" → tell the owner plainly.

## 9. Done checklist
- [ ] Build clean · checks pass (grew with new logic) · smoke passes
- [ ] Invariants hold · 03 updated · docs consistent with 01
- [ ] 05/06 updated if needed · "not tested" written honestly · questions asked · commit made

## 10. Resume in a new session
"odin-skill: resume" — or paste: Read design/03.progress.md, then the needed parts of 02 and 01. Continue from "Next step" with the seven stages. Ask before deciding.
```

---

## 03.progress.md  (keep under ~200 lines)

```markdown
# Progress Board — <Project>

> Workflow: [02.workflow.md](02.workflow.md) · Source of truth: [01.global_design.md](01.global_design.md)
> **Update at the end of every step.** Last updated: <YYYY-MM-DD>
> ✅ done and tested · 🟨 code done, waiting for human/real test · ⬜ not started · ⛔ waiting for owner · 🔄 in progress

## Next step
<ID + one or two lines. Note if a question must be answered first.>

## In progress
None. <or: step ID · done so far · remaining · files touched>

## Pending confirmation
| ID | What the owner must check or answer | Status (<date>) |
|---|---|---|

## Open issues
| Issue | Impact | Plan |
|---|---|---|

## Decisions needed
| Related | Question (with recommended answer) |
|---|---|

## Phases
Completed phases: <A (see 90.journal.md)>

### <B. Phase name>
| ID | Step | Status | Notes (what was tested, what was not) |
|---|---|---|---|
| B1 | <…> | ⬜ | |
```

---

## 04.project_structure.md

```markdown
# Project Structure — <Project>

> Describes the code; if the code differs, the code is right. Decisions: [01.global_design.md](01.global_design.md).

## 0. Folder rules (humans and AI)
1. Root holds only build/run entry files, README, config of the build (<list>).
2. Each file lives in the folder of its function: `src/`, `tests/`, `scripts/`, `config/` (machine-specific, git-ignored), `assets/`, `libs/`, `design/`, `<build output>/`.
3. Paths in code are relative to the project root.
4. Scripts change to the project root first.
5. Files with IPs, PINs, tokens, or machine data go in `config/` and are git-ignored.

## 1. Folder tree
<tree with one-line comments; start from a profile in layouts.md>

## 2. Architecture layers
<diagram + responsibilities; what may depend on what>

## 3. Runtime flow
<startup, main loop / request flow, shutdown>

## 4. Build and dependencies
<build system, targets, outputs>
```

---

## 05.decisions.md

```markdown
# Decision Log — <Project>

> The "why" of each decision. The current decision itself is stated in [01.global_design.md](01.global_design.md).
> Status: Fixed · Proposed · Superseded by D-xxx

| ID | Date | Decision | Reason / alternatives considered | Status |
|---|---|---|---|---|
| D-001 | <YYYY-MM-DD> | <…> | <…> | Fixed |
```

---

## 06.dependencies.md

```markdown
# Dependencies — <Project>

> Record before use. Policy: [01.global_design.md](01.global_design.md) §5.

| Name | Version | License | Location / how obtained | Used for | Notes |
|---|---|---|---|---|---|

## To verify with legal
<items not clearly permissive: system libraries, proprietary SDKs, model weights>
```

---

## 90.journal.md  (history, not read at resume)

```markdown
# Journal — <Project>

> History only. Current state: [03.progress.md](03.progress.md).

## Completed phases
### A. <Phase> (completed <date>)
<the phase table moved from 03>

## Short log
| Date | What happened |
|---|---|
```
