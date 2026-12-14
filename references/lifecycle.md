# Odin Skill — the whole project, start to finish

Used by SKILL.md §0b. What a professional team prepares from the first conversation to the handover, phase by phase, and where each piece lives in odin-skill. The phase map is in SKILL.md §0b; this file holds the checklist and the "done when" of each phase.

Read only the phase you are in. Scale the paperwork to the project (see "Minimum for a small project" below), but never skip a phase: shrink it.

---

## Phase 1 — Initiation and discovery (SKILL.md §1, chat only)

Prepare:
- [ ] Business goal: which problem, for whom, and how success is measured (KPIs with numbers)
- [ ] Stakeholders: who decides, who uses the product, who accepts the result
- [ ] Rough scope: what is in, and what is explicitly out
- [ ] Budget, timeline, team roles, big milestones
- [ ] Legal (client projects): contract or statement of work, NDA, who owns the source code, third-party licenses, data-protection law where the users live (e.g. GDPR, Indonesia's UU PDP)
- [ ] First risk list: what is most likely to make the project fail

Done when: the user can say in two sentences what will be built and how success will be measured. No files are written yet.

## Phase 2 — Requirements → PRD (SKILL.md §1 → §3)

Prepare, following [prd.md](prd.md):
- [ ] Users and their roles
- [ ] Features as user stories with IDs (`F1`, `F2`…), each with testable acceptance criteria
- [ ] Priorities (MoSCoW); the Musts form the MVP
- [ ] Non-functional requirements with numbers (speed, security, availability, devices, backup)
- [ ] Out of scope for this version
- [ ] Assumptions, dependencies, risks, milestones

Done when: `design/07.prd.md` v1.0 is agreed explicitly (for a client: in writing).

## Phase 3 — Design → ERD and the other design docs (SKILL.md §2 → §3)

Prepare:
- [ ] Architecture sketch and stack, each with a reason (`01` §3 and §6, reasons in `05`)
- [ ] Data model: ERD derived from the PRD, following [erd.md](erd.md) → `10.data_model.md`
- [ ] API contract (OpenAPI or a table of endpoints) → `11.api_contract.md`, so front end and back end can work in parallel
- [ ] UI/UX: wireframes or a clickable prototype → `12.ui_design.md`
- [ ] Security design: who may log in and do what (authentication, authorization), what is encrypted, where secrets live, a short threat list (what can go wrong, who could attack, what we do about it)
- [ ] Every non-obvious choice recorded as a decision in `05` (this is the ADR, architecture decision record)

Done when: every Must feature in `07` can be traced to a component, to its data in `10` and to an API or screen.

## Phase 4 — Working environment (SKILL.md §3, §3b)

Prepare:
- [ ] Git repository, a branching rule (default: short-lived branches on one main branch), main branch protected if there is a remote
- [ ] Code style, linter, formatter, pull-request template
- [ ] One check script (SKILL.md §5) that CI runs on every push
- [ ] Separate environments: development, staging, production, each with its own config and database
- [ ] Secrets outside git (`config/` git-ignored or a secret manager); an example config (`.env.example`) committed
- [ ] A work board: `03.progress.md`, or an issue tracker linked from it
- [ ] PRD and ERD kept in the repository (`design/`), so their history is versioned with the code
- [ ] Infrastructure as code once there is more than one server

Done when: the walking skeleton (phase A in `03`) builds, passes the check script in CI and runs on staging.

## Phase 5 — Implementation (SKILL.md §5)

- Each step in `03` names the F-ID(s) it serves. Their acceptance criteria are the step's test cases.
- The data model changes only through migration files that match `10` ([erd.md](erd.md) §8). Never edit a production table by hand.
- Logging and error handling from the first step, not at the end.
- Unfinished features behind a feature flag if the product is released continuously.
- Every change is reviewed: by a teammate, or (AI working alone) against the done checklist and then by the user through the stage-7 report.
- Progress is reported on a fixed rhythm: the stage-7 report plus `03`.

Done when: every Must F-ID has all its steps ✅.

## Phase 6 — Testing (SKILL.md §5 stage 5)

Prepare:
- [ ] Automated: unit, integration, end-to-end
- [ ] Smoke test on staging
- [ ] Performance or load test wherever a non-functional requirement gives a number
- [ ] Security: dependency scan, static analysis, OWASP Top 10 check for web apps
- [ ] Data tests from the ERD constraints: duplicates refused, required fields enforced, no negative stock, no orphan rows
- [ ] UAT (user acceptance test): one checklist row per acceptance criterion in `07`, checked together with the user or client (this is the "human" test level)
- [ ] Bugs tracked with severity and priority (`03` "Open issues", or the tracker)

Done when: every Must acceptance criterion passes UAT and no high-severity bug is open. Optional report: `7N.uat_report.md`.

## Phase 7 — Release (last phase in `03`)

Prepare, recorded in `51.release_guide.md`:
- [ ] Go-live checklist: domain, TLS certificate, production config and environment variables, accounts and keys
- [ ] Backup taken right before the release
- [ ] Database migration rehearsed on staging with production-like data
- [ ] Rollback plan: how to return to the previous version and data state, who decides, and the time limit before rolling back
- [ ] Release notes / CHANGELOG
- [ ] Users told about downtime or visible changes

Deploying to production touches a system you do not own: always ask first (SKILL.md §5 "When to stop and ask").

Done when: production runs the new version, a smoke test passes on production, and a rollback was either not needed or done cleanly.

## Phase 8 — Operations and maintenance

Prepare, recorded in `52.operations_guide.md`:
- [ ] Monitoring and alerts: uptime, error rate, server resources
- [ ] Incident procedure: who is called, how it escalates, a short postmortem afterwards
- [ ] Scheduled backups, and a restore actually tested at least once
- [ ] Disaster recovery targets: how long a restore may take (RTO), how much data may be lost (RPO)
- [ ] Security and dependency updates on a schedule
- [ ] SLA and warranty period as agreed in the contract

Changes after release follow the same path as before: change request → new `07` version → `10` and a migration if data changes → new steps in `03`.

## Phase 9 — Closing and handover (final phase in `03`)

Prepare:
- [ ] Source code and every access handed over: repositories, servers, domains, third-party accounts; credentials rotated after the handover
- [ ] Technical documents: the `design/` folder with the final `07` and `10`, build, release and operations guides
- [ ] User manual and training for users or the client's team
- [ ] Formal acceptance: a signed acceptance document (in Indonesia: BAST, berita acara serah terima)
- [ ] Retrospective: what worked, what to change next time → `9N.retrospective.md`

Done when: the client has signed the acceptance and can run the system without you.

---

## Across all phases

- **Change requests** (SKILL.md §6): every scope change bumps the `07` version, is checked against `10` (new migration if the data changes), is re-estimated and is agreed explicitly (for a client: in writing) before any work starts. This is the main defence against scope creep.
- **Living documents:** `07` and `10` always describe the product as it is now.
- **Communication:** a fixed reporting rhythm; every decision written in `05` with the date.
- **Risks:** review the risk list at the start of each phase.

## Traceability: PRD → ERD → code → test

Every Must F-ID must have: at least one step in `03`, its data in `10` (if it stores any), and a test for each acceptance criterion. Check this at the end of phases 3, 5 and 6.

| PRD | ERD (`10`) | Steps (`03`) | Test / UAT |
|---|---|---|---|
| F1 Product catalog | `products.stock`, `products.active` | B1, B2 | Product with stock 0 cannot be bought |
| F3 Online payment | `payments`, `orders.status` | C3 | Status becomes "paid" after a successful payment |
| F4 Order tracking | `orders.status`, `orders.tracking_no` | C4 | Tracking number shown on the customer's order page |

## Minimum for a small or personal project

- [ ] One-page PRD: goal, F-IDs with acceptance criteria, out of scope ([prd.md](prd.md) §10)
- [ ] Logical ERD: tables, PK/FK, relations (if anything is stored)
- [ ] Git and the check script (CI if there is a remote)
- [ ] A staging environment, or at least a local copy with production-like config
- [ ] Backups
- [ ] A rollback plan, even if it is only "check out the previous tag and restore the backup"

## Glossary for beginners

| Term | Meaning |
|---|---|
| PRD | Product Requirements Document: what is built, for whom, why ([prd.md](prd.md)) |
| ERD | Entity Relationship Diagram: what data is stored and how it relates ([erd.md](erd.md)) |
| User story | "As a <role>, I want <action>, so that <benefit>" |
| Acceptance criteria (AC) | Testable conditions that say when a feature is done |
| MoSCoW | Priorities: Must, Should, Could, Won't (this time) |
| MVP | Minimum viable product: the Musts only |
| KPI | A number that shows whether the project reached its goal |
| PK / FK | Primary key (unique ID of a row) / foreign key (column pointing to another table) |
| Migration | A versioned script that changes the database structure |
| ADR | Architecture decision record: a decision with its reason (`05`) |
| CI / CD | Continuous integration (checks run on every push) / continuous delivery (automatic deploy) |
| Staging | A copy of production for testing before release |
| UAT | User acceptance test: the user checks the acceptance criteria |
| Rollback | Returning to the previous working version |
| SLA | Service level agreement: promised availability and response times |
| RTO / RPO | Maximum restore time / maximum data loss after a disaster |
| OWASP Top 10 | The ten most common web security risks |
