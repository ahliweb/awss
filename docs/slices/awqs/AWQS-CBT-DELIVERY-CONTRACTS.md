# AWQS CBT Delivery, Security, Accessibility and Continuity Contracts (B06 CBT / C03 Practice)

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, independent-review findings applied, re-review pending | Issue #19 | Lifecycle step(s): 3, 7, 8 (candidates for B06/C03 delivery)
Document Changeset: QB-05
Evidence baseline: AWSS `main` at `73269c5` (read 2026-12-10); AWQS standard v0.2.1, discovery PRD v0.2.1, UX plan v0.2.1, data and access design v0.2.0, psychometrics and AI governance v0.2.0, format adapters v0.2.0, operational readiness plan v0.2.1 and admission compatibility document v0.2.2 as on that commit; AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` read from the object database only (step 8 conventions, OpenAPI and AsyncAPI drafts, ADR-0011, ADR-0016, ADR-0018, PRD section 8, algorithm specification, CBT research note); OpenAPI 3.1.0 specification page fetched 2026-12-10 (HTTP 200); specification check of section 9.3 run 2026-12-10 on the committed script.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is the candidate delivery contract for AWQS, the AhliWeb Question Standard behind two capabilities of the AWSS catalogue: B06 (computer-based test, "CBT") and C03 (question bank and practice). It specifies how a participant takes an attempt safely: what the server decides (time, order, acceptance, finality), what a participant may see, what happens when the network or a server fails, and how the delivery data feeds scoring, regrade and audit. It adds the delivery-specific threat model and privacy input, a business impact analysis (BIA), a workload model, accessible-delivery scenarios, negative test oracles, a load and recovery plan, and an OpenAPI 3.1 candidate. Everything is a CANDIDATE: no decision, no frozen contract, no authorisation to implement.

**Scope.** (1) Threat model delta `THR-QB-CBT-nnn` and privacy-assessment input `DPIA-QB-nnn`. (2) BIA for delivery, split into practice and summative by owner decision DEC-009. (3) The attempt state machine and algorithms `ALG-QB-CBT-nnn`: authoritative server timer, autosave with a response sequence, idempotent final submit with exactly one receipt, resume after interruption, late-submission handling, accommodations, audit and regrade hook. (4) Actor and error contract aligned with the AWBMS error taxonomy. (5) The OpenAPI candidate [`contracts/awqs-delivery.openapi.yaml`](contracts/awqs-delivery.openapi.yaml) and its specification check script. (6) An offline and LAN continuity ADR candidate. (7) Practice-first slice definition, workload model, accessibility scenarios `ACC-QB-CBT-nn`, oracles `TST-QB-CBT-nnn`, load and recovery plan (all `NOT_RUN`).

**Non-goals.** Product code, migrations, deployment, registration of any API, real learner or exam data, a performance claim, any AWBMS ADR change, summative delivery design beyond outlines, authoring, import and review contracts (issue #18 and the data design), psychometrics (issue #20).

**Owner decisions this document follows** (all in the [decision register](../../DECISIONS.md)).

| Decision | Statement | Consequence here |
|---|---|---|
| DEC-006 | School modules are candidate internal AWBMS modules, admitted only after the AWBMS v1 Gate 9; admission is `PENDING` (the AWBMS maintainers' disposition is recorded in the decision register and [ADR-0002](../../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md); it is not at the pin) | The OpenAPI file is not an AWBMS contract and is registered nowhere (`BLK-QB-CBT-01`) |
| DEC-008 | One AWBMS tenant per school | Tenant comes from the session; no cross-tenant path; workload is derived per school (section 11) |
| DEC-009 | First slice is the question bank and formative practice; summative and high-stakes CBT follow a workload profile and the AWBMS Gate 9 | Practice-first slice in section 3.3; summative endpoints are outlines only |
| DEC-012 | One federated guardian identity, one principal per school tenant | Guardian result access stays a deferred outline (`BLK-QB-CBT-03`) |

**Relationships.**

| Document | Relationship |
|---|---|
| [AWQS standard](../../AWQS-QUESTION-BANK-STANDARD.md) v0.2.1, section 5 | Upstream. Requirements of section 5 (server-authoritative time, durable autosave, idempotent submit, no keys on devices, offline ADR, 10,000 concurrent as a hypothesis) are refined here |
| [Discovery PRD](AWQS-DISCOVERY-PRD.md) v0.2.1, section 10.2 | Upstream. It hands requirements `019`–`023`, `034`, `049`, `050`, `053` and the delivery oracles to this document; derived requirements `REQ-QB-CBT-nnn` extend them |
| [UX plan](AWQS-UX-PROTOTYPE-UXT-PLAN.md) v0.2.1 | Upstream. Screens `UI-QB-006`, `007` and `008` and their data needs `D1`–`D7` are traced to operations in section 9.1; all usability tasks are `NOT_RUN` |
| [Data and access design](AWQS-CANONICAL-DATA-ACCESS-DESIGN.md) v0.2.0 | Upstream. Tables `TBL-QB-033`…`039`, invariants `INV-QB-015`…`021`, permissions `PERM-QB`, policies `RLS-QB`. Proposed changes to it are in section 16 and are not applied |
| [Psychometrics and AI governance](AWQS-PSYCHOMETRICS-AI-GOVERNANCE.md) v0.2.0 (issue #20) | Downstream consumer of the delivery events. `awqs.attempt.finalized` carries the finalization kind so that analytics can apply its own rule for `expired` attempts (`MET-QB-PSY-010`, `OQ-QB-PSY-02`). No participant-level analytics operation is defined here |
| [Format adapters](AWQS-FORMAT-ADAPTERS.md) v0.2.0 (issue #18) | Sibling. Delivery needs no import or export interface in slice P; its `EXR-11` says participant views are API projections of this document, not files |
| [Operational readiness plan](../../readiness/OPERATIONAL-READINESS-PLAN.md) v0.2.1 | Upstream. `BIA-02`, `WLD-01`, `WLD-02`, `OFF-01`…`OFF-07`, `RCV-09`, `NR-05` are refined here |
| AWBMS step 8 conventions at `63c018a` | Style and taxonomy source, read only. Nothing here refers to an AWBMS file from the contract; the shapes are copied locally |
| Issues #20, #21 | Downstream: #20 needs the delivery events (section 8.4); #21 decides whether delivery is in the first slice (`OQ-QB-CBT-01`) |

**Identifiers introduced.** `REQ-QB-CBT-001`…`014`, `THR-QB-CBT-001`…`019`, `DPIA-QB-001`…`013`, `BIA-QB-CBT-01`…`05`, `ALG-QB-CBT-001`…`011`, `API-QB-CBT-001`…`016`, `AWQS_*` error codes (nine), `COB-QB-CBT-01`…`10`, `EVT-QB-CBT-01`…`05`, `POL-QB-CBT-01`…`12`, `WLD-QB-CBT-01`…`06`, `ACC-QB-CBT-01`…`10`, `MSG-QB-CBT-01`…`09`, `TST-QB-CBT-001`…`046`, `SPC-QB-CBT-01`…`19`, `LDT-QB-CBT-01`…`10`, `RCT-QB-CBT-01`…`08`, `OQ-QB-CBT-01`…`11`, `DLT-QB-CBT-01`…`13`, `ADR-CAND-QB-CBT-01`, `BLK-QB-CBT-01`…`13`, `VF-QB-CBT-01`…`14`, `R-QB-CBT-01`…`08`. Existing namespaces are not changed.

## 2. Evidence read and verified facts

Each fact was read in the named source on 2026-12-10 and is `VERIFIED` as a reading of that source, not as a statement about any product. AWBMS paths are at `63c018a`.

| ID | Fact | Source |
|---|---|---|
| `VF-QB-CBT-01` | The AWBMS error taxonomy has sixteen codes with HTTP status and category (domain, security, validation, infrastructure, internal); a client treats an unknown code as its HTTP status class; `UNPROCESSABLE` carries a coded `details.reason` | `docs/specs/AWBMS-CONTRACTS-STEP-8.md` section 4.1 |
| `VF-QB-CBT-02` | `Idempotency-Key` (1 to 128 characters of `[A-Za-z0-9_:.-]`) is required on eleven listed operations; same key and content within 24 hours replays the first response; different content is `422 IDEMPOTENCY_KEY_REUSED`; a concurrent duplicate is `409 IDEMPOTENCY_IN_FLIGHT`; only `2xx` is stored | step 8 section 5.1 |
| `VF-QB-CBT-03` | Proposed limits: authenticated body class 128 KiB; deadlines read 10 s, write 15 s; every `429` and `503` carries `Retry-After` | step 8 section 5.2, 4.1 |
| `VF-QB-CBT-04` | Every credential format names its tenant; a tenant header is only a cross-check; a mismatch is `401` | step 8 section 5.3 |
| `VF-QB-CBT-05` | Session idle expiry 30 minutes, absolute 12 hours; `last_seen_at` is written at most every 30 seconds and extends idle expiry, so any authenticated request keeps a session alive | PRD `REQ-007`, `PD-06`; algorithm specification `PRM-01`, `PRM-06` |
| `VF-QB-CBT-06` | The consumer's server holds the session token; the browser holds only the consumer's cookie; native clients without a server side are the revisit case, undecided | ADR-0016 group A; step 8 `CO-05`; admission document `BLK-ADM-08` |
| `VF-QB-CBT-07` | Authenticated requests use admission class `EC-A`: bounded in-process quota when counter state fails, then `503` with `Retry-After` | step 8 section 4.3 |
| `VF-QB-CBT-08` | The AWBMS mock replays contract examples for the 15 consumer paths; it enforces no authorization, idempotency or rate limits | step 8 section 8; ADR-0018 group A |
| `VF-QB-CBT-09` | AWBMS capacity assumptions: 25 (peak 50) concurrent authenticated users per tenant at S1 and 100 (peak 200) at S2, editors and administrators only; 30 and 150 authenticated requests per second deployment-wide; all assumptions, none measured | AWBMS PRD section 8 |
| `VF-QB-CBT-10` | The non-binding AWBMS CBT note models 10,000 simultaneous students (2,000 requests/s sustained, 6,000 at start, 5,000 at submit) and asks for durable acknowledgement after commit, atomic finalization, deterministic rejection of late, reordered or replayed answers and no keys on devices | CBT research note of 2026-11-28 under `docs/research/` |
| `VF-QB-CBT-11` | The AWQS data design fixes `attempts.state` as `in_progress`, `submitted`, `expired`, `void`; one `receipt_id` per attempt; append-only `responses` unique on (attempt item, client sequence); the participant reads only the projection table `TBL-QB-033`; keys have a separate permission | data design sections 5.4, 7, 10 |
| `VF-QB-CBT-12` | The AWBMS step 8 files recorded that no OpenAPI or AsyncAPI validator was installed and none was run; their checks were structural and example validation | step 8 section 1 |
| `VF-QB-CBT-13` | The OpenAPI Specification v3.1.0 page exists and its schema dialect is JSON Schema 2020-12 | `https://spec.openapis.org/oas/v3.1.0.html`, fetched 2026-12-10 |
| `VF-QB-CBT-14` | The same note says acknowledged writes survive a process crash with a durable database configuration but are not guaranteed under total storage or site loss, and that CBT is not admitted into AWBMS v1 by the note | CBT research note, sections 1 and 4 |

## 3. Delivery model, actors and the practice-first slice

### 3.1 Boundary

AWBMS is the only authority that stores an attempt. A participant uses a consumer (Astro or Lynx, host undecided, `BLK-QB-011` of the PRD); the consumer's server-side broker holds the AWBMS session and calls the operations of section 9; the participant device holds neither the session token nor any key-bearing content (`COB-QB-CBT-01`). No client reads a database directly and there is no second writer: a client or edge component may hold unsent input only (readiness rules `OFF-01`, `OFF-06`). All writes for one attempt are serialised by a row lock on the attempt inside a tenant-bound transaction on the single AWBMS writer; this is the single-writer authority that this document sets as a design constraint for delivery. Offline or LAN authority of any other kind is only an ADR candidate (section 10).

### 3.2 Actors

| Actor (data design code) | Delivery operations (section 9.1) | AWBMS actor class | Notes |
|---|---|---|---|
| Participant (`PA`) | `API-QB-CBT-001`…`009`, `016` | `H` via broker | Own attempts only; practice and formative in the first slice |
| Proctor (`PR`) | `API-QB-CBT-010`, `011`, `012` | `H` | Deferred; counts only, never answers or keys |
| Exam administrator (`EA`) | `API-QB-CBT-013` | `H` | Deferred; accommodation category, no diagnosis |
| Privileged approver (`AP`) | `API-QB-CBT-014` | `H` with step-up | Deferred; late-response acceptance |
| Guardian (`GU`) | `API-QB-CBT-015` | `H` via federated login | Deferred; linked child, released results only |
| System actor (`SY`) | none over HTTP | worker | Scoring, expiry finalization, feedback computation (section 7) |

### 3.3 Practice-first slice (DEC-009)

Whether delivery belongs in the first slice at all is for issue #21 (`OQ-QB-CBT-01`); the table defines what it would contain. "P" is the practice and formative slice; "S" is summative and high-stakes, `DEFERRED-by-DEC-009` (trigger: an accepted workload profile and the AWBMS Gate 9).

| Capability | Slice P (candidate) | Slice S (deferred) |
|---|---|---|
| Purposes served | practice, formative | summative, high-stakes |
| Timer | `none` or `advisory` (shown, not enforced) | `enforced`, server refuses after deadline |
| Start, item projection, autosave, flags, submit, receipt | complete (`API-QB-CBT-001`…`007`, `016`) | same operations plus approval and window checks |
| Feedback | per policy, immediate allowed (`API-QB-CBT-008`, `009`) | after release only |
| Accommodations | self-service display settings, client side | recorded category, approver, extra time (`ALG-QB-CBT-009`) |
| Proctor roster, incidents, time extension | none | outline |
| Late response handling | not applicable (no enforced deadline) | option (b) of `OQ-QB-CBT-04`, outline |
| Result release, regrade, appeal, guardian view | none (practice never reaches B03) | outline, data design `D` tables |
| Offline or LAN authority | none; client buffer only | ADR candidate, options in section 10 |
| Workload | per-school, self-paced, no synchronised start (`WLD-QB-CBT-01`, `02`) | per-school exam window, synchronised bursts (`WLD-QB-CBT-03`…`06`) |

### 3.4 Tenant delivery policy candidates

These are the settings a school would configure per exam form version or as a tenant default. Every value is `(set by owner; not yet set)`; the table fixes only the shape, so that the contract can carry the result.

| ID | Policy | Shape | Where it surfaces |
|---|---|---|---|
| `POL-QB-CBT-01` | Time policy | `none`, `advisory`, `enforced`; duration in minutes (`DLT-QB-CBT-01`) | `timer.mode`, deadline |
| `POL-QB-CBT-02` | Warning thresholds | list of remaining seconds | `timer.warningThresholdsSeconds`; stored per `DLT-QB-CBT-09` |
| `POL-QB-CBT-03` | Attempt limit | integer or unlimited, per purpose | `AWQS_ATTEMPT_LIMIT_REACHED`; `REQ-QB-CBT-014`, `DLT-QB-CBT-09` |
| `POL-QB-CBT-04` | Feedback policy | `immediate`, `after_submit`, `after_release` (exists in the data design) | `feedbackPolicy` |
| `POL-QB-CBT-05` | Retry after feedback | allow or lock the item after feedback is shown (`OQ-QB-CBT-06`) | feedback and response rules |
| `POL-QB-CBT-06` | Network slack | seconds added to an enforced deadline for acceptance | `ALG-QB-CBT-002`; `DLT-QB-CBT-09` |
| `POL-QB-CBT-07` | Late handling | options a, b, c of `OQ-QB-CBT-04` | `ALG-QB-CBT-006` |
| `POL-QB-CBT-08` | Accommodation eligibility and approvers | owner rules (`BLK-QB-010` of the PRD) | `ALG-QB-CBT-009` |
| `POL-QB-CBT-09` | Resume and device rule | multi-device allowed or single device lease (`OQ-QB-CBT-09`) | `ALG-QB-CBT-005` |
| `POL-QB-CBT-10` | Prefetch window and poll interval | next items prefetched; status poll seconds | `ALG-QB-CBT-007`, `011` |
| `POL-QB-CBT-11` | Answer size limits | maximum text length per item type | `ResponseSubmission` |
| `POL-QB-CBT-12` | Retention class and notice version | references required before opening (`REQ-QB-DSC-026`) | `noticeVersionRef` |

## 4. Derived requirements

These requirements extend `REQ-QB-DSC-nnn`; each has a scenario in section 13. "Pri" is a proposed MoSCoW priority, not a decision.

| ID | Requirement | Refines | Pri | TST |
|---|---|---|---|---|
| `REQ-QB-CBT-001` | The system SHALL decide acceptance of every answer and every submission by a server-held deadline and server time, never by a client-supplied time. | `019`, `034` | Must | 011, 012 |
| `REQ-QB-CBT-002` | The system SHALL acknowledge an answer only after it is durably committed and SHALL return the stored sequence. | `020` | Must | 006 |
| `REQ-QB-CBT-003` | The system SHALL keep the answer with the highest client sequence as current and SHALL refuse a lower sequence, or the same sequence with different content, without changing any stored answer. | `020` | Must | 007, 008 |
| `REQ-QB-CBT-004` | The system SHALL create at most one final receipt per attempt however many submit requests arrive, concurrently or later, with whatever keys, and SHALL return that receipt to each. | `050` | Must | 016, 017, 018 |
| `REQ-QB-CBT-005` | The system SHALL let a participant resume an own in-progress attempt on the same or another device with every acknowledged answer present, and SHALL let a participant who does not know the attempt identifier find the attempt or its receipt without creating another attempt. | `020`, `050` | Must | 009, 010, 043, 044 |
| `REQ-QB-CBT-006` | The system SHALL serve item content to a participant only from the allowlisted projection and SHALL NOT include any key-bearing or staff-only field in it. | `023` | Must | 002, 004, 005 |
| `REQ-QB-CBT-007` | The system SHALL answer a request for another participant's or another tenant's attempt exactly as for a missing attempt. | `028` | Must | 001 |
| `REQ-QB-CBT-008` | The system SHALL NOT capture camera, screen, biometric or focus-loss data by default and SHALL NOT change an attempt, a score or a participant's standing automatically from a monitoring or AI signal. | `051` | Must | 035 |
| `REQ-QB-CBT-009` | The system SHALL treat an answer arriving after finalization as not stored, and SHALL accept a late response only through a privileged, independently approved, audited override that creates no second receipt. | `034` | Must (S) | 033 |
| `REQ-QB-CBT-010` | The system SHALL keep item text, answers, keys and participant names out of logs, metrics, events and error bodies. | `023`, `038` | Must | 025 |
| `REQ-QB-CBT-011` | The system SHALL refuse overload with a retry hint and SHALL NOT apply a write halfway. | `050` | Must | 024 |
| `REQ-QB-CBT-012` | The system SHALL apply an accommodation to the deadline before the attempt starts and SHALL NOT move the deadline of an attempt in progress backwards. | `034` | Must (S) | 031, 032 |
| `REQ-QB-CBT-013` | The system SHALL keep exactly one write authority per attempt; any client or edge buffer holds unsent input only and no key-bearing content. | `020`; AWQS section 5 | Must | 038, 039 |
| `REQ-QB-CBT-014` | The system SHALL refuse to start an attempt of a practice or formative form version once the attempt limit set for that form version is reached. | none: the PRD has no attempt-limit requirement; candidate (`POL-QB-CBT-03`) | Could | 013, 046 |

## 5. Threat model delta and privacy-assessment input

### 5.1 Threats

This section adds to the AWBMS threat model, the AWQS security list (standard section 5) and the data design threats `THR-QB-001`…`017` (which it names where it refines them). Every mitigation is a design candidate; none is tested.

| ID | Threat | Parent | Mitigation (candidate) | Residual or status |
|---|---|---|---|---|
| `THR-QB-CBT-001` | Key or hidden data reaches a participant through the delivery path: item DTO, feedback path, error body, timing, header, event, cache | `THR-QB-001`, `002` | Allowlist projection, closed schemas, separate feedback path, coded errors (`ALG-QB-CBT-007`, `008`); `TST-QB-CBT-002`, `004`, `020` | New fields are absent until allowlisted; schema probes executed, runtime `NOT_RUN` |
| `THR-QB-CBT-002` | Exfiltration of exam content: bulk scraping, prefetch of the whole form, shared account, photograph of the screen, content visible before the window | `THR-QB-003` | Per-item fetch after start, no bulk endpoint, bounded prefetch, rate limits, pool separation | Photographing a screen cannot be prevented; accepted residual |
| `THR-QB-CBT-003` | Cross-tenant or cross-participant access: guessed attempt, item or receipt identifier; cache key without tenant; guardian link of another school | `THR-QB-004`, `013` | Tenant from session only, own-attempt predicate, one neutral `NOT_FOUND` body, `Cache-Control: no-store`; `TST-QB-CBT-001` | Neutral timing needs measurement (`TST-QB-CBT-001`) |
| `THR-QB-CBT-004` | Replay and reordering of autosave and submit: old requests, duplicated requests, resubmission after final | `THR-QB-008` | Per-item sequence rules, compare-and-set finalization, one receipt (`ALG-QB-CBT-003`, `004`) | Platform key window is 24 hours; domain uniqueness is the real guard |
| `THR-QB-CBT-005` | Tampering: client-supplied time, score, order, tenant or sequence; forged acknowledgement manifest; altered body in transit | `THR-QB-007` | Server time, server order, tenant from session, manifest treated as a claim and compared with stored rows (an over-claim raises one rate-limited alarm per attempt), TLS (platform) | A participant can still send a wrong answer; that is not tampering |
| `THR-QB-CBT-006` | Impersonation: stolen session, shared device, another person taking the attempt, token in a browser | `THR-QB-013` | Session held by the consumer broker, short idle expiry, own-attempt predicate; no biometrics by default | Sit-in impersonation is a proctoring matter, not solved by software |
| `THR-QB-CBT-007` | Proctoring and monitoring privacy: capture of camera, screen or biometrics; accommodation labels shown to others; incident notes about a child; roster showing answers | `THR-QB-017` | No capture by default; roster counts only; coded accommodation category, label visibility undecided (`BLK-QB-018` of the UX plan) | Any later capture needs its own assessment and decision |
| `THR-QB-CBT-008` | Automatic punitive decision from an AI or integrity signal (focus loss, device change, answering speed) harms a child on a false positive | AWQS section 5 | No such signal collected in slice P; no automatic state change from any signal; human decision, audited | Policy for slice S is open (`BLK-QB-CBT-08`) |
| `THR-QB-CBT-009` | Lost or overwritten acknowledged answer by a race: two devices, retries, failover, restart | `THR-QB-008` | Commit before acknowledgement, append-only responses, highest sequence wins, manifest check at submit, client keeps the last acknowledged answers until a receipt (`COB-QB-CBT-09`) so a lost answer can be resent, no automatic promotion of a second writer | Total storage or site loss is outside the guarantee (`VF-QB-CBT-14`) |
| `THR-QB-CBT-010` | Time manipulation: device clock change, network pause, suspend; insider extends time or accepts late answers selectively | `THR-QB-006` | Absolute server deadline, no pause, extensions and late acceptance privileged, reasoned, audited, independent approval | Colluding insiders are limited by audit review only |
| `THR-QB-CBT-011` | Overload and retry storm at start, reconnect and submit; non-exam traffic starves answer writes; unfair admission | `THR-QB-008` | Jittered backoff and `Retry-After` (`COB-QB-CBT-03`), `EC-A` quota, request for reserved capacity (`BLK-QB-CBT-09`), load test (section 14) | Capacity unknown; no benchmark |
| `THR-QB-CBT-012` | Receipt abuse: guessable or forged receipt, receipt that reveals a score, receipt used as a credential | `THR-QB-008` | Random identifier, no score or content in it, no access granted by it, read only by the owner session | Digest construction is a candidate (`OQ-QB-DM-11`) |
| `THR-QB-CBT-013` | Logs, metrics, events, crash reports or analytics leak item text, answers or child identity | `THR-QB-013` | Identifiers only in events and logs, no third-party analytics in the participant client, redaction (`COB-QB-CBT-08`); `TST-QB-CBT-025` | Consumer code is outside AWBMS control |
| `THR-QB-CBT-014` | Delivery insider alters attempt state: voids attempts, extends time or accepts late answers for chosen participants | `THR-QB-006` | Separate permissions, reason mandatory, step-up for acceptance, audit rows, independent approver | One-person schools cannot separate duties (`OQ-QB-DM-10`) |
| `THR-QB-CBT-015` | Offline or LAN: keys on a device, local queue theft, dual writers after a link loss, replay at reconnect, wrong authority handover | AWQS section 5 | No keys on devices, unsent input only, single writer, fenced epochs if an edge is ever approved (section 10) | Edge options need an ADR; not designed here |
| `THR-QB-CBT-016` | Media abuse: shared signed link, hotlinking, public CDN or static copy, media of another tenant, missing text equivalent | `THR-QB-016` | Time-limited tenant-bound reference after authorisation, no public listing, required `altText` | The media registry and storage port are `BLK-QB-DM-10` |
| `THR-QB-CBT-017` | Over-collection of children's data: device fingerprint, address, location, heartbeats, typing dynamics | `THR-QB-013` | Data minimisation list in `DPIA-QB-003` | Platform request logs are outside this document |
| `THR-QB-CBT-018` | Session lifetime versus a long attempt: idle expiry during reading, absolute expiry, forced re-login on a shared device | `THR-QB-013` | Status poll and autosave refresh the session; re-login keeps the local queue and resumes (`ALG-QB-CBT-005`) | Whether every authenticated request refreshes idle expiry is read at the pin (`VF-QB-CBT-05`) but is not a contract |
| `THR-QB-CBT-019` | Feedback enumeration: unlimited attempts with immediate feedback teach the key of items that should stay confidential | `THR-QB-001` | Practice banks are public by definition; confidential pools never served under `immediate` (`INV-QB-022`); lock option `OQ-QB-CBT-06` | If pool separation fails, practice leaks exam items |

### 5.2 Privacy-assessment input

This is input for the data-protection impact assessment, not the assessment. Under DEC-006 the AWBMS maintainers own that assessment for school modules; the lawful basis, controller status, retention periods and guardian notice are `PENDING` for a legal reviewer and a privacy officer (`BLK-QB-CBT-08`).

| ID | Topic | Input from this design | Status |
|---|---|---|---|
| `DPIA-QB-001` | Data inventory of delivery | Participant principal reference, attempt metadata, answers (children's work), timestamps, receipt, score revisions, coded accommodation category (S), proctor incident notes (S), platform request metadata. No camera, screen, biometric or location data | CANDIDATE |
| `DPIA-QB-002` | Purposes | Delivering and recording an attempt, scoring, receipt, appeal evidence. Not profiling or behavioural scoring | CANDIDATE |
| `DPIA-QB-003` | Minimisation | No integrity heartbeat, no device fingerprint, no focus-loss telemetry in slice P; liveness for proctors (S) is a last-seen time only | CANDIDATE |
| `DPIA-QB-004` | Children and guardians | Learners are children; participant notice version pinned before opening (`REQ-QB-DSC-026`); notice wording in plain Indonesian; guardian consent where applicable | `PENDING` legal |
| `DPIA-QB-005` | Lawful basis and controller | Not analysed; school and foundation roles undefined | `PENDING` legal and privacy officer |
| `DPIA-QB-006` | Retention | Classes `RC-QB-05`, `RC-QB-06` of the data design; periods `(set by owner; not yet set)`; practice results short-lived; erasure after restore is open (`BLK-OPS-15` of the readiness plan) | `PENDING` |
| `DPIA-QB-007` | Automated decisions | Objective scoring is computation; no consequential or punitive decision is automatic; release and regrade are human decisions. Legal characterisation not made | `PENDING` legal |
| `DPIA-QB-008` | Monitoring proportionality | Invasive proctoring is off by default; any later capture needs a separate assessment and decision | CANDIDATE |
| `DPIA-QB-009` | Recipients and processors | AWBMS operators, consumer servers that carry session and content in transit, a media storage provider if admitted; no responses go to an AI service or to client analytics | `PENDING` (processor terms) |
| `DPIA-QB-010` | Security measures | Section 5.1 mitigations; keys separated from content; encryption in transit and at rest are platform facts not verified here | CANDIDATE |
| `DPIA-QB-011` | Data-subject rights | Access to own answers and results (`UI-QB-008`); correction through regrade and appeal; erasure subject to retention and legal hold | `PENDING` |
| `DPIA-QB-012` | Hosting and transfers | Deployment and hosting location undecided; no statement made | `PENDING` |
| `DPIA-QB-013` | Incident handling | Roles, severity scale and notification duties not set (`BLK-OPS-14` of the readiness plan); `AWQS_ACK_MISSING` is proposed as a suspected-loss signal, raised at most once per attempt and rate-limited, because the manifest is a client claim; an operator sets the severity after comparing with backups | `PENDING` |

## 6. Business impact analysis for delivery

This refines `BIA-02` of the readiness plan, which treated CBT as one class, by splitting it at DEC-009. Losses are candidate analysis by the author; no school process owner confirmed them (`BLK-QB-CBT-02`). Recovery time objective (RTO) and recovery point objective (RPO) are `(set by owner; not yet set)` for every class.

| ID | Delivery class | Impact if unavailable | Impact if data lost | Time sensitivity | RTO / RPO |
|---|---|---|---|---|---|
| `BIA-QB-CBT-01` | Practice (self-paced, public bank) | Learners retry later; low harm; no grade effect | Lost practice answers are an annoyance; a lost result harms no grade | Evenings, before tests | owner-set / owner-set |
| `BIA-QB-CBT-02` | Formative (teacher-set, may count by teacher policy) | A lesson activity is postponed; teacher may fall back to paper | Lost answers may change a teacher's formative judgement | Lesson time | owner-set / owner-set |
| `BIA-QB-CBT-03` | Summative or high-stakes (deferred) | A scheduled exam cannot proceed; hundreds of learners are affected at once | Lost acknowledged answers invalidate fairness; duplicate finalization is a correctness failure | Fixed exam windows | owner-set / owner-set |
| `BIA-QB-CBT-04` | Feedback and score summary (practice, formative) | Learner waits; attempt unaffected | A recomputable result is lost; recompute from stored answers | After submit | owner-set / owner-set |
| `BIA-QB-CBT-05` | Proctor monitoring (deferred) | Proctors lose live status; exam may continue | Incident notes lost; audit trail impaired | During an exam | owner-set / owner-set |

**Failure model for the acknowledged-answer guarantee (candidate).** The hypothesis is that no acknowledged answer is lost (`MET-QB-007` of the PRD, hypothesis zero). It is stated against this failure model, not beyond it.

| Failure | Expected behaviour | Evidence needed |
|---|---|---|
| Client crash or device replaced | Resume from server state on any device; unsent local answers may be lost, which the participant is told | `TST-QB-CBT-009`, `038` |
| Network loss, short or long | Answers shown as not saved; retried with jitter; acknowledged answers unaffected | `TST-QB-CBT-009`, `RCT-QB-CBT-03` |
| API process crash or restart | Committed answers survive; timer continues from the absolute deadline | `TST-QB-CBT-010`, `RCT-QB-CBT-01` |
| Database restart or failover | No automatic promotion of a second writer; loss bounded by the database RPO | `RCT-QB-CBT-02`, `04` |
| Worker or outbox lag | Feedback `pending`; no duplicate score revision | `RCT-QB-CBT-06` |
| Server clock jump | Decisions follow the server clock; monitor and alert; behaviour recorded, no claim | `RCT-QB-CBT-08` |
| Total storage or site loss | Outside the guarantee (`VF-QB-CBT-14`); restore drill measures what is recoverable | `RCT-QB-CBT-04` |

## 7. Attempt state machine and algorithms

Algorithms are behaviour, not pseudocode. They reuse `ALG-QB-007` (order) and `ALG-QB-008` (projection) of the data design without repeating them. Points arithmetic is that of the data design. Every worked value is synthetic.

### 7.1 States and edges

The stored `attempts.state` is that of the data design. The delivery edges are:

| Edge | From to | Trigger and actor | Guard | Effect |
|---|---|---|---|---|
| A1 | none to `in_progress` | `startAttempt`, participant | Form version published and open; purpose in the slice; not PAUD; attempt limit; notice version matches | Attempt row, attempt items with fixed positions, deadline, attempt seed |
| A2 | `in_progress` to `in_progress` | `saveResponse`, `setItemFlag`, participant | Own attempt; deadline rule; sequence rule | Append-only response row, counters; acknowledgement after commit |
| A3 | `in_progress` to `submitted` | `submitAttempt`, participant | Confirmed; manifest verified; compare-and-set on state | Receipt, outbox event, audit |
| A4 | `in_progress` to `expired` | Server, on a write or submit after the deadline or by the sweeper, never by a read; enforced mode only | `now` after the effective deadline | Receipt with kind `server_timeout`, outbox event, audit |
| A5 | `in_progress` to `void` | Staff (deferred) | Permission, reason | Audit; no receipt to the participant in this candidate; the participant's reads answer `NOT_FOUND` |

```mermaid
stateDiagram-v2
  [*] --> in_progress : A1 start or resume
  in_progress --> in_progress : A2 save answer or flag
  in_progress --> submitted : A3 participant submit
  in_progress --> expired : A4 server finalizes at deadline
  in_progress --> void : A5 staff void, deferred
  submitted --> [*]
  expired --> [*]
  void --> [*]
```

The diagram shows that an attempt has one live state and three terminal states, that only A3 and A4 create a receipt, and that nothing leaves a terminal state: a later late-response acceptance is a score revision, never a reopening.

### 7.2 Algorithms

**`ALG-QB-CBT-001` Start or resume.** Operation `startAttempt` (`API-QB-CBT-001`). (1) Authorise `awqs:attempt.take` for the session principal; the tenant is the session's. (2) Check the form version is published and open, its purpose is practice or formative (a summative or high-stakes form is refused with `AWQS_ATTEMPT_NOT_OPEN`, reason `purpose_not_in_slice`), the class group is not early childhood (`REQ-QB-DSC-003`), and `noticeVersionRef`, when sent, equals the pinned notice. (3) In one transaction look for an `in_progress` attempt of this principal on this form version. If it is past its enforced deadline, finalize it first as A4 (`ALG-QB-CBT-002`) and continue as if none were in progress; otherwise return it with `resumed` true (status 200). (4) Check the attempt limit (`REQ-QB-CBT-014`, `AWQS_ATTEMPT_LIMIT_REACHED`), insert the attempt with the next `attempt_no`, positions for every attempt item, the deadline (`ALG-QB-CBT-002`) and the order seed (`ALG-QB-007`), and return status 201. (5) Audit and commit. The `Idempotency-Key` makes a double click a replay; the in-progress rule makes a second intent a resume. Two simultaneous intents with different keys both reach step 4; the unique triple (form version, participant, attempt number) lets one insert win, and the loser catches the unique violation, re-runs step 3 in a new transaction and returns the winner's attempt with `resumed` true, so the outcome is one attempt (`TST-QB-CBT-046`). A partial unique index on one `in_progress` attempt per participant and form version would make the guarantee structural (`DLT-QB-CBT-13`). A participant who does not know the attempt identifier calls `listOwnAttempts` (`API-QB-CBT-016`) rather than `startAttempt`, because a start after a final attempt creates another attempt when the limit allows.

**`ALG-QB-CBT-002` Authoritative timer.** (1) The only time source is the clock of the single writer's database (`clock_timestamp()`, as AWBMS does for event times), not the clock of an application instance; a device clock is never read by a decision (`REQ-QB-CBT-001`). (2) `base_deadline = started_at + duration`; with an accommodation `adjusted_deadline = started_at + duration x (1 + p/100)` or `+ m minutes`; each proctor extension adds minutes; the effective deadline is the largest of these and never decreases (`REQ-QB-CBT-012`). (3) Every response of `startAttempt`, `getAttempt` and `saveResponse` carries a timer snapshot with `serverTime` and `remainingSeconds`; item, flag, receipt, feedback and score responses do not. The client shows `remainingSeconds` minus the local time since the last snapshot and resynchronises on each snapshot (`COB-QB-CBT-07`), so a changed device clock changes nothing the server decides. (4) Acceptance in `enforced` mode: an answer or submission is accepted when `server_now <= effective_deadline + slack`; `advisory` and `none` never refuse. (5) Expiry is evaluated on a write or submit (any write or submit after the deadline finalizes the attempt in the same transaction) and by a sweeper job; both use the compare-and-set of `ALG-QB-CBT-004`, so exactly one finalization happens (`TST-QB-CBT-040`). A read never finalizes: `getAttempt` after an enforced deadline reports `remainingSeconds` 0 and the unchanged state, so a read stays safe and needs no audit row, and the next write or the sweeper finalizes (`TST-QB-CBT-045`). (6) There is no pause: losing the network does not stop the clock; the proctor extension is the only compensation (slice S). (7) Warning thresholds come from the policy; the client warns once per threshold, not per second (`REQ-QB-DSC-049`).

**`ALG-QB-CBT-003` Autosave with a response sequence.** Operation `saveResponse` (`API-QB-CBT-004`). (1) Authorise own attempt; otherwise answer `NOT_FOUND`. (2) Begin a tenant-bound transaction and lock the attempt row. (3) If the state is terminal answer `AWQS_ATTEMPT_FINALIZED`; if the mode is `enforced` and the deadline passed, finalize as in A4 and answer `AWQS_DEADLINE_PASSED`: the finalization is committed, the answer is refused and nothing is stored. (4) Validate the answer against the projection of this attempt item: option identifiers belong to the item, the kind matches `responseShape`, a single choice has at most one identifier, no duplicates; a failure is `VALIDATION_FAILED` with pointers and no echo. (5) Let `cur` be the highest stored sequence of the item (0 if none). If `clientSeq > cur` insert the response row with the server receive time and update the counters; if `clientSeq == cur` and the answer digest is equal return the stored acknowledgement with `replayed` true and write nothing; if `clientSeq == cur` and the digest differs answer `AWQS_RESPONSE_SEQUENCE_REUSED`; if `clientSeq < cur` answer `AWQS_RESPONSE_SEQUENCE_STALE`, both with `details.currentSeq` and nothing stored. (6) Commit, then acknowledge with `ackedSeq`, `savedAt`, `answeredCount` and a fresh timer; no acknowledgement is ever sent for a rolled-back write. Gaps in the sequence are legal because a client may coalesce several edits into the latest one. A lost response or an uncertain commit (`SERVICE_UNAVAILABLE`) is handled by retrying the same sequence: the outcome is a first write or a replay, never a duplicate (`INV-QB-016`). The platform `Idempotency-Key` is not used here; the natural key is (attempt item, sequence) plus the answer digest.

**`ALG-QB-CBT-004` Final submit with exactly one receipt.** Operation `submitAttempt` (`API-QB-CBT-006`). (1) Authorise own attempt; `Idempotency-Key` is required. (2) Lock the attempt row. (3) If the state is already `submitted` or `expired`, return the existing receipt with `alreadyFinal` true; this covers a retry, a second device and a request after expiry. (4) If the state is `in_progress` and the mode is `enforced` and the deadline passed, finalize as A4 and return that receipt (kind `server_timeout`). (5) Verify the acknowledgement manifest: for every entry the stored highest sequence of that item must be at least `ackedSeq`; an entry above the stored value means the server lost an answer it acknowledged, or that the client claim is wrong. The request fails with `AWQS_ACK_MISSING`, nothing changes and the attempt stays open (`THR-QB-CBT-009`). The manifest is a claim of the client and the server keeps no acknowledgement log, so the alarm is a suspected-loss signal, raised at most once per attempt and rate-limited, and an operator decides its severity. The participant is not stuck: the client still holds the last acknowledged answer of every item (`COB-QB-CBT-09`) and resends them with their original sequence numbers, which the server accepts where its stored sequence is lower; the submit is then repeated (`TST-QB-CBT-044`). A stored value above the manifest is normal (the client lost an acknowledgement in transit). (6) Compare-and-set: update the state from `in_progress` only where it still is `in_progress`; exactly one request changes one row, which is what makes the receipt unique. That request creates the receipt (random identifier, a short display code, kind `participant`, time, counts) and an `answersDigest` over the stored rows at that moment (candidate construction: SHA-256 over the position-ordered lines `attemptItemId`, highest sequence, SHA-256 of the canonical answer; canonicalisation per `OQ-QB-DM-11`); the manifest itself is not stored, writes the outbox event `awqs.attempt.finalized` and the audit row, and commits. (7) Respond with the receipt. The receipt carries no score and no answer content. Concurrent requests serialise on the lock; the later ones read the state and return the same receipt. The platform replays the first response for the same key within its window, and may answer `IDEMPOTENCY_IN_FLIGHT` with `Retry-After` to a concurrent identical request; the invariant is at the outcome level: one final row, one receipt, every successful response carrying it. A client must show "submitted" only after it holds a receipt (`COB-QB-CBT-06`). The same key with a changed body (for example a manifest refreshed after a retry) is `IDEMPOTENCY_KEY_REUSED`; the client then reads `getAttemptReceipt`.

```mermaid
sequenceDiagram
  participant C1 as Client first request
  participant C2 as Client retry or second device
  participant API as Delivery API
  participant DB as Single writer database
  C1->>API: submit with key K1
  C2->>API: submit with key K2, second device or new intent
  API->>DB: lock attempt row for request 1
  API->>DB: lock attempt row for request 2, waits
  DB-->>API: request 1 sets submitted, creates receipt R, writes event, commits
  DB-->>API: request 2 resumes, state is submitted, reads R
  API-->>C1: 200 receipt R, alreadyFinal false
  API-->>C2: 200 receipt R, alreadyFinal true
```

The diagram shows that two concurrent submits with different keys serialise on the attempt row, that exactly one creates the receipt, and that the other returns the same receipt. With the same key K1 the platform answers the second request `IDEMPOTENCY_IN_FLIGHT` while the first runs, and the stored first response (`alreadyFinal` false, header `Idempotent-Replayed`) afterwards.

**`ALG-QB-CBT-005` Resume after interruption and client reconciliation.** (1) Triggers: reload, crash, device change, re-login after session expiry, network return. (2) Knowing the attempt identifier, the client calls `getAttempt`; it persists only the attempt identifier locally, never item content. Without an identifier (new device, cleared storage) it calls `listOwnAttempts` for the form version and takes the attempt in progress or the final attempt with its receipt; it calls `startAttempt` only to begin a new attempt, which also resumes an attempt in progress. (3) The server returns state, timer and, for every item, `ackedSeq`; a final attempt leads to `getAttemptReceipt`. After a response with `Idempotent-Replayed: true` the client calls `getAttempt` before it reconciles, because a replay is a stored snapshot (`COB-QB-CBT-10`). (4) Reconciliation rule on the client: a buffered answer with sequence `s` for item `i` is dropped from the retry queue when `s <= ackedSeq(i)`, but the last acknowledged answer of each item stays in memory until a receipt is held (`COB-QB-CBT-09`); otherwise only the highest buffered answer of `i` is resent; a new edit uses `max(local, ackedSeq) + 1`. (5) Item content and the current answer are fetched again (`getAttemptItem`). (6) With two devices on one attempt, both may write; the highest sequence wins; the older device sees a higher `ackedSeq` on its next status poll and shows that the answer changed on another device; a sequence reuse is refused, never merged silently. In slice S a single-device lease is a candidate (`OQ-QB-CBT-09`). (7) Guarantee: every acknowledged answer is returned after any client failure or server restart; unsent local answers are not guaranteed, and the participant is told so (`MSG-QB-CBT-01`). (8) A `401` mid-attempt does not touch the attempt: the client keeps its queue, the participant signs in again outside AWQS, and resume proceeds (`TST-QB-CBT-026`).

**`ALG-QB-CBT-006` Deadline edge cases, late submission and override.** In slice P no deadline is enforced, so the rows below matter for formative `enforced` forms and for slice S.

| Situation | Behaviour |
|---|---|
| Answer received at or before the effective deadline plus slack | Stored and acknowledged |
| Answer received after it, attempt still `in_progress` | Attempt finalized as `expired` in the same transaction; `AWQS_DEADLINE_PASSED`; nothing stored; the participant keeps what was acknowledged |
| Any write after finalization | `AWQS_ATTEMPT_FINALIZED`; nothing stored |
| Submit after finalization | The existing receipt, `finalizationKind` shown |
| Proctor extension before expiry | Adds minutes, reason mandatory, audited (`ALG-QB-CBT-009`) |
| Late-response override, option (b) of `OQ-QB-CBT-04` | Outline: late answers were quarantined; a privileged principal with step-up, a reason and an independent approver accepts them, producing a `policy_correction` score revision; the receipt and attempt state stay unchanged |

Option (a) is the recommended starting point: only extension before expiry, no reopening and no quarantine store (`DLT-QB-CBT-07`).

**`ALG-QB-CBT-007` Item serving and stable order.** Operation `getAttemptItem` (`API-QB-CBT-003`). (1) Authorise own attempt. (2) Read the projection row of the pinned form item (`TBL-QB-033`) and the attempt item. (3) If `option_order` is unset (first presentation), compute it with `ALG-QB-007` and set it once with a conditional update (`WHERE option_order IS NULL`), then read the stored value, so two concurrent first reads converge on one order (`TST-QB-CBT-003`). (4) Build the response only from allowlisted projection fields plus the participant's own `currentAnswer` and flag; the number of correct options of a multiple-choice item is never disclosed. (5) Media references are issued short-lived on each read after authorisation. (6) Item content is fetched one item at a time; a bounded prefetch of the next items is a policy (`POL-QB-CBT-10`) and a trade-off with low-bandwidth use. (7) After finalization the item is served only for a practice or formative form whose feedback policy allows review; otherwise `AWQS_ATTEMPT_FINALIZED` (this needs `DLT-QB-CBT-08`). (8) Every response is `Cache-Control: no-store`.

**`ALG-QB-CBT-008` Feedback delivery per policy.** Operations `getItemFeedback` and `getAttemptScoreSummary` (`API-QB-CBT-008`, `009`). (1) Authorise own attempt and `awqs:feedback.view` or `awqs:result.read`. (2) Check the form feedback policy: `immediate` serves item feedback once the item has an acknowledged response; `after_submit` only once the attempt is final; `after_release` is not served here; otherwise `AWQS_FEEDBACK_NOT_AVAILABLE` with reason `policy`. (3) The correctness and explanation are computed by a path separate from item reading; the participant role has no read of any key table (`INV-QB-021`). Candidate path: a worker scores each response (option (a) of `OQ-QB-DM-02`); the contract is neutral and answers `pending` until done. The stored result row holds only correctness, points and `based_on_seq`; the explanation text is read at feedback time by a system context (option (b), which needs an AWBMS decision) because the data design §4.3 says an explanation is never a stored row the participant reads. If the owner prefers to store the explanation with the result, §4.3 and `INV-QB-021` must name that table as the separate feedback path (`DLT-QB-CBT-04`, `BLK-QB-CBT-05`). (4) Feedback names `basedOnSeq`; if the stored highest sequence of the item is higher, the answer is `pending` for the new sequence, so feedback never describes an answer the participant has replaced. (5) A practice or formative result is never an input to B03 (`REQ-QB-DSC-002`, `INV-QB-020`). (6) Whether showing feedback locks the item is `OQ-QB-CBT-06`.

**`ALG-QB-CBT-009` Accommodations (slice S).** A recorded accommodation is read in the start transaction. Extra time sets `adjusted_deadline` at start (`ALG-QB-CBT-002`) and `timer.adjusted` is true, visible to the participant and the proctor (`REQ-QB-DSC-034`); a change after the start only happens through a proctor extension with a reason. Keyboard and screen-reader mode and display settings are client side and need no server data in slice P. The record holds a coded category and an approver; there is no diagnosis, medical or free-text field (`INV-QB-028`). Eligibility and approvers are `POL-QB-CBT-08`.

**`ALG-QB-CBT-010` Audit, events and the regrade hook.** (1) Audit rows are written in the same transaction for start, finalization (participant or timeout), void, extension, late acceptance, accommodation changes and for every failed lookup of an attempt identifier, without stating the cause because a hidden object and an unknown identifier cannot be told apart under the tenant fence (`TST-QB-DM-009`; rate-limited so that guessing identifiers cannot flood the audit); whether each autosave also gets one is `OQ-QB-CBT-08`. (2) Finalization writes the outbox event `awqs.attempt.finalized`; the scoring job creates score revision 1 (`INV-QB-018`). (3) Responses are append-only with `INSERT` only for the application role (`RLS-QB-005`), so a regrade (`ALG-QB-009`) reads exactly what was acknowledged; after finalization nothing writes a response. (4) The receipt digest lets an appeal check that the stored set at finalization is the one that was digested; it does not prove what the client manifest claimed, which is not stored. (5) A late-accepted response is a separate record and a `policy_correction` revision. Events are in section 8.4.

**`ALG-QB-CBT-011` Client retry and local buffer (consumer obligation).** The consumer keeps unsent answers in memory, optionally in encrypted local storage limited to answers (never keys or item text), one queue entry per item (coalesced), retries with full jitter between a base and a cap (both `(set by owner; not yet set)`), honours `Retry-After`, never retries in a tight loop, polls `getAttempt` at an owner-set interval (which also keeps the session alive, `VF-QB-CBT-05`), flushes before the final submit, shows the true save state, keeps the last acknowledged answer per item until it holds a receipt (`COB-QB-CBT-09`), and on `AWQS_ACK_MISSING` stops, keeps its state, shows the message of `MSG-QB-CBT-05`, resends the retained acknowledged answers with their original sequence numbers and submits again. A request definitively refused is not resubmitted automatically; a lost-response retry of the same intent uses the same key and the same body; a changed body takes a new key only after `getAttemptReceipt` shows no receipt.

## 8. Actor and error contract

### 8.1 Permission and ownership map

Permission keys are those of the data design (section 9.2 there). The ownership rule is the `SELF` predicate: the attempt belongs to the session principal. Keys marked "proposed" do not exist yet and are listed in `DLT-QB-CBT-05`.

| Operation | Permission key | Existing PERM | Ownership | Idempotency key | Audit |
|---|---|---|---|---|---|
| `startAttempt` | `awqs:attempt.take` | `PERM-QB-031` | self | required | start |
| `getAttempt`, `getAttemptReceipt`, `listOwnAttempts` | `awqs:attempt.read-own` | `PERM-QB-032` | self | no | none |
| `getAttemptItem`, `saveResponse`, `setItemFlag`, `submitAttempt` | `awqs:attempt.take` | `PERM-QB-031` | self | submit only | per `ALG-QB-CBT-010` |
| `getItemFeedback` | `awqs:feedback.view` | `PERM-QB-014` | self | no | none |
| `getAttemptScoreSummary`, `getReleasedResult` | `awqs:result.read` | `PERM-QB-038` | self; linked guardian (S) | no | none (S: audited) |
| `listProctorRoster` | `awqs:attempt.monitor` | `PERM-QB-033` | assigned room | no | read |
| `extendAttemptTime` | `awqs:attempt.extend-time` | `PERM-QB-034` | assigned room | required | extension |
| `recordProctorIncident` | `awqs:attempt.record-incident` | proposed | assigned room | required (a retry must not duplicate the note) | incident |
| `setAccommodation` | `awqs:accommodation.manage` | `PERM-QB-035` | tenant staff | natural: last write wins per form version and participant | accommodation |
| `acceptLateResponses` | `awqs:attempt.accept-late` | proposed, privileged | tenant staff, step-up | required | late acceptance |

### 8.2 Error taxonomy

The sixteen base codes are used unchanged (`VF-QB-CBT-01`); the OpenAPI file carries a local copy and a script check compares it with the reading (`SPC-QB-CBT-06`). AWQS adds nine candidate codes, each mapped onto an AWBMS category. An AWBMS client that does not know them treats them as their HTTP status class. The alternative is no new code at all, using `UNPROCESSABLE` or `RESOURCE_CONFLICT` with a coded `details.reason`. The recommendation is to keep both: the AWQS code for programmatic branching and `details.reason` for finer reasons. Whether prefixed domain codes are acceptable to the AWBMS maintainers is `DLT-QB-CBT-06`.

| Code | HTTP | Category | When | Client action |
|---|---|---|---|---|
| `AWQS_ATTEMPT_NOT_OPEN` | 422 | domain | Form not published, not open, purpose not in the slice, early-childhood class group | Show that the exam is not open |
| `AWQS_ATTEMPT_LIMIT_REACHED` | 422 | domain | Attempt limit of the form reached | Show the limit |
| `AWQS_ATTEMPT_FINALIZED` | 409 | domain | Write or read of content after finalization | Fetch the receipt |
| `AWQS_ATTEMPT_NOT_FINAL` | 409 | domain | Receipt or summary requested before finalization | Wait; no retry loop |
| `AWQS_DEADLINE_PASSED` | 422 | domain | Answer after an enforced deadline; attempt finalized as `expired` | Fetch the receipt |
| `AWQS_RESPONSE_SEQUENCE_STALE` | 409 | domain | Lower sequence than stored | Drop the buffered entry; resync |
| `AWQS_RESPONSE_SEQUENCE_REUSED` | 422 | domain | Same sequence, different answer | Fetch the item; ask the participant |
| `AWQS_ACK_MISSING` | 409 | domain | Manifest above stored sequence at submit; suspected loss, one rate-limited alarm per attempt | Stop, keep state, resend the retained acknowledged answers, submit again; contact staff if it repeats |
| `AWQS_FEEDBACK_NOT_AVAILABLE` | 422 | domain | Policy forbids feedback now | Do not show feedback |

Mapping of outcomes: another participant's or tenant's object, an unknown route and a hidden object all give `NOT_FOUND` with one body (`REQ-QB-CBT-007`); an attempt that staff voided answers `NOT_FOUND` to the participant; a missing permission gives `FORBIDDEN` without naming the layer; `401` is one body for every cause; every refusal is `Cache-Control: no-store` and carries the correlation identifier; load refusals carry `Retry-After`.

**Participant message candidates** (Indonesian with English gloss; pre-UXT, not validated with learners).

| ID | Situation | Indonesian | English gloss |
|---|---|---|---|
| `MSG-QB-CBT-01` | Not saved, retrying | Jawaban belum tersimpan. Kami mencoba lagi. Jawaban Anda tetap di layar. | Answer not saved yet. We are retrying. Your answer stays on screen. |
| `MSG-QB-CBT-02` | Busy | Layanan sedang sibuk. Jawaban Anda tetap di layar dan akan dicoba lagi. | The service is busy. Your answer stays on screen and will be retried. |
| `MSG-QB-CBT-03` | Session ended | Sesi berakhir. Masuk kembali; jawaban yang sudah tersimpan tidak hilang. | Session ended. Sign in again; saved answers are not lost. |
| `MSG-QB-CBT-04` | Deadline passed | Waktu telah habis. Jawaban yang sudah tersimpan telah dicatat. | Time is over. The answers that were saved have been recorded. |
| `MSG-QB-CBT-05` | Ack missing | Pengiriman dihentikan karena data belum cocok. Jangan tutup halaman ini dan hubungi guru atau pengawas. | Submission stopped because the data does not match. Do not close this page and contact your teacher or proctor. |
| `MSG-QB-CBT-06` | Already final | Ujian ini sudah dikirim. Jawaban tidak dapat diubah. | This exam was already submitted. Answers cannot be changed. |
| `MSG-QB-CBT-07` | Limit reached | Batas percobaan latihan ini sudah tercapai. | The attempt limit of this practice is reached. |
| `MSG-QB-CBT-08` | Not open | Latihan ini belum dibuka. | This practice is not open yet. |
| `MSG-QB-CBT-09` | Feedback unavailable | Pembahasan belum tersedia untuk latihan ini. | Feedback is not available for this practice. |

### 8.3 Consumer obligations

These are candidates addressed to the consuming screens, in the spirit of AWBMS step 8 section 7; they are also listed in the OpenAPI file. Whether a consumer honours them is for a walkthrough, which is `NOT_RUN`.

| ID | Obligation | Aligns with |
|---|---|---|
| `COB-QB-CBT-01` | Keep the session token on the consumer server; the device holds only the consumer cookie | AWBMS `CO-05` |
| `COB-QB-CBT-02` | Fresh `Idempotency-Key` per user intent; reuse only for retries of that intent | AWBMS `CO-10` |
| `COB-QB-CBT-03` | Honour `Retry-After`; jittered retries; bounded queue | AWBMS `CO-11` |
| `COB-QB-CBT-04` | Treat every response as private; no shared or persistent cache of item content, answers or feedback | AWBMS `CO-12` |
| `COB-QB-CBT-05` | Save state is true to the last acknowledgement; keep an unsent answer on screen | `REQ-QB-DSC-020` |
| `COB-QB-CBT-06` | Flush and send the manifest before final submit; show "submitted" only with a receipt; on `AWQS_ACK_MISSING` resend retained answers and submit again | `ALG-QB-CBT-004` |
| `COB-QB-CBT-07` | Clock from `serverTime` and `remainingSeconds` of the latest `startAttempt`, `getAttempt` or `saveResponse` response; the device clock only ticks | `ALG-QB-CBT-002` |
| `COB-QB-CBT-08` | No item text, answer or feedback in analytics, crash reports or console output | `THR-QB-CBT-013` |
| `COB-QB-CBT-09` | Keep the last acknowledged answer of every item in memory until a receipt is held; dropping it from the retry queue is not dropping this copy | `ALG-QB-CBT-005` |
| `COB-QB-CBT-10` | After any response with `Idempotent-Replayed: true`, call `getAttempt` before reconciling | `ALG-QB-CBT-005` |

### 8.4 Events

Events follow the AWBMS envelope (identifier, tenant, per-tenant sequence, name, schema version, aggregate, occurrence time, correlation, privacy class, payload) and carry identifiers only. They are outlines; no AsyncAPI file is produced here. The AWBMS envelope also carries a causation identifier, which a producer fills when an event follows another. Issue #20 reads submitted and `expired` attempts and decides by its own rule which count in a cohort; the `finalizationKind` of `EVT-QB-CBT-02` is what it needs from delivery.

| ID | Event name | Outbox or audit only | Payload (identifiers and counts) | Consumers | Privacy class |
|---|---|---|---|---|---|
| `EVT-QB-CBT-01` | `awqs.attempt.started` | audit only | attempt, form version | none | `R` |
| `EVT-QB-CBT-02` | `awqs.attempt.finalized` | outbox | attempt, form version, finalization kind, receipt, answered count | scoring job, analytics (issue #20) | `R` |
| `EVT-QB-CBT-03` | `awqs.attempt.time-extended` (S) | audit only | attempt, minutes, reason code | none | `R` |
| `EVT-QB-CBT-04` | `awqs.attempt.voided` (S) | outbox | attempt, reason code | notification | `R` |
| `EVT-QB-CBT-05` | `awqs.attempt.late-accepted` (S) | outbox | attempt, revision | scoring job | `R` |

## 9. OpenAPI candidate

### 9.1 Operations

[`contracts/awqs-delivery.openapi.yaml`](contracts/awqs-delivery.openapi.yaml) is OpenAPI 3.1.0, `info.version` `0.2.0-candidate`, and states in its description that it is not registered, not frozen and not an AWBMS contract. The path namespace `/api/v1/awqs/` is a placeholder; the final namespace follows module admission. Screen data needs of `UI-QB-006`, `007` and `008` are traced in the last column.

| ID | `operationId` | Method and path (after `/api/v1/awqs`) | Status | UI data need |
|---|---|---|---|---|
| `API-QB-CBT-001` | `startAttempt` | POST `/exam-forms/{formVersionId}/attempts` | complete (P) | `UI-QB-006.D1` |
| `API-QB-CBT-002` | `getAttempt` | GET `/attempts/{attemptId}` | complete (P) | `D1`, `D4`, `D5`, `D7` |
| `API-QB-CBT-003` | `getAttemptItem` | GET `/attempts/{attemptId}/items/{attemptItemId}` | complete (P) | `D2` |
| `API-QB-CBT-004` | `saveResponse` | PUT `/attempts/{attemptId}/items/{attemptItemId}/response` | complete (P) | `D3` |
| `API-QB-CBT-005` | `setItemFlag` | PUT `/attempts/{attemptId}/items/{attemptItemId}/flag` | complete (P) | `D4` |
| `API-QB-CBT-006` | `submitAttempt` | POST `/attempts/{attemptId}/submit` | complete (P) | `D6` |
| `API-QB-CBT-007` | `getAttemptReceipt` | GET `/attempts/{attemptId}/receipt` | complete (P) | `D6` |
| `API-QB-CBT-008` | `getItemFeedback` | GET `/attempts/{attemptId}/items/{attemptItemId}/feedback` | complete (P) | `UI-QB-006` feedback state |
| `API-QB-CBT-009` | `getAttemptScoreSummary` | GET `/attempts/{attemptId}/score-summary` | complete (P) | `UI-QB-008.D1` for practice |
| `API-QB-CBT-010` | `listProctorRoster` | GET `/exam-forms/{formVersionId}/roster` | outline (S) | `UI-QB-007.D1`, `D2` |
| `API-QB-CBT-011` | `extendAttemptTime` | POST `/attempts/{attemptId}/time-extensions` | outline (S) | `UI-QB-007.D4` |
| `API-QB-CBT-012` | `recordProctorIncident` | POST `/attempts/{attemptId}/incidents` | outline (S) | `UI-QB-007.D4` |
| `API-QB-CBT-013` | `setAccommodation` | PUT `/exam-forms/{formVersionId}/participants/{participantRef}/accommodation` | outline (S) | `UI-QB-010.D1` |
| `API-QB-CBT-014` | `acceptLateResponses` | POST `/attempts/{attemptId}/late-acceptance` | outline (S) | none yet |
| `API-QB-CBT-015` | `getReleasedResult` | GET `/attempts/{attemptId}/released-result` | outline (S) | `UI-QB-008.D1`…`D3` |
| `API-QB-CBT-016` | `listOwnAttempts` | GET `/exam-forms/{formVersionId}/attempts` | complete (P) | `UI-QB-006.D1` (find the attempt or receipt without a new start) |

The data needs `UI-QB-006.D5` (warning thresholds, `DLT-QB-CBT-09`) and `UI-QB-007.D5` (update mechanism of the proctor view, `OQ-QB-CBT-11`) are handed on, not solved, and `UI-QB-007.D3` (accommodation indicator) is not served because label visibility is undecided (`BLK-QB-018` of the UX plan). Authoring, import, review, form assembly and publication, and form discovery by a participant are not in this file; they need their own contract after the lifecycle decisions of issue #17 and issue #21.

### 9.2 Design choices

| Topic | Choice (candidate) | Reason |
|---|---|---|
| Envelope | `{success, data, meta}` and `ApiError`, local copy; every envelope and `ApiError` is closed, `ErrorDetails` stays open as in AWBMS (design rule: coded values only, `TST-QB-CBT-025`) | Same shape as the AWBMS step 8 conventions, with no reference to AWBMS files |
| Extensions | `x-awqs-*` for actor, permission, ownership, admission class, limits, idempotency, step-up, audit, error codes, trace, status, slice | Same vocabulary as AWBMS `x-awbms-*`, namespaced to AWQS |
| Participant item | One closed object (`additionalProperties: false`), per-type rules in prose that a generator will not enforce, no `if`/`then`; the option has `id` and `text` only: the response omits `anchored` because the server has already applied the order (the stored projection keeps it, `DLT-QB-CBT-12`) | The data design warns that some OpenAPI generators handle `if`/`then` poorly; no generator was run, so the warning stays open (`BLK-QB-CBT-11`); the staff item schema of issue #17 is not reused in this contract |
| Answer | `oneOf` three kinds with a `discriminator` on `kind` | Typed union; generator behaviour untested |
| Correctness | Only `ItemFeedback` and `ScoreSummary` may carry it, marked `x-awqs-class: policy-gated-feedback` | The allowlist is checkable |
| Sequence | Per attempt item, strictly increasing, gaps allowed, highest wins | Matches `TBL-QB-036`; permits coalescing |
| Idempotency | Header required on start, submit, extension, incident note and late acceptance; natural key for autosave, flag and accommodation | Key window of the platform is shorter than the guarantee |
| Cache | `Cache-Control: no-store` on every response | Private by design |
| Limits | Authenticated body class 128 KiB as a candidate; no per-answer maximum yet | `POL-QB-CBT-11` |
| Media | `href` and `expiresAt` exist only if a storage port is admitted | `BLK-QB-DM-10` |

### 9.3 Executed specification check

No OpenAPI validator was available without installing packages (`python3 -I -c "import openapi_spec_validator"` raised `ModuleNotFoundError`). The check is therefore a script of this repository, [`contracts/check_awqs_delivery_contract.py`](contracts/check_awqs_delivery_contract.py): a specification check, not product code. It uses the standard library, PyYAML and `jsonschema` 4.10.3 (Draft 2020-12), with local checkers for the `date-time`, `uuid` and `uri` formats. It is a structural check of the candidate file; it is not a conformance test, not the verdict of an OpenAPI tool, and says nothing about a product.

Command, run from the repository root on 2026-12-10 under the maintainers' local CI limiter, on `main` `73269c5` plus this change:

```text
python3 -I docs/slices/awqs/contracts/check_awqs_delivery_contract.py docs/slices/awqs/contracts/awqs-delivery.openapi.yaml
```

Result: exit status 0, final line `SUMMARY: 19 passed, 0 failed (none)`. The script was also run on eight mutated copies of the file (an open envelope, an open error body, a missing idempotency key in the root list, a wrong `itemCount`, a removed error code, a key-bearing property on the participant item, a broken `$ref`, an undefined body class); each was reported as failing the expected check and the real file was not changed. That shows the checks have teeth for those cases, not that the file is correct beyond them.

| ID | Group | What it checks | Result |
|---|---|---|---|
| `SPC-QB-CBT-01` | Header | Version 3.1.0, `info.version`, description states not registered, not frozen, not an AWBMS contract | pass |
| `SPC-QB-CBT-02` | References | Every `$ref` (289) and discriminator mapping (3) resolves inside the file | pass |
| `SPC-QB-CBT-03` | Operations | 16 unique `operationId`s; tags and security on every operation | pass |
| `SPC-QB-CBT-04` | Operations | The twelve required `x-awqs-*` extensions on every operation | pass |
| `SPC-QB-CBT-05` | Idempotency | Header parameter, flag and root list agree | pass |
| `SPC-QB-CBT-06` | Errors | Sixteen base codes equal the reading of AWBMS step 8 section 4.1; nine AWQS candidates; enum equals taxonomy | pass |
| `SPC-QB-CBT-07` | Errors | `ApiError` on every error response; `Retry-After` on `429` and `503`; example codes match their status | pass |
| `SPC-QB-CBT-08` | Examples | 43 request and response example instances validate against their schemas | pass |
| `SPC-QB-CBT-09` | Allowlist | The participant item reaches 9 schemas, all closed and free of the 34 key-bearing and staff-only property names | pass |
| `SPC-QB-CBT-10` | Allowlist | No other non-feedback schema holds a key-bearing name; correctness only in the two feedback schemas | pass |
| `SPC-QB-CBT-11` | Allowlist | 17 negative probes (key-bearing extras on item and envelopes, unknown type, bad sequence, bad answer kind, duplicate option ids in an answer, unconfirmed submit, bad error body) are rejected | pass |
| `SPC-QB-CBT-12` | Public safety | Only `example.test` hosts and `github.com`; no e-mail-shaped string | pass |
| `SPC-QB-CBT-13` | Operations | Complete operations carry success examples; outline operations are marked deferred by DEC-009 | pass |
| `SPC-QB-CBT-14` | Cross-document | Permission keys exist in the data design; requirement, algorithm, threat, test and obligation identifiers exist in the PRD or this document | pass |
| `SPC-QB-CBT-15` | Closure | Every schema reachable from a response (29 from 2xx, 4 from errors) is closed, envelopes and `ApiError` included; only `ErrorDetails` and the outline body are open | pass |
| `SPC-QB-CBT-16` | Errors | `x-awqs-error-codes` and the declared error responses agree in both directions | pass |
| `SPC-QB-CBT-17` | Idempotency | Every mutating operation requires a key or names a natural key | pass |
| `SPC-QB-CBT-18` | Examples | Item counts, navigation, `answeredCount` and timer arithmetic of the examples agree | pass |
| `SPC-QB-CBT-19` | Structure | No duplicate YAML keys, no orphan components, path parameters declared, body classes defined, `Cache-Control: no-store` on every response | pass |

These checks executed the structure and the allowlist property of the candidate. They did not execute any `TST-QB-CBT` oracle: all of those remain `NOT_RUN`.

### 9.4 Mock generation: `NOT_RUN`

No mock was generated and no generator was run. Mock generation from the contract is an obligation of step 8 of the lifecycle and is recorded `NOT_RUN`. Plan: after independent review and admission, follow the approach AWBMS recorded in ADR-0018 group A: an example-replay mock whose input is a fixture generated from the contract examples by a repository script, with a check that fails when the fixture and the contract diverge; the options are in `OQ-QB-CBT-10` and the untested tooling is `BLK-QB-CBT-11`. Issue #19 asks for mocks only after scope and design review; this plan is consistent with that. An example-replay mock shows shapes and lets a consumer branch on codes; it enforces no ownership, idempotency, timer or ordering, so it cannot discharge `TST-QB-CBT-001`, `006`…`011`, `016`…`018`; those need the real service and the runtime harness (`VF-QB-CBT-08`).

## 10. Offline and LAN continuity: ADR candidate

`ADR-CAND-QB-CBT-01` is a candidate for a future decision record; it is not an ADR and changes none. It exists because the standard requires an ADR, a BIA and a single-writer authority before any offline or LAN continuity, and because the readiness plan defers offline authority until an ADR (`OFF-07`).

**Context.** Exam windows are fixed, schools have unreliable links, and a mid-exam outage affects many children at once (`BIA-QB-CBT-03`). The first slice is practice, where an outage costs little (`BIA-QB-CBT-01`).

**Constraints (all candidates, carried from the standard and the readiness plan).** One write authority per attempt; no answer keys, rubrics or explanations on any candidate device or edge cache; local queues hold unsent input only, are encrypted and size-limited; every acknowledged answer is one the authority committed; no competing cloud and LAN writers; no automatic promotion of a second writer; explicit failure messages; reconciliation by acknowledged sequence; offline grading only on an authoritative local AWBMS if ever approved.

| Option | Description | Assessment |
|---|---|---|
| A (recommended for slice P) | Online-first. Client buffer of unsent answers, retries and resume (`ALG-QB-CBT-005`, `011`); no edge component | Consistent with `OFF-01`, `OFF-06`, `OFF-07`; no new authority; outage means the participant waits and resumes |
| C (optional, later) | A content-only LAN cache that preloads embargoed media and non-key content; answers still go to the single central writer | Helps bandwidth; must not hold keys or answers; adds an embargo and cache-invalidation problem; no new writer; the attempt-specific option order (`INV-QB-015`) stays a server decision, so a cache could hold form-level content only |
| B (slice S only, needs an AWBMS decision) | A school-edge authoritative AWBMS instance for the exam window, fenced by an authority epoch, reconciled to the central instance afterwards | Removes the WAN dependency; is a deployment exception (`BLK-ADM-11`); needs fencing, handover rules and a reconciliation drill |
| D (not recommended) | Local grading and local keys on devices | Contradicts the no-keys rule and creates a second authority |

```mermaid
stateDiagram-v2
  [*] --> CentralAuthoritative
  CentralAuthoritative --> ClientBuffering : link lost, client holds unsent input only
  ClientBuffering --> CentralAuthoritative : link back, reconcile by acknowledged sequence
  CentralAuthoritative --> EdgeAuthoritative : planned handover with fencing epoch, option B only
  EdgeAuthoritative --> Reconciling : window closed or link restored
  Reconciling --> CentralAuthoritative : epochs merged, edge fenced
```

The diagram shows the authority states. The transitions through `EdgeAuthoritative` exist only if option B is ever approved; the default path never leaves `CentralAuthoritative` and `ClientBuffering`, where the client holds unsent input only.

**Reconciliation rules (option B only, outline).** Each attempt is owned by exactly one epoch at a time; a write carrying a stale epoch is rejected; reconciliation compares per item the highest acknowledged sequence and the receipt digest, never merges two different receipts for one attempt, and reports every difference to a human; an unresolved difference blocks release. These rules are a sketch, not a design, and need a drill (`RCT-QB-CBT-02`).

**Consequence if the owner chooses A.** A long outage during an enforced exam ends in expiry at the deadline with whatever was acknowledged; compensation is a proctor extension before expiry or a re-sit decided by the school, outside the system. This is a process decision (`BLK-QB-CBT-06`).

## 11. Workload model

No benchmark exists and none is claimed. This section turns the aspiration of 10,000 concurrent learners into per-school assumptions, to be replaced by real enrolment and scheduling data (`BLK-QB-CBT-02`).

**What the sources say.** AWBMS sized for 25 (peak 50) or 100 (peak 200) concurrent authenticated users per tenant, editors and administrators only, and 30 or 150 authenticated requests per second for the whole deployment (`VF-QB-CBT-09`). The Smart School aspiration is 10,000 concurrent students, with a research-note model of 2,000 requests per second sustained, 6,000 at start and 5,000 at submit, at one origin or distributed school origins (`VF-QB-CBT-10`). Under DEC-008 each school is its own tenant, so the 10,000 figure is an aggregate over schools, not the size of one tenant.

**Model.** For `N` concurrent participants of one school: per participant, one durable answer write every 20 s, one item read every 30 s and one status poll every 60 s (these three are the frequencies of the research note; its integrity heartbeat is dropped because slice P collects none); start adds 3 requests per participant within 10 s, submit adds 2; a 30 percent reserve is added; staff traffic is separate and `(set by owner; not yet set)`. Steady rate = `N x 0.1 x 1.3`; start burst = `N x (0.1 + 0.3) x 1.3`; submit burst = `N x (0.1 + 0.2) x 1.3`, in requests per second at one school's tenant. The class sizes are assumptions to be replaced, not facts about any school. The write rate of one per 20 s is the research note's batched figure; the contract here sends one answer per request (`OQ-QB-CBT-05`), so a participant who changes answers quickly may exceed it and the rates are lower bounds until that question is decided. The note's fixed allowance of 100 requests per second for staff and other traffic is left out and is `(set by owner; not yet set)`.

| ID | Scenario (assumption) | `N` | Steady | Start burst | Submit burst | Against AWBMS assumptions |
|---|---|---|---|---|---|---|
| `WLD-QB-CBT-01` | Practice, self-paced, one class group in a lesson (about 40) | 40 | 5.2 | 20.8 (if synchronised) | 15.6 | Above the S1 per-tenant users (25) |
| `WLD-QB-CBT-02` | Formative, one grade in parallel (4 groups of 40) | 160 | 20.8 | 83.2 | 62.4 | Steady is 69 percent of the S1 deployment-wide rate and 14 percent of S2 |
| `WLD-QB-CBT-03` | Summative, a whole school in one window | 480 | 62.4 | 249.6 | 187.2 | Start burst is 166 percent of the S2 deployment-wide rate |
| `WLD-QB-CBT-04` | Summative, a large school | 1,000 | 130.0 | 520.0 | 390.0 | Steady is 87 percent of S2; bursts exceed it |
| `WLD-QB-CBT-05` | Foundation aggregate, simultaneous exams in many schools of one deployment | 10,000 | 1,300 | 5,200 | 3,900 | Not a tenant size; compares with the 150 requests per second of S2 |
| `WLD-QB-CBT-06` | Research-note profile, one origin (hypothesis) | 10,000 | 2,000 (note, with its allowance and heartbeat) | 6,000 | 5,000 | 13 times S2 for the sustained rate (`WLD-02` of the readiness plan) |

The percentages divide one school's computed rate by the AWBMS deployment-wide assumption, which is shared by all tenants; they show scale, not capacity. Practice is the least synchronised class; its real peak (evening, before a test) is `(set by owner; not yet set)`. Round-trip time per request, payload size and database cost per request are unknown. Target latencies exist only as AWBMS proposals (read p95 500 ms, write p95 900 ms, research-note p99 1,000 ms and 2,000 ms); none is a measurement. The 10,000 concurrent figure remains a hypothesis that needs an accepted workload profile and a deployment decision (`BLK-QB-CBT-02`).

## 12. Accessible delivery scenarios

These scenarios state expected outcomes; no assistive-technology session has been held (`BLK-QB-003`, `BLK-QB-016` of the PRD and UX plan). Success criteria numbers are those cited by the UX plan.

| ID | Given | When | Then (expected outcome) | Trace |
|---|---|---|---|---|
| `ACC-QB-CBT-01` | A participant using keyboard only | Takes the six-item practice from start to receipt | Every task completes; focus is visible and never trapped; selecting an option does not move focus | `REQ-QB-DSC-035`; `UI-QB-006.A1`, `A2`; `TST-QB-CBT-027` |
| `ACC-QB-CBT-02` | A participant using a screen reader | Moves through items, answers, saves | Each control announces name, role and state; save state is a polite status message; the timer is not announced every second and remaining time can be requested | `REQ-QB-DSC-053`; `UI-QB-006.A1`, `A3`; `TST-QB-CBT-028` |
| `ACC-QB-CBT-03` | A participant with extra time (slice S) | Starts the exam | The deadline and warnings shown are the adjusted ones; the proctor sees the same | `REQ-QB-DSC-034`; `TST-QB-CBT-032` |
| `ACC-QB-CBT-04` | A participant on a slow connection | Opens an item with a large image | The stem and options are usable before the image loads; answering works while media loads; a failed media load does not block the answer | `REQ-QB-DSC-036`; `UI-QB-006.A9`; `TST-QB-CBT-029` |
| `ACC-QB-CBT-05` | The connection drops during an answer | The save fails | The state reads "not saved"; the answer stays on screen; retries are visible and jittered; it returns to "saved" after reconnection | `REQ-QB-DSC-020`; `MSG-QB-CBT-01`; `TST-QB-CBT-009` |
| `ACC-QB-CBT-06` | A participant at 200 percent text and 320 CSS pixel width | Answers and reviews | The page reflows without loss of function; the sticky bar never covers the focused control | `UI-QB-006.A5`, `A6` |
| `ACC-QB-CBT-07` | A session expires during a long reading pause | The next request returns `401` | The participant is told that saved answers are safe; after sign-in the attempt resumes; the clock was not stopped or reset | `MSG-QB-CBT-03`; `ALG-QB-CBT-005`; `TST-QB-CBT-026` |
| `ACC-QB-CBT-08` | A participant reads the review list | Opens "review and submit" | Unanswered and flagged items are listed by text, not colour alone; after confirmation a receipt is shown and announced | `REQ-QB-DSC-021`, `022`; `UI-QB-006.A5` |
| `ACC-QB-CBT-09` | An item that is normally answered by dragging (P1 type) | No pointer is available | A keyboard way to set the same answer exists | `REQ-QB-DSC-037`; deferred until such an item type is admitted |
| `ACC-QB-CBT-10` | A participant with a cognitive or reading need | Reads messages and instructions | Messages are plain Indonesian, state what happened and what to do, and do not ask for information already given | `MSG-QB-CBT-01`…`09`; `UI-QB-006.A8` |

Whether the exam time limit falls under an exception of the time-limit criterion is not decided here; the accessibility reviewer decides, and the design adjusts time per participant before the start (UX plan, `UI-QB-006.A4`).

## 13. Negative test oracles

All `NOT_RUN`. Layer: C contract, A API, D database, U user interface or human, O operations. Data is synthetic (for example "Siswa Contoh A", "SD Contoh Satu"). Parent identifiers name the requirement or threat checked. Where an executed specification check already exercises the schema part, it is named; the runtime oracle stays `NOT_RUN`.

| ID | Parent | Layer | Given / When / Then | Status |
|---|---|---|---|---|
| `TST-QB-CBT-001` | `REQ-QB-CBT-007`, `THR-QB-CBT-003` | A | Given an attempt of school A, when a principal of school B or another participant of school A calls each operation with its identifiers, then every call answers `NOT_FOUND` with one body, nothing is returned, and one rate-limited audit row of the failed lookup exists under the caller's tenant | `NOT_RUN` |
| `TST-QB-CBT-002` | `REQ-QB-CBT-006`, `THR-QB-CBT-001` | A | Given each item type of the valid fixtures, when the participant reads the item, then the response bytes, headers, logs and caches contain no path annotated key-bearing, restricted or staff-only and no scoring, explanation, rubric, status, source or curriculum field | `NOT_RUN` (schema part `SPC-QB-CBT-09`, `10`, `11` executed) |
| `TST-QB-CBT-003` | `ALG-QB-CBT-007`, `INV-QB-015` | A, D | Given two concurrent first reads of one item, then one option order is persisted and both responses show it; given reload, resume and another device, then the same order | `NOT_RUN` |
| `TST-QB-CBT-004` | `REQ-QB-CBT-006` | C | Given the contract, when an item response carries an extra property (`scoring`, `explanation`, `correct`, `status`), then the closed schema rejects it | `NOT_RUN` as runtime; contract probes executed (`SPC-QB-CBT-11`) |
| `TST-QB-CBT-005` | `THR-QB-003` of the data design | A | Given two multiple-choice items with one and three correct options, then their response shapes are identical and neither discloses the number of correct options | `NOT_RUN` |
| `TST-QB-CBT-006` | `REQ-QB-CBT-002`, `ALG-QB-CBT-003` | A, D | Given the process is killed after commit and before the response, when the client retries the same sequence, then the answer is a replay with the same acknowledgement and one stored row | `NOT_RUN` |
| `TST-QB-CBT-007` | `REQ-QB-CBT-003` | A | Given stored sequence 3, when sequence 3 with another answer, sequence 2 and sequence 3 with the same answer arrive, then `AWQS_RESPONSE_SEQUENCE_REUSED`, `AWQS_RESPONSE_SEQUENCE_STALE` and a replay result, and the stored answer is unchanged | `NOT_RUN` |
| `TST-QB-CBT-008` | `REQ-QB-CBT-003` | A | Given sequence 3 arrives before sequence 2, then 3 is stored, 2 is refused as stale, and the current answer is 3 | `NOT_RUN` |
| `TST-QB-CBT-009` | `REQ-QB-CBT-005`, `MET-QB-007` | A, U | Given 4 acknowledged answers, when the device is replaced or the network is cut and restored, then `getAttempt` returns all 4 with `ackedSeq`, the client drops its acknowledged buffer and resends only newer answers, and no acknowledged answer is missing at submit | `NOT_RUN` |
| `TST-QB-CBT-010` | `REQ-QB-CBT-005`, `THR-QB-CBT-009` | A, O | Given the API process restarts mid-attempt, then acknowledged answers survive and the deadline is the original absolute deadline | `NOT_RUN` |
| `TST-QB-CBT-011` | `REQ-QB-CBT-001` | A | Given an enforced attempt, when an answer arrives just before and just after the effective deadline plus slack, then the first is stored and the second finalizes the attempt as `expired` and is not stored | `NOT_RUN` |
| `TST-QB-CBT-012` | `REQ-QB-CBT-001`, `TST-QB-DSC-019` | A, U | Given the device clock is set one hour ahead and behind, then the displayed remaining time stays within one synchronisation interval of the server's and acceptance is unchanged | `NOT_RUN` |
| `TST-QB-CBT-013` | `ALG-QB-CBT-001` | A | Given a double start with the same key, a second start with another key, a summative form and an early-childhood class group, then one in-progress attempt exists, the limit is enforced, and the last two are refused with `AWQS_ATTEMPT_NOT_OPEN` | `NOT_RUN` |
| `TST-QB-CBT-014` | `REQ-QB-DSC-021` | A | Given flags set and cleared, then scoring and the receipt digest ignore them | `NOT_RUN` |
| `TST-QB-CBT-015` | `ALG-QB-CBT-004` | A | Given a manifest equal to the stored sequences, when submitted, then one receipt exists without score or answer content; given a manifest above a stored sequence, then `AWQS_ACK_MISSING`, nothing changes and at most one rate-limited alarm is raised for the attempt | `NOT_RUN` |
| `TST-QB-CBT-016` | `REQ-QB-CBT-004`, `INV-QB-016`, `TST-QB-DM-024` | A, D | Given 50 concurrent submits with one key and 50 with distinct keys, then exactly one attempt row is final, one receipt and one `awqs.attempt.finalized` event exist, and every successful response carries that receipt (an `IDEMPOTENCY_IN_FLIGHT` answer, retried, gives the same receipt) | `NOT_RUN` |
| `TST-QB-CBT-017` | `REQ-QB-CBT-004`, `TST-QB-DSC-050` | A | Given a submit whose response was lost, when it is repeated, then the same receipt returns with `alreadyFinal` and no second event; `getAttemptReceipt` returns the same record | `NOT_RUN` |
| `TST-QB-CBT-018` | `ALG-QB-CBT-004`, `THR-QB-CBT-004` | A, D | Given an autosave concurrent with submit, then it either precedes the finalization and is in the digest, or follows it and is refused as finalized and not stored; no half state | `NOT_RUN` |
| `TST-QB-CBT-019` | `THR-QB-CBT-012` | A | Given a receipt, then it holds no score and no answer text; given another participant's receipt identifier, then `NOT_FOUND`; the identifier alone grants no access | `NOT_RUN` |
| `TST-QB-CBT-020` | `ALG-QB-CBT-008`, `REQ-QB-DSC-023` | A | Given feedback policy `after_submit` or `after_release` and an attempt in progress, when feedback is requested, then `AWQS_FEEDBACK_NOT_AVAILABLE` and no correctness appears anywhere in the response | `NOT_RUN` |
| `TST-QB-CBT-021` | `ALG-QB-CBT-008`, `TST-QB-DM-017` | A, D | Given policy `immediate`, when an answer is acknowledged, then feedback is `pending` or `available` with `basedOnSeq` equal to the stored sequence; after a new answer it is `pending` for the new sequence; a participant selecting from a key table gets no rows | `NOT_RUN` |
| `TST-QB-CBT-022` | `REQ-QB-DSC-002`, `INV-QB-020` | A, D | Given a practice or formative attempt, then no release to the B03 interface exists, and a summative form cannot be started in slice P | `NOT_RUN` |
| `TST-QB-CBT-023` | `VF-QB-CBT-02` | A | Given a start or submit without a key, then `IDEMPOTENCY_KEY_REQUIRED`; given the same key with different content, then `IDEMPOTENCY_KEY_REUSED` and no effect | `NOT_RUN` |
| `TST-QB-CBT-024` | `REQ-QB-CBT-011`, `THR-QB-CBT-011` | A, O | Given load above the admission cap, then answer writes are refused with `RATE_LIMITED` or `OVERLOADED` and `Retry-After`, no write is half-applied, and the backlog drains after the load drops; the client retries with jitter | `NOT_RUN` |
| `TST-QB-CBT-025` | `REQ-QB-CBT-010`, `THR-QB-CBT-013` | A, O | Given canary strings in stems, answers and names, then none appears in logs, metrics labels, events or error bodies | `NOT_RUN` |
| `TST-QB-CBT-026` | `THR-QB-CBT-018`, `ACC-QB-CBT-07` | A, U | Given a session that expires mid-attempt, then the attempt is unchanged, the client keeps its queue, and resume after sign-in loses nothing | `NOT_RUN` |
| `TST-QB-CBT-027` | `ACC-QB-CBT-01`, `REQ-QB-DSC-035` | U | Keyboard-only session completes the six-item practice | `NOT_RUN` (needs participants) |
| `TST-QB-CBT-028` | `ACC-QB-CBT-02`, `REQ-QB-DSC-053` | U | Screen-reader session on at least two reader and browser pairs (set by owner) | `NOT_RUN` (needs participants) |
| `TST-QB-CBT-029` | `ACC-QB-CBT-04`, `REQ-QB-DSC-036` | U | Throttled-network session: text first, answering works while media loads | `NOT_RUN` |
| `TST-QB-CBT-030` | `REQ-QB-DSC-024`, `051`; `THR-QB-CBT-007` | A, U | Given the proctor roster, then it shows status and counts only, never answers or keys, and no camera or screen control exists (slice S) | `NOT_RUN` (deferred) |
| `TST-QB-CBT-031` | `REQ-QB-CBT-012` | A | Given an extension, then participant and proctor see the new deadline; a decrease or an extension after finalization is refused (slice S) | `NOT_RUN` (deferred) |
| `TST-QB-CBT-032` | `REQ-QB-CBT-012`, `REQ-QB-DSC-052` | A | Given a recorded accommodation, then no diagnosis field exists and the adjusted deadline is applied at start (slice S) | `NOT_RUN` (deferred) |
| `TST-QB-CBT-033` | `REQ-QB-CBT-009` | A | Given a late acceptance by one principal, then it needs step-up, a reason and a different approver, creates a `policy_correction` revision and no second receipt (slice S) | `NOT_RUN` (deferred) |
| `TST-QB-CBT-034` | `REQ-QB-DSC-027`, `028` | A | Given a guardian linked to one child in school A, then only that child's released result appears and nothing of school B (slice S) | `NOT_RUN` (deferred) |
| `TST-QB-CBT-035` | `REQ-QB-CBT-008` | A, U | Given a full attempt, then network traces contain no camera, screen, biometric or focus-loss data and no signal changes any state | `NOT_RUN` |
| `TST-QB-CBT-036` | `THR-QB-CBT-016` | A | Given a media reference, then it expires, is refused to another tenant with `NOT_FOUND`, is not listed publicly and always has `altText` | `NOT_RUN` (needs storage port) |
| `TST-QB-CBT-037` | `COB-QB-CBT-04` | A | Given a shared cache in front of the API, then no response of one participant is served to another; every response is `no-store` | `NOT_RUN` |
| `TST-QB-CBT-038` | `REQ-QB-CBT-013`, `THR-QB-CBT-015` | U | Given a local storage dump after an offline period, then it holds unsent answers only and no key, rubric or explanation; a definitively refused request is not resubmitted automatically | `NOT_RUN` |
| `TST-QB-CBT-039` | `ADR-CAND-QB-CBT-01` option B | O | Given a handover with a fencing epoch, then a write with the old epoch is rejected and reconciliation reports differences | `DEFERRED` (only if option B is chosen) |
| `TST-QB-CBT-040` | `ALG-QB-CBT-002` | A, O | Given an enforced attempt past its deadline, when the sweeper and a participant submit race, then one finalization and one receipt result, with kind `server_timeout` or `participant` according to who won | `NOT_RUN` |
| `TST-QB-CBT-041` | `ALG-QB-CBT-010` | A, D | Given a finalized attempt, then the audit row and the outbox event exist, the application role cannot update or delete a response, and a regrade reads the stored responses | `NOT_RUN` |
| `TST-QB-CBT-042` | `THR-QB-CBT-003`, `THR-QB-CBT-011` | O | Given two tenants under load with one flooding, then the other keeps its latency within its target and no data crosses | `NOT_RUN` (needs targets) |
| `TST-QB-CBT-043` | `REQ-QB-CBT-005`, `ALG-QB-CBT-005` | A | Given a final submit that committed but whose response was lost, when the participant opens the form on another device and calls `listOwnAttempts`, then the attempt and its receipt are returned, `getAttemptReceipt` returns the receipt, and no second attempt exists | `NOT_RUN` |
| `TST-QB-CBT-044` | `REQ-QB-CBT-005`, `THR-QB-CBT-009` | A, U | Given a manifest entry above the stored sequence, when the client resends its retained acknowledged answer with the original sequence and submits again, then the answer is stored, the submit returns one receipt, and a forged manifest raises at most one alarm per attempt | `NOT_RUN` |
| `TST-QB-CBT-045` | `ALG-QB-CBT-002` | A | Given an enforced attempt past its deadline, when only `getAttempt` and `getAttemptReceipt` are called, then the state is unchanged, `remainingSeconds` is 0, and no audit row, receipt or event is written; the next write or the sweeper finalizes once | `NOT_RUN` |
| `TST-QB-CBT-046` | `REQ-QB-CBT-014`, `ALG-QB-CBT-001` | A, D | Given two concurrent starts with different keys, then one attempt exists, one request answers 201 and the other 200 with `resumed` true; given a limit of one and a final attempt, then a further start is `AWQS_ATTEMPT_LIMIT_REACHED` | `NOT_RUN` |

## 14. Load and recovery test plan

Everything here is `NOT_RUN`: no system, environment, dataset, hardware profile or accepted target exists. Full-scale runs do not fit the 60-second limit of local checks and need an isolated environment that no source defines (`BLK-OPS-04` of the readiness plan). Method follows the AWBMS CBT note: an open-workload generator with constant or ramping arrival rate and many stateful synthetic identities, independent generators, dropped iterations reported, database state verified after every run, three repeats, a hardware and configuration manifest, no real learner data. All pass thresholds other than the correctness invariants are `(set by owner; not yet set)`.

| ID | Load test | Workload | What is measured | Expected (hypothesis) |
|---|---|---|---|---|
| `LDT-QB-CBT-01` | Smoke, CI-sized | A few synthetic participants | Correctness of all `TST-QB-CBT` that run at this size | All oracles hold |
| `LDT-QB-CBT-02` | Steady state | `WLD-QB-CBT-01`…`04` rates, 60 to 120 minutes | Status distribution, p50, p95, p99 by route, achieved rate, dropped iterations | Targets owner-set |
| `LDT-QB-CBT-03` | Start burst | `N` starts in 10 s | Start latency, refusals, resume correctness | No duplicate attempt |
| `LDT-QB-CBT-04` | Submit burst | `N` submits in 10 s with duplicates | One receipt per attempt, refusal rate | Zero duplicate finalization |
| `LDT-QB-CBT-05` | Reconnect storm | A fraction of clients flap | Jittered versus unjittered retries, queue growth | Bounded rejection and recovery |
| `LDT-QB-CBT-06` | Overload | 2 times then 10 times the burst for short windows | Refusal with `Retry-After`, drain time | No corruption; no half-applied write |
| `LDT-QB-CBT-07` | Tenant isolation | Two tenants, one flooding | Cross-tenant latency and data | No leakage |
| `LDT-QB-CBT-08` | Soak with backup | 120 minutes with a concurrent backup | I/O contention, lag | Owner-set |
| `LDT-QB-CBT-09` | Reconciliation after each run | Any of the above | Count of acknowledged answers equals stored rows; one receipt per final attempt; no response after finalization; sequences monotone | Zero lost acknowledged answers (hypothesis, `MET-QB-007`) |
| `LDT-QB-CBT-10` | Aspirational profile | `WLD-QB-CBT-06` | Only if an owner accepts that workload profile | No claim before it runs |

| ID | Recovery test | Fault | Expected (hypothesis) | Evidence |
|---|---|---|---|---|
| `RCT-QB-CBT-01` | Process kill mid-exam | Kill and restart the API | Resume with every acknowledged answer; same deadline (`RCV-09` of the readiness plan) | Reconciliation query |
| `RCT-QB-CBT-02` | Database restart and failover rehearsal | Restart; planned standby promotion | No second writer; loss within the database RPO | Fencing log, reconciliation |
| `RCT-QB-CBT-03` | Client-side network partition | Cut and restore for a share of clients | Buffers flush; no duplicate; messages shown | Client log, reconciliation |
| `RCT-QB-CBT-04` | Restore drill | Restore a production-like snapshot | Attempts, responses and receipts consistent; RPO measured | Row counts, digests |
| `RCT-QB-CBT-05` | Sweeper outage | Stop the sweeper past deadlines | On the next write or submit, or on restart, each attempt finalized once | Receipt count |
| `RCT-QB-CBT-06` | Worker or outbox lag | Delay scoring | Feedback `pending`; one score revision per attempt | Revision count |
| `RCT-QB-CBT-07` | Media outage | Make the storage port unavailable | Answering continues text-first | Error rates |
| `RCT-QB-CBT-08` | Server clock step | Step the clock forwards and backwards in a test | Behaviour recorded; alert fires | Observed deadline decisions |

Each recovery test needs a named operator and a process owner for the exam rules (`BLK-QB-CBT-02`); results go to the readiness plan evidence structure at Gate 15, not here.

## 15. Open questions and options

Decisions belong to the named role. Recommended option first. None is decided here.

| ID | Decision | Options | Owner role | Status |
|---|---|---|---|---|
| `OQ-QB-CBT-01` | Is attempt delivery in the first slice? | (a) yes, practice and formative with `none` or `advisory` timer; (b) question bank only, delivery in the next slice; (c) include formative with an enforced timer | Issue #21 reviewer with the repository owner | `PENDING` |
| `OQ-QB-CBT-02` | Timer policy and extra time in slice P | (a) practice `none` or `advisory`, formative `advisory`; enforced only once accommodation records exist; (b) pull a minimal accommodation record into slice P; (c) enforced always | Curriculum deputy with the accessibility reviewer | `PENDING` |
| `OQ-QB-CBT-03` | Network slack at an enforced deadline | (a) none, strict server receive time; (b) a fixed number of seconds; (c) none because slice P is advisory | Exam committee | `PENDING` |
| `OQ-QB-CBT-04` | Late-response handling in slice S | (a) extension before expiry only, no reopening; (b) quarantine and privileged, independently approved acceptance as a policy-correction revision; (c) reopen the attempt | Head of unit | `PENDING` |
| `OQ-QB-CBT-05` | One answer per request or a batch | (a) single (this candidate), measure first; (b) batch with per-item outcomes; (c) both | Data-model author with the platform owners | `PENDING` |
| `OQ-QB-CBT-06` | Lock an item after feedback is shown | (a) practice allows retry, counted formative locks; (b) always lock; (c) never lock | Curriculum deputy | `PENDING` |
| `OQ-QB-CBT-07` | Abandoned practice attempts | (a) leave open and resumable; (b) auto-finalize after an owner-set idle period; (c) purge unsubmitted attempts by retention | Privacy officer | `PENDING` |
| `OQ-QB-CBT-08` | Audit granularity for autosave | (a) the append-only response row is the evidence; audit state changes only; (b) an audit row per autosave; (c) sampled or aggregated audit | Data-model author with AWBMS maintainers | `PENDING` |
| `OQ-QB-CBT-09` | Several devices on one attempt | (a) allowed in slice P, single-device lease in slice S; (b) single device always; (c) always allowed | Exam committee | `PENDING` |
| `OQ-QB-CBT-10` | Mock approach after admission | (a) example-replay fixture generated from the contract, as AWBMS chose; (b) an off-the-shelf mock tool, with a supply-chain review; (c) none until the AWBMS Gate 9 | AWBMS maintainers | `PENDING` |
| `OQ-QB-CBT-11` | Update mechanism of the proctor view (`UI-QB-007.D5`, slice S) | (a) the view polls the roster at an owner-set interval, with a pause control; (b) server push; (c) manual refresh only | UX owner with the AWBMS maintainers | `PENDING` (`DEFERRED-by-DEC-009`) |

Open questions of the data design that this document depends on: `OQ-QB-DM-01` (seed scope), `OQ-QB-DM-02` (feedback path), `OQ-QB-DM-11` (digest serialisation).

## 16. Changes proposed for other AWQS documents

These are proposals for the authors of those documents; none is applied here.

| ID | Document | Proposal |
|---|---|---|
| `DLT-QB-CBT-01` | Data design `TBL-QB-031` | Add `time_policy` (`none`, `advisory`, `enforced`); keep `duration_minutes` nullable |
| `DLT-QB-CBT-02` | Data design `TBL-QB-034` | Add `finalization_kind` (`participant`, `server_timeout`), `receipt_display_code`, `answers_digest` |
| `DLT-QB-CBT-03` | Data design `TBL-QB-034` | Add `last_seen_at` for the proctor status (slice S only) |
| `DLT-QB-CBT-04` | Data design, new table | Per-response scoring result (correctness, points, `based_on_seq`) for immediate feedback, with its own `RLS-QB` policy. The explanation is read by a system context at feedback time (`OQ-QB-DM-02` option b); a stored explanation needs §4.3 and `INV-QB-021` amended (`ALG-QB-CBT-008`) |
| `DLT-QB-CBT-05` | Data design section 9.2 | Permission candidates `awqs:job.attempt-finalize` (system actor), `awqs:attempt.record-incident`, `awqs:attempt.accept-late` (privileged) |
| `DLT-QB-CBT-06` | AWBMS conventions, via issue #2 | Whether domain error codes with a prefix are acceptable, or `details.reason` on base codes only |
| `DLT-QB-CBT-07` | Data design, new table | Quarantine of late responses, only if option (b) of `OQ-QB-CBT-04` is chosen |
| `DLT-QB-CBT-08` | Data design `RLS-QB-004` | The policy allows reading the projection for own `LIVE` attempts only; review after final (practice and formative) needs a read rule for final attempts |
| `DLT-QB-CBT-09` | Data design `TBL-QB-031` | Policy columns that have no home yet: `warning_thresholds_seconds` (the gap the data design leaves for `UI-QB-006.D5` and `REQ-QB-DSC-049`), `attempt_limit` (`REQ-QB-CBT-014`) and `network_slack_seconds`; display preferences stay client side |
| `DLT-QB-CBT-10` | Data design `TBL-QB-036` | The table has `selected_option_ids` and `answer_text` only: define how a boolean answer of a `true_false` item is stored (a token or a column) and how a cleared answer (`optionIds: []`) is stored and counted in `answered_count` |
| `DLT-QB-CBT-11` | UX plan `UI-QB-007.A4` | Errata: it cited `REQ-QB-DSC-024` (proctor status) for the no-capture rule; the requirement is `REQ-QB-DSC-051`. Applied in UX plan v0.2.1 with this change |
| `DLT-QB-CBT-12` | Data design `ALG-QB-008` | Clarify that the stored `view_payload` keeps `options[].anchored` (the server needs it to apply the order, `ALG-QB-007`) while the participant response DTO is a subset and omits it |
| `DLT-QB-CBT-13` | Data design `TBL-QB-034` | A partial unique index on (`form_version_id`, `participant_id`) where `state` is `in_progress`, so that one attempt in progress per participant and form version is structural |

## 17. Blocker register

| ID | Description | Evidence | Owner role | What unblocks it | Affected issues |
|---|---|---|---|---|---|
| `BLK-QB-CBT-01` | AWBMS admission of school modules is `PENDING`; this contract is registered nowhere and cannot be implemented | DEC-006; `BLK-QB-001` of the PRD; `BLK-QB-DM-02` | AWBMS maintainers via issue #2 | AWBMS v1 Gate 9, then admission | #2, #19, #21 |
| `BLK-QB-CBT-02` | No process owner has confirmed the BIA, recovery objectives, exam rules or per-school workload; no enrolment or scheduling data | Sections 6 and 11; `BLK-OPS-01`, `BLK-OPS-02` of the readiness plan | School process owners; repository owner | Reviewed BIA, objectives, accepted workload profile | #19, #21 |
| `BLK-QB-CBT-03` | Learner and guardian identity and the native-client session model are not defined; the consumer host is undecided | `BLK-QB-DM-04`; `BLK-ADM-08`; `BLK-QB-011` of the PRD | AWBMS maintainers; consumer maintainers | AWBMS decisions; consumer ADRs | #8, #19 |
| `BLK-QB-CBT-04` | All usability and accessibility sessions are `NOT_RUN`; save state, timer and receipt copy are unvalidated | `BLK-QB-003`, `BLK-QB-016` | UX owner; accessibility reviewer | Sessions held and anonymised evidence recorded | #16, #19 |
| `BLK-QB-CBT-05` | The feedback path without participant key access is undecided; a stored explanation row would conflict with §4.3 of the data design | `OQ-QB-DM-02`; `BLK-QB-DM-09`; `DLT-QB-CBT-04` | AWBMS maintainers with the UX owner | Decision on the scoring context or asynchronous design | #17, #19 |
| `BLK-QB-CBT-06` | Offline and LAN authority needs an ADR and an AWBMS decision; the outage rule for an enforced exam is a process decision | Section 10; `OFF-07`; `BLK-ADM-11` | Repository owner; AWBMS maintainers; head of unit | An ADR, or the decision to stay online-first | #11, #19 |
| `BLK-QB-CBT-07` | Time, late, extension and accommodation rules are owner decisions not yet made | `OQ-QB-CBT-02`…`04`; `BLK-QB-010` | Head of unit; exam committee | Owner decisions | #16, #19 |
| `BLK-QB-CBT-08` | Lawful basis, retention, guardian notice, monitoring policy and automated-decision position are not decided; the DPIA is not done | Section 5.2; `BLK-QB-012`; `BLK-QB-DM-05` | Privacy officer; legal reviewer | DPIA and written positions | #16, #17, #19 |
| `BLK-QB-CBT-09` | Platform asks: reserved admission capacity for answer and finalize; confirmation that any authenticated request refreshes idle expiry; error-code extension convention | `VF-QB-CBT-05`, `07`; `DLT-QB-CBT-06` | AWBMS maintainers | Answers recorded on issue #2 | #2, #19 |
| `BLK-QB-CBT-10` | The media storage port and registry are not specified | `BLK-QB-DM-10` | AWBMS maintainers | Admitted capability | #17, #19 |
| `BLK-QB-CBT-11` | No OpenAPI tool or generator was run (only the structural script of section 9.3); mock generation and generator behaviour with `oneOf` and discriminators are untested | Section 9.3, 9.4; `VF-QB-CBT-12` | AWBMS maintainers; contract owner | Tooling chosen, mock generated, consumer harness run | #19 |
| `BLK-QB-CBT-12` | No load or recovery test can run: no environment, dataset, hardware profile or accepted targets | Section 14; `BLK-OPS-04` | Platform operator; repository owner | Environment and accepted targets | #19, #21 |
| `BLK-QB-CBT-13` | This version has not been re-reviewed after the first independent review (findings `F19-01`…`F19-22` applied) | Decision DEC-002 | Orchestrator | Independent re-review of this version | #19 |

## 18. Acceptance criteria of issue #19

Issue #19 stays open: it depends on human activities (`BLK-QB-CBT-04`), on owner decisions and on the AWBMS admission disposition. No freeze is claimed.

| Clause | Status | How and with what evidence |
|---|---|---|
| Given cross-tenant access, then the oracle denies | Satisfied as a candidate oracle; runtime `NOT_RUN` | `REQ-QB-CBT-007`, `THR-QB-CBT-003`, `TST-QB-CBT-001`, `042`; neutral `NOT_FOUND` in the contract and its examples |
| Given a valid participant, then the response allowlist holds no key or hidden data | Satisfied as a candidate design; schema part executed, runtime `NOT_RUN` | `REQ-QB-CBT-006`, `ALG-QB-CBT-007`, `TST-QB-CBT-002`, `004`, `005`; `SPC-QB-CBT-09`, `10`, `11` executed |
| Given concurrent submit or retry, then the oracle shows one final receipt | Satisfied as a candidate design; runtime `NOT_RUN` | `ALG-QB-CBT-004`, `REQ-QB-CBT-004`, `TST-QB-CBT-016`, `017`, `018`, `040` |
| Given an interruption, then acknowledged responses are recovered and single-writer authority is set | Satisfied as a candidate design; authority set as a design constraint; offline authority is an ADR candidate | `ALG-QB-CBT-005`, `TST-QB-CBT-009`, `010`, `043`, `044`; `listOwnAttempts`; section 3.1 sets one writer per attempt; section 10 holds the offline options (`BLK-QB-CBT-06`) |
| Given keyboard, screen reader and extra-time needs, then scenarios and outcomes are documented | Satisfied as scenarios; not user-tested | Section 12, `ACC-QB-CBT-01`…`10`; `TST-QB-CBT-027`, `028`, `032` `NOT_RUN` |
| THR/DPIA, ALG, API/mock, BIA and load/recovery plan exist | Satisfied as candidates; mock `NOT_RUN` | Sections 5, 7, 9, 6, 14; the OpenAPI candidate passed the specification check of section 9.3 (script committed beside the file); no mock generated (section 9.4) |
| 10k concurrent is a hypothesis, not a benchmark result | Satisfied | Section 11 derives per-school assumptions; `WLD-QB-CBT-05`, `06`; no benchmark exists or is claimed |
| Scope: participant-safe DTO, secure media, tenant policy, stable order, authoritative timer, autosave, concurrent submit idempotency, regrade and audit, accommodation, offline authority ADR candidate, load model | Covered as candidates | `ParticipantItem` and `ParticipantMedia`; `POL-QB-CBT-01`…`12`; `ALG-QB-CBT-007`, `002`, `003`, `004`, `010`, `009`; `ADR-CAND-QB-CBT-01`; section 11 |
| Definition of done: traceable PR with version, source and HEAD, trace identifiers, evidence, expected versus actual, reviewer, blockers | Open until independent review and merge | Header, sections 2, 9.3, 17; reviewer entry `BLK-QB-CBT-13` |
| Definition of done: one issue, one branch, one PR; no self-approval | Open | Branch `docs/19-awqs-cbt-delivery-contracts`; independent review pending |
| Definition of done: no claim of testing, approval, certification or release without evidence; `NOT_RUN`, pending, deferred distinguished; synthetic data only | Satisfied for this document | Only the structural check of section 9.3 is marked executed; every `TST`, `LDT`, `RCT` is `NOT_RUN` or `DEFERRED`; examples are fictional |
| Dependencies: #16 and #17 results, #18 import interface only, #2 owner and contract | Open | `BLK-QB-CBT-01`, `03`, `04`; no import interface is needed by delivery in slice P |

## 19. What this document does not claim

It does not claim that any usability, accessibility, security, load, recovery or other test has been run (the only executed evidence is the structural check of the OpenAPI candidate in section 9.3, whose script is committed beside the file), nor that any threat is mitigated, any requirement approved, the contract frozen, registered, generated into a mock, accepted by an OpenAPI tool or compatible with any AWBMS contract, or that B06 or C03 is admitted to AWBMS or authorised for implementation. It does not claim any capacity, latency, availability, recovery time or recovery point, nor that 10,000 concurrent learners or any other number can be served. It does not claim legal compliance, conformance with a standard, certification, accessibility conformance or readiness. It does not decide the timer policy, late-submission rule, accommodation eligibility, retention, monitoring policy, offline authority, feedback path or tenant policy values. The AWBMS facts are readings of the named files at `63c018a`; the AWQS section numbers are those of drafts that are still changing.

## 20. References

| ID | Source | What was read |
|---|---|---|
| R-QB-CBT-01 | AWBMS step 8 conventions, `docs/specs/AWBMS-CONTRACTS-STEP-8.md` at `63c018a`: <https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/specs/AWBMS-CONTRACTS-STEP-8.md> | Sections 1, 2, 4, 5, 6, 7, 8 (`VERIFIED`, object database, 2026-12-10) |
| R-QB-CBT-02 | AWBMS OpenAPI and AsyncAPI drafts at `63c018a`: <https://github.com/ahliweb/awbms/tree/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/contracts/awbms> | Style, extension vocabulary, `ApiError`, event envelope (`VERIFIED`) |
| R-QB-CBT-03 | AWBMS ADR-0011, ADR-0016, ADR-0018 at `63c018a` under `docs/adr/` | Rate-limit posture, broker, mock approach (`VERIFIED`) |
| R-QB-CBT-04 | AWBMS PRD sections 6 to 8 and `REQ-007`; algorithm specification `PRM-01`, `PRM-06` at `63c018a` | Capacity assumptions, session lifetimes (`VERIFIED`) |
| R-QB-CBT-05 | AWBMS CBT research note at `63c018a`: <https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md> | Load model, acceptance profile, backend requirements, method (`VERIFIED`; non-binding) |
| R-QB-CBT-06 | OpenAPI Specification v3.1.0: <https://spec.openapis.org/oas/v3.1.0.html> | Page fetched 2026-12-10 (HTTP 200); title, version and JSON Schema 2020-12 dialect read |
| R-QB-CBT-07 | JSON Schema Draft 2020-12 (AWQS reference R21) | Dialect used by the check; not re-fetched here |
| R-QB-CBT-08 | W3C WCAG 2.2 (AWQS reference R11) | Only the success criteria cited by the UX plan are used; not re-fetched here |

## Changelog

- v0.2.0 (2026-12-10): independent review fixes F19-01…F19-22. Baseline moved to `main` `73269c5`; contract and a committed specification check script moved to `docs/slices/awqs/contracts/` (internal tool names removed from §9.3, which is compressed); `listOwnAttempts` (`API-QB-CBT-016`) added so a participant finds the attempt or receipt without starting another; a read never finalizes an attempt (`ALG-QB-CBT-002`); timer snapshot limited to the three operations that carry it, with the database clock named as the time source; `AWQS_ACK_MISSING` recovery (retained acknowledged answers, `COB-QB-CBT-09`, `-10`), one rate-limited alarm per attempt; concurrent start handling and the attempt limit requirement `REQ-QB-CBT-014`; envelopes and `ApiError` closed, `anchored` dropped from the participant response, `maxAgeSeconds` and poll hints added; idempotency of the incident note and accommodation; B-NONE defined, code lists and examples corrected; feedback storage conflict stated (`DLT-QB-CBT-04`); hand-offs from #16 and #17 recorded (`DLT-QB-CBT-09`…`13`, `OQ-QB-CBT-11`); `TST-QB-CBT-043`…`046`, `SPC-QB-CBT-15`…`19`; UX plan errata `DLT-QB-CBT-11` applied in UX plan v0.2.1.
- v0.1.0 (2026-12-10): initial candidate delivery, security, accessibility and continuity contracts for issue #19 (Document Changeset QB-05) with the OpenAPI 3.1 candidate (first drafted at the repository root, now `docs/slices/awqs/contracts/awqs-delivery.openapi.yaml`): threat model delta and privacy input, BIA, attempt state machine and algorithms, error contract, offline ADR candidate, workload model, accessibility scenarios, negative oracles, load and recovery plan, blockers. Introduced `REQ-QB-CBT-001`…`013`, `THR-QB-CBT-001`…`019`, `DPIA-QB-001`…`013`, `BIA-QB-CBT-01`…`05`, `ALG-QB-CBT-001`…`011`, `API-QB-CBT-001`…`015`, `TST-QB-CBT-001`…`042`, `SPC-QB-CBT-01`…`14`, `BLK-QB-CBT-01`…`13` and the other identifiers listed in section 1.
