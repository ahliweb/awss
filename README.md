# AWSS — AhliWeb Smart School

Multi-school digital ecosystem specification and coordination for educational institutions. **Draft, no runtime or production readiness.**

- [Rust-first architecture decision](docs/ADR-0001-RUST-BACKEND.md): selected backend, frontend candidates, compatibility and blockers.
- [Master Blueprint](docs/MASTER-BLUEPRINT.md): 21 business groups / 94 capability IDs, architecture, reuse, risks and phases.
- [Reference validation](docs/REFERENCE-VALIDATION.md): verified source metadata, limitations and conflict dispositions.
- [Decision register](docs/DECISIONS.md): owner decisions DEC-001…DEC-016 with date, record and consequence.
- [ADR-0003 One guardian identity across schools](docs/ADR-0003-SINGLE-GUARDIAN-IDENTITY.md): owner decision 2026-12-10 (DEC-012): one federated login per guardian, one principal per school tenant; AWBMS realization pending (`OQ-01` requested in awbms#136 request 4; not addressed by AWBMS ADR-0022) (#8).
- [ADR-0002 School-domain placement](docs/ADR-0002-SCHOOL-DOMAIN-ADMISSION.md): owner decision 2026-12-10 (`ADM-OPT-1`, DEC-006): candidate internal AWBMS modules after AWBMS v1 Gate 9; AWBMS ADR-0022 (2026-12-10) accepted the candidate path; actual admission pending AWBMS v1 Gate 9 and a post-v1 PRD delta; not an implementation authorisation (#2).
- [AWBMS admission and frontend compatibility](docs/admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md): evidence at the AWBMS pin, foundation mapping, frontend verdicts and the blocker register `BLK-ADM-nn` (v0.2.2, #2); [upstream issue text](docs/admission/UPSTREAM-ISSUE-DRAFT.md) for `ahliweb/awbms`.
- [Engineering roadmap](docs/ENGINEERING-ROADMAP.md): AWSES lifecycle, gate evidence, pilot and issue dependency graph.
- [AWQS question bank standard](docs/AWQS-QUESTION-BANK-STANDARD.md): candidate canonical question-bank and CBT standard for B06/C03 (v0.2.1, #14); not an implementation authorization.
- [Pilot I02 discovery and PRD](docs/slices/i02/I02-DISCOVERY-PRD.md) and [threat model and privacy analysis](docs/slices/i02/I02-THREAT-PRIVACY.md): candidate library circulation slice, steps 2–3 (#3); research, process-owner validation and approvals PENDING.
- [Academic and master-data readiness](docs/readiness/ACADEMIC-MASTER-DATA-READINESS.md): groups A, B, D mapped to owners, sensitivity, AWBMS dependencies, slices and blockers (#8); candidate, process-owner review PENDING.
- [AWQS discovery PRD](docs/slices/awqs/AWQS-DISCOVERY-PRD.md) and [UX prototype and usability-test plan](docs/slices/awqs/AWQS-UX-PROTOTYPE-UXT-PLAN.md): candidate B06/C03 discovery, SOPs, process models, wireframes and UXT plan (#16); UXT NOT_RUN, freeze held.
- [School services and integration readiness](docs/readiness/SCHOOL-SERVICES-INTEGRATION-READINESS.md): groups C, E, F, G, H, K, L, Q, R, S, T mapped to owners, mandates, AWBMS dependencies, payment and reconciliation model, slices and blockers (#9); candidate, process-owner and security review PENDING.
- [Pondok, mosque, health and AI readiness](docs/readiness/PONDOK-HEALTH-AI-READINESS.md): groups I, J, M, N, O, P, U mapped to owners, legal mandates, AWBMS dependencies, slices and blockers (#10); candidate, process-owner and security review PENDING.
- [Operational readiness plan](docs/readiness/OPERATIONAL-READINESS-PLAN.md): BIA, recovery and capacity hypotheses vs AWBMS, online-first and offline rules, backup and restore drills, observability, Gate 9 vs Gate 15 evidence, exit and TCO structure (#11); all NOT_RUN.
- [Pilot I02 UI/UX prototype and usability-test plan](docs/slices/i02/I02-UX-PROTOTYPE-UXT.md): candidate screens and test plan, step 4 (#4); all usability results NOT_RUN, design freeze held.
- [AWQS canonical data, lifecycle, scoring and access design](docs/slices/awqs/AWQS-CANONICAL-DATA-ACCESS-DESIGN.md) with the [item-version JSON Schema candidate and fixtures](docs/slices/awqs/schema/README.md) (#17); candidate, not frozen; fixture check executed, runtime NOT_RUN.
- [Pilot I02 data, access and algorithms](docs/slices/i02/I02-DATA-ACCESS-ALGORITHMS.md): candidate ERD and dictionary, permissions and RLS, state machines and concurrency design for one active loan per copy, steps 5–7 (#5); not frozen, tests NOT_RUN.
- [AWQS psychometrics and governed AI](docs/slices/awqs/AWQS-PSYCHOMETRICS-AI-GOVERNANCE.md): candidate CTT metrics with exact denominators, suppression and reviewer workflow, AI draft-only governance, IRT/DIF/CAT and rich interactions deferred (#20); calculation check executed, thresholds unset.
- [AWQS format adapters](docs/slices/awqs/AWQS-FORMAT-ADAPTERS.md) with [format fixtures](docs/slices/awqs/fixtures/aiken/EXPECTED.md): Aiken strict/compat grammar, XLSX/CSV template v1, JSON, GIFT/Moodle XML/QTI 3 subsets, diagnostics, loss and refusal rules, hostile-input rules (#18); importers NOT_RUN.
- [AWQS CBT delivery contracts](docs/slices/awqs/AWQS-CBT-DELIVERY-CONTRACTS.md) with the [candidate delivery OpenAPI](docs/slices/awqs/contracts/awqs-delivery.openapi.yaml): practice-first attempt lifecycle, authoritative timer, autosave, one receipt per attempt, threat and privacy input, offline ADR candidate, workload hypotheses (#19); mock NOT_RUN.
- [AWQS Gate 9 review](docs/slices/awqs/AWQS-GATE-9-REVIEW.md) and [gate record](docs/slices/awqs/AWQS-GATE-9-RECORD.md) for slice SLC-QB-P0 (#21): checklist result not passed (1 lolos, 1 N/A, 13 gagal); owner decision PENDING.
- [Pilot I02 contract and mock plan](docs/slices/i02/I02-CONTRACT-MOCK.md) with the [candidate circulation OpenAPI](docs/slices/i02/contracts/i02-circulation.openapi.yaml): operations for every screen data need, error mapping onto the AWBMS taxonomy, consumer obligations, step 8 (#6); mock NOT_RUN.
- [Pilot I02 Gate 9 review](docs/slices/i02/I02-GATE-9-REVIEW.md) and [gate record](docs/slices/i02/I02-GATE-9-RECORD.md) for slice SLC-I02-P0 (#7): checklist result not passed (3 lolos, 1 N/A, 11 gagal); owner decision PENDING.
- [AWSES adoption review and conditional handoff](docs/AWSES-ADOPTION-AND-HANDOFF.md): how AWSS applied the lifecycle, Gate 9 status per slice, conditional handoff plan to the owner repositories, open owner decisions and follow-ups (#12); planning only.
- [Agent guide](AGENTS.md) and [Changelog](CHANGELOG.md).

**Owner direction (2026-12-08): Rust-first backend using [AWBMS](https://github.com/ahliweb/awbms) as the sole target system of record; relevant AWCMS frontend templates only.** [Architecture decision](docs/ADR-0001-RUST-BACKEND.md) defines the boundary. AWCMS remains a behavioral/security reference, not AWSS runtime. AWBMS is still in specification; the school-domain placement direction is decided (ADR-0002, DEC-006), while AWBMS has accepted only a candidate path (ADR-0022, 2026-12-10) and actual admission and frontend compatibility remain pending (#2). No fallback Bun business backend. Pilot I02 is a design-readiness assessment (#3–#7); no product code until Gate 9.

Public learning reference: [AWSES in Curriculum as Code](https://github.com/ahliweb/cac/blob/622d3158a1cf179149f883d96d9b3c14032dbdc7/docs/programs/awses.md). No private source documents, personal data, credentials, commercial records, or license claims. License selection is pending owner decision; public visibility alone does not grant reuse rights.

Status: v0.3.1, 2026-12-10, DRAFT pending independent review. Backlog #1–#12 and AWQS #14, #16–#21 (B06/C03, PR #15). All capability statuses are candidate; runtime tests NOT_RUN.

IDs are namespaced: capability IDs `A01`…`U03`, references `REF-nn`, conflicts `CON-nn`.
