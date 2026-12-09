# I02 Gate 9 record: slice SLC-I02-P0 (school library circulation: desk lend and return with refusals)

Version: v0.1.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #7 | Lifecycle step(s): 9
Document Changeset: I02-06
Evidence baseline: AWSS `main` at `ea422e2`; AWBMS `main` at `31457d01ec922442cafe1fe5ba07e9eb9fd20073` (the I02 documents themselves were written against the older AWBMS pin `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`); the full review is `docs/slices/i02/I02-GATE-9-REVIEW.md`.

This record is written to be posted as a comment on issue #7. It is the checklist result of an independent review. **It does not make the owner's decision.** The decision-maker is the repository owner, who decided No-Go on 2026-12-10 (DEC-013).

## Berita acara gerbang (gate record)

| Isian (field) | Nilai (value) |
| --- | --- |
| Gerbang (gate) | 9 (cross-specification review, Definition of Ready) |
| Repo | ahliweb/awss |
| Slice | `SLC-I02-P0`: desk lend and return with refusals for pilot I02 (lend, refuse, limited override, return once, safe retry, audit); issue #7; defined in section 3 of the review; increments P1 to P3 (copy status exceptions, public OPAC, desk supervision) are outside it |
| Versi atau SHA artefak yang ditinjau | AWSS `main` `ea422e21e4c128c80c8a8b9f4b44188e5c6530f1`: PRD v0.4.0, threat analysis v0.4.0, UX v0.2.2, data design v0.2.2, contract v0.2.0 (OpenAPI 0.2.0-candidate); digests in section 5 of the review; valid for this value only |
| Area Approval Tinggi | Not determinable from the repository (no inventory read). `DEC-010` lists payments, health and academic records as important or critical and names the library normal unless the owner says otherwise. The owner decides regardless: the roadmap requires an authorised decision |
| Profil langkah 13-14 (gerbang 15) | Not applicable to gate 9; gate 15 has not started |
| SLO (gerbang 15, repo tanpa staging) | Not applicable to gate 9 |
| Bentuk slice dan artefak bersyarat | Normal slice (human desk process, exception paths, concurrency); not headless. SOP: `ada` (`SOP-I02-01`…`06`). Process model: `ada` (`BPM-I02-01`…`03`, Mermaid; BPMN XML `DEFERRED`). Algorithms: `ada` (`ALG-I02-001`…`017`). Not confirmed by any process owner |
| Exit plan (gerbang 15) | Not applicable to gate 9 |
| Pemeriksa | Independent review agent (Claude Code, model Sonnet 5.5); no human examiner yet |
| Penulis spesifikasi | Specification agents under the orchestrator |
| Jenis pemeriksaan | Terpisah (agent): the reviewer is not an author; no human examiner yet |
| Pemutus | Repository owner: No-Go (DEC-013, 2026-12-10, [issue #7 comment](https://github.com/ahliweb/awss/issues/7#issuecomment-7569631813)) |
| Tanggal pemeriksaan | 2026-12-10 (Asia/Jakarta) |
| Tanggal dan sesi penulisan artefak terakhir | 2026-12-10, sessions of the specification agents (pull requests #22, #30, #31, #34, #36 and #40) under the orchestrator |

## Hasil per butir checklist (result per checklist item)

| Butir | Hasil | Bukti atau alasan N/A |
| --- | --- | --- |
| `G9-I02-01` Each requirement has screen, table, permission, contract and test derivations | gagal | Of 51 slice requirements: 51 have a test; 38 a screen, 42 a table, 39 a permission, 32 a slice operation (documented `N/A` adds 12, 9, 12, 15); 31 are traced on all four, 47 with documented `N/A`; unnamed by an operation: `022`, `024`, `032`, `044`. Whole pilot: 50 and 68 of 69; `065` has no screen |
| `G9-I02-02` Each screen data need maps to a contract operation | lolos | All 12 screens and 18 data needs map to a `complete` operation or a documented reason (`SPC-I02-13` re-run; re-query of the maps); slice: 7 and 11. The pass is on the mapping: member name (A03), title text (I01) and `API-I02-014` lack a source (`BLK-I02-API-02`, `03`) |
| `G9-I02-03` High-priority usability findings resolved or knowingly accepted | gagal | 0 of 22 usability tasks run (`UXT-I02-01`…`22` all `NOT_RUN`); design freeze `HELD`; no acceptor named; staff-screen host undecided (`BLK-I02-UX-01`); no prototype |
| `G9-I02-04` Design checked against WCAG 2.2 AA | gagal | 16 accessibility notes are design intent; level not set (`BLK-I02-14`); expert review `UXR-I02-01` `NOT_RUN`; no reviewer; no visual design to check contrast, focus or target size |
| `G9-I02-05` Personal-data tables have retention and a data-subject path | gagal | 5 of 10 tables carry personal data (15 columns): 5 name a candidate retention class, 0 an approved period; an erasure sequence exists for the 3 member-linked tables (`ALG-I02-014`), none for the 2 staff-reference tables; lawful basis and child consent route undecided |
| `G9-I02-06` Each endpoint has a mapped permission | lolos | 21 of 21 operations carry a permission (18 keyed, 2 `any-held`, 1 anonymous); all 18 keys have an operation or a documented reason; specification check re-run 2026-12-10: exit 0, `SUMMARY: 19 passed, 0 failed (none)`, `SELF-TEST SUMMARY: 9 of 9 mutations detected` |
| `G9-I02-07` Each event has producer, consumer and schema version | lolos | 4 of 4 events declare producer operations and algorithms, the consumer `library.opac-projection` and `schemaVersion` 1; envelopes validate (`SPC-I02-14`); no AsyncAPI file by candidate choice; for slice P0 alone the consumer belongs to increment P2 |
| `G9-I02-08` Conditional artefacts present and meeting the template checklist | gagal | Present (6 SOP, 3 process models, 17 algorithm sections), but no process owner confirmed them (`PV-I02-01`…`07` `PENDING`, `BLK-I02-02`), BPMN 2.0 XML `DEFERRED`, template validation not evidenced |
| `G9-I02-09` Each `TST` names its `REQ`; each `REQ` names its capability | gagal | `TST-I02` 69 of 69 and `TST-I02-API` 41 of 41 name a `REQ`; `TST-I02-DM` 40 of 45; 0 of 69 `REQ` rows name a capability |
| `G9-I02-10` Headless slice validated with its real consumer | N/A | The slice has screens and is not an interface-only slice; the undecided screen host is recorded under `G9-I02-03` |
| `G9-I02-11` Mock generated from the contract | gagal | No fixture generated, no mock built, no consumer case run (17 `NOT_RUN`, 1 `BLOCKED`); `NOT_RUN`. Only specification checks pass (301 examples validate) |
| `G9-I02-12` Security and privacy second pass, with data-flow diagram and non-functional requirements | gagal | A data-flow diagram exists (13 flows, 5 trust boundaries); no pass after step 8 (broker, CORS, CSRF, outbox, worker, step-up are absent from the threat analysis); no non-functional requirements document; no security or privacy reviewer; AWBMS human review `#63` open |
| `G9-I02-13` Test strategy and synthetic test-data plan | gagal | 155 test rows exist, all `NOT_RUN` and synthetic (integration 59, security or negative 67, property 21, end to end 3, usability 5); no unit level, no layered strategy and no consolidated data plan |
| `G9-I02-14` Issue-level Definition of Done agreed | gagal | Only per-issue text of the specification issues; none agreed for implementation |
| `G9-I02-15` AWBMS platform Gate 9 and admission (roadmap, ADR-0002 and issue scope) | gagal | `ahliweb/awbms#124` is OPEN with no decision as of 2026-12-10; its pre-check at AWBMS SHA `016e5ae` concluded "belum siap"; AWBMS ADR-0022 opens the admission path only after that decision, a post-v1 PRD delta and an ADR; ADR-0002 says I02 can reach its own Gate 9 only after both |

Totals: 3 `lolos`, 1 `N/A`, 11 `gagal`.

Pilot-specific roadmap items (not checklist bullets, not in the totals): process owner confirmation `PENDING`; SOP exception path drafted, walk-through `PENDING`; reviewed BPMN `PENDING`; lawful basis and retention `PENDING` (0 of 15 periods set); usability tested by users `NOT_RUN`; independent review by an agent only; authorised decision recorded as No-Go (DEC-013); the prior No-Go is unchanged.

## Temuan diterima sadar (findings knowingly accepted)

tidak ada (none)

| Temuan | Pemilik | Tenggat |
| --- | --- | --- |
| none | none | none |

## Bukti terlampir (evidence attached)

- Full review with evidence register `EVG-I02-01`…`18` and digests, coverage numbers, pilot-specific roadmap items `RMI-I02-01`…`14`, second-pass observations `SPO-I02-01`…`07`, inconsistencies `INC-I02-01`…`07`, blocker register `BLK-I02-G9-01`…`12` and the conditional handoff plan `HND-I02-00`…`12`: `docs/slices/i02/I02-GATE-9-REVIEW.md` (pull request for issue #7).
- Contract checker, re-run 2026-12-10 with `--self-test`: [contracts/check_i02_circulation_contract.py](https://github.com/ahliweb/awss/blob/ea422e21e4c128c80c8a8b9f4b44188e5c6530f1/docs/slices/i02/contracts/check_i02_circulation_contract.py).
- AWBMS gate issue: [ahliweb/awbms#124](https://github.com/ahliweb/awbms/issues/124); AWBMS disposition: [ADR-0022 at 31457d0](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md).
- Executed evidence is limited to the checker re-run above and the coverage queries over the merged documents; five AWBMS premises of the I02 design were re-read at `31457d0` and still hold. No usability, accessibility, security, privacy, concurrency, load, restore, process-owner, retention or acceptance activity has been run.

## Keputusan (decision)

- Keputusan: checklist result `tidak lolos` (not passed). The owner decided No-Go on 2026-12-10 (DEC-013, [issue #7 comment](https://github.com/ahliweb/awss/issues/7#issuecomment-7569631813)) for slice SLC-I02-P0 at AWSS main ea422e2, matching this result; this record itself does not make that decision, approves nothing and authorises no implementation, issue creation or admission. Gate 9 is repeated later with a new record at a new commit.
- Alasan (reason): the traces, permissions, events and screen-to-operation mapping that were queried agree with each other except for the gaps listed in `G9-I02-01`, but the evidence the gate requires from people does not exist: no process owner, no usability session, no approved retention or lawful basis, no security or accessibility review. The mock is not generated, there is no test strategy or agreed Definition of Done, and the AWBMS platform Gate 9 (`ahliweb/awbms#124`) is undecided, so no admission path is open.
- Langkah yang kembali dikerjakan (steps returned for rework): step 4 (prototype, usability sessions, WCAG 2.2 AA review), steps 2 and 7 (process-owner confirmation of SOPs and process models, parent columns on requirements and oracles), steps 3 and 5 (retention periods, data-subject path for staff-reference tables, security review and second pass covering the contract), step 8 (mock home and tool, generated mock, consumer cases), the test strategy, synthetic data plan and issue-level Definition of Done; on the AWBMS side, the v1 Gate 9 decision. The gate is repeated with a new record at a new commit.
- Gate 15 (release readiness) has not started and is recorded separately.

## Changelog

- v0.1.1 (2026-12-10): record the owner decision No-Go (DEC-013) in the decision section and the Pemutus row; checklist result unchanged.
- v0.1.0 (2026-12-10): initial gate record for issue #7 (Changeset I02-06): checklist result not passed; owner decision pending.
