# AWQS — AhliWeb Question Standard / AWSS Question Bank

Version: v0.2.1 | 2026-12-10 | Document Changeset: QB-01b
Status: **candidate specification, pending independent review and owner approval**. No implementation, certification, validated instrument, performance or release claim.
Scope: B06 (CBT) and C03 (question bank/practice), with B03 grade release integration. Related: #1, #2, #8 (B06), #9 (C03), #14, PR #15, backlog #16–#21, the merged foundation (PR #13: MASTER-BLUEPRINT, ADR-0001-RUST-BACKEND, ENGINEERING-ROADMAP; its documents remain DRAFT candidates). This proposal does not amend the foundation or upstream ADRs. Abbreviations are defined in the Glossary after section 8.
Evidence baseline: AWSS `main` at e1d05d4; AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (observed 2026-12-09); ahliweb/cac `622d3158a1cf179149f883d96d9b3c14032dbdc7`; Moodle `MOODLE_501_STABLE` source read 2026-12-09.

## 1. Decisions and verification
AWQS is a proposed versioned canonical *logical* schema, not an external standard or a separate product/runtime. Aiken is a convenient input profile; QTI 3 is the external interoperability target (candidate). Keep original import provenance and report every unsupported or lossy mapping; no silent degradation. Export only approved, authorized content.
| Format | Verified capability | AWSS profile / phase (candidate) |
|---|---|---|
| Aiken [R1] | Plain UTF-8 text, single-choice, one key. Cannot express feedback, weights, shuffle flag or category | P0 import and AWSS export (proposed); Moodle differential tests in both directions; no metadata, rich content or multi-key |
| XLSX/CSV [R19, R22] | Generic tabular formats, not question standards. RFC 4180 is Informational (de-facto CSV) | P0 documented versioned template, restricted types; CSV RFC 4180 profile, explicit UTF-8, delimiter and header; XLSX no macros, formulas not executed |
| JSON [R20, R21] | Generic representation (RFC 8259). JSON Schema 2020-12 is an IETF Internet-Draft, not an RFC | P0 AWQS JSON Schema, dialect pinned via `$schema`; separate API and participant projection |
| GIFT [R2] | Text, more types, feedback and weighting | P1 supported subset and escape rules; unsupported types explicitly report |
| Moodle XML [R3] | Moodle-specific import/export; rich text (HTML/Markdown/plain), images and embedded file attachments (base64); audio/video not documented | P1 versioned subset, secure XML, preserve semantics or refuse |
| QTI 3 [R4–R6] | QTI 3.0 core: Final (11 May 2022; implementation guide 3.0.1, Oct 2024). Results Reporting and CAT v1.0: Public Candidate Final, not Final | P1 discovery and basic item profile; P2 richer interactions/packages; name the exact profile (3.0.0 or 3.0.1) before use and validate; no conformance/certification claim without independent evidence |

Aiken is documented in the Moodle 2.1 documentation [R1a], the earliest page cited here (plugin presence since Moodle 2.0 was reported by the independent review and not re-verified); it is not ISO and not an academic quality standard. No guarantee of lossless round trip to Aiken from rich items. The Moodle Aiken documentation page describes only import, but the Moodle source (qformat_aiken, `provide_export()` returns true in `MOODLE_501_STABLE`, read 2026-12-09) also exports: only single-answer multichoice questions with at most 26 options, written with `A) ` labels and with formatting stripped to plain text. Differential tests therefore cover Moodle export to AWSS import and AWSS export to Moodle import; AWSS's own export remains a proposed feature. Candidate: pin one Moodle version for differential tests, recommended 5.1 (`MOODLE_501_STABLE`). QTI 3 core does not itself supply calibrated CAT algorithms or validity evidence, the CAT specification has no certification programme yet, and certification is a 1EdTech member programme. Results Reporting and CAT are not verified final capabilities. GIFT/Moodle XML are not neutral substitutes for QTI. AWQS is independent design; no third-party source code copying; review terms, dependency SPDX/license and content rights before adoption.

## 2. Aiken authoring and validation (REQ-QB-AIK candidates)
Moodle documented rules [R1]: single-line question; each option is an uppercase letter followed by `.` or `)` and a space; `ANSWER: ` followed by an uppercase letter immediately after the options; UTF-8 text. AWSS local additions (not Moodle): exactly one key per item and a blank-line separator between items on export. Example:
```text
Berapakah hasil 12 dikalikan 5?
A. 50
B. 55
C. 60
D. 65
ANSWER: C

Manakah bilangan prima?
A) 9
B) 11
C) 15
D) 21
ANSWER: B
```
AWSS strict profile (additional local policy, not Moodle specification): 2–26 options (Moodle: at least 2 on import, at most 26 on export) plus the additional local rules that follow, with sequential options A..Z, nonempty stem/options, no duplicate labels or normalized options, reject absent/unknown/multiple keys, multiline stems, invalid UTF-8 and trailing unrecognized content. UTF-8 BOM and CRLF normalize explicitly with diagnostics; NFC for comparison, preserve original content; never silently correct key or content. Tolerant mode only if documented and tested; distinguish recoverable formatting from semantic errors. Blank line is recommended canonical separator; parser should recognize ANSWER terminator and handle missing blank line only in tested compatibility mode. Treat numbers in stems as text. No embedded metadata extensions labeled as standard Aiken.
Import pipeline: authorized upload -> size/row/line/time limits -> parse into staged records -> row/line diagnostics with severity/code -> duplicate candidate fingerprints (tenant-scoped) -> preview and mapping -> explicit commit with idempotency key + payload digest -> draft versions only; transactional batch or explicit partial mode with results; retries cannot duplicate; error logs redact stems/keys. No automatic publishing. Export warns/refuses if options, media, feedback or scoring cannot be represented; require explicit lossy export acknowledgment and report. Do not include answer keys in student exports.
Fixtures: valid dot and paren, Unicode/CRLF/BOM, no final newline, two options, missing blank separator, malformed answer, wrong key, duplicate options, 27 options, multi-line, oversized file, invalid UTF-8, hostile markup, repeated upload, a stem that looks like an option line, a lowercase key (Moodle silently produces no correct answer; AWSS must reject it with a diagnostic), a key beyond the option count. Golden tests and fuzz/property tests; compare independently authored fixtures with a pinned Moodle version, document any intentional divergence.

## 3. Academic quality and governance (REQ-QB-ACA)
Define purpose (formative/summative/practice/high-stakes), construct, target population and accommodations; blueprint maps versioned curriculum/CP/TP, subject, topic, grade/phase, indicators, cognitive process, target difficulty, marks, estimated duration, distribution constraints. Bloom revised (Anderson & Krathwohl, 2001 [R8b]) C1–C6 describes cognition, not empirical difficulty; selected response is usually unsuitable as direct evidence of creating. PAUD observation/performance workflows are not forced into CBT (issue #16 treats PAUD as non-CBT, a candidate scope item). Curriculum and jurisdiction profiles are versioned (school/madrasah/pondok and other settings separately); national assessment regulation [R13] is background whose applicability to each profile is not yet mapped.
Apply material/construction/language checklist from national guide [R9] and item-writing research [R8]: aligned with objective; one defensible key for single-choice; plausible distinct distractors; clear stem; avoid irrelevant complexity, cues, double negatives, bias and unsupported facts; justified media, accessible equivalents, source/license, rubric for constructed response. Review subject accuracy, language, accessibility, rights and scoring separately. Independent reviewer for summative; separation of duties, documented rejection/correction. AI output is draft only, never auto-published; no confidential exams or student PII to unapproved AI; store model/version, prompt template version, generation date, source/provenance, output digest and human verification (restricted metadata). Validate calculations and factual citations independently. Do not assume AI-generated content is licensed openly.
Lifecycle states: draft, structurally_validated, in_review, approved, published, retired, archived. Rejection is a transition back to draft with a recorded reason; withdrawal is published to retired; versioned changes invalidate approval; a published version is immutable. Active exam pins versions, scoring rules, curriculum, blueprint and seed/option order; withdrawal prevents new selection, and attempts started before withdrawal keep the pinned version and are not rewritten. Corrections require authorized regrade with old/new results, reason, audit, notification and appeal. Public practice content separate from confidential exam item pools; clone across tenant only through explicit license/authorization and independent version.
Difficulty: author estimate separate from empirical p = correct/eligible attempted (define omit/missing denominator policy explicitly), sample N and cohort/date/test/form/version, uncertainty and exposure. Example optional thresholds p<0.30 difficult, 0.30–0.70 medium, >0.70 easy; no universal thresholds. Optional 30/50/20 easy/medium/hard blueprint, configurable, not law or quality guarantee. CTT: corrected item-total/point-biserial, distractor counts, missing, KR-20 for dichotomous scores or alpha where assumptions fit; investigate negative discrimination and nonfunctioning distractors. Reliability relates to scores and purpose/cohort, not certification of individual items. IRT 1PL/2PL/3PL only after fit, sample and invariance checks; DIF flags trigger fairness review, not automatic bias verdict. Restrict small cells, suppress PII, aggregate by cohort and version, set minimum sample and uncertainty with psychometric reviewer. CAT deferred until validated calibration, exposure/security, stopping/precision rules and accommodations; no automated consequential action from unvalidated models. Testing Standards [R7], ITC/ATP [R10] guide evidence.

## 4. Canonical logical contract (REQ-QB-DATA)
Candidate entity graph (no migration/table ownership decision): tenant/unit -> bank -> item -> immutable item_version -> option/interaction/media/scoring_rule/rubric -> approval; curriculum_ref and blueprint/version -> exam_form/version -> attempt -> response/event -> score_revision; analytics_snapshot, import_job/import_row, audit_event, source/license. Composite tenant-safe references; scope/share policy explicitly granted. Stable UUID or approved AWBMS ID independent of A/B display position; unique option ID within item version; answers reference IDs. Source import hash is not identity. Published versions immutable; no hard deletion of referenced versions except authorized retention process. Separate sensitive content from participant view.
Synthetic example (illustrative, not frozen schema; field values, including the cognitive level, are examples only):
```json
{
  "schema_version": "0.1.0",
  "item_id": "demo-mat-001",
  "version": 1,
  "type": "single_choice",
  "language": "id-ID",
  "curriculum": {"subject":"Matematika","grade":6,"objective_ref":"DEMO-CP-01"},
  "cognitive_level": "C2",
  "difficulty_estimate": "easy",
  "stem": {"format":"plain","text":"Berapakah hasil 12 dikalikan 5?"},
  "options": [{"id":"o1","text":"50"},{"id":"o2","text":"55"},{"id":"o3","text":"60"},{"id":"o4","text":"65"}],
  "scoring": {"correct_option_ids":["o3"],"max_points":1,"incorrect_points":0,"unanswered_points":0},
  "explanation": "12 dikalikan 5 sama dengan 60.",
  "shuffle_options": false,
  "source": {"kind":"synthetic","rights_status":"review_pending"},
  "status": "draft"
}
```
Option order is a per-item policy: fixed for numeric or ordinal options (ordered by magnitude, per the item-writing guidance [R9]) and for options such as "all of the above"; shuffling is a per-item attribute, not a default. JSON Schema discriminated by type; semantic checks for referenced IDs, nonempty strings, bounds, decimal precision, allowed media/markup, scoring/rubric totals and version compatibility. API DTO allowlists separate author/reviewer, participant, scorer and report; never send keys, explanations, hidden tests, sensitive rubrics or item-bank inventory to candidate device before authorized release. Do not use client-supplied tenant or score as authority. Access/retention from institution review. No automatic open license assignment.
Type candidates: P0 single_choice, multiple_choice (explicit exact/partial policy), true_false, short_answer (normalization and accepted variants), essay (rubric/manual, moderation); implement by independently gated vertical slices. P1 numeric (units/tolerance/decimal), matching, ordering, fill_blank, matrix_choice, coding (CAC integration); P2 hotspot, drag_drop (keyboard alternative), file/audio/video response, practical/project, CAT. Separate machine scoring and rubric/manual workflow. Format-by-type matrix (candidate; Aiken and tabular rows are the P0 profile):

| Type | Aiken | XLSX/CSV (P0) | JSON | GIFT / Moodle XML / QTI (P1+) |
|---|---|---|---|---|
| single_choice | yes, 2–26 options | yes | yes | subset, mapping to be versioned |
| multiple_choice | no | yes | yes | subset |
| true_false | only as two options | yes | yes | subset |
| short_answer | no | yes | yes | subset |
| essay | no | no (JSON or UI only) | yes | mapping to be decided |
| numeric, matching, ordering, fill_blank, matrix_choice | no | not in P0 | yes (P1) | subset, per mapping |
| coding, hotspot, drag_drop, file/audio/video, practical | no | no | JSON or UI only | not mapped; P2 or later |
 Coding: sandbox network default off, CPU/memory/time/file limits, hidden tests never client-side, pinned toolchains, no host secrets, isolated jobs; independent security gate. No assumption of upstream availability.

## 5. Architecture, security, continuity (REQ-QB-SEC/CBT)
AWBMS sole authoritative target: Rust 2024/Tokio/Axum/Tower/SQLx/PostgreSQL, module placement subject to approved internal admission (school domain modules are candidate internal AWBMS modules admitted only after AWBMS v1 Gate 9, [DEC-006](DECISIONS.md)); approved AWCMS family UI/consumer only, generated OpenAPI mocks before implementation, no frontend direct DB, alternative backend, or permanent dual write. Follow #2; AWBMS main observed 2026-12-09 at `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`. Its `gates.json` is unchanged from the earlier pin 7800303 (VG-01/03/04/15 PASS; VG-05/09/12 OPEN); upstream since added step 5–8 drafts (ERD, authorization matrix, algorithms, OpenAPI/AsyncAPI drafts, contract mock) and ADR-0013 to ADR-0019, none of which covers B06 or C03. PASS entries are not proof of question-bank behaviour. Re-pin at Gate 9. No upstream modifications.
Default-deny RBAC/ABAC + FORCE RLS per tenant/unit, non-bypass roles, service/job/export authorization and revocation; roles author, independent reviewer, approver, exam administrator, proctor, scorer, participant, auditor, guardian (authorized result only). Policy scope item access vs key access vs publish vs export vs exam delivery; separation of duties; immutable redacted audit; privileged access reviewed. Private media via approved storage port, scoped access, signed URLs only if admitted; no public CDN or SSG leaks. Sanitized HTML/MathML, alt text, no script execution; XML disable DTD/external entities, QTI ZIP path traversal/zip bombs/remote assets blocked, enforce extraction budgets, spreadsheet formula injection prevention on export, no macro execution, server-side file-type verification by signature (magic bytes) without trusting the client Content-Type, quotas and rate limits. No automatic import from external URLs. Threat model includes exfiltration, insider access, cross-tenant leakage, replay, tampering, AI prompt injection, proctoring privacy.
Exam form snapshots pinned item/scoring versions and per-attempt randomization stable through reload; constraints for stimuli/dependent options and accommodations. Server-authoritative time and final score; durable autosave with attempt ID, response version/sequence, idempotency, conflict/error response; submit atomic, duplicate retry same receipt, late submission policy with authorized overrides; no lost acknowledged responses, race-safe lock/state transitions. Separate exam delivery from authoring; audit exceptions, minimize monitoring, no automatic punitive decisions from AI/proctoring signals. Offline/LAN continuity requires separate ADR, BIA, single-writer authority, encrypted limited local queue, reconnect/resume/reconciliation, explicit failure UX; no answer keys on candidate device; no competing cloud/LAN writers. Offline grading on authoritative local AWBMS only if approved. Backup, restore and failover rehearsal, RPO/RTO agreed. Aspirational 10,000 concurrent users is a hypothesis, not a benchmark, and needs an ADR/PRD delta: the AWBMS PRD assumes 25 (peak 50) to 100 (peak 200) concurrent authenticated users per tenant, administrators and editors only (`docs/product/AWBMS-PRD.md` section 8 at the pin), and CBT is not admitted into AWBMS v1 (AWBMS research note on Smart School CBT capacity, issue #67, [`docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md`](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md)). Therefore derive workload, hardware, concurrent starts/autosave/submit bursts, p95/p99, error budgets, backpressure, failover and zero lost acknowledged submissions in agreed profile before Gate 15.
WCAG 2.2 AA target [R11] including keyboard navigation, focus, screen readers, contrast, text scaling, accessible math, timing accommodations, accessible equivalents for visual/drag tasks and low bandwidth; test real users with accessibility needs. GDPR only if jurisdiction applies; Indonesia UU PDP [R14], child-data lawful processing and guardian consent as applicable, purpose limitation, retention/deletion, access/correction, processor terms, incident handling; privacy assessment before collection. Proctoring proportional, prefer non-invasive controls, no biometric default.

## 6. Delivery sequence and test oracles (candidate)
Each task is a specification/discovery issue, not product implementation. Gate 9 for AWBMS platform AND B06/C03 slice before product tickets, Gate 15 before release. Follow the AWBMS ADR-0004 / AWSES 18-step lifecycle as defined in the merged foundation (ADR-0001 and ENGINEERING-ROADMAP v0.3.0, candidate pending owner approval; lifecycle Gate 9 and Gate 15 are unrelated to the AWBMS verification-gate IDs VG-05/09/12): discovery PRD/SOP/BPMN, threat/privacy, validated UX/consumer, ERD/dictionary, access, invariants, contract/mock, independent Gate 9. Use trace REQ/THR/UI/UXT/TBL/PERM/ALG/API/TST with ID finalization during discovery. Separate each type/slice and approved owner repo.
| Candidate | Evidence/acceptance oracle |
|---|---|
| Aiken/XLSX and author UX | Teacher UXT, malformed input reports exact line, valid import creates only draft, retry returns same IDs |
| Academic lifecycle | Reviewer checks blueprint, key, bias, source; self-approval denied; published revision cannot mutate |
| Canonical schema / integration | JSON Schema + semantic validation and mock contracts; mismatched key/version rejected, stable ID shuffle |
| Security / CBT | Cross-tenant denied everywhere, participant DTO contains no key, concurrent submit and retry exactly one final receipt; restore evidence at Gate 15 |
| Psychometrics / AI | Known synthetic counts reproduce p and score; cohort/version and N shown; AI always draft, no PII sent; reviewed fairness flags |
| Interoperability | Versioned GIFT/XML/QTI mapping; malicious XML/ZIP refused; import/export round-trip preserves supported semantics; loss report otherwise |

Five illustrative scenarios: (1) teacher imports 50 Aiken items; two invalid keys remain staged with line diagnostics; (2) reviewer rejects misleading distractor and new version is reviewed; (3) candidates see different option order yet same score by stable IDs; (4) interrupted attempt resumes without losing acknowledged responses; (5) export an approved item pool to QTI profile and reconcile score/metadata, refusing unsupported interactions. These are desired behaviors, not executed tests.

## 7. Reference register (verified 2026-12-08, re-verified 2026-12-09, public sources)
Evidence: primary documentation/catalog or publisher page; ISO catalog scope only, not full paid clauses; no certification or legal opinion. Verification was done by fetching each page with an HTTP client on 2026-12-09 and reading it, plus the Moodle source on GitHub and Crossref for bibliographic data. Hosts that block automated clients (docs.moodle.org, iso.org, tandfonline.com) were not machine-reproducible on 2026-12-09; their entries rest on the earlier manual check and must be rechecked at Gate 9/15. Recheck versions and applicability at Gate 9/15.
- R1 Moodle 5.1 Aiken: https://docs.moodle.org/501/en/Aiken ; R1a historical 2.1: https://docs.moodle.org/21/en/Aiken_format ; export behaviour from source: https://github.com/moodle/moodle/blob/MOODLE_501_STABLE/public/question/format/aiken/format.php
- R2 Moodle 5.2 GIFT: https://docs.moodle.org/502/en/GIFT
- R3 Moodle 5.1 XML: https://docs.moodle.org/501/en/XML
- R4 1EdTech QTI specifications (QTI 3.0 core Final 11 May 2022; implementation guide 3.0.1, Oct 2024; Results Reporting and CAT v1.0 Public Candidate Final): https://www.1edtech.org/standards/qti/index ; QTI 3 implementation guide https://www.imsglobal.org/spec/qti/v3p0/impl
- R5 QTI 3 conformance: https://www.imsglobal.org/spec/qti/v3p0/conf ; certification (a 1EdTech member programme; none yet for CAT) https://www.1edtech.org/standards/qti/conformance
- R6 QTI accessibility: https://www.1edtech.org/standards/qti/accessibility
- R7 AERA/APA/NCME Testing Standards (2014, open access; revisions underway): https://ncme.org/resources/books/testing-standards/ ; https://www.testingstandards.net/open-access-files.html
- R8 Haladyna, Downing & Rodriguez (2002), Applied Measurement in Education 15(3), 309–333, 31 guidelines from review: https://doi.org/10.1207/S15324818AME1503_5 (bibliographic data verified via Crossref; abstract not independently re-verified; no claim of full-text review).
- R8b Anderson & Krathwohl (eds., 2001), A Taxonomy for Learning, Teaching, and Assessing (bibliographic reference only; verify edition during review).
- R9 Pusat Penilaian Pendidikan (2019), Panduan Penilaian Tes Tertulis: https://repositori.kemendikdasmen.go.id/18344/ (catalog verified; verified by reading the full PDF; licence CC BY-NC 4.0, so its text must not be copied into this repository).
- R10 ITC/ATP technology-based assessment guidelines July 2025 update: https://www.intestcom.org/page/16
- R11 W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- R12 Background; applicability not mapped; no compliance claim. PP 57/2021 as amended by PP 4/2022: https://peraturan.bpk.go.id/Details/165024/pp-no-57-tahun-2021 ; https://peraturan.bpk.go.id/Details/196151/pp-no-4-tahun-2022
- R13 Cited in section 3 as background; applicability not mapped; no compliance claim. Permendikbudristek 21/2022 (PAUD/basic/secondary assessment; not Aiken mandate): https://peraturan.bpk.go.id/Details/224425/permendikbudriset-no-21-tahun-2022 ; Permendikdasmen 12/2025 standards of content: https://peraturan.bpk.go.id/Details/322494/permendikdasmen-no-12-tahun-2025
- R14 UU 27/2022 PDP (in force 17 Oct 2022; Constitutional Court decision 151/PUU-XXII/2024 modifies Art. 53(1)(b); implementing regulations and supervisory-agency status not verified): https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022
- R15 Background; applicability not mapped; no compliance claim. ISO 21001:2025 organizational education management: https://www.iso.org/standard/21001 ; ISO/IEC 23988:2007 IT assessment code of practice, published, edition 2 under development (stage 50.00): https://www.iso.org/standard/41840.html ; https://www.iso.org/standard/87987.html
- R16 Background; applicability not mapped; no compliance claim. ISO/IEC 27001:2022 (+Amd 1:2024) ISMS https://www.iso.org/standard/27001 ; ISO/IEC 27701:2025 PIMS https://committee.iso.org/standard/27701 ; ISO/IEC 42001:2023 AI management https://www.iso.org/standard/42001
- R17 Background; applicability not mapped; no compliance claim. Additional applicability candidates (verify editions and full requirements separately): ISO/IEC 15408 product security evaluation only if scoped; 20000-1 service management; ISO 22301 continuity; ISO/IEC 27002 controls, 27005 risk, 27017 cloud, 27018 public-cloud PII processor, 27034 application security, 25010 software quality; ISO/IEC/IEEE 12207 lifecycle. ISO catalog https://www.iso.org/standards.html ; no mandatory certification or clause-level assessment claimed.
- R18 upstream baseline (re-pinned 2026-12-09): https://github.com/ahliweb/awbms/tree/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953 ; https://github.com/ahliweb/awss/pull/13 ; https://github.com/ahliweb/awss/issues/8
- R19 RFC 4180, Common Format and MIME Type for CSV Files (Informational; de-facto CSV): https://www.rfc-editor.org/rfc/rfc4180 (fetched 2026-12-09, HTTP 200)
- R20 RFC 8259, The JSON Data Interchange Format: https://www.rfc-editor.org/rfc/rfc8259 (fetched 2026-12-09, HTTP 200)
- R21 JSON Schema Draft 2020-12 (IETF Internet-Draft, not an RFC; pin the dialect via `$schema`): https://json-schema.org/draft/2020-12 (fetched 2026-12-09, HTTP 200)
- R22 ECMA-376 Office Open XML file formats (XLSX); ISO/IEC 29500 is the corresponding ISO/IEC standard (ISO page not machine-reachable; UNVERIFIED): https://ecma-international.org/publications-and-standards/standards/ecma-376/ (fetched 2026-12-09, HTTP 200)
- R23 ahliweb/cac AWSES guide (AhliWeb Software Engineering Standard learning guide, draft; lifecycle source): https://github.com/ahliweb/cac/blob/622d3158a1cf179149f883d96d9b3c14032dbdc7/docs/programs/awses.md

## 8. Gate blockers / non-goals
Foundation merged (PR #13) but its documents remain DRAFT; school modules including B06/C03 are candidate internal AWBMS modules admitted only after AWBMS v1 Gate 9 ([DEC-006](DECISIONS.md)) and are not admitted; slice scope not approved; real process owners, teacher UXT, lawful retention, psychometric thresholds, QTI conformance profile, scoring policies, test load and continuity authority not decided. No runtime code, DB migration, API registration, release, real exam content or personal data in public repository. No claim of certification, tested compatibility, full paid ISO review or compliance. Recheck source HEAD, verify reference links, review rights and decide before execution. Do not bypass blocked gates or introduce another backend. Test status: design oracles only, NOT_RUN.

## Glossary
| Term | Meaning |
|---|---|
| CAC | Curriculum as Code, the ahliweb/cac repository [R23]; "CAC integration" refers to a possible coding-assessment link |
| CP / TP | Capaian Pembelajaran (learning outcomes) / Tujuan Pembelajaran (learning objectives) in the Indonesian curriculum |
| BIA | Business impact analysis |
| UXT | Usability-test identifier prefix in AWSS documents |
| PERM, ALG, THR | Identifier prefixes for permission, algorithm and threat artefacts in AWSS documents |
| CTT | Classical test theory |
| IRT | Item response theory (1PL, 2PL, 3PL parameter models) |
| DIF | Differential item functioning |
| CAT | Computerized adaptive testing |

## Changelog
- v0.2.1 (2026-12-10): status corrections after the foundation and AWQS merges and the owner decision of 2026-12-10: foundation described as merged (documents still DRAFT); baseline `e1d05d4`; school-module admission statement aligned with DEC-006; PAUD scope-item wording aligned with issue #16; R9 licence version CC BY-NC 4.0 (checked at the catalogue page's licence link). No requirement changed.
- v0.2.0 (2026-12-09): applied independent-review findings F15-01 to F15-23: AWBMS pin re-pinned to 63c018a; Moodle Aiken export documented from source; QTI 3 maturity and certification wording corrected; Moodle rules separated from AWSS additions; extra Aiken fixtures and format-by-type matrix; lifecycle states; option-order policy; capacity hypothesis note; added references R8b, R19–R23 and background labels; glossary; verification method stated.
- v0.1.0 (2026-12-08): initial candidate AWQS, external format/academic evidence, architecture boundary, risk and gate constraints.
