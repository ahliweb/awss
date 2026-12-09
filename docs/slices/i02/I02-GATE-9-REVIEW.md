# I02 Gate 9 Readiness Review and Phased Handoff Plan (School Library Circulation and Membership)

Version: v0.1.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #7 | Lifecycle step(s): 9
Document Changeset: I02-06
Evidence baseline: AWSS `main` at `ea422e2` (read 2026-12-10); AWBMS `main` at `31457d01ec922442cafe1fe5ba07e9eb9fd20073` (committed 2026-12-09T21:43:09Z, resolved through the GitHub API on 2026-12-10; the I02 documents themselves were written against the older AWBMS pin `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`); AWBMS issue `ahliweb/awbms#124`, `docs/architecture/gates.json` and AWBMS ADR-0022 read on 2026-12-10 through the GitHub API; WCAG, OpenAPI and other external pages were not re-fetched for this review.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document records an independent cross-specification review of the specification set of pilot slice I02 (school library circulation: lending a physical copy to a member and recording its return; OPAC means the online public access catalogue) against the Gate 9 checklist, which is the Definition of Ready: the check that the specifications agree with each other well enough for atomic implementation issues to be written. Gate 9 is not the AWBMS verification gate `VG-09` (performance evidence). The review applies the checklist to the smallest first vertical slice, defined in section 3, and records for each checklist item the result `lolos` (passed), `gagal` (failed) or `N/A` (not applicable, with a reason). The companion file [I02-GATE-9-RECORD.md](I02-GATE-9-RECORD.md) holds the same outcome in the gate-record layout, ready to be posted on issue #7.

**The reviewer records a checklist result and decides nothing.** The agent that wrote this document did not write any of the specifications reviewed. It does not approve, pass or fail the gate. The gate decision belongs to the repository owner, recorded as `PENDING` below. This document does not authorise implementation, the creation of implementation issues, admission of a library module into AWBMS, or a release.

**Scope.** (1) Definition of the smallest first vertical slice and an applicability matrix. (2) An evidence register with digests. (3) A result per checklist item with coverage numbers computed by queries over the merged documents, including the requirement-to-screen-to-table-to-permission-to-operation-to-test trace, screen data needs against operations, personal-data tables, endpoint permissions, conditional artefacts, test parents, the mock, a second-pass security and privacy check, the test strategy and the issue-level Definition of Done. (4) The pilot-specific items of the engineering roadmap that are human activities not yet done (process owner, lawful basis and retention approval, usability tests). (5) The AWBMS platform Gate 9 (`ahliweb/awbms#124`) and admission (AWBMS ADR-0022). (6) A blocker register with owner roles that points to the blockers the specifications already define. (7) The conditional handoff plan. (8) The record that Gate 15 has not started.

**Non-goals.** Product code, migrations, API registration, deployment, real member, staff or loan data, any change to an architecture decision record or to another I02 document, creation of issues, and any claim of readiness. Errors found in other documents are reported in section 8 and are not fixed here.

**Relationships.**

| Document | Relationship |
|---|---|
| [PRD](I02-DISCOVERY-PRD.md) v0.4.0 (issue #3, `I02-01`) | Reviewed input: requirements `REQ-I02-001`…`069`, tests `TST-I02-001`…`069`, `SOP-I02-01`…`06`, `BPM-I02-01`…`03`, process-owner validation `PV-I02-01`…`07` |
| [Threat and privacy analysis](I02-THREAT-PRIVACY.md) v0.4.0 (issue #3, `I02-02`) | Reviewed input: `THR-I02`, `DPI-I02`, `RET-I02`, data-subject path, approvals `APR-I02` |
| [UX prototype and usability-test plan](I02-UX-PROTOTYPE-UXT.md) v0.2.2 (issue #4, `I02-03`) | Reviewed input: `UI-I02`, `DN-I02`, `UXT-I02`, accessibility notes `AX-I02` |
| [Data, access and algorithms](I02-DATA-ACCESS-ALGORITHMS.md) v0.2.2 (issue #5, `I02-04`) | Reviewed input: `TBL-I02`, `PERM-I02`, `RLS-I02`, `ALG-I02`, `INV-I02`, `TST-I02-DM` |
| [Contract and mock plan](I02-CONTRACT-MOCK.md) v0.2.0, [OpenAPI](contracts/i02-circulation.openapi.yaml) 0.2.0-candidate and [checker](contracts/check_i02_circulation_contract.py) (issue #6, `I02-05`) | Reviewed input: `API-I02`, `EVT-I02`, `CC-I02`, `TST-I02-API` |
| [Decisions](../../DECISIONS.md), [ADR-0001](../../ADR-0001-RUST-BACKEND.md), [ADR-0002](../../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), [ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md), [admission](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md), [roadmap](../../ENGINEERING-ROADMAP.md) | Governance inputs: `DEC-003`, `006`, `008`, `010`, `012`, AWBMS ADR-0022 (upstream disposition), the pilot Gate 9 checklist |
| [Master blueprint](../../MASTER-BLUEPRINT.md), [operational readiness plan](../../readiness/OPERATIONAL-READINESS-PLAN.md) | Pilot definition and capability catalogue (group I, capability `I02`); operational dispositions |
| [AWQS Gate 9 review](../awqs/AWQS-GATE-9-REVIEW.md) | Precedent for the structure and the honesty rules of this document |
| [I02-GATE-9-RECORD.md](I02-GATE-9-RECORD.md) | Downstream: the gate record built from sections 6 and 12 |

## 2. Method and its limits

**Queries, not a reading.** The cross-specification checks were run as queries over the merged documents: identifiers were extracted with regular expressions, the trace tables of each document were parsed, and the results were counted. The queries are a reviewer tool kept outside the repository; section 7 states the rules precisely enough to repeat them. The committed contract checker was run again by the reviewer (section 5, `EVG-I02-06`).

**Independence and its limits.** The reviewer is an agent that did not author the specifications. It shares the orchestrating process and the calendar day (2026-12-10) with the authors, and no human examiner has taken part. The record therefore says `terpisah (agent)`, separate agent review, and not human review.

**What the counts mean.** A requirement counts as covered for a dimension only if a trace table, an operation trace or a row of the reviewed documents names the artefact for that requirement. A requirement whose document says, with a reason, that it has no screen, table, permission or operation (a service rule, a client concern, a platform property, an absence) is counted separately as `documented N/A`. A missing trace is not always a missing design: where the design exists in another section but no trace row names it, the count still shows a gap, because Gate 9 is a consistency check and an unnamed link cannot be queried.

**Limits.** The checklist item on conditional artefacts asks whether an artefact meets its template's validation checklist; the template validation checklist was not available to this review and is recorded as not evidenced. No usability, accessibility, security, privacy, load, concurrency or runtime test was run by anyone; every runtime oracle in the specifications is `NOT_RUN`. AWBMS content was read only through the GitHub API at the SHAs named in the header. The reviewer did not read the independent pull-request reviews of the I02 documents; they are outside this review's evidence.

## 3. Slice definition

### 3.1 Options considered (decision of the owner, not of the reviewer)

The pilot definition in the master blueprint is: "one copy, one active loan; member eligibility and scope; reserve if applicable; transaction with constraint/lock; duplicate retry returns same result; return once, exception and audit; public OPAC no member identity". The PRD (section 4) already marks reservation, renewal, fines, kiosk and digital loans as `DEFERRED` or `OUT`. The PRD does not define an increment order inside the pilot; this review does, as a candidate.

| Option | Content | Assessment |
|---|---|---|
| A (recommended) | Desk lend and return with refusals: resolve member and copy, lend, refuse with stable reasons, limited override, return once (including a damaged outcome), safe retry, audit. Increment P0 | The smallest set that exercises every element of the pilot definition except the public OPAC: the single-active-loan invariant, eligibility, the atomic transaction, duplicate retry, return once, exception and audit. One actor class (staff), one data store, no worker |
| B | A plus copy status exceptions (record lost, record found, restore) | Adds three operations, one screen, a separation-of-duties rule (`SOD-I02-02`) and `REQ-I02-021`, `057`, `058`, `069`; SOP cases F and G. Not the smallest |
| C | A plus public OPAC availability | Adds an anonymous actor class, a second host (an Astro page, `BLK-I02-API-05`), a projection worker (`BLK-I02-DM-10`), an I01 title source (`BLK-I02-API-02`), and rate-limit and freshness values that are unset (`BLK-I02-API-09`). Not the smallest |
| D | The whole pilot (21 operations, 12 screens, 69 requirements) | Largest; every blocker applies at once |

The review applies the checklist to option A, slice `SLC-I02-P0`, and gives the whole-pilot numbers alongside so that the effect of the choice is visible.

```mermaid
flowchart LR
  PRE["Prerequisites: policy, memberships, copies, I01 and A03 inputs"] --> P0["P0 desk lend and return with refusals"]
  P0 --> P1["P1 copy status exceptions"]
  P0 --> P2["P2 public OPAC availability"]
  P0 --> P3["P3 desk supervision: lookup, overdue list, late entry, history"]
```

The diagram shows the candidate order: the prerequisites must exist before the first lend; P0 is the slice under review; the three later increments each depend on P0 and are independent of one another.

### 3.2 Exact capability set of `SLC-I02-P0` (CANDIDATE)

| ID | Capability | Main artefacts |
|---|---|---|
| `CAPSET-I02-P0-01` | Resolve a member and a copy by code at the desk, without showing the member's other loans | `UI-I02-001`, `002`, `004`; `API-I02-001`, `002`; `TBL-I02-004`, `005` |
| `CAPSET-I02-P0-02` | Lend one copy to one eligible member: one active loan per copy, due date from the category period in the school's day | `UI-I02-002`, `003`; `API-I02-003`; `ALG-I02-001`, `002`, `007`; `TBL-I02-001`, `002`, `004`…`006` |
| `CAPSET-I02-P0-03` | Refuse with a stable reason and a next step; override only a limit or overdue refusal, with a coded reason, never the invariant | `UI-I02-005`, `006`; `API-I02-013`; `ALG-I02-009`; `TBL-I02-003`, `008`; `RSN-I02-01`…`16` |
| `CAPSET-I02-P0-04` | Return once, including the damaged outcome; a stale repeat of a return is refused through the expected loan | `UI-I02-004`; `API-I02-004`; `ALG-I02-003`; `TBL-I02-006`, `007` |
| `CAPSET-I02-P0-05` | Safe retry under one idempotency key and an explicit unknown-outcome state | `UI-I02-011`; `ALG-I02-008`; `REQ-I02-005`, `006`, `016`, `026`, `027`, `050`, `067`, `068` |
| `CAPSET-I02-P0-06` | Audit, tenant isolation, staff revocation, closing rule of the retention design and the privacy properties of the above | `ALG-I02-009`, `011`, `014`; `RLS-I02-001`…`009`; `PERM-I02-001`…`003`; `EVT-I02-001`…`003` are produced |

Counts of the slice against the whole pilot: 51 of 69 requirements (40 Must, 11 Should), 7 of 12 screens, 11 of 18 data needs, 6 of 21 operations (all `complete`; `API-I02-001`, `002`, `003`, `004`, `013`, `014`), 8 of 10 tables (`TBL-I02-001`…`008`), 3 of 18 permission keys as the core (`PERM-I02-001`, `002`, `003`), 3 of 4 events produced (`EVT-I02-001`…`003`, whose only consumer, the OPAC projection, belongs to increment P2), and 14 of 22 usability tasks in full (`UXT-I02-01`…`09`, `11`, `12`, `17`, `18`, `22`) with 3 in part (`19`, `20`, `21` include the OPAC task `16`).

**Requirements in the slice (51).** `REQ-I02-001`…`020`, `022`, `024`…`027`, `029`…`032`, `038`…`052`, `059`, `060`, `062`, `063`, `066`, `067`, `068`. The set was chosen by rule: every requirement that governs a lend, a return, a refusal, a retry, or a property of the data those operations store (audit, tenant isolation, retention, privacy, accessibility of the slice screens).

### 3.3 Prerequisites of the slice (not slice operations)

A lend cannot run in any school until these exist. They are specified only as `outline` operations without a screen, or as inputs that no slice specifies. They are counted as blockers, not as slice coverage.

| ID | Prerequisite | State in the specifications |
|---|---|---|
| `PRE-I02-01` | School policy: time zone, member categories with loan period and limit, coded reason lists | `API-I02-018`, `019` are `outline`; no screen; values `(set by owner; not yet set)` (`BLK-I02-07`, `BLK-I02-15`) |
| `PRE-I02-02` | Memberships: an active membership per member with a card code | `API-I02-016`, `017` are `outline`; no screen; member identity comes from A03, which no slice specifies (`BLK-I02-06`) |
| `PRE-I02-03` | Copies: a circulation record per physical copy with a lendable status | `API-I02-020` is `outline`; no screen; copy identity comes from I01, which no slice specifies (`BLK-I02-06`) |
| `PRE-I02-04` | Staff roles for lending, returning and override, and revocation | AWBMS role operations are referenced, not specified for I02; AWBMS admission pending (`BLK-I02-01`) |
| `PRE-I02-05` | A staff-screen host and a session broker | Undecided (`BLK-I02-UX-01`, `BLK-I02-API-04`, `BLK-I02-API-05`) |

### 3.4 Explicitly outside the slice (dispositions)

Every disposition is `DEFERRED` with a reason and a trigger. None of them claims that the feature is ready.

| ID | Feature | Reason | Trigger |
|---|---|---|---|
| `OUT-I02-01` | Copy status exceptions: record lost, found, restore (`REQ-I02-021`, `057`, `058`, `069`; `API-I02-005`…`007`; `UI-I02-007`) | Not needed to prove the invariant; adds a separation-of-duties rule and an open owner question | P0 reviewed; `OQ-I02-15` decided |
| `OUT-I02-02` | Public OPAC availability and its projection (`REQ-I02-033`…`036`, `064`; `API-I02-021`; `UI-I02-010`; `TBL-I02-010`) | Second actor class and host; I01 title source; unset values | P0 reviewed; `BLK-I02-API-02`, `05`, `09` resolved |
| `OUT-I02-03` | Member lookup, overdue list, a member's active loans, loan history and its recording, exceptions review, late entry (`REQ-I02-023`, `028`, `037`, `053`…`056`, `061`, `065`) | Browsing and recording choices still open (`OQ-I02-05`, `08`, `10`); history of a minor is sensitive in effect | Owner decisions on those questions; privacy review |
| `OUT-I02-04` | Reservation, renewal, fines and fees, class-set loans, kiosk, stocktake, digital loans, guardian or student self-view | PRD section 4: `DEFERRED` or `OUT` | PRD triggers |

Nothing in this table, nor in the whole of this document, claims that I02 as a whole is ready.

## 4. Applicability matrix

| Item | Checklist item (translated) | Applies | Reason |
|---|---|---|---|
| `G9-I02-01` | Each `REQ` has derivations in screens, tables, permissions, contract and tests | Applies | Slice has 51 requirements |
| `G9-I02-02` | Each screen has data sources mapped to contract operations | Applies | Slice has screens `UI-I02-001`…`006`, `011` |
| `G9-I02-03` | High-priority usability findings resolved or knowingly accepted | Applies | Usability tasks exist; none was run |
| `G9-I02-04` | Design checked against WCAG 2.2 AA | Applies | Screens exist |
| `G9-I02-05` | Personal-data tables have retention and a data-subject path | Applies | Memberships, loans, copy status history, refusal and lookup records carry personal data, partly children's data |
| `G9-I02-06` | Each endpoint has a mapped permission | Applies | Six operations in the slice, 21 in the contract |
| `G9-I02-07` | Each event has producer, consumer and schema version | Applies | Four events are declared; three are produced by the slice |
| `G9-I02-08` | Conditional artefacts: SOP, process model, full `ALG` | Applies | Human processes at the desk, multi-actor exception paths, status transitions and concurrency |
| `G9-I02-09` | Each `TST` names its `REQ`; each `REQ` names its capability | Applies | Tests and requirements exist; AWSS has a capability catalogue (capability `I02`) |
| `G9-I02-10` | Headless slice validated with its real consumer | N/A (reason) | The slice has screens and is not an interface-only slice. The undecided host of the screens (`BLK-I02-UX-01`) is recorded under `G9-I02-03` |
| `G9-I02-11` | Mock generated from the contract | Applies | Step 8 contract exists |
| `G9-I02-12` | Security and privacy second pass, with data-flow diagram and non-functional requirements | Applies | Step 3 exists; the second pass is the question |
| `G9-I02-13` | Test strategy and synthetic test-data plan | Applies | Always |
| `G9-I02-14` | Issue-level Definition of Done agreed | Applies | Always |
| `G9-I02-15` | AWBMS platform Gate 9 and admission (roadmap, ADR-0002 and issue #7 scope; not a checklist bullet) | Applies | AWBMS is the sole system of record (ADR-0001) |

Conditional artefacts, in the gate-record wording: SOP, `ada` (`SOP-I02-01`…`06`; `SOP-I02-02`, `03`, `04` are the slice); process model, `ada` (`BPM-I02-01`…`03`; Mermaid diagrams, BPMN 2.0 XML is `DEFERRED`); full algorithm specification, `ada` (`ALG-I02-001`…`017`, two state machines, `INV-I02-001`…`018`, `FM-I02-01`…`17`). Money does not occur in the slice (`REQ-I02-024`); quota occurs as a member category loan limit.

## 5. Evidence register

Status values: `VERIFIED` (read or re-run by this review at the stated commit), `EXECUTED` (run by this review), `NOT_RUN`, `PENDING`. The commit is the last commit on `main` that touched the artefact.

| ID | Artefact and version | Commit on main | What it proves | Status |
|---|---|---|---|---|
| `EVG-I02-01` | [PRD](I02-DISCOVERY-PRD.md) v0.4.0 | `9a2a8c4` (PR #36, merge `6987968`) | 69 `REQ-I02` (47 Must, 21 Should, 1 Could), 69 `TST-I02`, 6 `SOP`, 3 `BPM`, 14 `PAR`, 16 `RSN`, `PV-I02-01`…`07` all `PENDING` or `NOT_RUN`, 11 blockers | `VERIFIED` (read, queried) |
| `EVG-I02-02` | [Threat and privacy analysis](I02-THREAT-PRIVACY.md) v0.4.0 | `9a2a8c4` (PR #36) | 36 `THR` (15 High, none closed), 19 `DPI`, 15 `RET` (every period unset), a data-flow diagram, `APR-I02-01`…`09` all `PENDING` | `VERIFIED` (read, queried) |
| `EVG-I02-03` | [UX document](I02-UX-PROTOTYPE-UXT.md) v0.2.2 | `eddf0cd` (PR #40, merge `ea422e2`) | 12 screens, 18 data needs, 16 accessibility notes, 22 usability tasks all `NOT_RUN`, design freeze `HELD` | `VERIFIED` (read, queried) |
| `EVG-I02-04` | [Data, access and algorithms](I02-DATA-ACCESS-ALGORITHMS.md) v0.2.2 | `eddf0cd` (PR #40; design at PR #34) | 10 tables, 18 permission keys, 9 policies, 12 negative cases, 17 algorithms, 18 invariants, 45 oracles all `NOT_RUN` | `VERIFIED` (read, queried) |
| `EVG-I02-05` | [Contract](I02-CONTRACT-MOCK.md) v0.2.0 and [OpenAPI](contracts/i02-circulation.openapi.yaml) 0.2.0-candidate | `eddf0cd` (PR #40) | 21 operations (14 `complete`, 7 `outline`), 4 events, 18 consumer cases, 41 contract tests, all runtime oracles `NOT_RUN` | `VERIFIED` (read, queried) |
| `EVG-I02-06` | [Contract checker](contracts/check_i02_circulation_contract.py) | `eddf0cd` | Re-run by this review with `--self-test`: exit 0, `SUMMARY: 19 passed, 0 failed (none)`, `SELF-TEST SUMMARY: 9 of 9 mutations detected`; 301 examples validate | `EXECUTED` 2026-12-10 |
| `EVG-I02-07` | [Decision register](../../DECISIONS.md) v0.3.1 | `56e6329` | `DEC-003` (Gate 9 reviews record not passed), `DEC-006` (candidate internal AWBMS module), `DEC-008`, `DEC-010` (library is a normal service), `DEC-012`, upstream dispositions | `VERIFIED` (read) |
| `EVG-I02-08` | [ADR-0001](../../ADR-0001-RUST-BACKEND.md), [ADR-0002](../../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), [ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md), [admission document](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md) v0.2.2 | `64488dc`, `56e6329` | ADR-0002: "pilot I02 can reach its own Gate 9 only after the AWBMS v1 Gate 9 and an AWBMS admission record for a library module"; I02 is level `L2` | `VERIFIED` (read) |
| `EVG-I02-09` | [Engineering roadmap](../../ENGINEERING-ROADMAP.md) v0.3.1 | `64488dc` | Pilot Gate 9 checklist; rule that platform Gate 9 and admission are part of the evidence; prior No-Go unchanged | `VERIFIED` (read) |
| `EVG-I02-10` | [Master blueprint](../../MASTER-BLUEPRINT.md) v0.3.1, [operational readiness plan](../../readiness/OPERATIONAL-READINESS-PLAN.md) v0.2.1, [readiness map for groups I, J, M, N, O, P, U](../../readiness/PONDOK-HEALTH-AI-READINESS.md) v0.2.1 | `64488dc`, `6ea9375` | Pilot definition, capability `I02`, readiness disposition | `VERIFIED` (read) |
| `EVG-I02-11` | AWBMS `main` `31457d0` | AWBMS, 2026-12-09T21:43:09Z | Same head as the AWQS review of the same day; 18 commits ahead of the pin `63c018a`: ERD v0.5.1, algorithm specification v0.3.1, step 8 v0.2.0, authorization matrix v0.3.1 | `VERIFIED` (API) |
| `EVG-I02-12` | AWBMS ADR-0022, Accepted 2026-12-10 | AWBMS `31457d0` | Candidate admission path, opened only after the v1 Gate 9 decision in `#124`, through a post-v1 PRD delta and an ADR; children's data needs its own threat and DPIA pass | `VERIFIED` (API) |
| `EVG-I02-13` | AWBMS `docs/architecture/gates.json` | AWBMS `31457d0` | `VG-01`, `VG-03`, `VG-04`, `VG-15` PASS; `VG-05`, `VG-09`, `VG-12` OPEN. These are verification gates, not lifecycle Gate 9 | `VERIFIED` (API) |
| `EVG-I02-14` | AWBMS issue `#124` | state read 2026-12-10 | OPEN; last update 2026-12-09T13:21:15Z; one comment, a per-item pre-check at AWBMS SHA `016e5ae` concluding the gate is "belum siap" (not ready to decide); no gate record, no decision | `VERIFIED` (API) |
| `EVG-I02-15` | AWBMS issues `#63`, `#101`, `#135`, `#98` and `#136` | state read 2026-12-10 | `#63` (human threat and legal review), `#101` (consumer validation), `#135` (mock CORS replay), `#98` (baseline refresh) OPEN; `#136` (admission request) CLOSED | `VERIFIED` (API) |
| `EVG-I02-16` | Five AWBMS premises of the I02 documents re-read at `31457d0` | this review | Section 6.4: all five still hold | `VERIFIED` (API) |
| `EVG-I02-17` | Coverage queries over `EVG-I02-01`…`05` | this review | Numbers of section 7 | `EXECUTED` 2026-12-10 (reviewer tool, not in the repository) |
| `EVG-I02-18` | Usability, accessibility, process-owner, legal, retention, security, concurrency, load, restore and acceptance evidence | none | Does not exist | `NOT_RUN` / `PENDING` |

Digests of the reviewed files at `ea422e2` (SHA-256 of the file content, so that a later change is detectable):

| File | SHA-256 |
|---|---|
| `docs/slices/i02/I02-DISCOVERY-PRD.md` | `a9dbac475f7a5578383ad46ecb7e1c5eff41819c7d78c1199c8be0dab5be3dc3` |
| `docs/slices/i02/I02-THREAT-PRIVACY.md` | `fb9eaf4c6c2463800bcac4c3234310c387cfde7c8fbf913a6422834c955ddf02` |
| `docs/slices/i02/I02-UX-PROTOTYPE-UXT.md` | `1457f92eba6a53550bbcb9e885cc611900b52b46dbc9ac05a6e514425687da4c` |
| `docs/slices/i02/I02-DATA-ACCESS-ALGORITHMS.md` | `1b68e5aca95ec7b1d2d7598a8b835a4f6658bcc9984e8ba325557e49b5a377e9` |
| `docs/slices/i02/I02-CONTRACT-MOCK.md` | `87dd1929e0352127f4bc1d2ba437d86a9b83cfdef1ef978a3ba0a07b8a28098f` |
| `docs/slices/i02/contracts/i02-circulation.openapi.yaml` | `d90f1492b6d07d62148c46a3b31242e77ceaac303263f969787c18481de49268` |
| `docs/slices/i02/contracts/check_i02_circulation_contract.py` | `906cb08ca7a0f6f4a7e156130f69a6eaba4298af2dfd55d5c418ce9e476bb518` |
| `docs/DECISIONS.md` | `ebefeef691abb31a7c7b12a585fbb30c150965d3a8d21e559ed2a4f4a8fc507f` |
| `docs/ENGINEERING-ROADMAP.md` | `db59e2a5826644a79e2c6c5d4c0bd59912174d9a79073cef368cbdf3f976ae8f` |
| `docs/ADR-0002-SCHOOL-DOMAIN-ADMISSION.md` | `fb5fda2d34330b38cc269d539d295da420cb24f9f7f852aaf2d72d54c5ceee04` |

## 6. Results per checklist item

Each row gives the expected state, the actual state and the result. Numbers refer to section 7.

| Item | Expected | Actual | Result |
|---|---|---|---|
| `G9-I02-01` | Every in-slice `REQ` has a screen, table, permission, operation or event, and test | Of 51 slice requirements: 51 have a test; screen 38 (12 documented, 1 gap); table 42 (9, 0); permission 39 (12, 0); operation 32 (15 documented, 4 gaps). 31 are traced positively on all four, 47 counting documented `N/A`. Whole pilot: 50 and 68 of 69. Gaps named in 6.1 | `gagal` |
| `G9-I02-02` | Every screen data need maps to an operation; none waits for "later" | All 12 screens and 18 data needs are mapped (`SPC-I02-13` re-run, and a re-query): 10 screens to a `complete` operation, 2 documented as behaviour; 14 data needs to `complete` ones, 1 mixed (`DN-I02-06`), 3 documented. Slice: 7 and 11, all mapped. Pass on the mapping only (6.1) | `lolos` |
| `G9-I02-03` | High-priority usability findings resolved or accepted by a named person | 0 of 22 tasks run (`UXT-I02-01`…`22` all `NOT_RUN`); no finding exists, so none is resolved; no acceptor named; design freeze `HELD`; host of the staff screens undecided (`BLK-I02-UX-01`); no prototype built (`BLK-I02-UX-10`) | `gagal` |
| `G9-I02-04` | Design checked against WCAG 2.2 AA | 16 accessibility notes (`AX-I02-01`…`16`) are design intent; the level is not set (`PAR-I02-10`, `BLK-I02-14`); expert review `UXR-I02-01` is `NOT_RUN`; no reviewer named; wireframes are text sketches, so contrast, focus and target size cannot be checked | `gagal` |
| `G9-I02-05` | Each personal-data table has a retention policy and a data-subject path | 5 of 10 tables carry personal data (`TBL-I02-004`, `006`, `007`, `008`, `009`; 15 columns). All 5 have a candidate retention class, 0 an approved period. Erasure sequence for the 3 member-linked tables (`ALG-I02-014`); none for the 2 staff-reference tables; 0 of 5 in the platform registry | `gagal` |
| `G9-I02-06` | Each endpoint has a mapped permission | 21 of 21 operations carry a permission: 18 name `PERM-I02` keys, 2 use the `any-held` set, 1 is the anonymous action `AA-I02-01`; each key has an operation or a reason; checker re-run: exit 0, `SUMMARY: 19 passed, 0 failed (none)`. Modes `any`, `any-held`: not in the AWBMS grammar (`BLK-I02-API-10`) | `lolos` |
| `G9-I02-07` | Each event has producer, consumer and schema version | 4 of 4 events have producer operations and algorithms, the consumer `library.opac-projection`, `schemaVersion` 1 and a payload schema; envelopes validate (`SPC-I02-14`). Declared in the OpenAPI file; no AsyncAPI file (`OQ-I02-API-10`). For slice P0 alone the consumer belongs to P2 | `lolos` |
| `G9-I02-08` | Conditional artefacts present and meeting the template checklist | Present: 6 SOP, 3 process models (Mermaid), 17 algorithm sections, 18 invariants, 2 state machines. Confirmed by no process owner (`PV-I02-01`…`07` `PENDING`, `BLK-I02-02`); BPMN 2.0 XML `DEFERRED`; template validation not evidenced | `gagal` |
| `G9-I02-09` | Each `TST` names its `REQ`; each `REQ` names its capability | `TST-I02` 69 of 69 and `TST-I02-API` 41 of 41 name a `REQ`; `TST-I02-DM` 40 of 45 do (5 name an invariant, negative case, separation-of-duties rule, failure mode or policy). 0 of 69 `REQ` rows name a capability; `I02` appears only in the identifier | `gagal` |
| `G9-I02-10` | Headless consumer validation | Not a headless slice | `N/A` |
| `G9-I02-11` | Mock generated from the contract and replaying its examples | No fixture generated, no mock built, no consumer case run (17 `NOT_RUN`, 1 `BLOCKED`); only specification checks pass (301 examples validate, example linkage). No mock home chosen (`BLK-I02-API-07`), no OpenAPI validator adopted (`BLK-I02-API-08`) | `gagal` |
| `G9-I02-12` | Second pass of step 3 after UI, data and API exist, on a data-flow diagram and non-functional requirements | A data-flow diagram exists (13 flows, 5 boundaries); the threats had deltas after steps 4 to 7 but no pass after step 8: broker, CORS, CSRF, outbox, worker and step-up are absent from them (6.3); no non-functional requirements document; no security or privacy reviewer; AWBMS `#63` open | `gagal` |
| `G9-I02-13` | Test strategy (unit, contract, integration, end to end) and a synthetic data plan | 155 test rows exist (levels: integration 59, security or negative 67, property or concurrency 21, end to end 3, usability 5), all `NOT_RUN`, all synthetic; no unit level, no layered strategy and no consolidated synthetic data plan for I02 (`SYN-I02` serves the usability tasks only) | `gagal` |
| `G9-I02-14` | Issue-level Definition of Done agreed | Only the per-issue text of the specification issues; none for implementation issues; the AWBMS proposal in its test strategy is not agreed | `gagal` |
| `G9-I02-15` | AWBMS platform Gate 9 passed and admission recorded | `ahliweb/awbms#124` OPEN with no decision; admission is a candidate path that opens only after that decision, a post-v1 PRD delta and an ADR (ADR-0022); ADR-0002 says I02 can reach its own Gate 9 only after both | `gagal` |

**Outcome of the checklist.** 3 `lolos`, 1 `N/A`, 11 `gagal`. The checklist is **not passed** for `SLC-I02-P0`. This is a recorded result, not the owner's decision; under `DEC-003` a Gate 9 review of I02 records "not passed" with blockers and owners.

### 6.1 Notes on individual items

**`G9-I02-01`.** The gaps in the table are `REQ-I02-022` (no slice screen, no slice operation) and, for the operation dimension, `024`, `032` and `044`. The failure is small and specific: the specifications are well traced compared with the AWQS set. The four slice gaps are cross-cutting requirements that no operation row names: `REQ-I02-022` (overdue definition, used by the overdue block of `REQ-I02-011`), `024` (no money, an absence, documented only inside the row of `025`), `032` (tenant isolation, named by one operation only) and `044` (audit unlinkability). `REQ-I02-065` (a member's active loans) has an operation, `API-I02-010`, and no screen; the UX document leaves 15 requirements (`055`…`069`) out of its reverse trace and they reach a screen only through the contract.

**`G9-I02-02`.** The mapping passes. Three sources behind it are not specified: the member display name (A03) and the title text (I01) are nullable fields with no source contract (`BLK-I02-API-02`), and `API-I02-014`, which serves the school name and the caller's permission flags (`DN-I02-12`, `13`), is an operation invented by the contract without an AWBMS source (`BLK-I02-API-03`). For the whole pilot the title search of `UI-I02-010` waits for an I01 operation. `DN-I02-06` (policy configured) depends in part on the `outline` operation `API-I02-018`.

**`G9-I02-03`.** Zero open high-priority findings does not mean resolved: no session was held, so the freeze rule of the UX document (no open S1 or S2 finding, a walk-through by the process owner, the host decided) cannot be evaluated. 19 of the 51 slice requirements have no usability task (13 of them Must); most are service rules, and seven (`059`, `060`, `062`, `063`, `066`, `067`, `068`) were added after the screens were designed.

**`G9-I02-05`.** The tables are `TBL-I02-004` (memberships), `006` (loans), `007` (copy status history, a staff reference), `008` (refusal records), `009` (lookup records, a staff reference). The data design marks the retention of `004` and `007` as `gap`, although the threat analysis v0.4.0 already has `RET-I02-12` and `13` for them (`INC-I02-01`). Erasure and export for a data subject run through the platform subject-request path (`DSR-I02-01`…`08`, AWBMS `ALG-17`); the school has no export screen in the slice (`PERM-I02-016` is `DEFERRED`). `ALG-I02-014` guard `G-RET-0` already states that no table with an unset period may be admitted for real data. Lawful basis, the child consent route and the controller allocation are undecided (`APR-I02-02`, `06`).

**`G9-I02-06`.** The result is `lolos` for the operations that exist. The 18 permission keys are candidates; three are flagged candidate step-up keys (`PERM-I02-006`, `013`, `014`) and the step-up decision belongs to AWBMS (`BLK-I02-API-10`).

**`G9-I02-09`.** The five oracles of the data design without a requirement parent are `TST-I02-DM-002`, `017`, `019`, `037` and `038`. The pilot elements of the PRD trace (section 13 there) name 53 of the 69 requirements.

**`G9-I02-12`.** The reviewer's observations of a second pass are in section 6.3. They are candidates for the security reviewer and are not a security review.

### 6.2 Pilot-specific items of the engineering roadmap

The roadmap lists these items for the pilot Gate 9. They are human activities or decisions; the reviewer records their state and counts none of them in the totals of section 6.

| ID | Roadmap item | State | Evidence |
|---|---|---|---|
| `RMI-I02-01` | Process owner confirms one active loan per copy and membership eligibility | `PENDING` | `PV-I02-01`, `02` `PENDING`; no process owner named (`BLK-I02-02`, `OQ-I02-01`) |
| `RMI-I02-02` | PRD atomic | Drafted | 69 requirements, each one "The system SHALL …" sentence with a planned test; process-owner review `PENDING` |
| `RMI-I02-03` | SOP exception path | Drafted | `SOP-I02-04` cases A to H; walk-through `PV-I02-03` `PENDING` |
| `RMI-I02-04` | Reviewed BPMN | `PENDING` | `BPM-I02-01`…`03` are Mermaid; BPMN 2.0 XML `DEFERRED` (data design acceptance table); no review |
| `RMI-I02-05` | Lawful basis and retention | `PENDING` | `APR-I02-02`, `03` `PENDING`; 0 of 15 retention periods set; no privacy or legal reviewer (`BLK-I02-09`) |
| `RMI-I02-06` | UX tested by users | `NOT_RUN` | 22 tasks `NOT_RUN`; no participant recruited |
| `RMI-I02-07` | ERD ownership and tenant | Drafted | 10 tables, tenant column first, composite foreign keys, one candidate owner module `library_circulation`; AWBMS admission pending; no database specialist review (`BLK-I02-DM-07`) |
| `RMI-I02-08` | Access allow and deny, and revocation | Drafted | 18 permission keys, 12 negative cases `RLN-I02-01`…`12`, `REQ-I02-046`; the revocation period is unset (`BLK-I02-API-09`); no security review |
| `RMI-I02-09` | Invariant, atomic operation, idempotency | Drafted | `INV-I02-001`…`018`, `ALG-I02-001`, `002`, `008`; the locking mechanism is an open question (`OQ-I02-DM-02`); concurrency oracles `NOT_RUN`; no performance baseline (`BLK-I02-DM-08`) |
| `RMI-I02-10` | Contracts and generated mock | Contract drafted, mock `NOT_RUN` | `G9-I02-11` |
| `RMI-I02-11` | Trace and test oracle | Drafted | Section 7; `G9-I02-01`, `09` |
| `RMI-I02-12` | Independent review and authorised decision | Agent review only; decision `PENDING` | This document; repository owner `PENDING` |
| `RMI-I02-13` | AWBMS admission and platform readiness; reviewed frontend contract, ownership and dependency scope | `PENDING` | `G9-I02-15`; host and broker undecided (`BLK-I02-UX-01`, `BLK-I02-API-04`, `05`, `06`) |
| `RMI-I02-14` | The prior No-Go is unchanged | Unchanged | Nothing in the evidence reverses it |

### 6.3 Second-pass observations (for the security and privacy reviewer)

These observations come from reading the contract and the data design against the threat analysis. They are candidates, each traceable to a source; they are not security findings and nothing here is a security review.

| ID | Observation | Evidence |
|---|---|---|
| `SPO-I02-01` | The contract adds elements that the data-flow diagram and the threat register do not show: a session broker, the cross-site request proof, CORS, cache headers, three rate-limit classes, an outbox and projection worker, a context operation returning permission flags | The words broker, CORS, CSRF, BFF, outbox, worker and step-up appear on 0 lines of the threat analysis and on 22, 10, 4, 2, 2, 1 and 4 lines of the contract document; contract sections 3, 8, 9, 10 |
| `SPO-I02-02` | Fifteen threats are rated High at the inherent level, none is closed, and nine are `needs-approval`; no security reviewer is assigned | Threat register summary; `BLK-I02-12`, `BLK-I02-API-13`, `BLK-I02-DM-07` |
| `SPO-I02-03` | A dissociated loan row keeps `loan_start_at`, `due_on` and `closed_at` (classified `R` and personal in the dictionary) and the category. In a small school the dates can still single out one child, which is what `REQ-I02-039` and `044` say must not happen | `TBL-I02-006`; `OQ-I02-DM-03` open |
| `SPO-I02-04` | The design compensates for two AWBMS gaps by triggers and code, not by the platform: legal hold covers `DELETE` only, and one worker role carries the union of workload grants, so the projection workload could read the member link. Both were re-read as unchanged at `31457d0` | `BLK-I02-DM-06`, `BLK-I02-DM-10`; section 6.4 |
| `SPO-I02-05` | Staff references (`opened_by_principal_id`, `closed_by_principal_id`, `status_changed_by_principal_id`, `actor_principal_id`) are personal data of staff; the tables that hold only these (`TBL-I02-007`, `009`) have no staff data-subject path and `007` has no purge column until a period exists | `TBL-I02-007`, `009`; RLS table; `RET-I02-11`, `13` |
| `SPO-I02-06` | `API-I02-014` and the `any-held` permission mode are new disclosure and authorization surface with no threat row and no AWBMS counterpart | `BLK-I02-API-03`, `BLK-I02-API-10` |
| `SPO-I02-07` | Consistent controls observed: no member field in the lend, return, lost, found or restore outcomes or in the events; public examples carry no member data and use reserved example hosts; another school's identifier and a nonexistent one give the same `NOT_FOUND` body | Checker `SPC-I02-11`, `12`, `14`; `TST-I02-API-010` |

### 6.4 Premises of the I02 documents re-read at AWBMS `31457d0`

The I02 documents cite AWBMS at `63c018a` (ERD v0.4.0, algorithm specification v0.2.0, step 8 v0.1.2). AWBMS `main` is 18 commits ahead. The premises on which the I02 design rests were re-read at the new head.

| Premise in the I02 documents | AWBMS `31457d0` | Result |
|---|---|---|
| No tenant-level time zone: only a nullable per-principal `time_zone` (`BLK-I02-15`) | ERD v0.5.1, `TBL-006` profiles: `time_zone`, `text`, `NULL`; the only `time_zone` column in the ERD | Still holds |
| Legal hold covers `DELETE` only (`BLK-I02-DM-06`) | ERD v0.5.1 section 3.7: a `RESTRICTIVE` `DELETE` policy; no `UPDATE` hold | Still holds |
| Idempotency stores successful outcomes only; keys kept 24 hours (`REQ-I02-067`, `PAR-I02-13`) | Algorithm specification v0.3.1: `ALG-12` "4xx and 5xx are not stored"; `PRM-09` 24 hours | Still holds |
| One `awbms_worker` role carries the union of workload grants (`BLK-I02-DM-10`) | ERD v0.5.1 section 3.2 and matrix v0.3.1: workloads named `WK-OUT`, `WK-JOB`, `WK-RET`, `WK-IDX`, `WK-MAIL`; a single role is the recommended option | Still holds; the question stays open upstream |
| The 16 `ErrorCode` values used by the contract (`CD-I02-API-02`) | AWBMS OpenAPI `0.2.0-draft` enum: the same 16 values as `0.1.0-draft`; all 16 of the I02 contract are in it | Still holds |

Not re-read: the AWBMS PRD, threat model, privacy analysis, ADR-0013 to ADR-0021 beyond what ADR-0022 cites, and the AWBMS consumer-obligation list of step 8 v0.2.0. The AWBMS OpenAPI at the new head adds one extension, `x-awbms-sender-constraint`, that the I02 contract style does not use; its effect on the contract was not assessed.

## 7. Computed coverage numbers

**Rules of the queries.** The requirement universe is every `REQ-I02-nnn` row defined in a PRD table: 69 (`001` to `069`, no gap). Screen coverage comes from the reverse trace of the UX document (its section 8) and, for requirements it omits, from the screens of the operation that names the requirement in the contract trace (its section 12.1). Table and permission coverage come from the trace of the data design (its section 7), its permission catalogue (section 4.1) and the operation rows of the contract (section 12.2). Operation coverage comes from the contract trace (section 12.1); for the slice only the six slice operations count. Documented `N/A` counts the requirements whose document says, with a reason, that the dimension does not apply (a service rule, a client concern, a platform property, an absence). Test coverage comes from the `TST` tables.

| Measure | Population | Covered | Not covered |
|---|---|---|---|
| Requirements defined | 69 | n/a | n/a (47 Must, 21 Should, 1 Could; all in the form "The system SHALL …") |
| Requirements with a test row | 69 | 69 | 0 |
| Slice requirements | 51 | 51 with a test | 0 |
| Slice requirements with a screen of the slice | 51 | 38 (+ 12 documented without surface) | 1: `022` |
| Slice requirements with a table | 51 | 42 (+ 9 documented) | 0 |
| Slice requirements with a permission | 51 | 39 (+ 12 documented) | 0 |
| Slice requirements named by a slice operation | 51 | 32 (+ 15 documented `N/A`) | 4: `022`, `024`, `032`, `044` |
| Slice requirements traced positively on screen, table, permission and operation | 51 | 31 | 20 (16 are documented service rules, client concerns or absences; 4 are the gaps above) |
| Slice requirements with a usability task | 51 | 32 | 19: `025`, `029`, `030`, `031`, `038`…`041`, `044`, `047`, `048`, `052`, `059`, `060`, `062`, `063`, `066`…`068` |
| Whole pilot: requirements traced positively on all four dimensions | 69 | 50 | 19 (18 documented, 1 gap: `065` has no screen) |
| Whole pilot: requirements with a screen, table, permission and operation, counting documented `N/A` | 69 | 68 | 1: `065` |
| Whole pilot: requirements with a usability task | 69 | 39 | 30 |
| Screens mapped to an operation or a documented reason | 12 | 12 (10 `complete`, 2 documented) | 0 |
| Data needs mapped to an operation or a documented reason | 18 | 18 (14 `complete`, 1 `complete` and `outline`, 3 documented) | 0 |
| Slice screens and data needs mapped | 7 and 11 | 7 and 11 | 0 |
| Permission keys with an operation or a documented reason | 18 | 18 (11 `complete` only, 3 `outline` only, 1 mixed, 3 documented) | 0 |
| Operations with a permission | 21 | 21 (18 keyed, 2 `any-held`, 1 anonymous) | 0 |
| Events with producer, consumer and schema version | 4 | 4 | 0 |
| Tables with personal data | 10 | 5 (15 columns) | n/a |
| Personal-data tables with a retention class, an approved period, a data-subject path | 5 | 5 (candidate class; 3 per the data design, 2 per the threat analysis), 0, 3 member-linked tables with an erasure sequence | 2 tables without a path; 0 periods |
| `TST-I02` rows naming a `REQ` | 69 | 69 | 0 |
| `TST-I02-API` rows naming a `REQ` | 41 | 41 | 0 |
| `TST-I02-DM` rows naming a `REQ` | 45 | 40 | 5 |
| `REQ` rows naming a capability | 69 | 0 | 69 |
| Test rows executed | 155 (69 + 45 + 41) | 0 | 155 |
| Usability tasks run | 22 | 0 | 22 |
| Consumer contract cases run | 18 | 0 | 18 (17 `NOT_RUN`, 1 `BLOCKED`) |
| Threats closed | 36 | 0 | 36 (15 High; 9 `needs-approval`) |
| Retention periods set | 15 | 0 | 15 |
| Unset values in the five documents (`(set by owner; not yet set)`) | 50 occurrences | 0 set | 50 (PRD 9, threat 15, UX 8, data 12, contract 6) |
| Identifiers referenced and never defined (requirement, test, screen, task, table, permission, policy, algorithm, invariant, threat, data, retention, reason, operation, event, case families) | all | 0 dangling | 0 |
| Blockers already defined by the specifications | 50 | all cited in section 9 | 0 |
| Process-owner validations, approvals needed | 7 and 9 | 0 and 0 | 7 and 9 |

## 8. Inconsistencies and stale statements observed

These are reported, not fixed. Each is a candidate for a correction by the owning document's author.

| ID | Where | Observation | Evidence |
|---|---|---|---|
| `INC-I02-01` | Data design section 3.3 and `BLK-I02-DM-02` versus threat analysis section 6 | The data design marks the retention of `TBL-I02-004` and `007` as `gap` and says the threat document has no `RET-I02` row for memberships or copy history; the threat analysis v0.4.0 already has `RET-I02-12` (membership) and `RET-I02-13` (copy status history) | Data design baseline cites threat analysis v0.4.0; threat section 6 and its changelog finding G1 |
| `INC-I02-02` | PRD `PV-I02-02` versus section 4.1 | `PV-I02-02` asks the process owner to confirm "the ten policy parameters `PAR-I02-01` to `09` and `11`"; `PAR-I02-12` (school time zone) and `14` (export roles) are school values added in v0.4.0 and no validation item covers them | PRD sections 4.1 and 11 |
| `INC-I02-03` | PRD `BLK-I02-13` versus the admission document and the data design | The PRD says I02 depends on the `reporting` capability that AWBMS v1 excludes; the admission document says I02 "depends on no non-v1 foundation capability"; the data design and the contract implement the overdue list as a database view and an operation, with no reporting module | PRD section 12 and `BLK-I02-13`; admission document level `L2` paragraph; data design `VW-I02-001` |
| `INC-I02-04` | Readiness map for groups I, J, M, N, O, P, U, section 5.1 | It says the I02 drafts define `REQ-I02-001` to `048` and cites drafts `I02-01` and `I02-02`; the set now has 69 requirements and five documents (`I02-01`…`05`) | Readiness map section 1 and 5.1; PRD |
| `INC-I02-05` | UX section 8 reverse trace | The reverse trace stops at `REQ-I02-054`: `055`…`069` (15 requirements) have no row; twelve reach a screen only through the contract trace; `063` and `066` are documented as client concerns with no screen row; `065` has an operation and no screen | Query of UX section 8; contract section 12.1 |
| `INC-I02-06` | PRD `REQ-I02-068` and `OQ-I02-18` versus contract `CD-I02-API-07` | The PRD says a return repeated after the key period is refused when "the copy has no active loan"; the contract refuses it when the expected loan is not the active one (not edited, `BLK-I02-API-11`). The UX control "Catat rusak" of `UI-I02-007` has no requirement or operation | Contract sections 7, 15 and `BLK-I02-API-11` |
| `INC-I02-07` | All I02 documents | AWBMS is read at the pin `63c018a`; AWBMS `main` is now `31457d0` (ERD v0.5.1, algorithm specification v0.3.1, step 8 v0.2.0, ADR-0020 to ADR-0022). The five premises re-read still hold (section 6.4); the contract document says that later AWBMS `main` was not read | Section 6.4; contract acceptance table |

## 9. Blocker register

Existing blockers that the review relies on are cited, not renumbered. Owners are roles. Every blocker affects issue #7 and the Gate 9 decision.

| ID | Description | Evidence | Owner role | What unblocks it | Existing blocker IDs |
|---|---|---|---|---|---|
| `BLK-I02-G9-01` | AWBMS v1 Gate 9 is undecided and no admission record exists for a library module; ADR-0002 makes I02's own Gate 9 conditional on both; platform capabilities the design relies on are unconfirmed | `G9-I02-15`; `EVG-I02-12`, `13`, `14` | AWBMS maintainers; AWBMS repository owner | A recorded v1 Gate 9 decision in `ahliweb/awbms#124`, then the post-v1 PRD delta and ADR and an admission record | `BLK-I02-01`, `BLK-I02-13`, `BLK-I02-DM-01`, `BLK-I02-DM-06`, `BLK-I02-DM-10`, `BLK-I02-API-01`, `BLK-I02-API-10`, `BLK-ADM-02`, `BLK-ADM-03` |
| `BLK-I02-G9-02` | No process owner has confirmed the invariant, eligibility, parameters, SOPs, exception cases or process models; policy values unknown | `G9-I02-08`; `RMI-I02-01`, `03`, `04` | Programme owner, to name a school or foundation role | A named role, a review session and a dated decision record | `BLK-I02-02`, `BLK-I02-07`, `BLK-I02-DM-03`, `BLK-I02-UX-04`, `BLK-I02-UX-06` |
| `BLK-I02-G9-03` | No usability test has run; no prototype; the staff-screen host and the session broker are undecided; student participation unapproved | `G9-I02-03`; `INC-I02-05` | UX owner with the process owner; repository owner | Participants, a prototype, sessions held, findings dispositioned, a host decision | `BLK-I02-03`, `BLK-I02-04`, `BLK-I02-UX-01`, `BLK-I02-UX-03`, `BLK-I02-UX-05`, `BLK-I02-UX-10`, `BLK-I02-13`, `BLK-I02-API-04`, `BLK-I02-API-05`, `BLK-I02-API-12` |
| `BLK-I02-G9-04` | No accessibility level, reviewer or participants; no WCAG 2.2 AA review against a visual design | `G9-I02-04` | Repository owner; accessibility reviewer (not named) | A set level, a reviewer, assistive-technology pairs, a recorded review | `BLK-I02-14`, `BLK-I02-UX-07` |
| `BLK-I02-G9-05` | Retention periods unset, no approved lawful basis or child consent route, no controller allocation, no data-subject path for staff-reference tables, no registry rows | `G9-I02-05`; `RMI-I02-05` | Privacy or legal reviewer with the process owner | A written retention schedule per class, a lawful basis and consent decision, a per-table erasure and export rule | `BLK-I02-05`, `BLK-I02-09`, `BLK-I02-10`, `BLK-I02-11`, `BLK-I02-DM-02` |
| `BLK-I02-G9-06` | No second pass of step 3 after the contract exists; no non-functional requirements document; no security reviewer; AWBMS human review `#63` open | `G9-I02-12`; section 6.3 | Security reviewer; privacy reviewer; AWBMS maintainers | A security review of the threat model, then a second pass over the data-flow diagram that covers the step 8 elements | `BLK-I02-12`, `BLK-I02-UX-12`, `BLK-I02-DM-07`, `BLK-I02-API-13` |
| `BLK-I02-G9-07` | No mock generated from the contract, no mock home, no OpenAPI validator adopted | `G9-I02-11` | AWBMS maintainers; contract owner; repository owner | A tool and home chosen, a fixture generated, examples replayed, consumer cases run | `BLK-I02-API-05`, `BLK-I02-API-06`, `BLK-I02-API-07`, `BLK-I02-API-08` |
| `BLK-I02-G9-08` | Inputs the slice needs from other slices and the platform have no contract: member identity (A03), copy and title (I01), the context and session source, the provisioning operations without screens | `G9-I02-02`; section 3.3 | Owners of the readiness maps (issues #8 and #10); AWBMS maintainers | An input contract for I02; a decision on the context source; screens or an admin path for provisioning | `BLK-I02-06`, `BLK-I02-DM-05`, `BLK-I02-UX-09`, `BLK-I02-API-02`, `BLK-I02-API-03` |
| `BLK-I02-G9-09` | Trace hygiene: no capability on any requirement, 5 oracles without a requirement, UX reverse trace incomplete, `REQ-I02-065` without a screen, 4 slice requirements unnamed by an operation, stale statements | `G9-I02-01`, `09`; `INC-I02-01`…`07` | Authors of the documents with the orchestrator | Parent columns added, rows added, statements corrected, pin refreshed | `BLK-I02-API-11`, `BLK-I02-DM-04` |
| `BLK-I02-G9-10` | No I02 test strategy, consolidated synthetic data plan or agreed issue-level Definition of Done; values and baselines unset | `G9-I02-13`, `14` | Test lead named by the repository owner; repository owner | A layered strategy and data plan written; a Definition of Done agreed by the owner; baselines measured | `BLK-I02-DM-08`, `BLK-I02-API-09`, `BLK-I02-08`, `BLK-I02-15`, `BLK-I02-UX-08` |
| `BLK-I02-G9-11` | Owner questions that change data, algorithms or the contract are open: lookup, request-code recovery, active-loan recording, staff accounts, damage outside a return, refusal outcomes, lost-to-lendable, export roles, time-zone source, stale return | Section 3.1; PRD section 12 | Process owner; repository owner | Decisions recorded and the documents updated | `BLK-I02-DM-04`, `BLK-I02-API-11` (questions `OQ-I02-04`…`18`, `OQP-I02-01`, `05`, `07`…`09`, `OQ-I02-DM-02`…`08`) |
| `BLK-I02-G9-12` | No human examiner and no authorised decision-maker have taken part; the examiner shares the orchestrating process with the authors | Section 2 | Repository owner | A human examiner, or the owner's decision on a separate-agent review | none |

## 10. Conditional handoff plan (no issue is created)

After a lawful Gate 9 pass by the owner for the slice, a recorded AWBMS v1 Gate 9 decision and AWBMS admission through its own process, these atomic implementation issues would be proposed, each in its own owner repository, one issue, one branch, one pull request. Until all preconditions hold, no product ticket exists and none is to be created. Titles are indicative; the AWBMS rows are requests to the AWBMS maintainers, who own their backlog.

| ID | Indicative atomic issue | Owner repository | Precondition beyond the gates | Spec input |
|---|---|---|---|---|
| `HND-I02-00` | Rework of the specifications listed in section 12 | `ahliweb/awss` (specification) | Closes `BLK-I02-G9-02`…`11` before Gate 9 is re-run; not a post-pass item | Section 12 |
| `HND-I02-01` | Post-v1 PRD delta and ADR for a library module, with the children's-data threat and DPIA pass | `ahliweb/awbms` | v1 Gate 9 recorded in `#124` | ADR-0022, admission document |
| `HND-I02-02` | Tables `TBL-I02-001`…`008`: composite keys, row-level security, catalogue checks, retention registry rows | `ahliweb/awbms` | `HND-I02-01` accepted; retention periods approved | Data design sections 3, 4.5, 5.4 |
| `HND-I02-03` | Lend and return transaction path: copy lock, active-loan unique index, closure trigger, idempotency binding, refusal recording | `ahliweb/awbms` | `HND-I02-02`; locking mechanism decided (`OQ-I02-DM-02`) | `ALG-I02-001`…`003`, `007`…`009` |
| `HND-I02-04` | Retention job: dissociation, legal hold, erasure ledger and restore gate | `ahliweb/awbms` | `HND-I02-02`; `BLK-I02-DM-06` dispositioned | `ALG-I02-014` |
| `HND-I02-05` | Operations `API-I02-001`…`004`, `013`, `014` and the provisioning operations, registered | `ahliweb/awbms` | `HND-I02-03`; contract accepted by the AWBMS maintainers | Contract, OpenAPI |
| `HND-I02-06` | Generated mock and consumer cases `CC-I02-008`…`018` | Home decided by `OQ-I02-API-06` | Contract frozen; host decided | Contract sections 11, 14 |
| `HND-I02-07` | Staff screens `UI-I02-001`…`006`, `011` against the mock | Frontend repository decided by `BLK-I02-UX-01` | `HND-I02-06`; usability sessions run; accessibility level set | UX document |
| `HND-I02-08` | End-to-end security, tenant isolation, revocation, concurrency and accessibility tests | `ahliweb/awbms` and the frontend repository | `HND-I02-05`, `07` | `TST-I02`, `TST-I02-DM`, `TST-I02-API` |
| `HND-I02-09` | Increment P1: copy status exceptions | `ahliweb/awbms` and the frontend repository | P0 accepted; `OQ-I02-15` decided | `OUT-I02-01` |
| `HND-I02-10` | Increment P2: public availability projection and public page | `ahliweb/awbms` and the frontend repository | P0 accepted; I01 title source; values set | `OUT-I02-02` |
| `HND-I02-11` | Increment P3: desk supervision | `ahliweb/awbms` and the frontend repository | P0 accepted; privacy review of lookup and history | `OUT-I02-03` |
| `HND-I02-12` | Traceability and status update of the specification | `ahliweb/awss` | After each of the above | This document |

## 11. Gate 15 (recorded separately)

Gate 15, release readiness, **has not started** and is not required to write the specifications reviewed here. For this slice it would need executed tests at every level (including the concurrency oracle for the single active loan), integration and security evidence, a baseline for lock contention and purge cost (none exists), backup and restore evidence including the erasure ledger (`REQ-I02-052`), accessibility sessions with users who use assistive technology, user acceptance with real librarians, release provenance, AWBMS correctness and security parity evidence (`VG-05` is `OPEN`), recovery evidence (`VG-12` is `OPEN`), and an authorised decision. Under `DEC-010` the library is a normal service, so an exit plan is not required unless the owner reclassifies it; the threat analysis rates a minor's reading history as sensitive in effect, so the classification is the owner's to confirm. Nothing in sections 3 to 10 substitutes for any of these.

## 12. Resulting outcome and steps to rework

**Checklist outcome: not passed (`tidak lolos`).** The decision-maker is the repository owner, who decided No-Go on 2026-12-10 (`DEC-013`); this document records the checklist result and did not make the decision.

| Failed item | Specification step to return to | What the rework is |
|---|---|---|
| `G9-I02-01`, `09` | Steps 2, 4 to 8 | Add a capability parent to every requirement; give five oracles a requirement parent; add the missing trace rows and a screen or an explicit deferral for `REQ-I02-065` |
| `G9-I02-03` | Step 4 | Build the prototype, run the sessions, record findings and who accepts them |
| `G9-I02-04` | Step 4 | Set the level; review the design against WCAG 2.2 AA with a named reviewer |
| `G9-I02-05` | Steps 3 and 5 | Approve retention periods; a data-subject path for the staff-reference tables; fix `INC-I02-01` |
| `G9-I02-08` | Steps 2 and 7 | Process-owner confirmation of the SOPs, exception cases and process models; template validation; a reviewed BPMN form if the owner requires it |
| `G9-I02-11` | Step 8 | Choose the home and tool, generate the fixture, replay the examples, run the consumer cases |
| `G9-I02-12` | Step 3 | Security review, then a second pass over the data-flow diagram that covers the contract; a non-functional requirements document |
| `G9-I02-13`, `14` | Steps 7 and 8 (before the gate) | Layered test strategy, synthetic data plan, agreed Definition of Done |
| `G9-I02-15` | AWBMS side | AWBMS v1 Gate 9 decision, then its admission process |

The gate is repeated with a new record at a new commit once the rework is merged.

## 13. Acceptance criteria of issue #7

| Clause | Status | How and with what evidence |
|---|---|---|
| Given UXT, retention or approval incomplete, then No-Go | Satisfied as a report | Sections 6, 9, 12: `G9-I02-03` (0 of 22 tasks run), `G9-I02-05` (0 retention periods), `RMI-I02-01`, `05` (`PENDING`); result 3 `lolos`, 1 `N/A`, 11 `gagal`; the report is not a permission to implement |
| Given all evidence present, then submit the Gate 9 decision, not self-approve | Satisfied as a conditional | Not the case today; the record names the repository owner as decision-maker; the owner decided No-Go on 2026-12-10 (DEC-013, [issue #7 comment](https://github.com/ahliweb/awss/issues/7#issuecomment-7569631813)), and the reviewer approves nothing |
| Only after a pass create implementation issues at the owner repository | Satisfied as a conditional plan | Section 10 lists 13 proposed issues and states that none is created; preconditions named |
| Architecture addition: AWBMS the sole target backend; frontend uses relevant approved AWCMS components only; no dual write, direct database access or legacy runtime dependency; missing upstream prerequisites explicit blockers | Satisfied in text; review `PENDING` | The contract and data design state the boundary (`CD-I02-API-01`, `09`; `ALG-I02-010`); checks `SPC-I02-11`, `12`; blockers `BLK-I02-G9-01`, `03`, `07`, `08` |
| Scope: independent review of prerequisites 1 to 8; record of the authorised decision, digest, applicability and blockers | Satisfied as a report | Sections 4, 5 (digests), 6, 9; owner decision No-Go (2026-12-10, DEC-013) |
| Scope: review admission; recovery test plan only as a plan at Gate 9 | Satisfied | `G9-I02-15`, section 6.4; recovery appears as requirement `REQ-I02-052`, `ALG-I02-014` and oracle `TST-I02-DM-026`; execution belongs to Gate 15 (section 11) |
| Steps: read the ADRs and the owner repository head; check existing issues | Satisfied | AWBMS `31457d0`, `#124`, `#63`, `#101`, `#135`, `#98`, `#136`, ADR-0022 read through the API; AWSS issues #2 to #7 states read |
| Steps: review with process owner and security | `PENDING` | `BLK-I02-G9-02`, `06` |
| DoD: evidence and source versions recorded | Satisfied for this document | Header baseline; sections 5 and 16 |
| DoD: applicable checks pass | See pull request | Contract checker re-run exit 0 (`EVG-I02-06`); the documentation checker result is reported on the pull request |
| DoD: human review per authority | `PENDING` | `BLK-I02-G9-12` |
| DoD: one issue, branch, pull request | Open | Branch `docs/7-i02-gate-9-review`; independent review recorded in PR #41; issue #7 closed after the owner's No-Go (`DEC-013`) |
| DoD: no claim of testing, approval, certification or release without evidence; synthetic data only | Satisfied for this document | Only one re-run of the contract checker and the coverage queries are marked executed; everything else is `NOT_RUN`, `PENDING` or `DEFERRED` |
| Dependency: #6 done or its blockers validly dispositioned | Partly | The #6 documents are on `main` and issue #6 stays open (`DEC-003`); its blockers `BLK-I02-API-01`…`13` are carried into section 9 |

## 14. What this document does not claim

It does not claim that Gate 9 passed or failed: the reviewer records a checklist result and the repository owner decides. It does not claim that I02, the slice or any specification is ready, approved, frozen or admitted into AWBMS, or that any implementation issue may be created. It does not claim that any usability, accessibility, security, privacy, process-owner, legal, retention, concurrency, load, restore or acceptance activity took place. The only executed items are the re-run of the contract checker, a specification check that shows internal consistency and says nothing about a product, and the coverage queries. It does not claim that the coverage queries are complete: they depend on how each document writes its trace. It does not choose the slice (the owner does); the slice of section 3 is a candidate for review. It does not claim human review, and it does not decide any open question of the specifications. The second-pass observations are not a security review. It carries no personal data and no secrets.

## 15. References

| Source | Read | Status |
|---|---|---|
| AWSS documents of section 5, at `ea422e2` | 2026-12-10 | `VERIFIED` (local commit) |
| AWBMS `main` `31457d0`, ADR-0022, `docs/architecture/gates.json`, ERD v0.5.1, algorithm specification v0.3.1, authorization matrix v0.3.1, OpenAPI `0.2.0-draft` | 2026-12-10 | `VERIFIED` (GitHub API, by SHA) |
| AWBMS issue `#124` and its comment; issues `#63`, `#101`, `#135`, `#98`, `#136` | 2026-12-10 | `VERIFIED` (GitHub API; state at read time only) |
| Gate 9 checklist of the engineering roadmap | 2026-12-10 | `VERIFIED` (local) |
| WCAG 2.2, UU 27/2022 and other external sources | not re-read | The I02 documents cite them; this review relies on their own status marks |

## Changelog

- v0.1.1 (2026-12-10): acceptance-criteria rows updated for the owner decision No-Go (DEC-013); checklist result unchanged.
- v0.1.0 (2026-12-10): initial independent Gate 9 readiness review for the I02 slice (Changeset I02-06): slice definition `SLC-I02-P0` with `CAPSET-I02-P0-01`…`06`, prerequisites `PRE-I02-01`…`05`, exclusions `OUT-I02-01`…`04`, applicability matrix `G9-I02-01`…`15`, evidence register `EVG-I02-01`…`18` with digests, pilot-specific roadmap items `RMI-I02-01`…`14`, second-pass observations `SPO-I02-01`…`07`, inconsistencies `INC-I02-01`…`07`, blockers `BLK-I02-G9-01`…`12`, conditional handoff plan `HND-I02-00`…`12`. Checklist outcome: not passed.
