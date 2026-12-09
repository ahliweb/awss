# AWQS Gate 9 record: slice SLC-QB-P0 (B06 CBT / C03 question bank and practice)

Version: v0.1.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #21 | Lifecycle step(s): 9
Document Changeset: QB-07
Evidence baseline: AWSS `main` at `8c6b218`; AWBMS `main` at `31457d01ec922442cafe1fe5ba07e9eb9fd20073`; the full review is `docs/slices/awqs/AWQS-GATE-9-REVIEW.md`.

This record is written to be posted as a comment on issue #21. It is the checklist result of an independent review. **It does not make the owner's decision.** The decision-maker is the repository owner, who decided No-Go on 2026-12-10 (DEC-013).

## Berita acara gerbang (gate record)

| Isian (field) | Nilai (value) |
| --- | --- |
| Gerbang (gate) | 9 (cross-specification review, Definition of Ready) |
| Repo | ahliweb/awss |
| Slice | `SLC-QB-P0`: staff question bank (author, Aiken strict import, review, approval) plus participant practice attempts, for B06 and C03 under owner decision DEC-009; issue #21; defined in section 3 of the review |
| Versi atau SHA artefak yang ditinjau | AWSS `main` `8c6b218bc98a4d344a21a7793586fa8100a6a406`; this record is valid for this value only |
| Area Approval Tinggi | Not determinable from the repository. The owner classified academic records as important or critical (DEC-010), so the decision is treated as an owner decision |
| Profil langkah 13-14 (gerbang 15) | Not applicable to gate 9; gate 15 has not started |
| SLO (gerbang 15, repo tanpa staging) | Not applicable to gate 9 |
| Bentuk slice dan artefak bersyarat | Normal slice with human and multi-actor processes; not headless. SOP: `ada` (`SOP-QB-001`, `SOP-QB-002`). Process model: `ada` (`BPM-QB-001`, `BPM-QB-002`, Mermaid). Full algorithm specification: `ada` (`ALG-QB-001`…`012`, `ALG-QB-CBT-001`…`011`). Not confirmed by any process owner |
| Exit plan (gerbang 15) | Not applicable to gate 9 |
| Pemeriksa | Independent review agent (Claude Code, Sonnet); no human examiner yet |
| Penulis spesifikasi | Specification agents under the orchestrator |
| Jenis pemeriksaan | Terpisah (agent): the reviewer is not an author; no human examiner yet |
| Pemutus | Repository owner: No-Go (DEC-013, 2026-12-10, [issue #21 comment](https://github.com/ahliweb/awss/issues/21#issuecomment-7569632450)) |
| Tanggal pemeriksaan | 2026-12-10 (Asia/Jakarta) |
| Tanggal dan sesi penulisan artefak terakhir | 2026-12-10, sessions of the specification agents (pull requests #33, #35, #37, #38) under the orchestrator |

## Hasil per butir checklist (result per checklist item)

| Butir | Hasil | Bukti atau alasan N/A |
| --- | --- | --- |
| `G9-QB-01` Each requirement has screen, table, permission, contract and test derivations | gagal | Of 49 slice requirements: 49 have a test, 42 a screen, 26 a table trace, 33 a permission trace, 20 a complete operation; 9 are traced on all five. 24 need authoring, import, review or publication operations that no contract defines |
| `G9-QB-02` Each screen data need maps to a contract operation | gagal | 7 of 34 data needs of the slice screens map to a complete operation; the 27 of `UI-QB-001`…`005` and `UI-QB-006.D5` do not; the delivery contracts defer authoring, import and review contracts to "later" |
| `G9-QB-03` High-priority usability findings resolved or knowingly accepted | gagal | 0 of 11 slice usability tasks run (`UXT-QB-001`…`018` all `NOT_RUN`); host of the screens undecided (`BLK-QB-011`); no acceptor named |
| `G9-QB-04` Design checked against WCAG 2.2 AA | gagal | 46 accessibility notes are design intent; no review; no accessibility reviewer (`BLK-QB-016`); no visual design to check contrast, focus or target size |
| `G9-QB-05` Personal-data tables have retention and a data-subject path | gagal | 10 of 46 tables are class `R`: 10 name a retention class, 0 a period, 0 a data-subject path (`DPIA-QB-011` `PENDING`) |
| `G9-QB-06` Each endpoint has a mapped permission | lolos | 16 of 16 operations in the delivery OpenAPI carry a permission key; the 10 slice operations use `PERM-QB-014`, `031`, `032`, `038`; specification check re-run 2026-12-10: exit 0, `SUMMARY: 19 passed, 0 failed (none)` |
| `G9-QB-07` Each event has producer, consumer and schema version | gagal | 5 outline events, no AsyncAPI file, no producer column, no schema version; consumers named for 3 |
| `G9-QB-08` Conditional artefacts present and meeting the template checklist | gagal | Present (4 SOP, 4 process models, 23 algorithm sections), but no process owner confirmed them (`BLK-QB-002`) and template validation is not evidenced |
| `G9-QB-09` Each `TST` names its `REQ`; each `REQ` names its capability | gagal | Of 242 `TST` rows 51 name a `REQ` and 53 are parented by a numbering rule; 0 of 82 `REQ` rows name a capability |
| `G9-QB-10` Headless slice validated with its real consumer | N/A | The slice has screens and is not an interface-only slice; the undecided screen host is recorded under `G9-QB-03` |
| `G9-QB-11` Mock generated from the contract | gagal | No mock generated, no generator run (`BLK-QB-CBT-11`); `NOT_RUN` |
| `G9-QB-12` Security and privacy second pass, with data-flow diagram and non-functional requirements | gagal | Only deltas exist; no data-flow diagram or non-functional requirements document; AWBMS human review `#63` and the children's-data privacy assessment are not done |
| `G9-QB-13` Test strategy and synthetic test-data plan | gagal | 242 oracles and synthetic fixtures exist (schema fixture check re-run 2026-12-10: exit 0, `counts {'valid': 8, 'schema': 14, 'semantic': 9} RESULT OK`); no layered strategy or consolidated data plan |
| `G9-QB-14` Issue-level Definition of Done agreed | gagal | Only per-issue text of the specification issues; none agreed for implementation |
| `G9-QB-15` AWBMS platform Gate 9 and admission (roadmap and issue scope) | gagal | `ahliweb/awbms#124` is OPEN with no decision as of 2026-12-10; its pre-check at AWBMS SHA `016e5ae` concluded "not ready to decide"; AWBMS ADR-0022 opens the admission path only after that decision, a post-v1 PRD delta and an ADR |

Totals: 1 `lolos`, 1 `N/A`, 13 `gagal`.

## Temuan diterima sadar (findings knowingly accepted)

tidak ada (none)

| Temuan | Pemilik | Tenggat |
| --- | --- | --- |
| none | none | none |

## Bukti terlampir (evidence attached)

- Full review with evidence register `EVG-QB-01`…`20`, coverage numbers, blocker register `BLK-QB-G9-01`…`13`, dispositions `DSP-QB-01`…`09` and the conditional handoff plan `HND-QB-00`…`11`: `docs/slices/awqs/AWQS-GATE-9-REVIEW.md` (pull request for issue #21).
- Specification check of the delivery contract, re-run 2026-12-10: [contracts/check_awqs_delivery_contract.py](https://github.com/ahliweb/awss/blob/8c6b218bc98a4d344a21a7793586fa8100a6a406/docs/slices/awqs/contracts/check_awqs_delivery_contract.py).
- Schema fixture check, re-run 2026-12-10: [schema/validate_fixtures.py](https://github.com/ahliweb/awss/blob/8c6b218bc98a4d344a21a7793586fa8100a6a406/docs/slices/awqs/schema/validate_fixtures.py).
- AWBMS gate issue: [ahliweb/awbms#124](https://github.com/ahliweb/awbms/issues/124); AWBMS disposition: [ADR-0022 at 31457d0](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md).
- Executed evidence is limited to the two re-runs above and the coverage queries over the merged documents. No usability, accessibility, security, privacy, load, restore, process-owner or acceptance activity has been run.

## Keputusan (decision)

- Keputusan: checklist result `tidak lolos` (not passed). The owner decided No-Go on 2026-12-10 (DEC-013, [issue #21 comment](https://github.com/ahliweb/awss/issues/21#issuecomment-7569632450)) for slice SLC-QB-P0 at AWSS main 8c6b218, matching this result; this record itself does not make that decision, approves nothing and authorises no implementation, issue creation or admission. Gate 9 is repeated later with a new record at a new commit.
- Alasan (reason): the specifications do not yet agree with each other for the first slice: no contract defines the authoring, import, review and publication operations (27 of 34 screen data needs are unserved), no usability or accessibility evidence exists, and the personal-data, event, test-strategy and second-pass security items are incomplete. The AWBMS platform Gate 9 (`ahliweb/awbms#124`) is also undecided, so no admission path is open.
- Langkah yang kembali dikerjakan (steps returned for rework): step 8 (operation contract for authoring, import, review and publication; AsyncAPI; generated mock), step 4 (practice entry screen, usability sessions, WCAG 2.2 AA review), step 3 (data-flow diagram, non-functional requirements, first pass reviewed, then the second pass; retention periods and data-subject path), steps 2 and 7 (process-owner confirmation, parent columns on `TST` and `REQ`), and the test strategy, synthetic data plan and issue-level Definition of Done; on the AWBMS side, the v1 Gate 9 decision. The gate is repeated with a new record at a new commit.
- Gate 15 (release readiness) has not started and is recorded separately.

## Changelog

- v0.1.1 (2026-12-10): record the owner decision No-Go (DEC-013) in the decision section and the Pemutus row; checklist result unchanged.
- v0.1.0 (2026-12-10): initial gate record for issue #21 (Changeset QB-07): checklist result not passed; owner decision pending.
