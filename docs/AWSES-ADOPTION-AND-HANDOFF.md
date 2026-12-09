# AWSES adoption review and conditional implementation handoff plan

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #12 | Lifecycle step(s): 1, 9, 10
Document Changeset: HND-01
Evidence baseline: AWSS `main` at `5cadbaa`; AWBMS `main` at `31457d01ec922442cafe1fe5ba07e9eb9fd20073` (committed 2026-12-09T21:43:09Z, observed as remote HEAD on 2026-12-10); AWBMS issue `ahliweb/awbms#124` read on 2026-12-10; public AWSES guide v0.2.1 and mapping page `awses-pemetaan.md` v0.1.0 at `ahliweb/cac` `622d3158a1cf179149f883d96d9b3c14032dbdc7`, `ahliweb/cac#304` with its owner-decision comment, and `ahliweb/cac#302` and `#311` (all live reads, 2026-12-10); frontend repositories not re-read for this document.

IDs introduced here: `ADP-01…10` (AWSES practices reviewed), `PRG-01…20` (programme pull requests by step, #13…#41), `GST-01…05` (gate and readiness status rows), `HNDX-01…08` (handoff rules), `OD-HND-01…06` (open owner decisions), `FUP-01…11` (follow-ups), `BLK-HND-01…07` (blockers). Existing namespaces are cited and never redefined (including `HND-I02-00…12` of the I02 review): `DEC-`, `BLK-ADM-`, `BLK-OPS-`, `BLK-QB-`, `BLK-QB-G9-`, `BLK-I02-`, `BLK-I02-G9-`, `HND-QB-`, `HND-I02-`, `INC-QB-`.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** Issue #12 asks for two things: a review of how the AhliWeb Software Engineering Standard (AWSES) was applied in this programme, and a plan for handing implementation over to the owning repositories. This document does both and, because no Gate 9 has passed, keeps the second part strictly conditional: it is a plan, not a handoff.

**Scope.** Section 2 reviews the adoption of AWSES in AWSS. Section 3 states the gate and readiness status that decides whether anything may be handed off. Section 4 gives the conditional handoff plan for the two slices that exist (pilot I02 and the question-bank slice `SLC-QB-P0`). Section 5 lists open owner decisions, follow-ups and blockers. Section 6 answers the acceptance criteria of issue #12.

**Non-goals.** No issue is created and no pull request is requested by this document. It adopts no manifest and no validator, adds no CI enforcement, changes no ADR and no decision, passes or fails no gate, and contains no product code, deployment, personal data or private guidance.

**Relationships.** Upstream: the [engineering roadmap](ENGINEERING-ROADMAP.md) (the 18-step flow and the statement that this roadmap does not authorise formal adoption), the [decision register](DECISIONS.md), [ADR-0001](ADR-0001-RUST-BACKEND.md), [ADR-0002](ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), [ADR-0003](ADR-0003-SINGLE-GUARDIAN-IDENTITY.md), the [admission and frontend compatibility analysis](admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md), the [operational readiness plan](readiness/OPERATIONAL-READINESS-PLAN.md), and the Gate 9 documents of the [AWQS slice](slices/awqs/AWQS-GATE-9-REVIEW.md) and [record](slices/awqs/AWQS-GATE-9-RECORD.md). The [I02 Gate 9 review](slices/i02/I02-GATE-9-REVIEW.md) and [record](slices/i02/I02-GATE-9-RECORD.md) (issue #7, PR #41) are on `main` and are cited here. Downstream: future implementation issues, created only after the conditions of section 4.

```mermaid
flowchart LR
  A["Specification PRs #13..#41 (steps 1-9, none passed)"] --> B{"Gate 9 per slice"}
  B -->|"not passed / PENDING"| C["Rework steps, planning only (this document)"]
  B -->|"passed, owner decision recorded"| D["Atomic issues in owner repositories"]
  E["AWBMS v1 Gate 9 (awbms#124) + admission"] --> D
  D --> F["Frontend vs mock, AWBMS Rust domain, integration and security E2E"]
```

The diagram shows that issue creation needs both a passed slice Gate 9 and the AWBMS prerequisites; today neither is true.

## 2. AWSES adoption review

### 2.1 What AWSES is, and what the public sources say about its status

The public guide describes AWSES as a learning framework whose process map has 18 steps ("Peta proses 18 langkah"). Its own header says it is a draft public enrichment material not yet reviewed as a module or syllabus of a programme, and that it is not a national or international standard, certification or compliance statement (`VERIFIED`: guide v0.2.1 at the pinned commit, header lines and section 1, read 2026-12-10). Section 6 of the guide shows a machine-readable evidence note as an illustration that needs no special tool ("ilustratif"). The guide, as read, contains no manifest schema and no validator.

The guide's mapping page for programmes and modules (`awses-pemetaan.md`, v0.1.0 DRAFT, `VERIFIED` read 2026-12-10) says it is a proposal, "not an owner decision", and it keeps syllabi and approved modules untouched. Its section 9 lists owner decisions D1 to D4 about the scope of integration into learning programmes. The owner's answers are recorded in `ahliweb/cac#304` (closed; comment of 2026-11-29, live read, not at the pinned commit): D1 first round for the university and adult coding programmes only, D2 links only from programme READMEs and the map, D3 supplementary sheets as drafts under `docs/programs/awses-lembar/<program>/` (the mapping page leaves the corpus `data/` and `content/` untouched), D4 no syllabus change; the sheets stay drafts until the owner approves them, which that decision does not cover. By the comment only PR-1 to PR-3 of the mapping plan were opened (`cac#314`, `#315`, `#316`, all closed). The publication of the guide itself was requested by the programme owner in `cac#302` (closed) as a public, generic, educational presentation, marked draft and supplementary, with no accreditation claim; `cac#302` and `cac#311` (closed) record no decision on a manifest, validator, CI enforcement or software-project use. The guide remains draft and unreviewed as module or syllabus content, and the decision approves no sheet and no module. These decisions concern the educational use of the guide. Neither the mapping page nor the comment mentions a manifest, a validator, CI enforcement or use of AWSES as a software-project standard.

| ID | Question | Finding | Status |
| --- | --- | --- | --- |
| ADP-01 | Is there an authorised decision to distribute or adopt AWSES as a programme standard, with a manifest and validator? | A decision exists only for educational integration (`cac#304`, 2026-11-29, see above). None found on manifest, validator, CI or software-project adoption; the AWSS roadmap says formal adoption "is not authorized by this document" (it neither adopts nor refuses) | `VERIFIED` (educational); `PENDING` (owner) for manifest or validator; `UNVERIFIED` for non-public sources |
| ADP-02 | Does AWSS adopt a manifest or validator? | No. AWSS uses manual trace and the approved neutral templates (roadmap, "Agent instructions") | Not adopted, by design |
| ADP-03 | Does AWSS enforce AWSES in CI? | No. See section 2.4 | Not adopted; issue condition "validator adoption not accepted, then no CI enforcement" holds |

### 2.2 How the programme applied the 18 steps

Every row below is a merged documentation pull request on `main`. All are candidates; none is a decision about a gate.

| ID | PR | Subject | AWSES step(s) covered | Result |
| --- | --- | --- | --- | --- |
| PRG-01 | #13 | Blueprint, roadmap, ADR-0001, foundation (issue #1) | 1 | Blueprint and roadmap done as candidate |
| PRG-02 | #15 | AWQS question bank standard and evidence baseline | 1 | Baseline for the AWQS slice |
| PRG-03 | #22 | I02 discovery PRD and threat/privacy analysis (#3) | 2, 3 | Candidate; no user research run |
| PRG-04 | #24 | School-domain placement ADR-0002 and compatibility analysis (#2) | 1 (admission) | Placement decided (`DEC-006`); admission `PENDING` |
| PRG-05 | #25 | Academic and master-data readiness map (#8) | 1, 2 (readiness) | Map only |
| PRG-06 | #26 | School services and integration readiness map (#9) | 1, 2 (readiness) | Map only |
| PRG-07 | #27 | Pondok, mosque, health and AI readiness map (#10) | 1, 2 (readiness) | Map only |
| PRG-08 | #28 | Operational readiness plan (#11) | 13–18 (planning) | Plan; all verification `NOT_RUN` |
| PRG-09 | #29 | Decisions `DEC-008…012`, ADR-0003 | 1 | Owner decisions transcribed |
| PRG-10 | #23 | AWQS discovery PRD and UX/UXT plan (#16) | 2, 4 | Candidate; usability `NOT_RUN` |
| PRG-11 | #30 | I02 UI/UX prototype and usability-test plan (#4) | 4 | Prototype described; no test run |
| PRG-12 | #31 | I02 step-4 findings returned to PRD and threat analysis (#3) | 2, 3 (loop back) | Rework loop applied |
| PRG-13 | #32 | AWBMS ADR-0022 disposition recorded (#2) | 1 (admission) | Candidate admission path recorded |
| PRG-14 | #33 | AWQS canonical data, lifecycle, scoring, access, schema candidate (#17) | 5, 6, 7 | Candidate; fixture check run |
| PRG-15 | #34 | I02 data, access and algorithms (#5) | 5, 6, 7 | Candidate |
| PRG-16 | #35 | AWQS psychometrics and governed AI (#20) | 7 | Candidate; AI rules limited by `INC-QB-02` |
| PRG-17 | #36 | I02 step-5 findings returned to PRD and threat analysis (#3) | 2, 3 (loop back) | Rework loop applied |
| PRG-18 | #37 | AWQS format adapters with fixtures (#18) | 7, 8 | Candidate; fixtures only |
| PRG-19 | #38 | AWQS CBT delivery contracts and candidate OpenAPI (#19) | 8 | Candidate; no mock generated |
| PRG-20 | #39, #40, #41 | AWQS Gate 9 review and record (#21); I02 contract candidate and mock plan (#6); I02 Gate 9 review and record (#7) | 9; 8; 9 | AWQS and I02 checklists not passed; I02 mock `NOT_RUN` |

Steps 10 to 12 were not started because no Gate 9 passed (issue creation, implementation, review and CI). Steps 13 to 18 exist only as plan items in `PRG-08`. The steps that need a real human activity, namely user research, usability testing, process-owner validation and legal or retention approval, are recorded `NOT_RUN` or `PENDING` under `DEC-003`; no agent substituted for them.

### 2.3 AWSES practices used, and their limits

| ID | Practice | How it was applied | Evidence | Limit |
| --- | --- | --- | --- | --- |
| ADP-04 | Stable trace identifiers | Namespaced IDs (`REQ-`, `TST-`, `BLK-`, `PERM-` and so on), never renumbered | All documents; roadmap | Trace gaps remain: `BLK-QB-G9-07`, `G9-QB-09` |
| ADP-05 | `NOT_RUN` discipline | Tests, usability sessions, mocks, restore drills and load tests are recorded `NOT_RUN`; no result is claimed | I02 contract doc section 14; operational plan section 11; AWQS record | Discipline of the authors; not machine-checked |
| ADP-06 | Independent review before merge | An independent agent review precedes each merge (`DEC-002`) | Pull request threads | The examiner shares the orchestrating process with the authors; no human examiner (`BLK-QB-G9-13`) |
| ADP-07 | Gate records | The AWQS Gate 9 review and record state checklist results; the owner decided No-Go for both (`DEC-013`) | AWQS review and record | Two slices (AWQS, I02), both not passed |
| ADP-08 | Loop-back of findings | Step 4 and step 5 findings were returned to the I02 PRD and threat analysis | `PRG-12`, `PRG-17` | Not repeated for AWQS (`INC-QB-03`) |
| ADP-09 | Tailoring with reasons | Conditional artefacts marked `N/A (reason)` | AWQS record, applicability matrix | Template checklist validation not evidenced (`G9-QB-08`) |
| ADP-10 | Neutral templates | Document header, blocker register, acceptance table and "does not claim" section are used uniformly. The gate record uses a bilingual form (Indonesian field names with an English gloss) | AWQS record | No template file is stored in AWSS; whether this form matches an approved AWBMS or AWSES template is `UNVERIFIED` (`FUP-08`) |

### 2.4 What is not adopted

| Item | Status | Reason |
| --- | --- | --- |
| Machine-readable manifest of slices, requirements and tests | Not adopted | No owner decision; roadmap says a manifest proposal is not proof |
| Validator for the manifest | Not adopted | Same; committing a check script does not adopt a validator (the I02 contract document says this explicitly) |
| CI enforcement of AWSES rules in AWSS | Not adopted | AWSS has no accepted validator; the only automation is a documentation check run by the orchestrator |
| Reading the 18 steps as a mandate | Not adopted | The guide presents the 18 steps as a learning map and disclaims being a standard, certification or compliance statement; the roadmap uses it as a lifecycle and trace discipline |
| Claims of conformance or certification | Not made | Guide and roadmap disclaim them |

Specification check scripts that exist in the repository (the AWQS delivery contract check, the AWQS schema fixture check and the I02 circulation contract check) are checks of this repository's own documents. They are not product tests, not an adopted validator, and are not wired to any required CI check by this document.

If the owner later wants a manifest and validator, the options are in `OD-HND-01`.

## 3. Handoff readiness: Gate 9 and platform status

Handoff has three independent prerequisites: the school slice Gate 9, the AWBMS platform Gate 9 plus admission of the module, and the frontend consumer prerequisites. The roadmap states that no product code or implementation issue is allowed before the applicable Gate 9.

| ID | Prerequisite | Status on 2026-12-10 | Evidence |
| --- | --- | --- | --- |
| GST-01 | Pilot I02 slice `SLC-I02-P0` Gate 9 (issue #7) | Per the I02 Gate 9 review (#7): checklist `tidak lolos` (not passed): 3 passed, 1 not applicable, 11 failed; owner decision No-Go (2026-12-10, `DEC-013`) | I02 Gate 9 review and record; `BLK-I02-G9-01…12` and the blocker registers it cites |
| GST-02 | AWQS slice `SLC-QB-P0` Gate 9 (issue #21) | Checklist result `tidak lolos` (not passed): 1 passed, 1 not applicable, 13 failed; owner decision No-Go (2026-12-10, `DEC-013`) | AWQS record and review; `BLK-QB-G9-01…13` |
| GST-03 | AWBMS platform v1 Gate 9 | `ahliweb/awbms#124` was OPEN on 2026-12-10 (last update 2026-12-09T13:21:15Z); no decision recorded | `gh issue view` on 2026-12-10; `BLK-ADM-03`; `BLK-QB-G9-11` |
| GST-04 | AWBMS admission of school modules | Candidate path only: opened after the `#124` decision, through a post-v1 PRD delta and an AWBMS ADR; no wave promised; nothing admitted | AWBMS ADR-0022 decisions 1 to 3 at `31457d0`; `BLK-ADM-02`; `DEC-006` |
| GST-05 | Operational readiness (#11) | Plan merged; owner review and objectives (RTO, RPO per class) not set; all verification `NOT_RUN`; no staging or UAT defined | `BLK-OPS-01…16`; `BLK-OPS-03`, `BLK-OPS-04` |

AWBMS `main` remained at `31457d0` when observed on 2026-12-10. Gate 9 in this repository is the Definition of Ready of the AWBMS ADR-0004 flow; it is distinct from verification gate `VG-09` of the AWBMS gate register, which concerns performance evidence.

**Conclusion.** Because `GST-01` to `GST-04` are not satisfied, only planning is permitted. The issue condition "Given Gate 9 pending, then only planning" is applied: section 4 lists the issues that would be created, not issues that exist.

## 4. Conditional handoff plan (no issue is created now)

### 4.1 Handoff rules

| ID | Rule | Source |
| --- | --- | --- |
| HNDX-01 | No issue in section 4 is created, labelled or scheduled until its trigger (section 4.2) holds and a human with authority has recorded the Gate 9 pass for the slice | Roadmap; `DEC-003` |
| HNDX-02 | Each future issue names its evidence IDs (the requirement, test, contract operation, blocker and gate record it depends on), its owner role, one branch and one pull request (sizes S or M) | Issue #12 acceptance criteria |
| HNDX-03 | Roadmap step 11 names the order frontend against the mock, then AWBMS Rust domain, then integration and security end-to-end work, per slice; the dependencies in the reviews' HND tables decide what may run in parallel and take precedence for sequencing | Roadmap; HND tables |
| HNDX-04 | AWBMS is the sole business backend; the AWCMS family supplies frontends only; no dual write, no direct database access from a client, no automatic fallback backend, no AWCMS runtime dependency | `DEC-001`; ADR-0001 |
| HNDX-05 | Backend issues are filed in `ahliweb/awbms` and follow its own current ADRs and checks; AWSS does not write module code or module paths on AWBMS's behalf | `DEC-006`; AWBMS ADR-0022 |
| HNDX-06 | Required checks are the owning repository's full set: for AWBMS the Rust, documentation, changeset, contract and PostgreSQL checks as AWBMS defines them (categories from the AWSS roadmap; AWBMS CI not read: `BLK-HND-07`); for a frontend its own checks and mirror policy. Bun-only is not backend proof | Roadmap, "Agent instructions" |
| HNDX-07 | If AWBMS is blocked (no admission, no capacity, contract not accepted), the issue is escalated to the AWBMS maintainers and the repository owner and stays blocked. It is never bypassed with a second backend or a temporary store | Issue #12 text; ADR-0001 |
| HNDX-08 | No validator or manifest is a precondition of any issue and none is added to CI by a handoff issue | Section 2.4 |

### 4.2 Triggers common to all issues

1. The slice Gate 9 record is "passed" and the decision-maker (repository owner, or the role named in the record) is on record.
2. AWBMS v1 Gate 9 is decided in `ahliweb/awbms#124`, and the AWBMS admission record (post-v1 PRD delta and ADR) names the school module (`BLK-ADM-02`, `BLK-ADM-03`).
3. For every frontend issue, the host of the screen is decided and a consumer ADR in that frontend names AWBMS as backend (`BLK-ADM-12`, `BLK-ADM-13`).
4. Usability results exist for the screens concerned (`BLK-I02-UX-03`, `BLK-QB-G9-02`).

### 4.3 Slice AWQS (`SLC-QB-P0`): follow the review's plan

The AWQS review already contains the conditional plan `HND-QB-00…11` and its dependencies; it is not repeated here. Only the consolidated mapping to owner repositories is stated.

| Group | Review steps | Owner repository | Held back by |
| --- | --- | --- | --- |
| Specification rework | `HND-QB-00`, `HND-QB-11` | `ahliweb/awss` | Missing step 8 contract for authoring, import, review and publication (`BLK-QB-G9-01`, `INC-QB-01`) |
| Frontend against mock | `HND-QB-06`, `HND-QB-09` | The frontend repository decided by `BLK-QB-011`; staff screens also depend on `BLK-ADM-13` | Host undecided; usability not run; practice screen undesigned |
| AWBMS Rust domain | `HND-QB-01…05`, `07`, `08` | `ahliweb/awbms` | `#124`, admission, learner identity (`BLK-QB-DM-04`) |
| Integration and security E2E | `HND-QB-10` | `ahliweb/awbms` and the frontend repository | All of the above |

### 4.4 Slice I02 (`SLC-I02-P0`, desk lend and return): follow the review's plan

The I02 Gate 9 review contains the conditional plan `HND-I02-00…12` with triggers and evidence; it is authoritative and is not repeated here. Only the mapping to owner repositories and the frontend consequences are stated.

| Group | Review steps | Owner repository | Held back by |
| --- | --- | --- | --- |
| Specification rework | `HND-I02-00`, `HND-I02-12` | `ahliweb/awss` | Open items of the review's section 12 (`BLK-I02-G9-02…11`) |
| AWBMS Rust domain | `HND-I02-01…05` | `ahliweb/awbms` | `#124`, admission, retention periods, locking decision |
| Mock and staff screens against the mock | `HND-I02-06`, `HND-I02-07` | Mock home by `OQ-I02-API-06`; frontend by `BLK-I02-UX-01` | Host undecided (`BLK-ADM-13`); usability sessions not run |
| Integration and security E2E | `HND-I02-08` | `ahliweb/awbms` and the frontend repository | All of the above |
| Later increments P1 to P3 (exceptions, public availability, supervision) | `HND-I02-09…11` | `ahliweb/awbms` and frontends | P0 accepted first; public availability page needs the Astro consumer ADR (`BLK-ADM-12`, `BLK-I02-API-05`) |

Lynx has no role in this slice (`BLK-ADM-08`; `BLK-I02-API-06`); no Lynx issue is planned for it.

### 4.5 Frontend verdicts that bind the plan

The admission document gives these verdicts, which a future frontend issue must respect and which this document does not change.

| Frontend | Verdict (admission document) | Consequence for the plan |
| --- | --- | --- |
| `awcms-astro` public site | Compatible for frozen content paths only, by contract design, `NOT_RUN`; `requires decision` for authenticated or school flows | Public pages only after the Astro consumer ADR; authenticated flows wait for a decision |
| `awcms-lynx` | `requires decision` (native session model and backend profile) | No Lynx issue until `BLK-ADM-08` is resolved |
| Admin-UI patterns from `awcms` | `requires decision` (extraction or reuse path, ownership of staff screens, `BLK-ADM-13`) | No staff screen issue until the host is decided |
| `awcms-one` | `not verified` as a UI reference; not a runtime consumer | Reference only; no issue |

## 5. Open owner decisions, follow-ups and blockers

### 5.1 Open owner decisions

| ID | Question | Options (first is recommended) | Consequence |
| --- | --- | --- | --- |
| OD-HND-01 | Adopt a manifest and validator for AWSES evidence? | 1. Not now: keep manual trace and revisit after the first Gate 9 pass. 2. Adopt a small manifest and validator for AWSS documents, advisory only. 3. Adopt with CI enforcement | Option 1 matches the roadmap and this review. Option 3 needs an accepted validator and an owner decision recorded as a `DEC-` row |
| OD-HND-02 | DECIDED (`DEC-016`, 2026-12-10: "Pemeriksa manusia (Disarankan)"; option 1). Who decides the Gate 9 outcome and who acts as human examiner? | 1. Repository owner decides after a human examiner reads the review. 2. Owner accepts a separate-agent review as the examination. 3. Delegate to named process owners per slice | Option 1 closes `BLK-QB-G9-13`; option 2 must be recorded as a decision |
| OD-HND-03 | Which frontend hosts the staff screens (AWQS and I02)? | 1. Extract or reuse the AWCMS admin patterns into an AWSS-owned admin surface bound to AWBMS (admission E.3); recommended, with the AWCMS maintainers. 2. Host in the AWCMS admin shell (E.3: outside the owner direction). 3. Host in an Astro authenticated surface (E.1: BFF not built) | Unblocks `HND-I02-06` and `HND-QB-06` (`BLK-ADM-13`, `BLK-QB-011`) |
| OD-HND-04 | Which slice goes first after AWBMS v1 Gate 9? | 1. I02 (carries the prior No-Go; fits only if the owner keeps the roadmap's pilot choice). 2. AWQS `SLC-QB-P0` (consistent with `DEC-009`, practice first). 3. Neither until the AWBMS delta names an order. Recommendation: option 3, because the AWBMS maintainers decide capacity | AWBMS maintainers decide capacity; AWSS only recommends |
| OD-HND-05 | ANSWERED by issue #44 (`DEC-014`, 2026-12-10). Who names the contract owner for the missing AWQS step 8 operations? | 1. Repository owner names a successor of issues #18 and #19. 2. AWBMS maintainers co-author | Needed for `BLK-QB-G9-01`, `BLK-QB-G9-05` |
| OD-HND-06 | Is there a decision about AWSES as a software-project standard, beyond the educational decision of `cac#304`? | 1. Owner confirms in issue #12 whether one exists and where. 2. Treat adoption as not authorised (current reading) | Resolves `ADP-01` |

### 5.2 Follow-ups (from the Gate 9 reviews and this document's reading)

| ID | Follow-up | Source | Owner role |
| --- | --- | --- | --- |
| FUP-01 | Withdrawn: done in v0.1.0 (section 4.4 and `GST-01` aligned to the I02 Gate 9 review) | Section 3 | Author of this document |
| FUP-02 | Write the AWQS step 8 contract for authoring, import, review, approval, publication and practice-set discovery; both source documents defer it to each other | `INC-QB-01`; `BLK-QB-G9-01` | Contract owner (`OD-HND-05`) |
| FUP-03 | Add AsyncAPI for the slice events | `BLK-QB-G9-05` | Contract owner |
| FUP-04 | Refresh the AWBMS pin in AWQS documents (`main` is now `31457d0`) | `INC-QB-04`; `BLK-QB-G9-07` | Authors with orchestrator |
| FUP-05 | Resolve the practice screen mismatch (timer-less practice versus exam screen `UI-QB-006`) | `INC-QB-05` | UX owner |
| FUP-06 | Add parent columns to `TST` rows and capability parents to `REQ` rows | `G9-QB-09`; `INC-QB-08` | Authors |
| FUP-07 | Re-align `BLK-ADM-` identifiers cited in the operational plan: done in pull request #42 and the `BLK-OPS-16` row (re-checked 2026-12-10) | `BLK-OPS-16` | Authors |
| FUP-08 | Confirm whether the bilingual gate-record form matches an approved neutral template | `ADP-10` | Process owner |
| FUP-09 | Withdrawn: done in v0.1.0 (mapping page read; it states no rule on manifests or validators, section 2.1) | `ADP-01`, `OD-HND-06` | Author of this document |
| FUP-10 | Issue #18 is closed while its acceptance table still lists the review as pending | `INC-QB-07` | Orchestrator |
| FUP-11 | Consistency PR for other documents: the roadmap range `DEC-001…007` and the operational readiness plan's AWBMS pin note | Reading on 2026-12-10 | Done in pull request #42 (main `5cadbaa`) |

### 5.3 Consolidated blocker view

The blockers below are the ones that prevent handoff. Detail and owners stay in the cited registers; nothing is copied.

| Programme concern | Registers to read | Status |
| --- | --- | --- |
| AWBMS platform and admission | `BLK-ADM-02`, `03`, `07`, `14` (AWBMS ADR-0022 dispositions in the admission document) | `BLOCKED`: `#124` open; admission candidate only |
| Capabilities absent from AWBMS v1 (workflow, reporting, notifications beyond email, inventory, HR, payments, AI, workload) | `BLK-FND-01`; `BLK-ADM-04…06`, `11`, `15…18` | `BLOCKED`: candidates for later admission, no wave |
| Frontend consumers | `BLK-ADM-08`, `12`, `13` | `BLOCKED`: no consumer ADR, host and native session model undecided |
| Privacy, legal and security reviewers | `BLK-ADM-16`; `BLK-I02-09…12`; `BLK-QB-G9-04`, `09` | `PENDING`: no reviewer named |
| Real human activities | `BLK-I02-UX-03`, `04`; `BLK-QB-G9-02`, `06`; `BLK-OPS-12` | `NOT_RUN` (`DEC-003`) |
| Operations | `BLK-OPS-01…16` | `PENDING` (`BLK-OPS-09` resolved by `DEC-010`) |
| AWQS specification gaps | `BLK-QB-G9-01…13` | Gate 9 not passed |
| I02 specification gaps | `BLK-I02-G9-01…12`; `BLK-I02-API-01…13`, `BLK-I02-DM-01…10` | Gate 9 not passed |
| Licence | `BLK-ADM-19` | Open, owner |

Blockers introduced by this document:

| ID | Description | Evidence | Owner role | What unblocks it | Affected issues |
| --- | --- | --- | --- | --- | --- |
| BLK-HND-01 | No decision found on AWSES as a software-project standard; manifest and validator adoption not accepted (only the educational decision of `cac#304` exists) | Section 2.1; roadmap | Owner of the AWSES guide; repository owner | `OD-HND-01` and `OD-HND-06` answered | #12 |
| BLK-HND-02 | No slice Gate 9 passed, so no handoff issue may be created | `GST-01`, `GST-02` | Repository owner | A passed gate record per slice with the decision-maker named | #7, #21, #12 |
| BLK-HND-03 | AWBMS v1 Gate 9 undecided and no school module admitted | `GST-03`, `GST-04` | AWBMS maintainers; AWBMS repository owner | Decision in `#124`, then PRD delta and ADR | #12 and all future issues |
| BLK-HND-04 | No human examiner or human decision-maker has reviewed any Gate 9 | `BLK-QB-G9-13`; `BLK-I02-G9-12`; `ADP-06` | Repository owner | `OD-HND-02` | #7, #21, #12 |
| BLK-HND-05 | Frontend hosts and consumer ADRs absent | `BLK-ADM-12`, `13` | Frontend maintainers; repository owner | `OD-HND-03`, consumer ADRs | Frontend handoff steps |
| BLK-HND-06 | No independent review of this document yet | This document | Independent reviewer | Review record | #12 |
| BLK-HND-07 | Required AWBMS check names not read from AWBMS for this document | `HNDX-06` | Author of this document | Read AWBMS contributing and CI documents at the handoff date and cite them | Future AWBMS issues |

## 6. Acceptance criteria of issue #12

| Clause | Satisfied how, with what evidence | Status |
| --- | --- | --- |
| Given Gate 9 pending, then only planning | Section 3 shows `GST-01…05` not satisfied; section 4 creates no issue (`HNDX-01`) | Satisfied in text; review `PENDING` (`BLK-HND-06`) |
| Given validator adoption not accepted, then no CI enforcement | Sections 2.1 and 2.4: no manifest, validator or CI enforcement; `HNDX-08` | Satisfied in text |
| Given gate pass, then new issues point to evidence and owner | `HNDX-02`; tables 4.3 and 4.4 name evidence IDs and owner role per issue | Satisfied as a plan; no gate has passed |
| Scope: check status of the authorised distribution decision | Section 2.1, `ADP-01`: educational integration decided (`cac#304`); no decision on manifest, validator or software-project adoption | Satisfied for what public sources say; owner answer for the rest (`OD-HND-06`) |
| Scope: use the approved flow | Sections 2.2 and 2.3 | Satisfied in text |
| Scope: review neutral templates | `ADP-10`; `FUP-08` | Partly satisfied; no approved template found to compare |
| Scope: after I02 Gate 9 create frontend/mock, backend, E2E issues per owner, atomic PRs | Section 4.4 (conditional, following the I02 review's `HND-I02-00…12`); none created | Planned; trigger not met |
| Scope: do not copy private guidance | No private source read or cited; only public sources | Satisfied |
| Architecture addition: AWBMS sole backend, AWCMS frontends only, no dual write, direct database or legacy runtime dependency; missing prerequisites explicit | `HNDX-04`, `HNDX-07`; sections 3 and 5.3 | Satisfied in text |
| Steps: read existing ADR and owner repository HEAD; check existing issues; trace; review with process owner and security; report blockers; atomic PR | AWBMS HEAD `31457d0` and `#124` read; trace in section 2.2; blockers in 5.3; review with process owner and security | Review with process owner and security `PENDING` (`BLK-HND-04`, `BLK-HND-06`) |
| Dependency #7 and #11 done or blocker validly disposed | #11 plan merged, review pending; #7 review and record merged (PR #41), result not passed, owner decision No-Go (`DEC-013`) | Disposed as a candidate under `DEC-003`; the gate is repeated later with a new record |
| Definition of Done: no claim of unperformed test or approval; no private data | Section 7 | Satisfied in text; independent review `PENDING` |

## 7. What this document does not claim

- It does not claim that any gate, review, test or user activity has passed or been executed, and it records no decision that is not in the decision register.
- It does not authorise implementation, issue creation, deployment, admission of any module into AWBMS, or any change to an ADR.
- It does not adopt a manifest, a validator or CI enforcement, and it does not claim that AWSES is a standard, a certification or a compliance regime.
- It states about AWSES distribution only what the public sources named in section 2.1 say.
- It does not state the required check names of AWBMS or of any frontend; it states only that the owning repository's full set applies (`BLK-HND-07`).
- The I02 and AWQS handoff plans are those of their Gate 9 reviews, cited and not changed.
- No licence is selected or implied.

## Changelog

- v0.2.1 (2026-12-10): owner decisions recorded: `OD-HND-02` decided (`DEC-016`), `OD-HND-05` answered by issue #44 (`DEC-014`), `GST-01` and `GST-02` show the owner decision No-Go (`DEC-013`); no other change.
- v0.2.0 (2026-12-10): independent review fixes F12-01…F12-12 (roadmap quote scope, cac#302 and #311 read, D3 wording, owner-decision options, I02 blocker range, FUP withdrawals, HNDX-03 precedence, quote marks removed); baseline main `5cadbaa`; `FUP-07` and `FUP-11` marked done.
- v0.1.0 (2026-12-10): initial AWSES adoption review and conditional handoff plan for issue #12 (Document Changeset `HND-01`): `ADP-01…10`, `PRG-01…20`, `GST-01…05`, `HNDX-01…08`, `OD-HND-01…06`, `FUP-01…11`, `BLK-HND-01…07`.
