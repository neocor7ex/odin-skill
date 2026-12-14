# Odin Skill — writing the PRD

Used by SKILL.md §1–§3 (phase 2 in §0b). Result: `design/07.prd.md`; template in [templates.md](templates.md).

## 1. What a PRD is

The **Product Requirements Document** says **what** is built, **for whom** and **why**, in business language. It does not say **how**: stack, database and framework belong to the design (`01`, `05`, `10`).

- Written by: the product owner or analyst, or the AI together with the user during discovery.
- Agreed by: the user or client, explicitly (for a client: in writing).
- Used afterwards for: settling scope disputes, estimates, the steps in `03`, tests, UAT, and change requests.

## 2. Sections

| Section | Content | Example (online store) |
|---|---|---|
| Header | Title, version, owner, author, date, status | v1.0, draft |
| Background | The problem today | Orders arrive by chat and get lost |
| Goals and KPIs | Targets with numbers | ≥ 70% of orders through the website within 3 months |
| Users | Roles or personas | Customer (mostly on phones), admin |
| Features | User stories with IDs, acceptance criteria, priority | F1 Catalog, F2 Checkout… |
| Main user flows | The main paths, step by step | Browse → cart → pay → track |
| Non-functional | Speed, security, availability, devices, backup, law | Page loads in ≤ 3 s on 4G; HTTPS |
| Out of scope | What this version does not do | Vouchers, mobile app |
| Assumptions, dependencies, risks | What we take as true, what we wait for, what may go wrong | Payment gateway verification takes 1–2 weeks |
| Milestones | Big dates | Release in week 8 |
| Change history | Version, date, change, agreed by | — |
| Agreement | Who agreed, when | — |

## 3. User stories and acceptance criteria

- **User story:** "As a <role>, I want <action>, so that <benefit>."
  Example: "As a customer, I want to see the stock of a product, so that I do not order something that is sold out."
- **Acceptance criteria (AC):** 1–5 per story, each answerable with **pass or fail**. Use *Given / When / Then* when it helps:
  *Given* a product with stock 0, *when* a customer opens its page, *then* the label "Sold out" is shown and the buy button is disabled.

| Not testable | Testable |
|---|---|
| "Checkout is easy" | "Given a cart with items, when the customer enters an address, then shipping cost and total appear without reloading the page" |
| "The app is fast" | "Product pages load in ≤ 3 s on a 4G phone" (non-functional N1) |
| "Login is secure" | "After 5 wrong passwords the account is locked for 15 minutes" |

## 4. Priorities (MoSCoW)

- **Must**: the product is useless without it. The Musts are the MVP.
- **Should**: important, but the launch can happen without it.
- **Could**: nice to have, done if time allows.
- **Won't (this time)**: moved to "Out of scope".

If everything is a Must, ask for each item: "Would you delay the launch for this?"

## 5. How to build it

1. Interview the stakeholders and some future users: what is the problem, how do they work today, what hurts most.
2. Write the background and the goals, with KPIs as numbers.
3. List every wish as a user story and give it an ID (`F1`, `F2`…).
4. Write acceptance criteria for each story.
5. Prioritise with MoSCoW; put the Won'ts in "Out of scope".
6. Add non-functional requirements (IDs `N1`, `N2`…), assumptions, risks and milestones.
7. Review it with the user or client and revise.
8. Get explicit agreement and mark it **v1.0**.

For the AI:
- Gather this during discovery (SKILL.md §1), at most 4 questions per batch, each with a recommended answer. Propose a feature list from the goal and let the user cross items out; that is faster than asking them to invent one.
- Show the feature list with priorities in the design proposal (§2), and write the full `07` only after agreement (§3).
- **Adopt mode:** list what the existing code does as features, mark each **[Proposed]**, and ask the user which are still wanted and what is missing.

## 6. Quality check before asking for agreement

- [ ] Every feature has an ID, and every ID is unique
- [ ] Every acceptance criterion is pass/fail testable
- [ ] Non-functional requirements carry numbers
- [ ] No technology choices in the PRD (they go to `01`/`05`)
- [ ] "Out of scope" is filled in
- [ ] KPIs are measurable after release
- [ ] Every Must can be delivered within the milestones, or the risk is written down

## 7. Common mistakes

- Requirements that are too vague ("fast", "easy", "modern").
- No "Out of scope", so every later wish looks like it was always included.
- No explicit or written agreement.
- The PRD is not updated when the scope changes, so it stops being the reference.
- Describing the solution instead of the need ("use a dropdown" instead of "the customer picks one of the delivery options").

## 8. Versions and change requests

- v1.0 at agreement. Every change after that goes through SKILL.md §6: new version (v1.1, v1.2…), a row in the change history, impact checked on `10` and on the plan in `03`, and agreement before work starts.
- F-IDs are never reused or renumbered. A dropped feature keeps its row with status `dropped (vX.Y)`.

## 9. PRD or SRS?

A PRD looks at the product and the business. An **SRS** (Software Requirements Specification) is more technical and detailed, often following ISO/IEC/IEEE 29148, and is common in government and enterprise projects. If the client asks for an SRS, keep `07` as the summary and add `15.srs.md` in band 10–49. Small and medium projects only need the PRD.

## 10. One-page PRD (small or personal projects)

Keep only: background (2 lines), goal and KPI, features with acceptance criteria, out of scope. Everything else may be one line or left out. A one-page PRD is still written, still versioned, and still agreed.

## 11. Example: one-page PRD for an online store

> **PRD — "Kopi Nusantara" online store** · v1.0 · Owner: shop owner · Status: draft

**Background:** orders come in by chat and are written down by hand; orders get lost, stock does not match, and the admin spends about 3 hours a day answering chats and checking transfers.

**Goals and KPIs** (3 months after release): ≥ 70% of orders through the website; admin time ≤ 1 hour a day; zero orders accepted for sold-out products.

**Users:** customers (retail, mostly on phones); admins (1–2 people).

| ID | User story | Acceptance criteria | Priority |
|---|---|---|---|
| F1 | As a customer, I want to browse products with price and stock | Photo, price and stock shown; stock 0 → "Sold out", cannot be bought | Must |
| F2 | As a customer, I want a cart and checkout | Quantities editable; shipping cost and total computed from the address | Must |
| F3 | As a customer, I want to pay online | Virtual account, e-wallet, QR payment via a payment gateway; order becomes "paid" automatically | Must |
| F4 | As a customer, I want to track my order | Status awaiting payment → paid → shipped (with tracking no.) → done; e-mail on each change | Must |
| F5 | As a customer, I want an account | Sign up with e-mail and password; password reset | Must |
| F6 | As an admin, I want to manage products | Add, edit, deactivate products; change stock | Must |
| F7 | As an admin, I want to manage orders | List and filter by status; enter tracking no.; stock drops when payment succeeds | Must |

**Non-functional:** N1 pages load in ≤ 3 s on 4G, mobile first · N2 HTTPS, passwords hashed, personal data handled as the data-protection law requires · N3 daily automatic backup.

**Out of scope (v1.0):** mobile app, vouchers, loyalty points, several warehouses, product reviews, live chat.

**Assumptions and risks:** the owner supplies photos and texts for ~50 products by week 4; payment gateway verification may take 1–2 weeks, so it starts in week 1.

**Milestones:** weeks 1–2 design agreed · weeks 3–6 F1–F7 · week 7 UAT · week 8 release.

The ERD derived from this PRD is the example in [erd.md](erd.md) §6.
