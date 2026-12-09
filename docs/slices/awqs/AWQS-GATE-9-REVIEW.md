# AWQS Gate 9 Readiness Review and Phased Handoff Plan (B06 CBT / C03 Question Bank)

Version: v0.1.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #21 | Lifecycle step(s): 9
Document Changeset: QB-07
Evidence baseline: AWSS `main` at `8c6b218` (read 2026-12-10); AWBMS `main` at `31457d01ec922442cafe1fe5ba07e9eb9fd20073` (committed 2026-12-09T21:43:09Z, resolved through the GitHub API on 2026-12-10; the AWQS documents themselves were written against the older AWBMS pin `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`); AWBMS issue `ahliweb/awbms#124` and AWBMS ADR-0022 read on 2026-12-10; WCAG, OpenAPI and other external pages were not re-fetched for this review.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document records an independent cross-specification review of the AWQS specification set (capabilities B06, computer-based test, and C03, question bank and practice) against the Gate 9 checklist, which is the Definition of Ready: the check that the specifications agree with each other well enough for atomic implementation issues to be written. Gate 9 is not the AWBMS verification gate `VG-09` (performance evidence). The review applies the checklist to the smallest first vertical slice, defined in section 3, and records for each checklist item the result `lolos` (passed), `gagal` (failed) or `N/A` (not applicable, with a reason). The companion file [AWQS-GATE-9-RECORD.md](AWQS-GATE-9-RECORD.md) holds the same outcome in the gate-record layout, ready to be posted on issue #21.

**The reviewer records a checklist result and decides nothing.** The agent that wrote this document did not write any of the specifications reviewed. It does not approve, pass or fail the gate. The gate decision belongs to the repository owner, recorded as `PENDING` below. This document does not authorise implementation, the creation of implementation issues, admission of B06/C03 into AWBMS, or a release.

**Scope.** (1) Definition of the smallest first vertical slice under owner decision DEC-009 and an applicability matrix. (2) An evidence register. (3) A result per checklist item, with coverage numbers computed by queries over the merged documents. (4) A blocker register with owner roles. (5) Dispositions of the P1/P2 features that are not in the slice. (6) The conditional handoff plan: which implementation issues would be created, in which owner repository, after a lawful Gate 9 pass and AWBMS admission. (7) The separate record that Gate 15 has not started.

**Non-goals.** Product code, migrations, API registration, deployment, real learner or exam data, any change to an architecture decision record or to another AWQS document, creation of issues, and any claim of readiness. Errors found in other documents are reported in section 8 and are not fixed here.

**Relationships.**

| Document | Relationship |
|---|---|
| [AWQS standard](../../AWQS-QUESTION-BANK-STANDARD.md), [discovery PRD](AWQS-DISCOVERY-PRD.md), [UX plan](AWQS-UX-PROTOTYPE-UXT-PLAN.md) | Reviewed inputs (issues #14, #16): requirements `REQ-QB-DSC`, screens `UI-QB`, usability tasks `UXT-QB`, processes `SOP-QB` and `BPM-QB` |
| [Data and access design](AWQS-CANONICAL-DATA-ACCESS-DESIGN.md), [schema and fixtures](schema/README.md) | Reviewed inputs (issue #17): tables `TBL-QB`, permissions `PERM-QB`, invariants, algorithms `ALG-QB` |
| [Format adapters](AWQS-FORMAT-ADAPTERS.md), [delivery contracts](AWQS-CBT-DELIVERY-CONTRACTS.md), [delivery OpenAPI](contracts/awqs-delivery.openapi.yaml), [psychometrics and AI](AWQS-PSYCHOMETRICS-AI-GOVERNANCE.md) | Reviewed inputs (issues #18, #19, #20) |
| [Decision register](../../DECISIONS.md), [ADR-0002](../../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), [admission document](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md), [roadmap](../../ENGINEERING-ROADMAP.md) | Governance inputs: DEC-003, DEC-006, DEC-009, DEC-010, AWBMS ADR-0022 (upstream disposition), the pilot Gate 9 checklist |
| Readiness maps ([academic](../../readiness/ACADEMIC-MASTER-DATA-READINESS.md), [school services](../../readiness/SCHOOL-SERVICES-INTEGRATION-READINESS.md), [operational](../../readiness/OPERATIONAL-READINESS-PLAN.md)) | Issues #8, #9, #11: ownership, dependencies and operational dispositions of B06 and C03 |
| [AWQS-GATE-9-RECORD.md](AWQS-GATE-9-RECORD.md) | Downstream: the gate record built from sections 6 and 13 |

## 2. Method and its limits

**Queries, not a reading.** The cross-specification checks were run as queries over the merged documents: identifiers were extracted with regular expressions, the trace tables of each document were parsed, and the results were counted. The queries are a reviewer tool kept outside the repository; section 7 states the rules precisely enough to repeat them. Two executable checks that earlier documents reported were run again by the reviewer (section 5, `EVG-QB-05` and `EVG-QB-08`).

**Independence and its limits.** The reviewer is an agent that did not author the specifications. It shares the orchestrating process and the calendar day (2026-12-10) with the authors, and no human examiner has taken part. The record therefore says `terpisah (agent)`, separate agent review, and not human review.

**What the counts mean.** A requirement counts as covered for a dimension only if a trace table, an operation trace or a row of the reviewed documents names the artefact for that requirement. For requirements of the contract and psychometrics documents that refine a discovery requirement, coverage through the refined requirement is accepted. A missing trace is not always a missing design: where the design exists in another section but no trace row names it, the count still shows a gap, because Gate 9 is a consistency check and an unnamed link cannot be queried.

**Limits.** The checklist item on conditional artefacts asks whether an artefact meets its template's validation checklist; the template validation checklist was not available to this review and is recorded as not evidenced. No usability, accessibility, security, privacy, load or runtime test was run by anyone; every runtime oracle in the specifications is `NOT_RUN`. AWBMS content was read only through the GitHub API at the SHAs named in the header.

## 3. Slice definition

### 3.1 Options considered (decision of the owner, not of the reviewer)

Owner decision DEC-009 sets the first slice to the question bank and formative practice only. The delivery contracts leave one question open for this review: whether attempt delivery is in the first slice (`OQ-QB-CBT-01`).

| Option | Content | Assessment |
|---|---|---|
| A (recommended) | Staff question bank plus participant practice attempts, built in two increments: P0.1 staff bank, P0.2 practice attempt | Matches DEC-009 literally and `OQ-QB-CBT-01` option (a). P0.2 additionally waits for `BLK-QB-DM-04` (no learner identity in AWBMS) and `BLK-QB-DM-09` (feedback path), so P0.1 can be planned and reviewed first |
| B | Question bank only, no attempts (`OQ-QB-CBT-01` option b) | Smallest, needs no learner identity; but formative practice, which DEC-009 names, would have no delivery |
| C | A plus formative with an enforced timer (`OQ-QB-CBT-01` option c) | Needs accommodation records and owner timer rules; not the smallest |

The review applies the checklist to option A, slice `SLC-QB-P0`. Option B equals increment P0.1; its coverage numbers differ only by the delivery rows.

### 3.2 Exact capability set of `SLC-QB-P0` (CANDIDATE)

| ID | Capability | Increment | Main artefacts |
|---|---|---|---|
| `CAPSET-QB-P0-01` | Author an item version: types `single_choice`, `true_false`, `multiple_choice` with exact scoring; plain-text stems; no media | P0.1 | `UI-QB-001`; `TBL-QB-001`…`007`, `009` |
| `CAPSET-QB-P0-02` | Import an Aiken file in the strict profile `FMT-AIKEN-S1` through staging, preview, diagnostics and commit as drafts | P0.1 | `UI-QB-002`; `TBL-QB-023`…`025`; `SOP-QB-002`, `BPM-QB-002` |
| `CAPSET-QB-P0-03` | Review and approve with the checklist, separation of duties and an owner-set number of independent reviews | P0.1 | `UI-QB-003`, `004`; `TBL-QB-004`, `017`…`019`; `SOP-QB-001`, `BPM-QB-001` |
| `CAPSET-QB-P0-04` | Record curriculum references, source and rights status before approval; AI provenance as schema and lifecycle rules only (no in-system AI helper) | P0.1 | `TBL-QB-014`…`016`, `020`, `021` |
| `CAPSET-QB-P0-05` | Assemble and publish a practice set: purpose `practice` or `formative`, pool scope `practice`, timer `none` or `advisory`, feedback policy, retention class and notice version, no blueprint | P0.2 | `UI-QB-005` (form part); `TBL-QB-030`…`033` |
| `CAPSET-QB-P0-06` | Take a practice attempt: start, allowlisted item projection, autosave, flag, submit with one receipt, resume, feedback by policy, own score summary; no result release | P0.2 | `UI-QB-006`, `UI-QB-008` (practice summary); `API-QB-CBT-001`…`009`, `016`; `TBL-QB-034`…`038` |
| `CAPSET-QB-P0-07` | Audit of lifecycle and attempt state changes; events `EVT-QB-CBT-01`, `02` | P0.1, P0.2 | `ALG-QB-CBT-010`; `EVT-QB-CBT-01`, `02` |
| `CAPSET-QB-P0-08` | Platform properties: default deny, tenant isolation, no key-bearing content to participants, no camera, screen or biometric capture, no automatic decision from a monitoring or AI signal | P0.1, P0.2 | `INV-QB-001`, `021`, `026`; `REQ-QB-CBT-006`, `007`, `008` |

Counts of the slice against the whole AWQS set: 28 of 46 tables, 7 of 10 screens (`UI-QB-005` and `UI-QB-008` partially), 11 of 18 usability tasks, 2 of 4 SOPs and process models, 10 of 16 operations (the ten marked `complete` for slice P), 2 of 5 events, and 49 of 82 requirements.

**Requirements in the slice (49).** `REQ-QB-DSC` 001, 002, 004, 007, 008, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 026, 035, 036, 038, 039, 040, 041, 045, 046, 047, 048, 050, 051, 053 (33); `REQ-QB-CBT` 001…008, 010, 011, 013, 014 (12); `REQ-QB-PSY` 001, 002, 003, 007 (4).

**Explicitly out of the slice (dispositions in section 10).** Summative and high-stakes forms and blueprints (DEC-009), item types `short_answer` and `essay`, media, XLSX, CSV, JSON, GIFT, Moodle XML and QTI import, export and licensed clones, proctor roster, incidents and time extension, accommodations beyond client display settings, result release, regrade, appeal, guardian view and the B03 interface, psychometric metrics, an AI helper, offline or LAN authority, and every other `REQ` not listed above (`REQ-QB-DSC` 003, 005, 006, 009, 024, 025, 027…034, 037, 042, 043, 044, 049, 052; `REQ-QB-CBT` 009, 012; `REQ-QB-PSY` 004…006, 008…015).

## 4. Applicability matrix

| Item | Checklist item (translated) | Applies | Reason |
|---|---|---|---|
| `G9-QB-01` | Each `REQ` has derivations in screens, tables, permissions, contract and tests | Applies | Slice has 49 requirements |
| `G9-QB-02` | Each screen has data sources mapped to contract operations | Applies | Slice has screens `UI-QB-001`…`006`, `008` |
| `G9-QB-03` | High-priority usability findings resolved or knowingly accepted | Applies | Usability tasks exist; none was run |
| `G9-QB-04` | Design checked against WCAG 2.2 AA | Applies | Screens exist |
| `G9-QB-05` | Personal-data tables have retention and a data-subject path | Applies | Attempts, responses and scores are children's data (class `R`) |
| `G9-QB-06` | Each endpoint has a mapped permission | Applies | Ten complete operations in the slice |
| `G9-QB-07` | Each event has producer, consumer and schema version | Applies | Two events in the slice |
| `G9-QB-08` | Conditional artefacts: SOP, process model, full `ALG` | Applies | Human processes (review, approval), multi-actor asynchronous flow, status transitions and concurrency |
| `G9-QB-09` | Each `TST` names its `REQ`; each `REQ` names its capability | Applies | Tests and requirements exist; AWSS has a capability catalogue (B06, C03) |
| `G9-QB-10` | Headless slice validated with its real consumer | N/A (reason) | The slice has screens and is not an interface-only slice. The undecided host of the screens (`BLK-QB-011`) is recorded under `G9-QB-03` |
| `G9-QB-11` | Mock generated from the contract | Applies | Step 8 contract exists for delivery |
| `G9-QB-12` | Security and privacy second pass, with data-flow diagram and non-functional requirements | Applies | Step 3 work exists only as deltas |
| `G9-QB-13` | Test strategy and synthetic test-data plan | Applies | Always |
| `G9-QB-14` | Issue-level Definition of Done agreed | Applies | Always |
| `G9-QB-15` | AWBMS platform Gate 9 and admission (roadmap and issue #21 scope; not a checklist bullet) | Applies | AWBMS is the sole system of record (ADR-0001) |

Conditional artefacts, in the gate-record wording: SOP, `ada` (`SOP-QB-001`, `002` in the slice; `003`, `004` out); process model, `ada` (`BPM-QB-001`, `002`; Mermaid diagrams, the XML form is `DEFERRED` in the PRD); full algorithm specification, `ada` (`ALG-QB-001`…`012`, `ALG-QB-CBT-001`…`011`, state machines in data design section 6 and delivery section 7). Money does not occur in the slice; quota occurs only as an attempt limit.

## 5. Evidence register

Status values: `VERIFIED` (read or re-run by this review at the stated commit), `EXECUTED` (run by this review), `NOT_RUN`, `PENDING`. The commit is the last commit on `main` that touched the artefact.

| ID | Artefact and version | Commit on main | What it proves | Status |
|---|---|---|---|---|
| `EVG-QB-01` | [AWQS standard](../../AWQS-QUESTION-BANK-STANDARD.md) v0.2.1 | `2ac4b1d` (PR #15, merge `e1d05d4`) | Candidate formats, phases and sections the later documents refine | `VERIFIED` (read) |
| `EVG-QB-02` | [Discovery PRD](AWQS-DISCOVERY-PRD.md) v0.2.1 | `6ea9375` (PR #23) | 53 `REQ-QB-DSC`, 53 `TST-QB-DSC`, 4 `SOP-QB`, 4 `BPM-QB`, blockers `BLK-QB-001`…`013` | `VERIFIED` (read, queried) |
| `EVG-QB-03` | [UX plan](AWQS-UX-PROTOTYPE-UXT-PLAN.md) v0.2.1 | `9e0a82f` (PR #38) | 10 screens, 53 data needs, 46 accessibility notes, 18 usability tasks, all `NOT_RUN` | `VERIFIED` (read, queried) |
| `EVG-QB-04` | [Data and access design](AWQS-CANONICAL-DATA-ACCESS-DESIGN.md) v0.2.0 | `975ea2b` (PR #33, merge `c4ae896`) | 46 tables, 53 permissions, 18 policies, 29 invariants, 12 algorithms, 17 threats, 48 oracles | `VERIFIED` (read, queried) |
| `EVG-QB-05` | [Schema](schema/README.md), 31 fixtures and check script | `975ea2b` | Re-run by this review: exit 0, `counts {'valid': 8, 'schema': 14, 'semantic': 9} RESULT OK` | `EXECUTED` 2026-12-10 |
| `EVG-QB-06` | [Format adapters](AWQS-FORMAT-ADAPTERS.md) v0.2.0 and [fixtures](fixtures/aiken/EXPECTED.md) | `e859a2e` (PR #37, merge `73269c5`) | Aiken strict grammar, 73 test rows, diagnostics; importers `NOT_RUN` | `VERIFIED` (read) |
| `EVG-QB-07` | [Delivery contracts](AWQS-CBT-DELIVERY-CONTRACTS.md) v0.2.0 | `9e0a82f` (PR #38, merge `8c6b218`) | Practice-first slice definition, 14 requirements, 5 events, 46 oracles, 13 proposed deltas (12 open) | `VERIFIED` (read, queried) |
| `EVG-QB-08` | [Delivery OpenAPI](contracts/awqs-delivery.openapi.yaml) 0.2.0-candidate and [checker](contracts/check_awqs_delivery_contract.py) | `9e0a82f` | Re-run by this review: exit 0, `SUMMARY: 19 passed, 0 failed (none)`; 16 operations, each with a permission key | `EXECUTED` 2026-12-10 |
| `EVG-QB-09` | [Psychometrics and AI](AWQS-PSYCHOMETRICS-AI-GOVERNANCE.md) v0.2.0 | `93940be` (PR #35, merge `bf83275`) | 15 `REQ-QB-PSY`, calculation check on synthetic data; thresholds unset | `VERIFIED` (read) |
| `EVG-QB-10` | [Decision register](../../DECISIONS.md) v0.3.1 | `56e6329` | DEC-003 (Gate 9 reviews record not passed), DEC-006, DEC-009, DEC-010, upstream dispositions | `VERIFIED` (read) |
| `EVG-QB-11` | [ADR-0002](../../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), [ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md), [admission document](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md) v0.2.2 | `56e6329` | Placement direction, guardian identity direction, blockers `BLK-ADM-01`…`20` | `VERIFIED` (read) |
| `EVG-QB-12` | Readiness maps #8, #9, #11 (v0.2.1) | `6ea9375` | B06 and C03 ownership, dependencies, operational dispositions | `VERIFIED` (read) |
| `EVG-QB-13` | [Engineering roadmap](../../ENGINEERING-ROADMAP.md) v0.3.1 | `64488dc` | Gate 9 checklist (pilot) and rule that platform Gate 9 and admission are part of the evidence | `VERIFIED` (read) |
| `EVG-QB-14` | AWBMS `main` `31457d0` | AWBMS, 2026-12-09T21:43:09Z | 18 commits and 32 files ahead of the pin `63c018a` (ADR-0020, 0021, 0022; ERD v0.5.1; algorithm specification v0.3.1; step 8 v0.2.0) | `VERIFIED` (API) |
| `EVG-QB-15` | AWBMS ADR-0022, Accepted 2026-12-10 | AWBMS `31457d0` | Candidate admission path, opened only after the v1 Gate 9 decision in `#124`, through a post-v1 PRD delta and an ADR | `VERIFIED` (API) |
| `EVG-QB-16` | AWBMS `docs/architecture/gates.json` | AWBMS `31457d0` | Stage 1 gates `VG-01`, `VG-03`, `VG-04`, `VG-15` PASS; `VG-05`, `VG-09`, `VG-12` OPEN. These are verification gates, not lifecycle Gate 9 | `VERIFIED` (API) |
| `EVG-QB-17` | AWBMS issue `#124` | state read 2026-12-10 | OPEN; last update 2026-12-09T13:21:15Z; one comment, a per-item pre-check at AWBMS SHA `016e5ae` concluding "not ready to decide"; no gate record, no decision | `VERIFIED` (API) |
| `EVG-QB-18` | AWBMS issues `#63`, `#101`, `#135`, `#98` | state read 2026-12-10 | All OPEN (human threat and legal review, consumer validation, mock CORS replay, baseline refresh) | `VERIFIED` (API) |
| `EVG-QB-19` | Coverage queries over `EVG-QB-02`…`09` | this review | Numbers of section 7 | `EXECUTED` 2026-12-10 (reviewer tool, not in the repository) |
| `EVG-QB-20` | Usability, accessibility, process-owner, legal, psychometric, load, restore and UAT evidence | none | Does not exist | `NOT_RUN` / `PENDING` |

## 6. Results per checklist item

Each row gives the expected state, the actual state and the result. Numbers refer to section 7.

| Item | Expected | Actual | Result |
|---|---|---|---|
| `G9-QB-01` | Every in-slice `REQ` has a screen, table, permission, operation or event, and test | 49 of 49 have a test and 42 a screen; 26 have a table trace, 33 a permission trace, and only 20 an operation of a complete contract; 9 are traced on all five dimensions | `gagal` |
| `G9-QB-02` | Every screen data need maps to an operation; none waits for "later" | Of 34 data needs of the slice screens, 7 map to a complete operation; the 27 of `UI-QB-001`…`005` and `UI-QB-006.D5` do not. Delivery contracts section 9.1 says authoring, import, review and form publication "need their own contract after the lifecycle decisions" | `gagal` |
| `G9-QB-03` | High-priority usability findings resolved or accepted by a named person | 0 of 11 slice tasks run; no finding exists, so none is resolved; no acceptor named; the host of the screens is undecided (`BLK-QB-011`) | `gagal` |
| `G9-QB-04` | Design checked against WCAG 2.2 AA | 46 accessibility notes are design intent; no review; no accessibility reviewer named (`BLK-QB-016`); wireframes are text sketches, so contrast, focus and target size cannot be checked | `gagal` |
| `G9-QB-05` | Each personal-data table has a retention policy and a data-subject path | 10 of 46 tables are class `R`; all 10 name a retention class, 0 a period, 0 a data-subject path (`DPIA-QB-011` is `PENDING`) | `gagal` |
| `G9-QB-06` | Each endpoint has a mapped permission | 16 of 16 operations carry a permission key; the 10 slice operations use existing `PERM-QB-014`, `031`, `032`, `038`; two outline operations outside the slice use proposed keys | `lolos` |
| `G9-QB-07` | Each event has producer, consumer and schema version | 5 events are outlines in a table: consumers named for 3 (the other 2 are audit only), no producer column, no schema version, no AsyncAPI file | `gagal` |
| `G9-QB-08` | Conditional artefacts present and meeting the template checklist | Present: 4 SOP, 4 process models, 23 algorithm sections. Confirmed by no process owner (`BLK-QB-002`); template checklist validation not evidenced | `gagal` |
| `G9-QB-09` | Each `TST` names its `REQ`; each `REQ` names its capability | Of 242 `TST` rows, 51 name a `REQ`, 53 more are parented by a numbering rule, 138 name only an invariant, section or diagnostic; 0 of 82 `REQ` rows name a capability | `gagal` |
| `G9-QB-10` | Headless consumer validation | Not a headless slice | `N/A` |
| `G9-QB-11` | Mock generated from the contract and replaying its examples | No mock generated, no generator run (`BLK-QB-CBT-11`); only a structural check of the contract passes | `gagal` |
| `G9-QB-12` | Second pass of step 3 after UI, data and API exist, on a data-flow diagram and non-functional requirements | Only deltas (`THR-QB`, `THR-QB-CBT`, `DPIA-QB` input); threat rows are informal lists, no data-flow diagram, no non-functional requirements document found; AWBMS human review `#63` and children's-data DPIA not done | `gagal` |
| `G9-QB-13` | Test strategy (unit, contract, integration, end to end) and a synthetic data plan | 242 oracles, 31 schema fixtures and Aiken, CSV, GIFT, Moodle XML and QTI sample files exist, all synthetic; no layered strategy (unit, contract, integration, end to end) and no consolidated data plan for AWQS | `gagal` |
| `G9-QB-14` | Issue-level Definition of Done agreed | Only the per-issue DoD text of the specification issues; none for implementation issues; the AWBMS proposal is not agreed | `gagal` |
| `G9-QB-15` | AWBMS platform Gate 9 passed and admission recorded | `ahliweb/awbms#124` OPEN with no decision; admission is a candidate path that opens only after that decision, a post-v1 PRD delta and an ADR | `gagal` |

**Outcome of the checklist.** 1 `lolos`, 1 `N/A`, 13 `gagal`. The checklist is **not passed** for `SLC-QB-P0`. This is a recorded result, not the owner's decision; under DEC-003 a Gate 9 review of AWQS records "not passed" with blockers and owners.

### 6.1 Notes on individual items

**`G9-QB-01` and `G9-QB-02` share one root cause.** No document specifies the operations that author, import, review, approve or publish. The format adapters document lists "API paths (issue #19)" as a non-goal; the delivery contracts document lists "authoring, import and review contracts (issue #18 and the data design)" as a non-goal. Each defers to the other and no issue owns the step 8 contract for them, so 24 of the 49 requirements have no operation to be traced to. The practice-set discovery step (how a participant finds a published set) has neither an operation nor a screen: the UX plan lists the learner practice mode and the start page as `DEFERRED`.

**`G9-QB-03`.** Zero open high-priority findings does not mean resolved: no session was held, so the severity rule of the UX plan (no open S0 or S1 finding on a task traced to a Must requirement) cannot be evaluated.

**`G9-QB-05`.** The class `R` tables are `TBL-QB-034`…`039` and `041`…`044`. The retention classes `RC-QB-05` and `RC-QB-06` name a trigger and no period (`(set by owner; not yet set)`). Erasure and export per table are not specified; the delivery contracts list erasure as "subject to retention and legal hold" and `PENDING`.

**`G9-QB-06`.** The result is `lolos` for the operations that exist. It says nothing about the operations that do not exist (`G9-QB-01`). The two proposed keys (`awqs:attempt.record-incident`, `awqs:attempt.accept-late`) belong to outline operations outside the slice and are not in the permission catalogue.

**`G9-QB-09`.** The 242 rows are `TST-QB-DSC` 53, `TST-QB-DM` 48, `TST-QB-CBT` 46, `TST-QB-PSY` 22 and `TST-QB-FMT` 73. In addition, `REQ-QB-PSY-015` (no automatic change from a psychometric flag) has no `TST` row; it is outside the slice.

**`G9-QB-12`.** The AWQS deltas are written on top of the AWBMS threat model and privacy analysis. That first pass has not had its human review (AWBMS `#63`), and the admission document records that it does not cover children's data (`BLK-ADM-16`). A second pass needs a first pass to be second to.

## 7. Computed coverage numbers

**Rules of the queries.** The requirement universe is every `REQ-QB-…` row defined in a table: 53 `DSC`, 14 `CBT`, 15 `PSY`, 82 in all; the standard's groups `REQ-QB-AIK`, `ACA`, `DATA` and `SEC` are headings without atomic identifiers and are not counted. Screen coverage comes from the UX plan's reverse trace (section 6 there). Table and permission coverage come from the data design's section 14.1 and, for permissions, from the operation extensions of the OpenAPI file. Operation coverage comes from the `x-awqs-trace` of each operation marked slice `P`; a `REQ-QB-CBT` is covered through the discovery requirement it refines. Test coverage comes from the `TST` tables.

| Measure | Population | Covered | Not covered |
|---|---|---|---|
| Requirements defined | 82 | n/a | n/a |
| `REQ-QB-DSC` with a usability screen | 53 | 47 | 6: 002, 003, 038, 042, 043, 044 |
| `REQ-QB-DSC` with an explicit table and permission trace row | 53 | 34 | 19: 014, 015, 017, 019…022, 024, 025, 033…037, 039, 040, 049, 051, 053 |
| `REQ-QB-DSC` named by any operation | 53 | 18 (13 by a complete operation) | 35 |
| Requirements with a test row (`TST` names the requirement or numbering rule) | 82 | 81 | 1: `REQ-QB-PSY-015` |
| Slice requirements with a screen | 49 | 42 | 7: DSC 002, 038; CBT 014; PSY 001, 002, 003, 007 |
| Slice requirements with a table trace | 49 | 26 | 23 |
| Slice requirements with a permission trace | 49 | 33 | 16 |
| Slice requirements with a complete operation | 49 | 20 | 29 (24 need an authoring, import, review or publication operation that no contract defines; 5 are client or platform properties: DSC 035, 038, 051, CBT 008, 014) |
| Slice requirements with a test | 49 | 49 | 0 |
| Slice requirements traced on all five dimensions | 49 | 9 | 40 |
| Slice screen data needs served by a complete operation | 34 | 7 | 27 |
| Operations with a permission key | 16 | 16 (14 existing `PERM`, 2 proposed) | 0 |
| Events with producer, consumer and version all stated | 5 | 0 | 5 |
| Class `R` tables with retention class, period, data-subject path | 10 | 10, 0, 0 | n/a |
| `TST` rows naming a `REQ` explicitly | 242 | 51 (104 with the numbering rule) | 138 or 191 |
| `REQ` rows naming a capability (B06 or C03) | 82 | 0 | 82 |
| Usability tasks run | 18 (11 in the slice) | 0 | 18 (11) |
| Cross-document deltas asked and not applied | 20 | 0 | `DLT-QB-CBT-01`…`10`, `12`, `13` (12 open) and eight deltas of `BLK-QB-FMT-07` |

## 8. Inconsistencies and stale statements observed

These are reported, not fixed. Each is a candidate for a correction by the owning document's author.

| ID | Where | Observation | Evidence |
|---|---|---|---|
| `INC-QB-01` | Format adapters section 1 and delivery contracts section 1 | Circular deferral of the authoring, import, review and form publication contract (see `G9-QB-01`). Follow-up: issue #44 (DEC-014) | Non-goal lines of both documents; delivery section 9.1 final paragraph |
| `INC-QB-02` | Psychometrics and AI, section 1, versus admission `BLK-ADM-18` | The AI governance rules "apply from the first slice", but AWBMS has no AI capability and no in-system helper path can exist; the slice therefore keeps only the lifecycle rules (`REQ-QB-PSY-001`…`003`, `007`) | Psychometrics section 1 (owner-decision paragraph); admission blocker register |
| `INC-QB-03` | Data design header and section 1 | Cites the UX plan at v0.2.0 and baseline `1890815`; the UX plan is now v0.2.1; the data design was not revised after issues #18 and #19 asked for 20 deltas | Header lines; delivery section 16; adapters section 11.3 |
| `INC-QB-04` | All AWQS documents | AWBMS is read at the pin `63c018a`; AWBMS `main` is now `31457d0` with ERD v0.5.1, algorithm specification v0.3.1, step 8 v0.2.0 and ADR-0020…0022. Statements such as "not at the pin" and the `VF-QB-CBT` facts need a refresh. The error-code names in AWBMS step 8 are the same set at both SHAs | `EVG-QB-14`; comparison of the upper-case code tokens of step 8 at both SHAs |
| `INC-QB-05` | UX plan section 2 versus delivery section 3.3 | The delivery slice P has timer `none` or `advisory`, but the only participant screen, `UI-QB-006`, is drawn as an exam screen with a remaining-time display; the learner practice screen and the start page are `DEFERRED` | UX plan section 2 ("Gaps"); delivery section 3.3 |
| `INC-QB-06` | Data design `BLK-QB-DM-04`, `TBL-QB-034` | `attempts.participant_id` has no table to reference; AWBMS has no learner identity, so an attempt cannot be created | Data design section 5.4 and blocker register |
| `INC-QB-07` | Issue state | Issue #18 is CLOSED while its acceptance table still lists the independent review of v0.2.0 as open (`PENDING`) | `gh issue list` on 2026-12-10; adapters section 12 |
| `INC-QB-08` | TST rows | `TST-QB-DSC` rows do not name their `REQ`; the parent is a numbering rule stated once above the table | PRD section 10.1 |

## 9. Blocker register

Existing blockers that the review relies on are cited, not renumbered. Owners are roles. Every blocker affects issue #21 and the Gate 9 decision.

| ID | Description | Evidence | Owner role | What unblocks it | Existing blocker IDs |
|---|---|---|---|---|---|
| `BLK-QB-G9-01` | No operation contract for authoring, import, review, approval, form publication and practice-set discovery; 27 screen data needs unserved | Section 6 `G9-QB-01`, `02`; `INC-QB-01` | Contract owner named by the repository owner (successor of issues #18 and #19) | A step 8 contract for those operations, then a re-run of the trace | none |
| `BLK-QB-G9-02` | Usability tasks not run; host of the screens undecided; learner practice screen and start page missing | `G9-QB-03`; `INC-QB-05` | UX owner; repository owner | Owner named, host decided, prototype, sessions held, practice screen designed | `BLK-QB-003`, `011`, `014`, `015`, `017`, `019` |
| `BLK-QB-G9-03` | No WCAG 2.2 AA review; no visual design to check contrast, focus and target size | `G9-QB-04` | Accessibility reviewer (not named) | Reviewer named, assistive-technology pairs set, review recorded against a design | `BLK-QB-016` |
| `BLK-QB-G9-04` | Retention periods unset, no data-subject-rights path per table, lawful basis and guardian notice undecided | `G9-QB-05` | Privacy officer with the legal reviewer | Written retention schedule and a per-table erasure and export rule | `BLK-QB-012`, `BLK-QB-DM-05`, `BLK-QB-CBT-08`, `BLK-QB-004` |
| `BLK-QB-G9-05` | No AsyncAPI file; events lack producer and version | `G9-QB-07` | Contract owner | AsyncAPI contract for the slice events | none |
| `BLK-QB-G9-06` | No process owner confirmed the SOPs and process models; template checklist validation not evidenced | `G9-QB-08` | Head of unit; process owners | Named owners confirm or amend `SOP-QB-001`, `002`; validation against the template | `BLK-QB-002` |
| `BLK-QB-G9-07` | Trace hygiene: 138 `TST` rows without a `REQ` parent, no capability parent on 82 requirements, 12 plus 8 unapplied deltas, stale AWBMS pin | `G9-QB-09`; `INC-QB-03`, `04` | Authors of the documents with the orchestrator | Parent columns added, deltas applied or rejected with reasons, pin refreshed | `BLK-QB-DM-13`, `BLK-QB-CBT-13`, `BLK-QB-FMT-07` |
| `BLK-QB-G9-08` | No mock generated from the contract | `G9-QB-11` | AWBMS maintainers; contract owner | Tool or script chosen, mock generated, examples replayed | `BLK-QB-CBT-11` |
| `BLK-QB-G9-09` | Step 3 for AWQS has no data-flow diagram, no non-functional requirements document and no pass organised by data-flow element, so there is no second pass; AWBMS human review and children's-data DPIA missing | `G9-QB-12` | Security reviewer; privacy officer; AWBMS maintainers | First pass completed and reviewed, then a second pass on the final UI, data and API | `BLK-ADM-16`, AWBMS `#63`, `BLK-QB-FMT-11`, `BLK-QB-CBT-08` |
| `BLK-QB-G9-10` | No AWQS test strategy, consolidated synthetic data plan or agreed issue-level DoD | `G9-QB-13`, `14` | Test lead named by the repository owner; repository owner | Strategy and data plan written; DoD agreed by the owner | `BLK-QB-CBT-12` (load only) |
| `BLK-QB-G9-11` | AWBMS v1 Gate 9 not decided; admission path opens only after it, through a post-v1 PRD delta and an ADR with its own children's-data pass | `G9-QB-15`; `EVG-QB-15`, `17` | AWBMS maintainers; AWBMS repository owner | Recorded v1 Gate 9 decision in `ahliweb/awbms#124`; then the delta and ADR | `BLK-QB-001`, `BLK-QB-DM-02`, `BLK-QB-CBT-01`, `BLK-ADM-02`, `BLK-ADM-03` |
| `BLK-QB-G9-12` | Slice-shaping decisions open: delivery in the slice, learner identity, practice feedback path, order seed, class-group reference, media registry | `INC-QB-06`; section 3.1 | Repository owner; AWBMS maintainers | Decisions recorded | `OQ-QB-CBT-01`, `BLK-QB-DM-04`, `BLK-QB-DM-09`, `BLK-QB-DM-07`, `BLK-QB-DM-14`, `BLK-QB-DM-10` |
| `BLK-QB-G9-13` | No human examiner and no authorised decision-maker has taken part; the examiner shares the orchestrating process with the authors | Section 2 | Repository owner | A human examiner, or the owner's decision on a separate-agent review | none |

## 10. Dispositions of features outside the slice (P1/P2 and later)

Every disposition is `DEFERRED` with a reason and a trigger. None of them claims that the feature is ready.

| ID | Feature | Reason | Trigger |
|---|---|---|---|
| `DSP-QB-01` | XLSX, CSV and JSON import (P0 of issue #18, outside the slice) | The slice takes Aiken strict only, to stay smallest | Slice P0.1 reviewed; owner asks for spreadsheets |
| `DSP-QB-02` | GIFT, Moodle XML, QTI 3 (P1, P2) | Provisional mappings; no Moodle instance, QTI profile undecided | `BLK-QB-FMT-04`, `05` resolved |
| `DSP-QB-03` | Item types `short_answer`, `essay`; media | Normalisation policy and rubric and scorer role; media registry absent | `BLK-QB-DM-06`, `BLK-QB-DM-10` resolved |
| `DSP-QB-04` | Summative and high-stakes forms, blueprints, enforced timer, proctor, accommodations | DEC-009 | Workload profile accepted and AWBMS Gate 9 |
| `DSP-QB-05` | Result release, regrade, appeal, guardian view, B03 interface | Not practice; B03 interface undefined | `BLK-QB-008`, `BLK-QB-DM-04`, `BLK-QB-DM-12` resolved |
| `DSP-QB-06` | Psychometric metrics (CTT), IRT, DIF, CAT | Thresholds unset; no real cohort; CAT needs calibration | `BLK-QB-PSY-01`, `03` resolved; admitted slice with data |
| `DSP-QB-07` | AI item helper, coding sandbox, curriculum-as-code items | AWBMS has no AI capability; separate slices | `BLK-ADM-18` and `BLK-QB-PSY-02` resolved |
| `DSP-QB-08` | Offline or LAN authority; load and recovery tests | Needs an ADR and an environment | `BLK-QB-CBT-06`, `12` resolved |
| `DSP-QB-09` | Export and licensed clone | Needs licence terms and a transfer path | `OQ-QB-DM-09` decided |

Nothing in this table, nor in the whole of this document, claims that AWQS as a whole is ready.

## 11. Conditional handoff plan (no issue is created)

After a lawful Gate 9 pass by the owner for the slice, a recorded AWBMS v1 Gate 9 decision and AWBMS admission through its own process, these atomic implementation issues would be proposed, each in its own owner repository, one issue, one branch, one pull request. Until all preconditions hold, no product ticket exists and none is to be created. Titles are indicative; the AWBMS rows are requests to the AWBMS maintainers, who own their backlog.

| ID | Indicative atomic issue | Owner repository | Precondition beyond the gates | Spec input |
|---|---|---|---|---|
| `HND-QB-00` | Step 8 contract for authoring, import, review, publication, discovery; AsyncAPI for slice events | `ahliweb/awss` (specification) | Closes `BLK-QB-G9-01`, `05` before Gate 9 is re-run; not a post-pass item | Delivery contracts, adapters |
| `HND-QB-01` | School-domain post-v1 PRD delta and ADR with children's-data pass | `ahliweb/awbms` | v1 Gate 9 recorded in `#124` | ADR-0022, admission document |
| `HND-QB-02` | Item core tables, composite keys, row-level security, catalogue checks (`TBL-QB-001`…`007`, `009`) | `ahliweb/awbms` | `HND-QB-01` accepted | Data design sections 3, 5, 10 |
| `HND-QB-03` | Lifecycle transition path, separation of duties, digest binding | `ahliweb/awbms` | `HND-QB-02` | Data design sections 6, 7, 8.12 |
| `HND-QB-04` | Authoring and review operations | `ahliweb/awbms` | `HND-QB-00`, `03` | New contract of `HND-QB-00` |
| `HND-QB-05` | Aiken strict import job: staging, diagnostics, idempotent commit | `ahliweb/awbms` | `HND-QB-00`, `02` | Adapters sections 4, 5, 6 |
| `HND-QB-06` | Author, import and reviewer screens against the generated mock | Frontend repository decided by `BLK-QB-011` | `HND-QB-00`; usability sessions run; host decided | UX plan section 4 |
| `HND-QB-07` | Practice set publication and participant projection | `ahliweb/awbms` | `HND-QB-04`; `BLK-QB-DM-07` decided | Data design 5.4, 8.8 |
| `HND-QB-08` | Practice attempt operations, scoring job, finalized event | `ahliweb/awbms` | `HND-QB-07`; learner identity and feedback path decided | Delivery contracts, OpenAPI |
| `HND-QB-09` | Participant practice screen and start page against the mock | Frontend repository decided by `BLK-QB-011` | `HND-QB-08` contract; practice screen designed and tested | UX plan, delivery section 12 |
| `HND-QB-10` | End-to-end security, tenant isolation and accessibility tests | `ahliweb/awbms` and the frontend repository | `HND-QB-04`, `08`, `09` | Delivery section 13; data design section 12.2 |
| `HND-QB-11` | Traceability and status update of the specification | `ahliweb/awss` | After each of the above | This document |

## 12. Gate 15 (recorded separately)

Gate 15, release readiness, **has not started** and is not required to write the specifications reviewed here. For this slice it would need executed tests at every level, integration and security evidence, a load baseline for the per-school workload (no benchmark exists; the 10,000-learner figure is a hypothesis), backup and restore evidence, accessibility sessions with users who use assistive technology, user acceptance with real teachers and learners, an exit plan where the owner's classification requires one (DEC-010 classes academic records as important or critical; whether practice results are academic records is not decided), release provenance, AWBMS correctness and security parity evidence, and an authorised decision. Nothing in sections 3 to 11 substitutes for any of these.

## 13. Resulting outcome and steps to rework

**Checklist outcome: not passed (`tidak lolos`).** The decision-maker is the repository owner, who decided No-Go on 2026-12-10 (`DEC-013`); this document records the checklist result and did not make the decision.

| Failed item | Specification step to return to | What the rework is |
|---|---|---|
| `G9-QB-01`, `02` | Step 8 (contracts), step 4 (screens) | Define the missing operations; design the practice entry screen; add the missing trace rows |
| `G9-QB-03` | Step 4 | Run usability sessions; record findings and dispositions |
| `G9-QB-04` | Step 4 | Review the design against WCAG 2.2 AA with a named reviewer |
| `G9-QB-05` | Steps 3 and 5 | Retention periods and a per-table data-subject path |
| `G9-QB-07` | Step 8 | AsyncAPI contract with producer, consumer, schema version |
| `G9-QB-08` | Steps 2 and 7 | Process-owner confirmation; template validation |
| `G9-QB-09` | Steps 2 and 5 to 7 | Parent columns on `TST` and `REQ` |
| `G9-QB-11` | Step 8 | Generate the mock and replay the examples |
| `G9-QB-12` | Step 3 | Data-flow diagram, non-functional requirements, first pass reviewed, then second pass |
| `G9-QB-13`, `14` | Steps 7 and 8 (before the gate) | Test strategy, synthetic data plan, agreed Definition of Done |
| `G9-QB-15` | AWBMS side | AWBMS v1 Gate 9 decision, then its admission process |

The gate is repeated with a new record at a new commit once the rework is merged.

## 14. Acceptance criteria of issue #21

| Clause | Status | How and with what evidence |
|---|---|---|
| Given incomplete mandatory evidence or approvals, then No-Go with blockers and owners; the review may be completed as a report | Satisfied as a report | Sections 6, 9, 13; result 1 `lolos`, 1 `N/A`, 13 `gagal`; the report is not a permission to implement |
| Given P1/P2 features outside the slice, then deferral with reasons, without claiming all AWQS ready | Satisfied | Section 10, `DSP-QB-01`…`09`; section 3.2 exclusions |
| Given platform and slice Gate 9 passed with authorised approval, then handoff in the lawful owner repository; if not, no product ticket | Satisfied as a conditional plan | Section 11 lists nine proposed issues and states that none is created; preconditions named; the AWBMS `#124` state is in `EVG-QB-17` |
| Gate 15 recorded separately with its evidence needs; not a condition of writing the Gate 9 specifications | Satisfied | Section 12 |
| DoD: evidence register, Go/No-Go disposition and conditional handoff saved through a traceable pull request with version, source, trace IDs, evidence, expected versus actual, reviewer and blockers | Open until the pull request is merged and independently reviewed | Sections 5, 6, 7, 9, 11; header baseline |
| DoD: one issue, branch and pull request; no self-approval | Open | Branch `docs/21-awqs-gate-9-review`; independent review of this document is `PENDING` |
| DoD: no claim of testing, approval, certification or release without evidence; `NOT_RUN`, pending and deferred distinguished; synthetic data only | Satisfied for this document | Only two re-runs of earlier checks and the coverage queries are marked executed; everything else is `NOT_RUN`, `PENDING` or `DEFERRED` |
| Dependencies: #14 baseline, #16 to #19 for the slice, #20 only the adopted part or a documented deferral | Satisfied | Section 3.2 (adopted: `REQ-QB-PSY-001`…`003`, `007`) and section 10 (deferred: the rest of #20) |

## 15. What this document does not claim

It does not claim that Gate 9 passed or failed: the reviewer records a checklist result and the repository owner decides. It does not claim that AWQS, B06, C03 or the slice is ready, approved, frozen or admitted into AWBMS, or that any implementation issue may be created. It does not claim that any usability, accessibility, security, privacy, process-owner, legal, psychometric, load, restore or acceptance activity took place. The only executed items are the two re-runs of earlier specification checks (schema fixtures and the OpenAPI structure) and the coverage queries; neither says anything about a product. It does not claim that the coverage queries are complete: they depend on how each document writes its trace. It does not choose the slice (the owner does); the slice of section 3 is a candidate for review. It does not claim human review, and it does not decide any open question of the specifications. It carries no personal data, no real exam content and no secrets.

## 16. References

| Source | Read | Status |
|---|---|---|
| AWSS documents of section 5, at `8c6b218` | 2026-12-10 | `VERIFIED` (local commit) |
| AWBMS `main` `31457d0`, ADR-0022, `docs/architecture/gates.json`, `docs/README.md`, step 8 contracts and traceability matrix header | 2026-12-10 | `VERIFIED` (GitHub API, by SHA) |
| AWBMS issue `#124` and its comment; issues `#63`, `#101`, `#135`, `#98` | 2026-12-10 | `VERIFIED` (GitHub API; state at read time only) |
| Gate 9 checklist of the engineering roadmap | 2026-12-10 | `VERIFIED` (local) |

## Changelog

- v0.1.1 (2026-12-10): `INC-QB-01` names the follow-up issue #44 (DEC-014); the owner decided No-Go (DEC-013, [issue #21 comment](https://github.com/ahliweb/awss/issues/21#issuecomment-7569632450)); checklist result unchanged.
- v0.1.0 (2026-12-10): initial independent Gate 9 readiness review for the AWQS slice (Changeset QB-07): slice definition `SLC-QB-P0` and `CAPSET-QB-P0-01`…`08`, applicability matrix `G9-QB-01`…`15`, evidence register `EVG-QB-01`…`20`, inconsistencies `INC-QB-01`…`08`, blockers `BLK-QB-G9-01`…`13`, dispositions `DSP-QB-01`…`09`, conditional handoff plan `HND-QB-00`…`11`. Checklist outcome: not passed.
