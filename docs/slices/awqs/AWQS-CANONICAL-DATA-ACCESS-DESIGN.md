# AWQS Canonical Schema, Lifecycle, Scoring and Data/Access Design (B06 CBT / C03 Question Bank)

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, independent-review findings applied, re-review pending | Issue #17 | Lifecycle step(s): 5, 6, 7 (candidates for B06/C03)
Document Changeset: QB-03
Evidence baseline: AWSS `main` at `1890815` (read 2026-12-10); AWQS standard v0.2.1, discovery PRD v0.2.1 and UX plan v0.2.0 as on that commit; AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` read from the object database only (ERD and data dictionary v0.4.0, authorization matrix v0.2.1, algorithm specification v0.2.0); owner decisions DEC-006, DEC-008, DEC-009 and DEC-012 of 2026-12-10 as recorded in [DECISIONS.md](../../DECISIONS.md); RFC 8785 page fetched 2026-12-10 (HTTP 200); schema and fixture check of 2026-12-10 (section 12.1).

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is the candidate data, scoring and access design for AWQS, the AhliWeb Question Standard, which underlies two capabilities of the AWSS catalogue: B06 (computer-based test, "CBT") and C03 (question bank and practice). It covers three lifecycle steps for these capabilities: step 5 (entity-relationship diagram, "ERD", and data dictionary), step 6 (role, attribute and row-level-security matrix) and step 7 (domain and verification algorithms). It also carries the candidate JSON Schema, synthetic fixtures and negative test oracles for issue #17. Every statement is a CANDIDATE: nothing here is a decision, a frozen contract or an authorisation to implement.

**Scope.** (1) An entity model with tenant-scoped composite keys, immutable item versions, options with stable identifiers, scoring rules and rubrics, curriculum references, blueprints and exam-form versions, attempts, responses, score revisions, import jobs, export jobs, audit, and source and licence. (2) The seven lifecycle states of AWQS with guards and invariants. (3) Scoring algorithms for the five P0 item types, option shuffling that scores by stable identifier, and regrade producing score revisions. (4) A permission matrix that keeps item access, key access, publication, export, exam delivery and regrade apart, and candidate row-level-security policies. (5) A threat and privacy delta and negative test oracles. (6) The JSON Schema candidate under `schema/` and its executed validation.

**Non-goals.** Product code, migrations, API contracts (issue #19), import and export grammars (issue #18), psychometrics and AI governance in depth (issue #20), the delivery protocol and capacity (issue #19), and any architecture decision record change. No table number of AWBMS is invented: tables of this document carry local identifiers `TBL-QB-nnn`, and AWBMS platform capabilities are named by capability and document section at the pin.

**Owner decisions this design follows (2026-12-10, recorded in the [decision register](../../DECISIONS.md) as DEC-008, DEC-009 and DEC-012).**

| Decision | Statement | Consequence for this design |
|---|---|---|
| DEC-008 | One AWBMS tenant per school ("Satu tenant per sekolah"). | Every tenant-scoped row carries one `tenant_id`; no shared bank, no `NULL` tenant, no cross-tenant read, view or job. A licensed copy into another tenant is an explicit export package imported there as an independent version (`ALG-QB-011`, `INV-QB-025`). |
| DEC-009 | First slice is the question bank and formative practice only; summative follows a workload profile and the AWBMS Gate 9. | Tables and columns needed only for summative or high-stakes use are marked `DEFERRED-by-DEC-009` but kept, so that pinning item versions, scoring rules, blueprint and seeds is not precluded later. |
| DEC-012 | One guardian identity across school tenants: one login federated to one principal per school tenant ([ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md)); tenants stay isolated. | The guardian link of results is a per-school relation verified and revocable by that school; no school sees another school's link or result. The realization needs AWBMS `OQ-01` and is `BLK-QB-DM-04`. |

**Relationships.**

| Document | Relationship |
|---|---|
| [AWQS question bank standard](../../AWQS-QUESTION-BANK-STANDARD.md) v0.2.1 | Upstream. Section 4 (canonical logical contract), section 3 (lifecycle states) and section 5 (security) are refined here. Differences from its illustrative JSON example are listed in section 4.2. |
| [AWQS discovery PRD](AWQS-DISCOVERY-PRD.md) v0.2.1 | Upstream. Requirements `REQ-QB-DSC-nnn` are traced in section 14. Section 10.2 of the PRD hands the mechanism of requirements `018`, `029` and `043` to this document. |
| [AWQS UX prototype and usability-test plan](AWQS-UX-PROTOTYPE-UXT-PLAN.md) v0.2.0 | Upstream. Screen data needs `UI-QB-nnn.Dn` are mapped to tables in section 14.2. All usability tasks are `NOT_RUN`, so no freeze. |
| [AWBMS admission and frontend compatibility](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md); [ADR-0001](../../ADR-0001-RUST-BACKEND.md); [decision register](../../DECISIONS.md) | Boundary. AWBMS is the sole target system of record; admission of school domain modules is `PENDING`; the AWBMS maintainers closed ahliweb/awbms#136 on 2026-12-09 (UTC) with a disposition recorded in AWBMS ADR-0022 (not at the pin; see [AWSS issue #2](https://github.com/ahliweb/awss/issues/2)). |
| Issues #18, #19, #20, #21 | Downstream consumers of the identifiers defined here. |

## 2. Conventions and inputs

**Status vocabulary** is the AWSS one: `VERIFIED`, `CANDIDATE`, `ASSUMPTION`, `NOT_RUN`, `PENDING`, `BLOCKED`, `DEFERRED`, `N/A (reason)`.

**Slice marker.** Each table carries one marker: `S1` (needed by the first slice of DEC-009, the question bank); `S1/D` (exists in the first slice only if formative practice delivery is part of it, which is for issue #21 to decide; its summative-only columns and behaviour are `DEFERRED-by-DEC-009`); `D` (`DEFERRED-by-DEC-009`: summative or high-stakes only, kept so that pinning is not precluded; trigger: a workload profile and the AWBMS Gate 9 as DEC-009 states).

**Candidate module keys.** For the AWBMS rule of one writer module per table, two keys are proposed: `qb_bank` (authoring, review, import and export tables) and `qb_assessment` (blueprints, exam forms, attempts, scoring and results). The names and the split are a proposal; module ownership is for the AWBMS maintainers under DEC-006.

**Identifiers and keys (AWBMS convention, adopted as a candidate).** Every tenant-scoped table has `tenant_id uuid NOT NULL` first and the primary key `(tenant_id, id)`. Every reference between tenant-scoped tables is a composite foreign key `(tenant_id, x_id) REFERENCES x (tenant_id, id)`, so a row cannot point at another tenant's row. Time is `timestamptz`. Text enumerations are `text` with a `CHECK`, so adding a value is an expand-and-contract change. Free text that could describe a person is marked `FT` and redacted from logs. A table marked `S0` has the standard columns `tenant_id`, `id`, `created_at`, `updated_at`; `S0-ro` omits `updated_at` (append-only or immutable rows). Source: AWBMS data dictionary sections 2.1 and 3.3 at `63c018a`.

**Data classification codes.** The AWBMS codes are `P` public, `I` internal, `C` confidential, `R` restricted-personal, `S` secret-credential; `P*` means public only after publication. This design adds one code, `K`: key-bearing content, a sub-class of `C` that has its own permission (`awqs:key.read…`) and that must never reach a participant projection (`INV-QB-021`). A column takes the highest level of any datum it can hold. All classifications below are candidates for the privacy officer to confirm (`BLK-QB-DM-05`).

**Retention classes (candidates).** Each class names the trigger from which a period would run; no figure is proposed. The AWBMS retention mechanism (a `purge_after` column, a legal-hold check that the database enforces, a disposal path through a worker) is reused as designed there (data dictionary section 3.7 at `63c018a`).

Every period is `(set by owner; not yet set)`; the class and its trigger are:

- `RC-QB-01`: item content, versions, options, keys, rubrics, media references, curriculum references. Trigger: bank archived and no retained attempt or release references the version.
- `RC-QB-02`: review decisions, checklist outcomes, transitions, contributors. Trigger: item version archived.
- `RC-QB-03`: import jobs, staged rows, diagnostics. Trigger: job committed, cancelled or expired.
- `RC-QB-04`: export jobs, their item lists and artefacts. Trigger: `expires_at` of the export.
- `RC-QB-05`: attempts, attempt items, responses, score revisions, manual score entries. Trigger: attempt submission or expiry (practice and summative may differ).
- `RC-QB-06`: regrade cases, releases, accommodations, proctor actions. Trigger: case closed or exam closed.
- `RC-QB-07`: analytics snapshots (aggregates). Trigger: snapshot computed.
- `RC-QB-08`: source, licence and AI provenance records. Trigger: with the item version.
- `RC-QB-00`: configuration that lives as long as its owner row (banks, curriculum profiles, blueprints, exam forms). Trigger: owner row removed or tenant offboarded; no ordinary purge.

**AWBMS platform capabilities reused, not re-modelled here.** Each is named by capability and located at the pin; none is given a table number.

| Capability | Where at `63c018a` | Use here |
|---|---|---|
| Append-only audit store, written in the same transaction as the change | Data dictionary section 3.4 | Every `awqs.*` operation of section 9.2 writes an audit row; the domain history tables (`TBL-QB-019`) add queryable lifecycle facts and do not replace audit. |
| Idempotency key (natural key tenant, scope, actor, key; 24-hour expiry) | Data dictionary section 3.6 | Import commit, export request, final submit and regrade commit (`ALG-QB-010`, `ALG-QB-009`). Domain uniqueness constraints below make idempotency hold beyond the 24 hours. |
| Transactional outbox and jobs, per-tenant claiming | Data dictionary sections 3.9 and 3.10; algorithm specification | Notifications, export generation, scoring jobs and retention. |
| Legal hold and retention disposal | Data dictionary section 3.7 | Disposal of item and attempt data; no hard delete of referenced versions (`INV-QB-024`). |
| Principals, roles, permissions, separation-of-duties rules | Authorization matrix sections 3 and 7 | Author, reviewer and other actors are principals of one tenant. Whether learners and guardians are principals is `BLK-QB-DM-04`. |
| Media registry and approved storage port | Not specified for school domains | `TBL-QB-013` references media by identifier; the registry is `BLK-QB-DM-10`. |

**Tenant model.** One AWBMS tenant per school (DEC-008, [DECISIONS.md](../../DECISIONS.md)); AWBMS ADR-0014 keeps one principal per tenant, so a person in two tenants has two principals (authorization matrix section 3.1 at the pin); for a guardian DEC-012 federates one login to one principal per school ([ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md)).

## 3. Entity model

### 3.1 Table register

Forty-six candidate tables, `TBL-QB-001` to `TBL-QB-046` (`TBL-QB-046` was added by the review fixes). All are tenant-scoped (`T`). There is no global table (`INV-QB-025`). Attribute-level detail is in section 5.

| ID | Table | Purpose | Slice | Module |
|---|---|---|---|---|
| `TBL-QB-001` | `question_banks` | A bank of items with a pool scope (`practice` or `confidential`) | S1 | `qb_bank` |
| `TBL-QB-002` | `items` | Logical item: stable identity and fixed type across versions | S1 | `qb_bank` |
| `TBL-QB-003` | `item_versions` | One version of an item: content, status, digest; immutable after review | S1 | `qb_bank` |
| `TBL-QB-004` | `item_version_contributors` | Everyone who authored or edited a version (for separation of duties) | S1 | `qb_bank` |
| `TBL-QB-005` | `item_options` | Options with stable identifiers, unique within a version | S1 | `qb_bank` |
| `TBL-QB-006` | `item_scoring_rules` | Scoring scalars per version (mode, points, penalty), key-bearing | S1 | `qb_bank` |
| `TBL-QB-007` | `item_scoring_keys` | Key option identifiers, with a composite key to the options | S1 | `qb_bank` |
| `TBL-QB-008` | `item_accepted_answers` | Accepted short-answer variants, key-bearing | S1 | `qb_bank` |
| `TBL-QB-009` | `item_feedback_texts` | Explanation and per-option feedback, key-bearing | S1 | `qb_bank` |
| `TBL-QB-010` | `item_rubrics` | Rubric of a constructed-response version, key-bearing | S1 | `qb_bank` |
| `TBL-QB-011` | `rubric_criteria` | Criteria of a rubric | S1 | `qb_bank` |
| `TBL-QB-012` | `rubric_levels` | Levels and points of a criterion | S1 | `qb_bank` |
| `TBL-QB-013` | `item_media_refs` | Media references with alternative text | S1 | `qb_bank` |
| `TBL-QB-014` | `curriculum_profiles` | Tenant-configured, versioned curriculum profile | S1 | `qb_bank` |
| `TBL-QB-015` | `curriculum_elements` | Elements of a profile (CP, TP or other types by configuration) | S1 | `qb_bank` |
| `TBL-QB-016` | `item_curriculum_refs` | Curriculum references of an item version | S1 | `qb_bank` |
| `TBL-QB-017` | `item_version_reviews` | Review and approval decisions with the reviewed content digest | S1 | `qb_bank` |
| `TBL-QB-018` | `review_checklist_outcomes` | Outcome per checklist criterion `CHK-01`…`CHK-15` | S1 | `qb_bank` |
| `TBL-QB-019` | `item_version_transitions` | Append-only lifecycle history with actor and reason | S1 | `qb_bank` |
| `TBL-QB-020` | `item_sources` | Source kind, rights status and licence reference per version | S1 | `qb_bank` |
| `TBL-QB-021` | `item_ai_provenance` | Model, version, prompt template, date and output digest of AI drafts | S1 | `qb_bank` |
| `TBL-QB-022` | `item_clone_links` | Opaque provenance of a licensed clone received from another tenant | S1 | `qb_bank` |
| `TBL-QB-023` | `import_jobs` | Staged import with digest, mode and idempotency key | S1 | `qb_bank` |
| `TBL-QB-024` | `import_rows` | Staged records with source location and result | S1 | `qb_bank` |
| `TBL-QB-025` | `import_diagnostics` | Diagnostics with severity, code and location | S1 | `qb_bank` |
| `TBL-QB-026` | `export_jobs` | Authorised export request, class, expiry and artefact reference | S1 | `qb_bank` |
| `TBL-QB-027` | `blueprints` | Blueprint (kisi-kisi) identity | S1/D | `qb_assessment` |
| `TBL-QB-028` | `blueprint_versions` | Versioned blueprint bound to a curriculum profile | S1/D | `qb_assessment` |
| `TBL-QB-029` | `blueprint_cells` | Cell: curriculum element, cognitive level, count, marks | S1/D | `qb_assessment` |
| `TBL-QB-030` | `exam_forms` | Exam form or practice set identity with one purpose | S1/D | `qb_assessment` |
| `TBL-QB-031` | `exam_form_versions` | Form version: pinned seeds, policies, retention class, notice version | S1/D | `qb_assessment` |
| `TBL-QB-032` | `exam_form_items` | Pinned item versions of a form version | S1/D | `qb_assessment` |
| `TBL-QB-033` | `exam_form_item_views` | Participant-safe projection written at publish; the only item content a participant can read | S1/D | `qb_assessment` |
| `TBL-QB-034` | `attempts` | Attempt of a participant on a form version, with receipt | S1/D | `qb_assessment` |
| `TBL-QB-035` | `attempt_items` | Per-attempt question position and persisted option order | S1/D | `qb_assessment` |
| `TBL-QB-036` | `responses` | Append-only answer events with client sequence | S1/D | `qb_assessment` |
| `TBL-QB-037` | `score_revisions` | Append-only score revisions per attempt | S1/D | `qb_assessment` |
| `TBL-QB-038` | `score_revision_items` | Points per attempt item in a revision, with scoring basis | S1/D | `qb_assessment` |
| `TBL-QB-039` | `manual_score_entries` | Rubric-level selections by a scorer | S1/D | `qb_assessment` |
| `TBL-QB-040` | `exam_form_decisions` | Approval of an exam form | D | `qb_assessment` |
| `TBL-QB-041` | `regrade_cases` | Appeal or error case with requester, approver and finding | D | `qb_assessment` |
| `TBL-QB-042` | `result_releases` | Release of a result to participant, guardian or the B03 interface | D | `qb_assessment` |
| `TBL-QB-043` | `accommodations` | Recorded accommodation category per participant and form (no diagnosis) | D | `qb_assessment` |
| `TBL-QB-044` | `proctor_actions` | Proctor incidents and time extensions with reason | D | `qb_assessment` |
| `TBL-QB-045` | `analytics_snapshots` | Cohort-and-version analytics aggregates (detail in issue #20) | D | `qb_assessment` |
| `TBL-QB-046` | `export_job_items` | Item versions selected into an export job, so that what left the system is listable | S1 | `qb_bank` |

### 3.2 Entity-relationship diagrams

Every arrow between tenant-scoped tables is a composite `(tenant_id, …)` reference; the diagrams do not repeat `tenant_id`. `||--o{` reads "one to many" and `||--o|` "one to at most one". The diagrams show keys and relationships, not columns.

**Authoring, review and provenance (`S1`).**

```mermaid
erDiagram
  question_banks ||--o{ items : "contains"
  items ||--o{ item_versions : "has versions"
  item_versions ||--o{ item_version_contributors : "authored or edited by"
  item_versions ||--o{ item_options : "has options"
  item_versions ||--o| item_scoring_rules : "scored by"
  item_versions ||--o{ item_scoring_keys : "key set"
  item_options ||--o{ item_scoring_keys : "is key"
  item_versions ||--o{ item_accepted_answers : "accepts"
  item_versions ||--o{ item_feedback_texts : "explains"
  item_options ||--o{ item_feedback_texts : "optional per option"
  item_versions ||--o| item_rubrics : "rubric"
  item_rubrics ||--o{ rubric_criteria : "has"
  rubric_criteria ||--o{ rubric_levels : "has"
  item_versions ||--o{ item_media_refs : "shows"
  curriculum_profiles ||--o{ curriculum_elements : "has"
  item_versions ||--o{ item_curriculum_refs : "aligned to"
  curriculum_elements ||--o{ item_curriculum_refs : "referenced by"
  item_versions ||--o{ item_version_reviews : "decided by"
  item_version_reviews ||--o{ review_checklist_outcomes : "records"
  item_versions ||--o{ item_version_transitions : "history"
  item_versions ||--o| item_sources : "source and rights"
  item_versions ||--o| item_ai_provenance : "AI draft only"
  item_versions ||--o| item_clone_links : "licensed clone only"
```

The diagram shows that every key, rubric, accepted answer and feedback text hangs off one immutable item version, and that a key option is a composite reference to an option of the same version in the same tenant.

**Import and export (`S1`).**

```mermaid
erDiagram
  import_jobs ||--o{ import_rows : "stages"
  import_jobs ||--o{ import_diagnostics : "reports"
  import_rows ||--o{ import_diagnostics : "located at"
  import_rows ||--o| item_versions : "creates draft"
  import_jobs ||--o{ item_sources : "provenance of"
  question_banks ||--o{ export_jobs : "exported from"
  export_jobs ||--o{ export_job_items : "lists"
  item_versions ||--o{ export_job_items : "selected into"
```

The diagram shows that an import creates only draft versions through staged rows, and that an export is a job tied to a bank and to a recorded list of selected versions rather than a direct read.

**Assembly, delivery and scoring (`S1/D`; the lower part is `D`).**

```mermaid
erDiagram
  curriculum_profiles ||--o{ blueprint_versions : "bound to"
  blueprints ||--o{ blueprint_versions : "versions"
  blueprint_versions ||--o{ blueprint_cells : "cells"
  curriculum_elements ||--o{ blueprint_cells : "targets"
  exam_forms ||--o{ exam_form_versions : "versions"
  blueprint_versions ||--o{ exam_form_versions : "assembled against"
  exam_form_versions ||--o{ exam_form_items : "pins"
  item_versions ||--o{ exam_form_items : "pinned as"
  exam_form_items ||--o| exam_form_item_views : "projected to"
  exam_form_versions ||--o{ attempts : "taken as"
  attempts ||--o{ attempt_items : "presents"
  exam_form_items ||--o{ attempt_items : "instance of"
  attempt_items ||--o{ responses : "answered by"
  attempts ||--o{ score_revisions : "scored as"
  score_revisions ||--o{ score_revision_items : "points"
  attempt_items ||--o{ score_revision_items : "scored item"
  attempt_items ||--o{ manual_score_entries : "marked by scorer"
  exam_form_versions ||--o{ exam_form_decisions : "approved by"
  regrade_cases ||--o{ score_revisions : "produces"
  score_revisions ||--o{ result_releases : "released as"
  exam_form_versions ||--o{ accommodations : "adjusted by"
  attempts ||--o{ proctor_actions : "acted on"
  exam_form_versions ||--o{ analytics_snapshots : "analysed in"
```

The diagram shows that attempts reference a form version and, through its pinned rows, immutable item versions, and that each regrade adds score revisions instead of changing earlier ones.

## 4. Canonical schema candidate

### 4.1 Shape of the schema

The file [`schema/awqs-item-version.schema.json`](schema/awqs-item-version.schema.json) is a JSON Schema in the Draft 2020-12 dialect, pinned by `$schema` (AWQS reference R21). It describes one item version as exchanged and stored logically, and is marked CANDIDATE in its `$comment`. The document is discriminated by `type` (the five P0 types; later types are deliberately rejected). Per-type rules sit in `if`/`then` branches; the scoring of `multiple_choice` uses `oneOf` over `mode`, so a failing multiple-choice scoring object reports nested errors instead of one message. Some OpenAPI generators handle `if`/`then` poorly; issue #19 checks that before the schema is reused in a contract.

| Aspect | Candidate rule |
|---|---|
| Identity | `item_id` (opaque, stable across versions) and `version` (integer from 1). A source file position or a content hash is never identity (AWQS section 4). |
| Options | `options[]` with `id` (stable, unique within the version, `SEM-01`) and `text`; no correctness flag on an option (a schema-invalid fixture proves it); optional `anchored` keeps a position when shuffled; optional `feedback` is key-bearing. |
| Scoring | One object per type, detailed in the next rows. |
| Scoring by type | `single_choice`: exactly one key. `multiple_choice`: `mode` `exact` or `partial`; `partial` requires `wrong_penalty_fraction` above 0 and at most 1. `true_false`: `correct_value`. `short_answer`: `accepted_answers`, `normalisation`, `unmatched_policy`. `essay`: a rubric. |
| Lifecycle | `status` is exactly the seven AWQS states: `draft`, `structurally_validated`, `in_review`, `approved`, `published`, `retired`, `archived`. |
| Purpose | `eligible_purposes` is a subset of `formative`, `practice`, `summative`, `high_stakes` (`REQ-QB-DSC-041`). |
| Source and licence | `source.kind` is `synthetic`, `authored`, `imported`, `licensed_clone` or `ai_draft`; `licensed_clone` requires `license_ref` and `ai_draft` requires `ai_provenance`. `rights_status` is `review_pending`, `school_owned`, `third_party_licensed` or `rejected` (a candidate vocabulary, `OQ-QB-DM-06`). |
| Versioning | `schema_version` is required and the candidate accepts only `0.1.0`. |
| Annotations | `x-awqs-class` marks `key-bearing`, `restricted-metadata` and `staff-only` paths (listed in section 4.3). Validators ignore it; the participant projection (`ALG-QB-008`) excludes every annotated path and `TST-QB-DM-016` checks that none appears. |
| Limits | No maximum length is set for stems, options or answers: the limits are `(set by owner; not yet set)` and belong to the import limits of issue #18. At most 26 options is aligned with the strict Aiken profile of AWQS section 2. |

### 4.2 Differences from the illustrative example of AWQS section 4

AWQS section 4 says its example is "illustrative, not frozen schema". Where this candidate differs, the table shows why. None changes an AWQS requirement.

| AWQS example field | Candidate | Reason |
|---|---|---|
| `curriculum` object with `subject`, `grade`, `objective_ref` | `curriculum` with `subject`, `grade`, `refs[]` (`profile_id`, `element_id`) and `non_curricular_reason` | The PRD (section 6) makes profile and element tenant configuration and allows a non-curricular reason (`REQ-QB-DSC-004`). |
| `scoring` with `correct_option_ids`, `max_points`, `incorrect_points`, `unanswered_points` | Same names for `single_choice`; other types add `mode`, `wrong_penalty_fraction`, `accepted_answers`, `rubric` | Needed by the five types; names kept where they exist. |
| `source` with `kind`, `rights_status` | Adds `license_ref`, `note`, `ai_provenance` | AWQS section 3 requires provenance of AI drafts and licence for clones. |
| No `eligible_purposes` | Added | `REQ-QB-DSC-041`. |
| `explanation` | Kept, marked key-bearing | `REQ-QB-DSC-023`. |
| `true_false` only as two options in Aiken | `true_false` has `labels` and `correct_value`, no options | A boolean answer needs no option identifiers. The Aiken mapping is for issue #18. |

### 4.3 Key-bearing field registry

These schema paths are never present in a participant-readable table or projection. The registry is the allowlist complement used by `ALG-QB-008` and the source of `INV-QB-021` and the column grants of section 10.

| Path in the schema | Table (section 5) | Class | Visible to |
|---|---|---|---|
| `scoring` (all keys, points, accepted answers, rubric) | `TBL-QB-006`…`012` | `K` | Per `PERM-QB-009`…`013` only |
| `explanation`; `options[].feedback` | `TBL-QB-009` | `K` | Only through the separate feedback path when the form feedback policy allows (`PERM-QB-014`, `OQ-QB-DM-02`); never as a stored row the participant reads |
| `source.ai_provenance` | `TBL-QB-021` | `C` (restricted metadata) | Reviewer, approver, auditor (metadata only) |
| `eligible_purposes`, `difficulty_estimate`, `cognitive_level`, `curriculum`, `status`, `source` (schema annotation `staff-only`) | `TBL-QB-003`, `016`, `020` | `C` | Staff roles; never the participant |
| `stem`, `options[].id`, `options[].text`, `media` | `TBL-QB-003`, `005`, `013`; copied to `TBL-QB-033` | `C` before release, `P*` for public practice | Participant through `TBL-QB-033` only, after the attempt starts |

Option identifiers must be opaque: an identifier that encodes correctness (for example a suffix `_correct`) defeats the projection (`THR-QB-003`). The fixtures use short synthetic identifiers for readability only.

## 5. Data dictionary

All entries are `CANDIDATE`. Columns listed are those beyond the standard columns (`S0` or `S0-ro`, section 2). `FK` always means the composite tenant key. `Cl` is the classification (section 2), `RC` the retention class (section 2; every period `(set by owner; not yet set)`). "Immutable after review" means the application and the database refuse the change (`INV-QB-006`, `INV-QB-007`). Participant identifiers (`participant_id`) refer to a learner identity that AWBMS v1 does not yet model (`BLK-QB-DM-04`).

### 5.1 Authoring core (`S1`, module `qb_bank`)

**`TBL-QB-001` `question_banks`** (S0, `RC-QB-00`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `bank_key` | `text NOT NULL`, unique per tenant | I | Human-readable key |
| `display_name` | `text NOT NULL` | I | |
| `pool_scope` | `text CHECK IN ('practice','confidential')`, immutable once the bank has an item | I | Separates public practice content from confidential exam pools (AWQS section 3) |
| `archived_at` | `timestamptz NULL` | I | |

**`TBL-QB-002` `items`** (S0-ro, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `bank_id` | FK to `TBL-QB-001` | I | |
| `item_ref` | `text NOT NULL`, unique per tenant | I | The `item_id` of the schema |
| `type` | `text CHECK IN` the P0 types, never updated | I | `INV-QB-002`; later types are added by expand-and-contract |
| `created_by` | FK to the platform principal | I | |

**`TBL-QB-003` `item_versions`** (S0, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_id` | FK to `TBL-QB-002` | I | |
| `version_no` | `int CHECK >= 1`; unique (`tenant_id`, `item_id`, `version_no`) | I | |
| `status` | `text CHECK IN` the seven AWQS states | I | Changed only by the transition path (section 6) |
| `language` | `text NOT NULL` | I | Language tag, for example `id-ID` |
| `subject`, `grade` | `text NULL`; `smallint NULL CHECK (grade BETWEEN 1 AND 12)` | I | Descriptive fields of the schema `curriculum` object; the curriculum references themselves are `TBL-QB-016` |
| `stem_format`, `stem_text` | `text CHECK IN ('plain')`; `text NOT NULL CHECK (btrim(stem_text) <> '')` | C, FT | Pre-release content; `P*` for public practice after publication |
| `shuffle_options` | `boolean NULL` | I | Only for choice types |
| `true_text`, `false_text` | `text NULL` | C | Only for `true_false` |
| `cognitive_level` | `text NULL CHECK IN ('C1',…,'C6')` | C | Thinking process, not difficulty |
| `difficulty_estimate` | `text NULL CHECK IN ('easy','medium','hard')` | C | Author estimate; empirical values are analytics (issue #20) |
| `eligible_purposes` | `text[] CHECK <@ {'formative','practice','summative','high_stakes'}` | C | `REQ-QB-DSC-041` |
| `non_curricular_reason` | `text NULL CHECK IN ('non_curricular_practice','other_documented')` | I | `REQ-QB-DSC-004` |
| `schema_version` | `text NOT NULL` | I | Candidate accepts `0.1.0` |
| `content_digest` | `bytea NULL`, 32 bytes | I | Set when `structurally_validated` (`ALG-QB-012`) |
| `content_frozen_at` | `timestamptz NULL` | I | Set on entering `in_review`; content immutable from then |
| `supersedes_version_id` | FK to `TBL-QB-003` NULL | I | Links a new version to the one it revises |
| `published_at`, `retired_at`, `retired_reason_code`, `archived_at` | `timestamptz NULL`; `text NULL` | I | Lifecycle facts |
| `created_by` | FK to the platform principal | I | |

**`TBL-QB-004` `item_version_contributors`** (S0-ro, `RC-QB-02`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK to `TBL-QB-003` | I | |
| `principal_id` | FK to the platform principal | I | Pseudonymous reference |
| `contribution` | `text CHECK IN ('author','editor')` | I | Feeds the separation-of-duties check (`INV-QB-010`) |

**`TBL-QB-005` `item_options`** (S0, immutable after review, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK to `TBL-QB-003` | I | |
| `option_id` | `text NOT NULL`, pattern as the schema; unique (`tenant_id`, `item_version_id`, `option_id`) | I | The stable identifier; target of key references. Enforces `SEM-01` |
| `position` | `int CHECK >= 1`, unique per version | I | Authoring order only; never used for scoring (`INV-QB-005`) |
| `option_text` | `text NOT NULL CHECK (btrim(option_text) <> '')` | C, FT | |
| `anchored` | `boolean NOT NULL DEFAULT false` | I | Keeps its slot when shuffled |

**`TBL-QB-006` `item_scoring_rules`** (S0, key-bearing, immutable after review, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK to `TBL-QB-003`, unique | K | |
| `scoring_mode` | `text CHECK IN ('single_key','exact_set','partial_set','true_false','accepted_answers','rubric')` | K | Must match the item `type` (trigger) |
| `max_points` | `numeric(7,2) CHECK > 0` | K | Two decimals (`SEM-04`) |
| `incorrect_points`, `unanswered_points` | `numeric(7,2) CHECK <= 0`; `incorrect_points <= unanswered_points` | K | `SEM-07`; `incorrect_points` is `NULL` for `partial_set` and `rubric`, and `unanswered_points` is 0 for those two modes |
| `wrong_penalty_fraction` | `numeric(3,2) NULL CHECK (> 0 AND <= 1)` | K | Present only for `partial_set` |
| `correct_value` | `boolean NULL` | K | Only for `true_false` |
| `case_sensitive`, `unmatched_policy` | `boolean NULL`; `text NULL CHECK IN ('zero','manual_review')` | K | Only for `accepted_answers` |
| `second_scorer_required` | `boolean NULL` | K | Only for `rubric` |

**`TBL-QB-007` `item_scoring_keys`** (S0-ro, key-bearing, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id`, `option_id` | Composite FK (`tenant_id`, `item_version_id`, `option_id`) to `TBL-QB-005`; unique | K | Enforces `SEM-02` and cross-tenant safety in the database. Count by type (exactly one for `single_choice`, at least one for `multiple_choice`) by deferred constraint trigger |

**`TBL-QB-008` `item_accepted_answers`** (S0, key-bearing, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK to `TBL-QB-003` | K | |
| `answer_text` | `text NOT NULL` | K, FT | Original text preserved |
| `answer_normalised` | `text NOT NULL`; unique per version | K | Output of `ALG-QB-002`; uniqueness enforces `SEM-08` |
| `points` | `numeric(7,2) NULL CHECK > 0` | K | At most `max_points`; default is `max_points` |

**`TBL-QB-009` `item_feedback_texts`** (S0, key-bearing, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id`, `option_id` | FK; `option_id` is `NULL` for the explanation, else composite FK to `TBL-QB-005` | K | |
| `kind` | `text CHECK IN ('explanation','option_feedback')`; `kind = 'explanation'` exactly when `option_id IS NULL` | K | |
| `body` | `text NOT NULL` | K, FT | Shown only when the form feedback policy allows (`PERM-QB-014`) |

**`TBL-QB-010` `item_rubrics`**, **`TBL-QB-011` `rubric_criteria`**, **`TBL-QB-012` `rubric_levels`** (S0, key-bearing, immutable after review, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_rubrics.item_version_id`, `rubric_ref` | FK, unique; `text NOT NULL` | K | One rubric per constructed-response version |
| `item_rubrics.total_points` | `numeric(7,2)` | K | Equals the sum of criteria maxima and `max_points` (`SEM-05`, deferred trigger) |
| `rubric_criteria.rubric_id`, `criterion_id`, `ordinal`, `description`, `max_points` | FK; `text`; `int`; `text` FT; `numeric(7,2) > 0`; unique (`rubric_id`, `criterion_id`) | K | |
| `rubric_levels.criterion_row_id`, `level_id`, `points`, `descriptor` | FK; `text`; `numeric(7,2) >= 0` and at most the criterion maximum; `text` FT; unique per criterion | K | One level must equal the criterion maximum (`SEM-05`) |

**`TBL-QB-013` `item_media_refs`** (S0, `RC-QB-01`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK | C | |
| `media_id` | `uuid NOT NULL` | C | Reference to the platform media registry; the foreign key waits for `BLK-QB-DM-10`; no public URL is stored |
| `kind`, `alt_text` | `text CHECK IN ('image')`; `text NOT NULL CHECK (btrim(alt_text) <> '')` | C | Alternative text is mandatory (`CHK-10`, `CHK-15`) |

**`TBL-QB-014` `curriculum_profiles`**, **`TBL-QB-015` `curriculum_elements`**, **`TBL-QB-016` `item_curriculum_refs`** (`RC-QB-00` for 014 and 015, `RC-QB-01` for 016)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `curriculum_profiles.profile_key`, `display_name`, `version_label`, `effective_from`, `status` | `text` unique per tenant; `text`; `text`; `date`; `text CHECK IN ('active','superseded')` | I | Versioned per school; never hard-coded (PRD section 6); under DEC-008 each school configures its own copy |
| `curriculum_elements.profile_id`, `element_key`, `element_type`, `parent_element_id`, `label` | FK; `text` unique per profile; `text`; self FK NULL; `text` | I | `element_type` is configured (CP, TP or other); the abbreviation set is not fixed here |
| `item_curriculum_refs.item_version_id`, `element_id` | Composite FKs; primary key on the pair | I | A version may reference several elements; the profile is implied by the element |

### 5.2 Review, lifecycle and provenance (`S1`, module `qb_bank`)

**`TBL-QB-017` `item_version_reviews`** (S0-ro, `RC-QB-02`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK | C | |
| `stage`, `outcome` | `text CHECK IN ('review','approval')`; `text CHECK IN ('accept','revise','reject','approve','return')` | C | |
| `reason_code`, `comment` | `text NULL`; `text NULL` FT | C | Both `NOT NULL` when the outcome is `revise`, `reject` or `return` (`REQ-QB-DSC-010`) |
| `reviewer_principal_id` | FK | I | Trigger: not a contributor of the version (`INV-QB-010`) |
| `reviewed_content_digest` | `bytea NOT NULL`, 32 bytes | I | Binds the decision to exact content (`INV-QB-007`) |
| `decided_at` | `timestamptz NOT NULL` | I | |

**`TBL-QB-018` `review_checklist_outcomes`** (S0-ro, `RC-QB-02`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `review_id` | FK to `TBL-QB-017` | C | |
| `criterion_code`, `result` | `text CHECK IN ('CHK-01',…,'CHK-15')`; `text CHECK IN ('pass','fail','na')`; unique per review | C | A decision needs an outcome for every criterion (`REQ-QB-DSC-007`) |

**`TBL-QB-019` `item_version_transitions`** (S0-ro, append-only, `RC-QB-02`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_version_id` | FK | I | |
| `from_status`, `to_status` | `text NULL`; `text NOT NULL`, both from the seven states | I | Only edges of section 6.2 |
| `actor_kind`, `actor_principal_id` | `text CHECK IN ('human','system')`; FK NULL | I | `INV-QB-026`: a `system` actor cannot reach `approved` or `published` |
| `reason_code`, `request_id`, `occurred_at` | `text NULL`; `text`; `timestamptz` | I | |

**`TBL-QB-020` `item_sources`**, **`TBL-QB-021` `item_ai_provenance`**, **`TBL-QB-022` `item_clone_links`** (`RC-QB-08`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `item_sources.item_version_id`, `source_kind`, `rights_status` | FK unique; `text CHECK` as the schema; `text CHECK` as the schema | C | Vocabulary is a candidate (`OQ-QB-DM-06`) |
| `item_sources.license_ref`, `note`, `import_job_id` | `text NULL` (required for `licensed_clone`); `text NULL` FT; FK NULL | C | Import hash is provenance, not identity |
| `item_ai_provenance.*` | `model_id`, `model_version`, `prompt_template_version` `text`; `generated_on date`; `output_digest bytea` (32 bytes) | C | Restricted metadata; required for `ai_draft` (AWQS section 3) |
| `item_clone_links.item_version_id`, `origin_ref`, `license_ref`, `package_digest`, `received_at` | FK unique; `text` opaque, no foreign key; `text NOT NULL`; `bytea`; `timestamptz` | C | `origin_ref` cannot be resolved by the receiving tenant (`INV-QB-025`) |

### 5.3 Import and export (`S1`, module `qb_bank`)

**`TBL-QB-023` `import_jobs`**, **`TBL-QB-024` `import_rows`**, **`TBL-QB-025` `import_diagnostics`** (`RC-QB-03`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `import_jobs.created_by`, `format`, `file_name`, `file_size_bytes` | FK; `text CHECK IN ('aiken','csv','xlsx','json')`; `text` FT; `bigint` | I | File name is free text and redacted from logs |
| `import_jobs.payload_digest`, `state`, `commit_mode`, `idempotency_key` | `bytea` 32; `text CHECK IN ('staged','committed','failed','cancelled','expired')`; `text NULL CHECK IN ('all','valid_only')`; `text NULL`, unique per tenant when set | I | `ALG-QB-010` |
| `import_jobs.committed_at`, `created_count`, `skipped_count`, `purge_after` | `timestamptz NULL`; `int`; `int`; `timestamptz` | I | |
| `import_rows.import_job_id`, `ordinal`, `source_location` | FK; `int`; `text NOT NULL` | I | Location is `line N`, `byte N`, a cell address, or the literal `unknown`; never invented (`REQ-QB-DSC-047`) |
| `import_rows.row_state`, `fingerprint`, `created_item_version_id`, `parsed_payload` | `text CHECK IN ('valid','invalid','duplicate_candidate','committed','skipped')`; `bytea`; FK NULL; `jsonb` | K | The payload holds stems and keys, so the row has the item-content class; the fingerprint is tenant-scoped and is not identity |
| `import_diagnostics.import_job_id`, `import_row_id`, `severity`, `code`, `message_key`, `location_kind`, `location_value` | FK; FK NULL; `text CHECK IN ('error','warning','info')`; `text`; `text`; `text CHECK IN ('line','byte_offset','cell','unknown')`; `text NULL` | I | `message_key` is a template key; raw stem or key text is never copied into a diagnostic or a log |

**`TBL-QB-026` `export_jobs`** (S0, `RC-QB-04`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `requested_by`, `export_class` | FK; `text CHECK IN ('items_no_key','items_with_key','licensed_clone_package','results')` | I | Class decides the permission (`PERM-QB-024`…`026`; `PERM-QB-050` for `results`, which is `D`) |
| `scope_kind`, `bank_id`, `selection_digest` | `text CHECK IN ('bank','selection')`; FK NULL; `bytea NULL` | I | |
| `format`, `state` | `text`; `text CHECK IN ('requested','authorised','generating','ready','expired','failed','revoked')` | I | |
| `license_ref` | `text NULL`; `NOT NULL` when the class is `licensed_clone_package` | C | `ALG-QB-011` |
| `expires_at`, `artefact_ref`, `artefact_digest`, `downloaded_at`, `idempotency_key` | `timestamptz`; `text NULL` (storage port, never a public URL); `bytea`; `timestamptz NULL`; `text` | I | The job re-checks the requester's permission when it runs and when the artefact is fetched (`INV-QB-027`) |

**`TBL-QB-046` `export_job_items`** (S0-ro, `RC-QB-04`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `export_job_id`, `item_version_id` | Composite FKs to `TBL-QB-026` and `TBL-QB-003`; unique pair | I | Written when the job is authorised; lets the audit and the privileged approver list what an export contained (`THR-QB-010`). No content or key is copied |

### 5.4 Assembly, delivery and scoring (`S1/D`, module `qb_assessment`)

**`TBL-QB-027`…`029` blueprints; `TBL-QB-030`…`033` forms** (`RC-QB-00`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `blueprints.blueprint_key`, `display_name` | `text` unique per tenant; `text` | I | Optional for practice, required for summative (`REQ-QB-DSC-005`) |
| `blueprint_versions.blueprint_id`, `version_no`, `status`, `curriculum_profile_id` | FK; `int`; `text CHECK IN ('draft','published')`; FK | I | Published versions are immutable |
| `blueprint_cells.blueprint_version_id`, `curriculum_element_id`, `cognitive_level`, `item_count`, `marks` | FK; FK; `text`; `int >= 1`; `numeric(7,2)` | I | |
| `exam_forms.form_key`, `display_name`, `purpose`, `audience_ref` | `text` unique per tenant; `text`; `text CHECK IN ('formative','practice','summative','high_stakes')`; `uuid NULL` | I | Exactly one purpose (`REQ-QB-DSC-001`); `audience_ref` points at a class group owned by academic master data (`BLK-QB-DM-14`) |
| `exam_form_versions.exam_form_id`, `version_no`, `state` | FK; `int`; `text CHECK IN ('draft','in_approval','approved','published','closed')` | I | Form states are a candidate; `in_approval` and `approved` are `D`  |
| `exam_form_versions.blueprint_version_id`, `duration_minutes`, `feedback_policy` | FK NULL; `int NULL`; `text CHECK IN ('immediate','after_submit','after_release')` | I | Practice sets may be untimed |
| `exam_form_versions.form_seed`, `order_algorithm_version` | `bytea` 32 bytes set at publish; `text` | C | Pinned at publish (`REQ-QB-DSC-018`, `OQ-QB-DM-01`); never sent to a client |
| `exam_form_versions.retention_class_ref`, `notice_version_ref`, `published_at`, `closed_at` | `text NULL`; `text NULL`; `timestamptz NULL`; `timestamptz NULL` | I | Both references required before opening to participants (`REQ-QB-DSC-026`); immutable after publish except `state` and `closed_at` |
| `exam_form_items.form_version_id`, `item_version_id`, `blueprint_cell_id`, `position`, `attachment` | FK; FK; FK NULL; `int`; `text CHECK IN ('selected','pending')` | I | `pending` exists only while the form is a draft and blocks publish (`INV-QB-012`) |
| `exam_form_item_views.form_item_id`, `projection_version`, `view_payload`, `view_digest` | FK unique; `text`; `jsonb`; `bytea` | C | Written once at publish by `ALG-QB-008`; contains no `K` field; the only item content a participant can read |

**`TBL-QB-034` `attempts`, `TBL-QB-035` `attempt_items`, `TBL-QB-036` `responses`** (`RC-QB-05`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `attempts.form_version_id`, `participant_id`, `attempt_no` | FK; `uuid` (external, `BLK-QB-DM-04`); `int >= 1`; unique on the triple | R | |
| `attempts.state`, `started_at`, `server_deadline`, `adjusted_deadline`, `submitted_at` | `text CHECK IN ('in_progress','submitted','expired','void')`; `timestamptz`; `timestamptz NULL`; `timestamptz NULL` (`D`); `timestamptz NULL` | R | Deadline is server-held (`REQ-QB-DSC-019`) |
| `attempts.receipt_id` | `uuid NULL`, unique per tenant | R | Exactly one final receipt per attempt (`INV-QB-016`) |
| `attempts.answered_count`, `attempts.last_saved_at` | `int NOT NULL DEFAULT 0`; `timestamptz NULL` | R | Counters maintained in the response transaction so a proctor can see progress without reading answers (`UI-QB-007.D2`, `RLS-QB-005`) |
| `attempt_items.attempt_id`, `form_item_id`, `question_position`, `flagged` | FK; FK; `int`; `boolean` | R | Unique per attempt on the item and on the position |
| `attempt_items.option_order` | `text[] NULL`; set once at the first presentation of the item to a permutation of the option identifiers, then refused by trigger | R | `question_position` is fixed at attempt start; `option_order` is persisted at first presentation (`INV-QB-015`) |
| `responses.attempt_item_id`, `client_seq`, `selected_option_ids`, `answer_text`, `received_at` | FK; `int >= 1`; `text[] NULL`; `text NULL` FT; `timestamptz` | R | Append-only; unique (`tenant_id`, `attempt_item_id`, `client_seq`); exactly one of the two answer columns is set; the current answer is the highest `client_seq` |

**`TBL-QB-037` `score_revisions`, `TBL-QB-038` `score_revision_items`, `TBL-QB-039` `manual_score_entries`** (`RC-QB-05`)

| Column | Type and constraint | Cl | Note |
|---|---|---|---|
| `score_revisions.attempt_id`, `revision_no`, `reason_code` | FK; `int >= 1`; `text CHECK IN ('initial','manual_score','regrade','policy_correction')`; unique (`attempt_id`, `revision_no`) | R | Append-only; the current revision is the highest number (`INV-QB-018`) |
| `score_revisions.regrade_case_id`, `computed_by_kind`, `computed_by_principal` | FK NULL; `text CHECK IN ('system','human')`; FK NULL | R | |
| `score_revisions.total_points`, `max_total_points` | `numeric(9,2)` | R | |
| `score_revision_items.score_revision_id`, `attempt_item_id`, `points`, `max_points` | FK; FK; `numeric(7,2)`; `numeric(7,2)` | R | Unique per revision and attempt item |
| `score_revision_items.basis`, `scoring_item_version_id`, `item_status` | `text CHECK IN ('auto','manual','override')`; FK; `text CHECK IN ('final','pending_manual')` | R | Records which version's key produced the points, so a regrade is explainable |
| `manual_score_entries.attempt_item_id`, `scorer_principal_id`, `criterion_id`, `level_id`, `points`, `entered_at` | FK; FK; `text`; `text`; `numeric(7,2)`; `timestamptz`; unique (`attempt_item_id`, `scorer_principal_id`, `criterion_id`) | R | Judgement about a learner's work |

### 5.5 Summative and results tables (`D`, module `qb_assessment`)

All rows in this group are `DEFERRED-by-DEC-009` (trigger: workload profile and AWBMS Gate 9). Key columns are listed so that pinning is not precluded.

| Table | Key columns (beyond standard) | Cl | RC | Rule it carries |
|---|---|---|---|---|
| `TBL-QB-040` `exam_form_decisions` (S0-ro) | `form_version_id`, `outcome` (`approve`, `return`), `decided_by`, `reason_code`, `comment` FT | C | `RC-QB-06` | Assembler of the form is not the approver for summative and high-stakes (SoD-2) |
| `TBL-QB-041` `regrade_cases` (S0) | `source` (`appeal`, `staff_report`, `item_correction`), `status`, `opened_by`, `finding`, `reason_code`, `comment` FT, `requested_by`, `approved_by`, `reviewer_principal_id`, `allow_lowering` (default false), `basis_item_version_id`, `applied_at` | R | `RC-QB-06` | `CHECK (approved_by IS NULL OR approved_by <> requested_by)`; reviewer is not a scorer of the response (`INV-QB-019`) |
| `TBL-QB-042` `result_releases` (S0-ro) | `score_revision_id`, `target` (`participant`, `guardian`, `b03`), `released_by`, `released_at`, `notification_state`, `b03_state` | R | `RC-QB-06` | Practice and formative attempts never produce a `b03` release (`INV-QB-020`) |
| `TBL-QB-043` `accommodations` (S0) | `participant_id`, `form_version_id`, `type` (`extra_time_percent`, `extra_time_minutes`, `display`, `alternative_interaction`), `parameter_value`, `reason_category` (coded), `approver_principal_id` | R | `RC-QB-06` | No diagnosis or medical column and no free text (`INV-QB-028`) |
| `TBL-QB-044` `proctor_actions` (S0-ro) | `attempt_id`, `actor_principal_id`, `action` (`incident`, `extend_time`), `reason_code`, `note` FT, `extension_minutes` | R | `RC-QB-06` | Reason mandatory; audited (`REQ-QB-DSC-025`) |
| `TBL-QB-045` `analytics_snapshots` (S0-ro) | `form_version_id`, `item_version_id`, `cohort_descriptor`, `n`, `method_version`, `computed_at`; metric columns are specified in issue #20 | C | `RC-QB-07` | Small cells suppressed below a minimum `(set by owner; not yet set)` |

### 5.6 How the database carries the semantic rules

The schema cannot compare values inside one document (section 8.1). In the stored model, several of the same rules are made structural, so an implementation cannot violate them even by a defect in application code. A rule listed as "application" is checked by `ALG-QB-001` only.

| Rule | Database mechanism (candidate) |
|---|---|
| `SEM-01` unique option identifiers | Unique (`tenant_id`, `item_version_id`, `option_id`) on `TBL-QB-005` |
| `SEM-02` key references an existing option | Composite foreign key from `TBL-QB-007` (and `TBL-QB-009` for option feedback) to `TBL-QB-005`; the tenant is part of the key, so a key cannot point into another tenant (`INV-QB-001`, `INV-QB-004`) |
| `SEM-03` no two options equal after normalisation | Application (`ALG-QB-001`); the normal form is not stored on options in this candidate |
| `SEM-04` two decimals | `numeric(7,2)` columns |
| `SEM-05` rubric totals | Deferred constraint trigger on `TBL-QB-010`…`012` |
| `SEM-07` point bounds | `CHECK` on `TBL-QB-006` |
| `SEM-08` accepted answers unique after normalisation | Unique on `answer_normalised` (`TBL-QB-008`) |
| `SEM-06` readiness content | Guard of the transition to `in_review` and `approved` (section 6.2) |
| Published immutability | Trigger and restrictive update policy (`RLS-QB-007`) |

Non-normative illustration, not a migration: the shape of the key-to-option reference. The tenant fence follows AWBMS data dictionary section 3.3 at the pin and is described in section 10.1.

```sql
-- non-normative: composite key from a scoring key to an option of the same version and tenant
ALTER TABLE item_scoring_keys
  ADD FOREIGN KEY (tenant_id, item_version_id, option_id)
  REFERENCES item_options (tenant_id, item_version_id, option_id);
```

## 6. Lifecycle state machine

### 6.1 States and transitions

The states are exactly those of AWQS v0.2.1 section 3: `draft`, `structurally_validated`, `in_review`, `approved`, `published`, `retired`, `archived`. The edges below are the PRD diagram plus two candidate edges (E2 and E9) that the PRD diagram does not show; both are flagged in section 13.

```mermaid
stateDiagram-v2
  [*] --> draft
  draft --> structurally_validated : E1 validation passes
  structurally_validated --> draft : E2 content edited, candidate
  structurally_validated --> in_review : E3 author submits
  in_review --> draft : E4 revise or reject with reason
  in_review --> approved : E5 reviews and approval
  approved --> published : E6 authorised publish
  published --> retired : E7 withdrawal with reason
  retired --> archived : E8 retention rule
  draft --> archived : E9 discard, candidate
```

The diagram shows the allowed edges of one item version; no edge leads back from `approved`, `published`, `retired` or `archived`, so a changed approved or published version is a new version that starts at `draft` while the earlier version stays as it is.

### 6.2 Edges, actors and guards

Guards are evaluated together and every failure is reported with the missing step named (`REQ-QB-DSC-046`, `ALG-QB-012`). "Contributor" means a principal in `TBL-QB-004` for that version.

| Edge | Actor (permission) | Guard | Effect |
|---|---|---|---|
| E1 `draft` to `structurally_validated` | Author, or the system on the author's request (`PERM-QB-002`) | `ALG-QB-001` passes: schema and the semantic rules; `content_frozen_at` is `NULL` (a frozen version returned from review is revised as version `n+1`) | `content_digest` set; transition row written |
| E2 `structurally_validated` to `draft` | Author (`PERM-QB-002`) | Version not frozen (`content_frozen_at` is `NULL`) | Digest cleared; the validation is void |
| E3 `structurally_validated` to `in_review` | Author (`PERM-QB-004`) | Digest equals the recomputed digest; `eligible_purposes` not empty (`REQ-QB-DSC-041`); a source record exists | `content_frozen_at` set: content and child rows immutable (`INV-QB-006`, `INV-QB-007`) |
| E4 `in_review` to `draft` | Reviewer (`PERM-QB-016`), or approver (`PERM-QB-017`) for outcome `return` | Outcome `revise` or `reject` (reviewer) or `return` (approver) with reason code and comment (`REQ-QB-DSC-010`); an outcome for every checklist criterion (`REQ-QB-DSC-007`); reviewer not a contributor (`INV-QB-010`) | Reason visible to the author (`REQ-QB-DSC-045`); content stays frozen; next step per `OQ-QB-DM-03` |
| E5 `in_review` to `approved` | Reviewer(s) then approver (`PERM-QB-016`, `PERM-QB-017`) | Guards listed under the table | Approval row; digest of approval recorded |
| E6 `approved` to `published` | Publisher (`PERM-QB-018`, privileged) | Digest equals the approved digest; bank `pool_scope` compatible with the purposes (`INV-QB-022`) | `published_at` set; the version becomes selectable for new forms (`OQ-QB-DM-04`) |
| E7 `published` to `retired` | Publisher or approver (`PERM-QB-019`, privileged) | Reason code mandatory | Not offered for new selection; attempts started earlier keep the pinned version (`INV-QB-014`) |
| E8 `retired` to `archived` | System under the retention path, or approver (`PERM-QB-020`) | No attempt in progress pins the version; no legal hold | `archived_at` set; disposal later by `RC-QB-01` |
| E9 `draft` to `archived` (candidate) | Author on own draft, or approver (`PERM-QB-006`) | Never published | A way to discard a draft or a returned version without a hard delete (`OQ-QB-DM-05`) |

**Guards of E5.** (1) The owner-set number of accepting reviews exists, each bound to the current digest (`INV-QB-007`) and none with a `fail` outcome (candidate). (2) The approver and the reviewers are not contributors, and for summative-eligible versions the approver is not an accepting reviewer (`INV-QB-010`, `INV-QB-011`). (3) A curriculum reference or a non-curricular reason exists (`REQ-QB-DSC-004`). (4) The rights status is `school_owned` or `third_party_licensed` (`REQ-QB-DSC-013`). (5) An `ai_draft` has provenance.

Any other edge is refused, including a system actor on E5 or E6 (`INV-QB-026`).

### 6.3 What each state allows

| State | Content editable | Selectable into a new form | Key readable by |
|---|---|---|---|
| `draft` | Yes, while not frozen (a version returned by E4 stays frozen) | No | Author (own), `SYS` |
| `structurally_validated` | Only through E2 | No | Author (own), `SYS` |
| `in_review` | No (frozen) | No | Assigned reviewers and approver (`PERM-QB-011`), `SYS` |
| `approved` | No | Per `OQ-QB-DM-04` | Approver, `SYS` |
| `published` | No | Yes | Approver, `SYS` (`PERM-QB-012`) |
| `retired`, `archived` | No | No | Approver, `SYS` |

A change to a frozen, approved or published version is made by `PERM-QB-005`, which creates version `n+1` in `draft` linked by `supersedes_version_id`; the earlier approval does not carry over (`REQ-QB-DSC-011`, `INV-QB-008`).

## 7. Invariants

Every invariant is a CANDIDATE and names where it is enforced. "DB" means a constraint, trigger or policy; "App" means application logic that a test oracle (section 12.2) must cover.

| ID | Invariant | Source | Enforced by |
|---|---|---|---|
| `INV-QB-001` | Every tenant-scoped row has a non-null `tenant_id` and every reference between tenant-scoped rows is composite, so references stay inside one tenant | DEC-008; AWBMS data dictionary 2.1 | DB (keys, fence) |
| `INV-QB-002` | The `type` of an item is fixed at creation and shared by all its versions | AWQS section 4 | DB (no update), App |
| `INV-QB-003` | Option identifiers are unique within a version; an identifier is reused in a later version only for the same option (a text correction keeps it and shows in the version difference, `UI-QB-004.D2`), never for a different one; identifiers do not encode correctness or position | AWQS section 4 | DB (unique), App (`ALG-QB-009` mapping), reviewer judgement |
| `INV-QB-004` | Every key reference resolves to an option of the same version in the same tenant | AWQS section 4 | DB (composite foreign key) |
| `INV-QB-005` | Scoring depends only on option identifiers, normalised answer text or rubric levels, never on display position or order | Issue #17 acceptance | App (`ALG-QB-003`…`007`) |
| `INV-QB-006` | A version in `published`, `retired` or `archived` changes in no column or child row except status, retirement and archive facts | AWQS section 3 | DB (trigger and restrictive update policy), App |
| `INV-QB-007` | A review, approval and publication is bound to the digest of the exact content it saw; a version that has entered review is frozen; the transition to `approved` or `published` is refused if the current digest differs | AWQS section 3 | DB (trigger on `content_frozen_at`), App |
| `INV-QB-008` | A change to a frozen, approved or published version creates the next version number in `draft`; earlier approval and publication do not carry over | `REQ-QB-DSC-011` | App |
| `INV-QB-009` | Status changes only along the edges of section 6.2; each change writes an append-only transition row with actor, time and reason, in the same transaction | AWQS section 3 | DB (check and append-only trigger) |
| `INV-QB-010` | A principal that authored or edited a version cannot review or approve it | `REQ-QB-DSC-008`; PRD SoD-1 | DB (trigger on `TBL-QB-017`), App |
| `INV-QB-011` | For a version eligible for summative or high-stakes use, the approver is not an accepting reviewer of that version | PRD SoD-5 (open `OQ-QB-02`) | App; DB trigger candidate |
| `INV-QB-012` | An exam form version is published only if every pinned item version is selectable and no attachment is `pending`; a refusal names the version and the missing step | `REQ-QB-DSC-012`, `046` | App; DB check on state change |
| `INV-QB-013` | A published form version pins its item versions, blueprint version (when present), seed, order algorithm version, feedback policy, retention class and notice version, and none changes afterwards | `REQ-QB-DSC-018`, `026` | DB (immutability), App |
| `INV-QB-014` | Withdrawing a version removes it from new selection only; attempts started before keep the pinned version and are not rewritten | `REQ-QB-DSC-043` | App; DB (no update of pinned rows) |
| `INV-QB-015` | The option order and question order shown to a participant are persisted at first presentation and never recomputed | AWQS section 5; `REQ-QB-DSC-018` | DB (set-once trigger on `option_order`), App |
| `INV-QB-016` | An attempt has at most one final receipt; a repeated final submit returns the same receipt; a repeated response event with the same client sequence returns the same acknowledgement | `REQ-QB-DSC-050` | DB (unique constraints), App |
| `INV-QB-017` | The score is computed on the server from the pinned version; a client-supplied score, tenant or option order is never authority | AWQS section 4 | App |
| `INV-QB-018` | Score revisions are append-only; each regrade adds revision `n+1` with reason, actor kind and scoring basis; earlier revisions stay readable; release and notification are separate records | `REQ-QB-DSC-029` | DB (append-only, unique revision number), App |
| `INV-QB-019` | The approver of a regrade is not its requester; the reviewer of an appeal did not score the response; lowering a released result requires `allow_lowering` recorded on the case | `REQ-QB-DSC-031`, `032` | DB (check, trigger), App |
| `INV-QB-020` | A practice or formative attempt never produces a release to the B03 interface; summative results stay provisional until released | `REQ-QB-DSC-002`, `027` | DB check on `TBL-QB-042`, App |
| `INV-QB-021` | Before authorised release and outside the form's feedback policy, nothing a participant or guardian can read (table, view, cache, event, DTO, log) holds a key-bearing (`K`) field; explanation and option feedback come only from the separate feedback path (`OQ-QB-DM-02`); projections are allowlists | `REQ-QB-DSC-023`; AWQS section 4 | DB (grants and policies), App (`ALG-QB-008`) |
| `INV-QB-022` | A version in a `practice` bank is eligible only for formative and practice; summative and high-stakes forms pin only versions of a `confidential` bank whose eligible purposes include that purpose; reuse of a practice item needs a new reviewed version in a confidential bank | `REQ-QB-DSC-042`; AWQS section 3 | App; DB check on pinning |
| `INV-QB-023` | An import commit creates draft versions only, atomically or in the explicit valid-only mode, and is idempotent by tenant, idempotency key and payload digest | `REQ-QB-DSC-016`, `048` | DB (unique), App (`ALG-QB-010`) |
| `INV-QB-024` | No hard deletion of a version referenced by a form, attempt, score revision or release, except through the authorised retention path that honours legal holds | AWQS section 4 | DB (foreign keys, hold policy) |
| `INV-QB-025` | No foreign key, view, join, job, export, cache key or event spans two tenants; a licensed clone is an export package imported as a new independent item with new identifiers | DEC-008 | DB (no global table, fence), App (`ALG-QB-011`) |
| `INV-QB-026` | No transition to `approved` or `published` is made by a system actor; `ai_draft` versions carry provenance and need human review decisions like any other | AWQS section 3 | DB (check on `TBL-QB-019`), App |
| `INV-QB-027` | An export is authorised at request, again when it runs and again at download; the artefact is time-limited and tenant-bound; a with-key export contains only approved or published content | AWQS section 5 | App; DB (job state) |
| `INV-QB-028` | An accommodation record has no diagnosis or medical column and no free text | `REQ-QB-DSC-052` | DB (no such column) |
| `INV-QB-029` | Each state-changing operation of section 9.2 writes an append-only audit row in the same transaction; a denied attempt to change a protected row is audited | `REQ-QB-DSC-038` | DB (append-only audit), App |

## 8. Algorithms

Algorithms are specified as behaviour; pseudocode is not given. All arithmetic on points uses exact decimals with two places and rounds half up (away from zero for positive values); floating point is never used for points. Every worked example is synthetic and is a design illustration, not an executed test.

### 8.1 `ALG-QB-001` Validation pipeline and semantic checks

**Purpose.** Decide whether an item version document is structurally valid (`draft` to `structurally_validated`, edge E1) and report every defect. **Inputs.** A JSON document. **Steps.** (1) Parse as UTF-8 JSON, rejecting duplicate object keys. (2) Check the document against the schema candidate (`check_schema` on the schema itself is part of the build of a validator). (3) Evaluate the semantic rules below. (4) Return all findings with a code, a path and a severity; never silently correct content or a key. (5) On success compute the content digest (`ALG-QB-012`). **Outputs.** Findings, or a validated version with a digest.

| Rule | Statement | Why JSON Schema cannot express it | Implemented in the run of section 12.1 |
|---|---|---|---|
| `SEM-01` | Option identifiers are unique within a version; criterion identifiers within a rubric; level identifiers within a criterion | Uniqueness of a property across array objects is not expressible | Yes (options) |
| `SEM-02` | Every identifier in `correct_option_ids` equals the `id` of an option of the same document | A value refers to another part of the document | Yes |
| `SEM-03` | No two options are equal after `ALG-QB-002` with case folding | Needs the normalisation function | Yes |
| `SEM-04` | Every point value has at most two decimal places | Decimal precision of a JSON number is not expressible portably | Yes (numbers read as exact decimals) |
| `SEM-05` | A rubric's criterion maxima sum to `max_points`; each criterion has a level equal to its maximum and none above it | Arithmetic over several values | Yes |
| `SEM-06` | When `status` is `approved` or `published`: `rights_status` is `school_owned` or `third_party_licensed`, `eligible_purposes` is not empty, and a curriculum reference or a non-curricular reason exists | Cross-field rule on status | Yes |
| `SEM-07` | `incorrect_points <= unanswered_points <= 0 < max_points`; an accepted answer's `points` is at most `max_points`; in `partial` mode and for `essay`, `unanswered_points` is 0 (the floor of the award, so a blank never beats a wrong selection) | Comparison between fields | Yes |
| `SEM-08` | Accepted short answers are unique and non-empty after `ALG-QB-002` | Needs the normalisation function | `NOT_RUN` (no fixture) |
| `SEM-09` | Text fields contain no control characters except newline and tab; `stem.format` is `plain`; allowed media and markup per owner policy | Character-class and policy rules beyond a pattern | `NOT_RUN` |
| `SEM-10` | `schema_version` is supported by the validating system; an (`item_id`, `version`) pair already stored is accepted only with an identical digest | Needs the validating system and the store | `NOT_RUN` (needs a store) |

**Invalid fixtures.** The fourteen `schema-*` fixtures are rejected by step 2; the nine `semantic-*` fixtures pass step 2 and are rejected by one `SEM` code each (index in [schema/README.md](schema/README.md)).

### 8.2 `ALG-QB-002` Text normalisation for comparison

**Purpose.** One comparison function for short answers and duplicate-option checks. Original text is always preserved; the normal form is used only to compare (AWQS section 2: "NFC for comparison, preserve original content").

**Steps for `N(s, case_sensitive)`.** (1) Convert to Unicode Normalization Form C. (2) Replace each run of Unicode white-space characters by one space. (3) Remove leading and trailing spaces. (4) If `case_sensitive` is false, apply full Unicode case folding. Nothing else changes: no diacritic stripping, no punctuation stripping, no number parsing (numeric answers are the P1 type `numeric`).

**Properties.** `N` is idempotent; two strings that differ only by composition form, white-space kind or (when allowed) case have the same normal form.

| Input | `case_sensitive` | `N` |
|---|---|---|
| `"  Kota   Contoh "` | true | `"Kota Contoh"` |
| `"  Kota   Contoh "` | false | `"kota contoh"` |
| `"Pulau"` + no-break space + `"Contoh"` | false | `"pulau contoh"` |

### 8.3 `ALG-QB-003` Scoring `single_choice` and `true_false`

**Inputs.** The pinned scoring rule `R` of the attempt item's version; the stored response (a set of option identifiers, a boolean token or nothing). **Steps.** (1) The capture endpoint rejects a response whose identifiers are not options of the pinned version, or whose cardinality is not exactly one (`single_choice`); a rejected response is not stored. (2) No response: `unanswered_points`. (3) Response equals the key (`correct_option_ids[0]`, or `correct_value` for `true_false`): `max_points`. (4) Otherwise `incorrect_points`. **Outputs.** Points and basis `auto`.

**Worked example 1: shuffled options, scored by stable identifier.** Item `demo-ipas-002` (fixture `single-choice-shuffled-ai-draft.json`): options `a1` "Kucing", `a2` "Ayam", `a3` "Ikan lele" and `a4` "Tidak ada jawaban yang benar" (anchored, so it always stays fourth); key `a1`; `max_points` 1; `incorrect_points` 0; the authored position of `a1` is 1. The options are not numeric or ordinal, so shuffling is allowed (AWQS section 4 keeps numeric and ordinal options in fixed order).

| Participant | Persisted display order | Participant chooses | Stored response | Score by identifier | Score if position were used (wrong) |
|---|---|---|---|---|---|
| Siswa Contoh A | `a3`, `a1`, `a2`, `a4` | second displayed | `a1` | 1.00 | second is not the authored first: 0.00 |
| Siswa Contoh B | `a2`, `a3`, `a1`, `a4` | first displayed | `a2` | 0.00 | first equals the authored first: 1.00 (incorrect) |
| Siswa Contoh C | `a1`, `a2`, `a3`, `a4` | nothing | none | 0.00 (`unanswered_points`) | not applicable |

The example shows why the answer must be stored and scored by option identifier: the same click position yields different answers under different orders.

### 8.4 `ALG-QB-004` Scoring `multiple_choice`

**Definitions.** `C` is the set of key identifiers (size `c`), `S` the selected set, `h = |S ∩ C|` hits, `w = |S \ C|` wrong selections. **Steps.** (1) Capture rejects identifiers that are not options of the pinned version. (2) `S` empty: `unanswered_points`. (3) Mode `exact`: if `S = C` then `max_points`, else `incorrect_points`. (4) Mode `partial`: `raw = max_points × (h − p × w) / c` with `p = wrong_penalty_fraction`; the award is `raw` clamped to the interval 0 to `max_points`, rounded half up to two decimals. **Rules.** Partial credit never goes below 0; negative marking applies only in `exact` mode through `incorrect_points`; in `partial` mode `unanswered_points` must be 0 (`SEM-07`). A policy for default values of `p` is not decided (`OQ-QB-DM-08`).

**Worked example 2 (fixture `multiple-choice-partial.json`).** Options `o1` "2", `o2` "5", `o3` "8", `o4` "10", `o5` "13"; `C` = {`o1`, `o3`, `o4`}, `c` = 3; `max_points` 3; `p` = 1.

| Selected `S` | `h` | `w` | Mode | Award |
|---|---|---|---|---|
| {`o1`, `o3`, `o4`} | 3 | 0 | partial | 3.00 |
| {`o1`, `o3`} | 2 | 0 | partial | 2.00 |
| {`o1`, `o2`} | 1 | 1 | partial | 0.00 |
| {`o1`, `o3`, `o4`, `o5`} | 3 | 1 | partial | 2.00 |
| {`o2`, `o5`} | 0 | 2 | partial | raw −2.00, clamped to 0.00 |
| all five | 3 | 2 | partial | 1.00 |
| none | 0 | 0 | partial | 0.00 (`unanswered_points`) |
| {`o1`, `o2`} with `p` = 0.5 | 1 | 1 | partial | 0.50 |
| {`o1`, `o3`} | 2 | 0 | exact (`incorrect_points` 0) | 0.00 |
| {`o1`, `o3`, `o4`} | 3 | 0 | exact | 3.00 |
| {`o1`} with `max_points` 1, `c` = 3, `p` = 1 | 1 | 0 | partial | raw 0.3333, rounded 0.33 |

The row "all five" shows an exposure of `partial` mode: selecting every option still earns 1.00 here. Setting `p` high enough, or requiring `n >= 2c` when `p = 1`, closes it; the choice is a scoring-policy decision for the owner and a psychometric reviewer (`OQ-QB-DM-08`, `BLK-QB-DM-06`).

### 8.5 `ALG-QB-005` Scoring `short_answer`

**Steps.** (1) `T = N(response, case_sensitive)`. (2) `T` empty: `unanswered_points`. (3) If `T` equals the normal form of an accepted answer, award that answer's `points` (default `max_points`); the accepted answers are unique after normalisation (`SEM-08`), so at most one matches. (4) Otherwise apply `unmatched_policy`: `zero` gives `incorrect_points`; `manual_review` marks the item `pending_manual`, adds it to a scorer queue and excludes it from the attempt total until a manual entry exists (the attempt total is then provisional). P0 offers no regular expression, numeric tolerance or spelling correction.

**Worked example 3 (fixture `short-answer.json`).** Accepted: "Kota Contoh" (1.0) and "Kota Contoh Raya" (0.5); case-insensitive; `unmatched_policy` `manual_review`; `max_points` 1.

| Response | `N` | Result |
|---|---|---|
| `"  kota   contoh "` | `kota contoh` | 1.00 |
| `"KOTA CONTOH RAYA"` | `kota contoh raya` | 0.50 |
| `"Kota Baru"` | `kota baru` | `pending_manual`; not counted until scored |
| `"   "` | empty | 0.00 (`unanswered_points`) |

### 8.6 `ALG-QB-006` Essay: rubric and manual scoring

**Steps.** (1) The response is stored; no automatic score exists; the score revision item is `pending_manual`. (2) An assigned scorer (`PERM-QB-036`) sees the response and the pinned rubric, without the participant's identity when policy requires blind marking (a candidate). (3) For each criterion the scorer picks one level of the pinned rubric; the points are the level's points; entries are unique per scorer and criterion. (4) The manual total is the sum of the chosen levels' points and lies between 0 and `max_points`. (5) If `second_scorer_required`, two different scorers enter independently; if their totals are equal that total is final; otherwise an authorised moderator (`PERM-QB-052`) who is neither scorer records the final total with a reason. The agreement tolerance, if any, is `(set by owner; not yet set)`. (6) The final total creates a score revision (`reason_code` `manual_score`). A scorer cannot decide an appeal on a response that scorer marked (`INV-QB-019`).

**Worked example 4 (fixture `essay-rubric.json`).** Criteria `isi` (max 3; levels `l3`=3, `l2`=2, `l1`=1, `l0`=0) and `bahasa` (max 2; levels `b2`=2, `b1`=1, `b0`=0); `max_points` 5.

| Scorer | `isi` level | `bahasa` level | Total |
|---|---|---|---|
| Penilai Contoh X | `l2` (2) | `b2` (2) | 4.00 of 5.00 |
| Penilai Contoh Y (second scorer) | `l2` (2) | `b1` (1) | 3.00 of 5.00 |

The totals differ, so moderation is required and no figure is invented for a tolerance.

### 8.7 `ALG-QB-007` Option and question order with stable identifiers

**Purpose.** Per-attempt random order that is reproducible, stable across reload, independent of scoring, and never sent as a seed to a client.

**Construction (candidate; the primitive and encoding are proposals).** (1) At form publish a 32-byte `form_seed` is generated by a cryptographically secure source and pinned (`TBL-QB-031`). (2) At attempt start `attempt_seed = HMAC-SHA-256(form_seed, UTF-8(attempt_id))`. (3) For each item with `shuffle_options` true, the sort key of an option is `HMAC-SHA-256(attempt_seed, UTF-8(item_version_id) || 0x00 || UTF-8(option_id))`; options with `anchored` true keep their authored position; the other options are sorted ascending by sort key (byte-wise) and fill the remaining positions in order. (4) With `shuffle_options` false the authored order is used. (5) Question order uses the same construction with a distinct domain label, subject to grouping constraints for stimuli and dependent items (`DEFERRED`: those item types are P1). (6) The resulting orders are written to `attempt_items` at the first time the participant is shown the item and are never recomputed (`INV-QB-015`); a later change of algorithm version cannot alter what an existing attempt shows. Option identifiers, not positions, are stored in responses and used by scoring (`INV-QB-005`).

**Why persist.** The persisted order reproduces what the participant saw for audit, appeal and regrade, even if the construction changes in a later version. A test vector with digests is produced when the algorithm is frozen (`TST-QB-DM-019`, `NOT_RUN`). Whether the seed is form-wide or per attempt is `OQ-QB-DM-01`; worked example 1 shows the orders as stored values, which does not depend on that choice.

### 8.8 `ALG-QB-008` Participant projection by allowlist

**Purpose.** Produce the only item content a participant can read, without any key-bearing field (`INV-QB-021`).

**Steps.** (1) At form publish, for each pinned item version build `view_payload` from an explicit allowlist: opaque view identifier, `type`, `stem` (`format`, `text`), options (`id`, `text`, `anchored`) in authored order, `labels` for `true_false`, media (`media_id`, `kind`, `alt_text`), and the response shape (single choice, multiple choice, boolean, text). (2) Exclude everything in the key-bearing registry (section 4.3): scoring, keys, accepted answers, rubric, explanation, option feedback, provenance, `status`, curriculum, difficulty, cognitive level, eligible purposes and source. (3) Store the payload with its digest in `TBL-QB-033`; it is immutable. (4) At serve time the participant API reads only `TBL-QB-033` and the participant's own attempt rows, applying the persisted order. (5) The projection is fail-closed: a new schema property is absent from the output until it is added to the allowlist. (6) The number of correct options of a multiple-choice item is not disclosed; only that several may be chosen.

**Oracle.** For every schema property carrying `x-awqs-class` (`key-bearing`, `restricted-metadata` or `staff-only`), the projection of every valid fixture must not contain it (`TST-QB-DM-016`). Immediate feedback for practice is not part of the projection; it is produced per response by a separate server-side path (`OQ-QB-DM-02`).

### 8.9 `ALG-QB-009` Regrade producing score revisions

**Inputs.** An approved regrade case with a basis: a corrected version `V2` of the same item (recommended path for a key error), a manual override list, or a policy correction. **Preconditions.** Approver is not the requester (`INV-QB-019`); the case is not already applied; the corrected version is in a state the policy allows.

**Steps.** (1) Select the attempt items whose pinned item version is the corrected one `V1`, in submitted attempts. (2) Map each stored response through `V2`: every selected identifier must exist in `V2` (identifiers are stable and survive a text correction of the same option, `INV-QB-003`); an unmappable response is flagged for a manual decision and the case cannot apply automatically. (3) Compute the new points with `ALG-QB-003`/`004`/`005` against `V2`'s rule. (4) Preview, without saving: per attempt old total, new total and direction (raised, lowered, unchanged), and counts. (5) If any released result would be lowered and `allow_lowering` is false, refuse the whole case; nothing is applied. (6) In one transaction, run by a principal holding `PERM-QB-051`: for each attempt with at least one changed item, insert score revision `n+1` (`reason_code` `regrade`, the case, the scoring basis) with items for the whole attempt (unchanged items copied), mark the case applied, write audit rows and outbox notification events for affected participants. (7) Releasing a revision to participants, guardians or B03 is a separate authorised action. Pinned forms, attempt items and responses are never changed (`INV-QB-014`); a retry finds the case applied and returns the same result (`INV-QB-018`).

**Worked example 5.** A form pins `V1` of two single-choice items, 1 point each. Item `q2` was published with key `o3`; the correct key is `o2`; `V2` corrects the key and keeps identifiers `o1`…`o4`. Item `q1` has key `o1` in both versions. The case is approved by someone other than the requester, and `allow_lowering` is true.

| Attempt | `q1` response | `q2` response | Revision 1 total | `q2` under `V2` | Revision 2 total | Direction |
|---|---|---|---|---|---|---|
| Siswa Contoh A | `o1` (correct) | `o2` | 1.00 (`q2` wrong under `V1`) | correct | 2.00 | raised |
| Siswa Contoh B | `o1` (correct) | `o3` | 2.00 (`q2` correct under `V1`) | wrong | 1.00 | lowered |
| Siswa Contoh C | `o2` | `o1` | 0.00 | wrong | no new revision | unchanged |
| Siswa Contoh D | none | none | 0.00 | unanswered | no new revision | unchanged |

Revisions 1 of A and B stay readable with the old key as basis. If B's result had been released and `allow_lowering` were false, the whole case would be refused and no revision would be written. The effect on the B03 interface is `BLK-QB-DM-12`.

### 8.10 `ALG-QB-010` Idempotent import commit (data rule)

The grammar, staging and diagnostics belong to issue #18; this is the data rule they rely on. **Steps.** (1) Authorise: only the job's creator may commit (`PERM-QB-022`). (2) Look up the idempotency key for the tenant: with the same payload digest and mode, return the stored result and write nothing; with a different digest or mode, return a conflict and write nothing. (3) Otherwise, in one transaction, create for each committed row an item, an item version in `draft`, options, scoring rows, a source record of kind `imported` with `rights_status` `review_pending` and the job reference, and a transition row; mark rows `committed`; set counts; write audit and outbox events. (4) A second upload with the same payload digest in the same tenant returns the earlier staged job instead of a second one.

**Worked example 6.** A staged job has 5 rows: 2 valid, 3 invalid. Commit mode `all` is refused naming the 3 invalid rows. Commit mode `valid_only` with key K creates 2 drafts and leaves 3 rows staged. The same request with key K returns the same 2 identifiers. The same key K with mode `all` returns a conflict. This mirrors `TST-QB-DSC-017` and `TST-QB-DSC-048`.

### 8.11 `ALG-QB-011` Licensed clone across tenants (DEC-008)

**Purpose.** The only way content moves between schools: an explicit, licensed, independent copy.

**Steps.** (1) In the source tenant an approver holding `PERM-QB-026` (privileged) requests an export of class `licensed_clone_package` for selected `published` or `approved` versions and records a `license_ref`: a reference to a licence agreed outside the system (terms are not modelled, `BLK-QB-DM-03`). (2) The export job runs as its own authorised job (`INV-QB-027`) and produces a package of AWQS documents with a digest; it carries an opaque origin reference and no tenant identifier of the source. (3) The package is transferred by people, outside the system, to the receiving school (an automatic transfer would be a cross-tenant path and needs its own decision, `OQ-QB-DM-09`). (4) In the receiving tenant an authorised author imports it through an import job (format `json`); every item becomes a new item with new identifiers, version 1, status `draft`, source kind `licensed_clone` with the `license_ref`, and an `item_clone_links` row holding the opaque origin and the package digest. (5) The clone enters the normal lifecycle in the receiving tenant and needs its own reviews; no approval carries over. (6) There is no live link: later changes or retirement in the source tenant do not reach the copy, and the receiving tenant cannot resolve the origin reference.

### 8.12 `ALG-QB-012` Content digest and transition guard evaluation

**Digest.** The content of a version is its schema document without lifecycle metadata (`status`); the digest is SHA-256 of its canonical serialisation. The candidate serialisation is the JSON Canonicalization Scheme of RFC 8785 (Informational; fetched 2026-12-10), chosen so that two systems compute the same digest from the same logical content (`OQ-QB-DM-11`). RFC 8785 writes numbers in the IEEE-754 double form; point values have at most two decimals (`SEM-04`), for which that form is lossless, and a different serialisation is option (b) of `OQ-QB-DM-11`. The digest is stored in `item_versions.content_digest` and copied into each review decision (`INV-QB-007`).

**Guard evaluation for a transition request.** (1) Authenticate and open the tenant-bound transaction. (2) Check the permission (section 9). (3) Load the version with a row lock. (4) Check that the edge exists (section 6.2). (5) Evaluate every guard of the edge and collect all failures, each naming the version and the missing step. (6) On success write the transition row, decision rows, audit row and outbox events in the same transaction. (7) A retry with the same request identifier returns the first result and writes nothing.

## 9. Roles and permissions

### 9.1 Actors, cell codes and attributes

Roles are seeded templates a tenant may compose; no role carries an implicit right and there is no administrator bypass (AWBMS authorization matrix sections 2.1 and 3.2). Default deny applies to every cell not marked. The role set is the AWQS list (author, independent reviewer, approver, exam administrator, proctor, scorer, participant, auditor, guardian) plus a publisher permission set, the tenant administrator and the system actor. The AWQS auditor role was `DEFERRED` in the PRD pending this matrix; it is proposed here as read-only on metadata.

| Code | Role | Persona (PRD section 4) | Note |
|---|---|---|---|
| `AU` | Author (guru penulis soal) | `PER-QB-01` | A teacher may also hold `EA` for practice and formative forms |
| `RV` | Independent reviewer | `PER-QB-02` | Never a contributor of the version reviewed |
| `AP` | Approver (head of unit or curriculum deputy) | `PER-QB-03` | |
| `PB` | Publisher (a permission set; a tenant may give it to `AP`) | none | Separate so that approve and publish can be separated if the owner wants |
| `EA` | Exam planner and administrator | `PER-QB-07` | |
| `PR` | Proctor | `PER-QB-04` | `D` |
| `SC` | Scorer | `PER-QB-08` | |
| `PA` | Participant (learner) | `PER-QB-05` | Identity model is `BLK-QB-DM-04` |
| `GU` | Guardian | `PER-QB-06` | `D`; linked child only |
| `AD` | Auditor | none | Read-only metadata; no content, keys or answers |
| `TA` | Tenant administrator (AWBMS platform persona P-04) | none | Holds no content, key or result permission by default |
| `SY` | System actor: worker for scoring, import processing, export generation, retention | none | Per tenant, tenant-bound transaction, no bypass |

| Cell | Meaning |
|---|---|
| `A` | Allowed by seeded default |
| `A+` | Allowed and privileged: a step-up authentication is required (AWBMS `REQ-008` at the pin) |
| `O` | Own rows only (own drafts, own jobs, own attempts) |
| `As`, `As+` | Allowed only for rows the principal is assigned to (review queue, scorer assignment, proctor room, linked child); `As+` is also privileged |
| `Ap` | Allowed only for forms whose purpose is practice or formative |
| `F` | Only after release or when the form's feedback policy allows |
| `R` | Read only, no mutation |
| `S` | Allowed to the system actor |
| `-` | Denied (default) |

**Attributes used by the policies (candidate).** `tenant` (from the session, never from the request); `contributor` (the principal is in `TBL-QB-004` for the version); `assigned` (review, scoring, proctoring or guardian link); `purpose` and `pool_scope`; version `status`; `release state`; form `feedback_policy`; and accommodation label visibility, which is undecided (`BLK-QB-018` of the UX plan).

### 9.2 Permission catalogue and matrix

A permission key is `awqs:<resource>.<action>`; its audit operation name is the key with `:` replaced by `.`. Item access (content without keys), key access, publication, export, delivery and regrade are separate groups on purpose: holding one never implies another. Final key names are fixed by module descriptors at a later step (`ASSUMPTION`, as in the AWBMS matrix). `PERM-QB-050`…`053` were added by the review fixes and sit with their groups. The system actor `SY` reads keys only under `PERM-QB-046` (scoring) and content only under the job permissions `PERM-QB-047`…`049`.

**Group 1 — item access (content, no key)**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-001` | `awqs:item.create` | A | - | - | - | - | - | - | - | - | - | - | - | In a bank the author may write to |
| `PERM-QB-002` | `awqs:item.edit-draft` | O | - | - | - | - | - | - | - | - | - | - | - | Unfrozen versions only; the editor is recorded as contributor |
| `PERM-QB-003` | `awqs:item.read` | O | As | A | R | R | - | - | - | - | - | - | S | Content without key; `EA` sees only selectable versions; `SY` only under the job permissions `PERM-QB-047`…`049` |
| `PERM-QB-004` | `awqs:item.submit-review` | O | - | - | - | - | - | - | - | - | - | - | - | Edge E3 guards |
| `PERM-QB-005` | `awqs:item.new-version` | A | - | A | - | - | - | - | - | - | - | - | - | Creates version `n+1` in `draft` |
| `PERM-QB-006` | `awqs:item.discard-draft` | O | - | A+ | - | - | - | - | - | - | - | - | - | Candidate edge E9 |
| `PERM-QB-007` | `awqs:bank.manage` | - | - | A+ | - | - | - | - | - | - | - | - | - | Create or archive a bank; `pool_scope` fixed once an item exists |
| `PERM-QB-008` | `awqs:curriculum.manage` | - | - | A | - | - | - | - | - | - | - | - | - | Profiles and elements of this tenant only |

**Group 2 — key access (scoring rules, accepted answers, rubric, explanation, feedback)**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-009` | `awqs:key.read-own-draft` | O | - | - | - | - | - | - | - | - | - | - | - | Contributor of the version |
| `PERM-QB-010` | `awqs:key.write` | O | - | - | - | - | - | - | - | - | - | - | - | Unfrozen versions only |
| `PERM-QB-011` | `awqs:key.read-review` | - | As+ | As+ | - | - | - | - | - | - | - | - | - | Assigned and not a contributor |
| `PERM-QB-012` | `awqs:key.read-bank` | - | - | A+ | - | - | - | - | - | - | - | - | - | Keys of approved or published versions outside one's own |
| `PERM-QB-013` | `awqs:rubric.read-assigned` | O | As | - | - | - | - | As | - | - | - | - | - | Rubric only; for scorers only the assigned responses |
| `PERM-QB-014` | `awqs:feedback.view` | - | - | - | - | - | - | - | F | - | - | - | - | Explanation per the form's feedback policy, delivered only by the separate feedback path of `OQ-QB-DM-02`; the participant role has no read of `TBL-QB-009`; never the key itself |

**Group 3 — review, approval, publication, withdrawal**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-015` | `awqs:review.queue-read` | - | As | A | - | - | - | - | - | - | - | - | - | Own submissions never listed (`REQ-QB-DSC-039`) |
| `PERM-QB-016` | `awqs:review.decide` | - | As | - | - | - | - | - | - | - | - | - | - | Not a contributor (`INV-QB-010`); all checklist outcomes |
| `PERM-QB-017` | `awqs:version.approve` | - | - | A+ | - | - | - | - | - | - | - | - | - | Edge E5; `INV-QB-010`, `INV-QB-011` |
| `PERM-QB-018` | `awqs:version.publish` | - | - | - | A+ | - | - | - | - | - | - | - | - | Edge E6; a tenant may grant `PB` to `AP` |
| `PERM-QB-019` | `awqs:version.withdraw` | - | - | A+ | A+ | - | - | - | - | - | - | - | - | Edge E7; reason mandatory |
| `PERM-QB-020` | `awqs:version.archive` | - | - | A+ | - | - | - | - | - | - | - | - | S | Edge E8; retention path and hold check |

**Group 4 — import and export**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-021` | `awqs:import.upload` | A | - | - | - | - | - | - | - | - | - | - | - | Staging only |
| `PERM-QB-022` | `awqs:import.commit` | O | - | - | - | - | - | - | - | - | - | - | - | Creator only; drafts only (`INV-QB-023`) |
| `PERM-QB-023` | `awqs:import.read-diagnostics` | O | - | - | - | - | - | - | - | - | - | - | - | Diagnostics carry template keys, not content |
| `PERM-QB-024` | `awqs:export.items-no-key` | O | - | A | - | - | - | - | - | - | - | - | - | Request; the job re-authorises |
| `PERM-QB-025` | `awqs:export.items-with-key` | - | - | A+ | - | - | - | - | - | - | - | - | - | Approved or published content only (`INV-QB-027`) |
| `PERM-QB-026` | `awqs:export.clone-package` | - | - | A+ | - | - | - | - | - | - | - | - | - | Licence reference mandatory (`ALG-QB-011`) |
| `PERM-QB-027` | `awqs:export.download` | O | - | O | - | - | - | - | - | - | - | - | - | Requester only, re-authorised, time-limited, no public URL |
| `PERM-QB-050` | `awqs:export.results` (`D`) | - | - | A+ | - | - | - | - | - | - | - | - | - | Export class `results`; never for `PA`, `GU` or `TA`; re-authorised at run and download (`INV-QB-027`) |

**Group 5 — exam assembly and delivery (`S1/D`; items marked `D` are deferred by DEC-009)**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-028` | `awqs:form.edit` | Ap | - | - | - | A | - | - | - | - | - | - | - | Refuse PAUD class groups (`REQ-QB-DSC-003`) |
| `PERM-QB-029` | `awqs:form.approve` (`D`) | - | - | A+ | - | - | - | - | - | - | - | - | - | Summative and high-stakes; assembler is not the approver |
| `PERM-QB-030` | `awqs:form.publish` | - | - | - | - | A+ | - | - | - | - | - | - | - | `INV-QB-012`; pins and projection written |
| `PERM-QB-031` | `awqs:attempt.take` | - | - | - | - | - | - | - | O | - | - | - | - | Start, answer, flag, submit own attempt |
| `PERM-QB-032` | `awqs:attempt.read-own` | - | - | - | - | - | - | - | O | - | - | - | - | Own progress only |
| `PERM-QB-033` | `awqs:attempt.monitor` (`D`) | - | - | - | - | - | As | - | - | - | - | - | - | Counts only; never answers or keys |
| `PERM-QB-034` | `awqs:attempt.extend-time` (`D`) | - | - | - | - | - | As | - | - | - | - | - | - | Reason mandatory; audited |
| `PERM-QB-035` | `awqs:accommodation.manage` (`D`) | - | - | - | - | A | - | - | - | - | - | - | - | Category and approver; no diagnosis |
| `PERM-QB-053` | `awqs:blueprint.manage` | - | - | - | - | A | - | - | - | - | - | - | - | Blueprint (kisi-kisi) of this tenant; published blueprint versions are immutable (`REQ-QB-DSC-005`) |

**Group 6 — scoring, release, regrade and appeal**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-036` | `awqs:score.manual` | - | - | - | - | - | - | As | - | - | - | - | - | Assigned responses; identity withheld when policy says blind |
| `PERM-QB-037` | `awqs:result.release` (`D`) | - | - | A+ | - | A+ | - | - | - | - | - | - | - | Never for practice or formative to B03 |
| `PERM-QB-038` | `awqs:result.read` | - | - | - | - | R | - | - | F | F | - | - | - | Participant: own; practice at once, summative after release; guardian: linked child, released only |
| `PERM-QB-039` | `awqs:regrade.request` (`D`) | - | A | - | - | A | - | - | - | - | - | - | - | Requester cannot approve |
| `PERM-QB-040` | `awqs:regrade.approve` (`D`) | - | - | A+ | - | - | - | - | - | - | - | - | - | Not the requester (`INV-QB-019`) |
| `PERM-QB-041` | `awqs:regrade.preview` (`D`) | - | A | A | - | A | - | - | - | - | - | - | - | Computed without saving |
| `PERM-QB-042` | `awqs:appeal.open` (`D`) | - | - | - | - | - | - | - | O | As | - | - | - | Within the owner-set window |
| `PERM-QB-043` | `awqs:appeal.decide` (`D`) | - | As | - | - | - | - | - | - | - | - | - | - | Not a scorer of the response |
| `PERM-QB-051` | `awqs:regrade.apply` (`D`) | - | - | - | - | A+ | - | - | - | - | - | - | - | Executes `ALG-QB-009` step 6 for an approved case; separate from `regrade.approve` |
| `PERM-QB-052` | `awqs:score.moderate` (`D`) | - | - | - | - | - | - | As | - | - | - | - | - | Final total when two scorers differ (`ALG-QB-006`); not a scorer of that response |

**Group 7 — audit and analytics; Group 8 — system**

| ID | Key | AU | RV | AP | PB | EA | PR | SC | PA | GU | AD | TA | SY | Guard or note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `PERM-QB-044` | `awqs:audit.search` | - | - | - | - | - | - | - | - | - | R | R | - | Metadata; no content, keys or answers |
| `PERM-QB-045` | `awqs:analytics.read` (`D`) | R | R | R | - | - | - | - | - | - | - | - | - | Aggregates only; small cells suppressed (issue #20) |
| `PERM-QB-046` | `awqs:job.score` | - | - | - | - | - | - | - | - | - | - | - | S | Reads keys under `job.score`; writes score revisions only |
| `PERM-QB-047` | `awqs:job.import-process` | - | - | - | - | - | - | - | - | - | - | - | S | Staging and commit on behalf of the creator |
| `PERM-QB-048` | `awqs:job.export-generate` | - | - | - | - | - | - | - | - | - | - | - | S | Re-checks the requester at run time (`INV-QB-027`) |
| `PERM-QB-049` | `awqs:job.retention-purge` | - | - | - | - | - | - | - | - | - | - | - | S | Only through the retention path and hold check |

### 9.3 Separation-of-duties catalogue

| Rule | Duty A | Duty B | Enforced at | Database backstop (candidate) | Trace |
|---|---|---|---|---|---|
| SoD-1 | Author or edit a version | Review or approve the same version | Action | Trigger on `TBL-QB-017` consults `TBL-QB-004` | `INV-QB-010`; `REQ-QB-DSC-008` |
| SoD-2 | Assemble an exam form | Approve that form (summative, high-stakes) | Action | Trigger on `TBL-QB-040` (`D`) | `REQ-QB-DSC-012`; PRD SoD-2 |
| SoD-3 | Score a response | Decide an appeal on it | Action | Trigger on `TBL-QB-041` consults `TBL-QB-039` (`D`) | `INV-QB-019`; `REQ-QB-DSC-031` |
| SoD-4 | Request a regrade | Approve it | Action | `CHECK (approved_by <> requested_by)` on `TBL-QB-041` | `INV-QB-019`; `REQ-QB-DSC-032` |
| SoD-5 | Accepting reviewer of a summative-eligible version | Approver of the same version | Action | Trigger candidate on `TBL-QB-017` | `INV-QB-011` |

Every refusal is an audit row naming the rule (`INV-QB-029`). A school with one author per subject cannot satisfy SoD-1 inside its own tenant, and under DEC-008 a reviewer cannot be borrowed from another school's tenant: the options are in `OQ-QB-DM-10` and `BLK-QB-DM-03`.

## 10. Row-level security candidates

### 10.1 Shape and predicates

The shape follows AWBMS data dictionary section 3.3 and authorization matrix section 8 at `63c018a`: every tenant-scoped table is `ENABLE` and `FORCE ROW LEVEL SECURITY`, carries one `RESTRICTIVE` tenant-fence policy for all commands, and adds permissive policies per actor; an unset tenant setting yields no rows; every query also carries an explicit tenant predicate (RLS is the backstop, not a substitute). Roles are the AWBMS database roles (`awbms_app` for the request path, `awbms_worker` for jobs); this design adds none. Definer functions are not used. A table that carries only the restrictive fence returns no rows to any role, so every readable table needs at least one permissive policy (section 10.2). The fence is declared `TO awbms_app, awbms_worker` as in AWBMS. AWBMS also has a classification-gate predicate `CLS(col)` (a value of class `R` is hidden unless the actor holds the named restricted key); this design reuses that shape for class `K` in `RLS-QB-003`.

| Predicate | Meaning (candidate) |
|---|---|
| `F` | The row's `tenant_id` equals the transaction-bound tenant setting (AWBMS predicate) |
| `FS` | The tenant is active; restrictive, for `awbms_app` only (AWBMS predicate) |
| `PERM(key)` | The actor holds the permission key (AWBMS predicate) |
| `HOLD` | No active legal hold covers the row (AWBMS predicate) |
| `OWN(v)` | The principal is a contributor of version `v` |
| `NOTCONTRIB(v)` | The principal is not a contributor of version `v` |
| `ASSIGNED(x)` | A review, scoring, proctoring or guardian-link assignment exists for the principal and `x` |
| `SELF(a)` | The attempt `a` belongs to the principal (`participant_id`) |
| `LIVE(a)` | The attempt `a` is `in_progress` |
| `REL(r)` | A release row exists for the revision `r` for the actor's target kind |

### 10.2 Policy candidates

| ID | Table(s) | Read (permissive, in addition to `F`) | Write | Note |
|---|---|---|---|---|
| `RLS-QB-001` | All forty-six | Fence only; there is no permissive policy that widens it | The fence covers `INSERT`, `UPDATE`, `DELETE` | DEC-008: no `NULL` tenant, no shared scope, no global table, no cross-tenant policy. Tests `TST-QB-DM-009`, `010`, `011` |
| `RLS-QB-002` | `TBL-QB-001`…`005`, `013`, `016` (content without key) | `PERM(item.read)` and (`OWN` or `ASSIGNED` or status `published` for `R` and `EA`) | `INSERT`: `PERM(item.create)`; `UPDATE`: `OWN` and unfrozen; no `DELETE` for the app role | A participant-only actor has no policy and is denied by default |
| `RLS-QB-003` | `TBL-QB-006`…`012` (key-bearing) | (`PERM(key.read-own-draft)` and `OWN`) or (`PERM(key.read-review)` and `ASSIGNED` and `NOTCONTRIB`) or `PERM(key.read-bank)` or (worker and `PERM(job.score)`) | `INSERT` and `UPDATE`: `PERM(key.write)` and `OWN` and unfrozen | The participant, guardian, proctor, auditor and tenant administrator have no policy here (`INV-QB-021`); grants on these tables are column-listed and absent for roles with no key permission |
| `RLS-QB-004` | `TBL-QB-033` (participant projection) | `PERM(attempt.take)` and an own `LIVE` attempt on the form version; `PERM(form.edit)` for staff preview | `INSERT` by the publish path only; no `UPDATE` or `DELETE` | The only item content a participant can read |
| `RLS-QB-005` | `TBL-QB-034`…`036` | Participant: `SELF`; proctor: `ASSIGNED` on `TBL-QB-034` counters only (`answered_count`, `last_saved_at`), no policy on `TBL-QB-036`; scorer: `ASSIGNED` on `TBL-QB-035`/`036` for assigned items, no policy on `TBL-QB-034` (blind marking by omission) | `responses`: `INSERT` only when `SELF` and `LIVE`; no `UPDATE` or `DELETE` | Proctor and scorer never read answers and identity together |
| `RLS-QB-006` | `TBL-QB-037`, `038` | Participant: `SELF` on totals (`TBL-QB-037`) when the feedback policy allows; per-item rows (`TBL-QB-038`) only when it allows per-item feedback; for summative or high-stakes also `REL`; guardian: linked child of this school and `REL`; staff: `PERM(result.read)` | `INSERT` only by the scoring and regrade paths; no `UPDATE`, no `DELETE` | Append-only (`INV-QB-018`); per-item points disclose the key by elimination, so they follow the feedback policy; guardian link is per school (DEC-012, `BLK-QB-DM-04`) |
| `RLS-QB-007` | `TBL-QB-003` and its child rows | as `RLS-QB-002` | A `BEFORE UPDATE` trigger refuses a content change once `content_frozen_at` is set; a status change needs a matching transition row in the same transaction; child-row triggers refuse writes when the parent is frozen; a restrictive `UPDATE` policy limits rows of `published`, `retired`, `archived` | Implements `INV-QB-006`, `INV-QB-007`, `INV-QB-009` |
| `RLS-QB-008` | `TBL-QB-023`…`025` | `created_by` equals the principal and `PERM(import.read-diagnostics)`; worker under `PERM(job.import-process)` | `INSERT`: `PERM(import.upload)`; `UPDATE` of state: creator or worker; no `DELETE` except retention | Staged payloads contain keys: tenant administrator and approver have no policy |
| `RLS-QB-009` | `TBL-QB-026`, `046` | `requested_by` equals the principal; `PERM(audit.search)` for metadata columns | `INSERT`: the class permission; state changes by the worker | The artefact is in the storage port, fetched through a time-limited, tenant-bound reference issued after re-authorisation |
| `RLS-QB-010` | `TBL-QB-019` and platform audit rows of `awqs.*` | `PERM(audit.search)`; the author reads own version's transitions | `INSERT` only; trigger refuses `UPDATE` and `DELETE` except the retention path | `INV-QB-009`, `INV-QB-029` |
| `RLS-QB-011` | `TBL-QB-017`, `018` | Author (`OWN`), `ASSIGNED` reviewer, `PERM(version.approve)` | `INSERT`: `PERM(review.decide)` or `PERM(version.approve)`, `NOTCONTRIB`, and the reviewed digest equals the current digest; no `UPDATE`, no `DELETE` | `INV-QB-007`, `INV-QB-010` |
| `RLS-QB-012` | `TBL-QB-041` (`D`) | `PERM(regrade.preview)`; participant: own appeal rows | `UPDATE` of `approved_by`: `PERM(regrade.approve)` and the principal is the approver and not the requester | `INV-QB-019` |
| `RLS-QB-013` | `TBL-QB-043`, `044` (`D`) | `PERM(accommodation.manage)`; participant: own; proctor visibility undecided (`BLK-QB-018` of the UX plan) | `INSERT`: `PERM(accommodation.manage)`; no diagnosis column | `INV-QB-028` |
| `RLS-QB-014` | Every purgeable table | Unchanged | `DELETE` restricted by `HOLD` and by the retention path for `awbms_app` and `awbms_worker` | AWBMS data dictionary section 3.7; `INV-QB-024` |
| `RLS-QB-015` | `TBL-QB-022` | As `RLS-QB-002` | `INSERT` only through an import of a clone package | `origin_ref` has no key and no policy that could resolve it (`INV-QB-025`) |
| `RLS-QB-016` | `TBL-QB-014`, `015`, `020`, `021` | `PERM(item.read)` or `PERM(curriculum.manage)`; `TBL-QB-021` (AI provenance) as `RLS-QB-011` readers and `PERM(audit.search)` for metadata | `INSERT` and `UPDATE`: `PERM(curriculum.manage)` for `TBL-QB-014`, `015`; `TBL-QB-020`, `021` as `RLS-QB-007` | Curriculum configuration is per tenant (DEC-008); source and provenance rows are frozen with the version |
| `RLS-QB-017` | `TBL-QB-027`…`032`, `040` (`040` is `D`) | `PERM(form.edit)`, `PERM(form.publish)`, `PERM(form.approve)` and `PERM(blueprint.manage)` for the matching tables | `INSERT` and `UPDATE`: the same permission; no `UPDATE` of a published blueprint or form version beyond `state` and `closed_at` | `INV-QB-013`; the participant has no policy here and reads only `TBL-QB-033` (`RLS-QB-004`) |
| `RLS-QB-018` | `TBL-QB-039`, `042`, `045` (`D`) | `039`: scorer `ASSIGNED` or `PERM(score.moderate)`; `042`: `PERM(result.release)` and, as `RLS-QB-006`, the participant and guardian for their own `REL`; `045`: `PERM(analytics.read)` | `INSERT` only by `PERM(score.manual)`, `PERM(result.release)` or the analytics job; no `UPDATE`, no `DELETE` | `INV-QB-018`, `INV-QB-020` |

### 10.3 Layers that keep keys away from participants, and authorised jobs

| Layer | What it does | Records |
|---|---|---|
| L1 API projection | Participant responses are built from `TBL-QB-033` and own attempt rows by allowlist (`ALG-QB-008`) | `INV-QB-021` |
| L2 permission | Every route declares its permission key; key permissions are never granted to the participant, guardian, proctor, auditor or tenant administrator templates | section 9 |
| L3 tenant fence | `RLS-QB-001` on every table | `INV-QB-001` |
| L4 key-table policies | `RLS-QB-003`; no policy for roles without a key permission | `INV-QB-021` |
| L5 projection store | The participant role can read no table that holds a `K` column | `RLS-QB-004` |
| L6 export classes | `export.items-no-key`, `items-with-key` and `clone-package` are separate permissions, re-checked at run and download | `INV-QB-027` |
| L7 logs and events | Events, diagnostics and logs carry template keys and identifiers, never stems, keys or answers | `ALG-QB-010` |

**Jobs and exports are authorised.** An import, export or scoring job is a row whose `requested_by` and permission are captured at request time. The worker runs one tenant at a time in a tenant-bound transaction with its own narrow grants (AWBMS authorization matrix section 3.4 at the pin), re-evaluates that the requester still holds the permission when the job runs and again when the artefact is fetched, and writes an audit row. A revoked requester's pending job ends in state `revoked`.

**Catalogue checks proposed for CI (candidate, `NOT_RUN`).** No table lacks `ENABLE` and `FORCE` and the fence; no `tenant_id` column is nullable; no policy mentions a literal tenant or a second tenant; no table-level grant exists on a table with a `K` column; no role without a key permission holds `SELECT` on a `K` column; no definer function exists in the schema; no foreign key lacks the `tenant_id` component.

## 11. Threat and privacy delta

This section adds to the threat model of AWBMS and to the AWQS security list (AWQS section 5); it does not replace them. A threat model and privacy analysis specific to B06/C03 belongs to issue #19. Every mitigation is a design candidate; none is tested (`NOT_RUN`). Traces name the discovery requirements and AWQS sections the threat touches.

### 11.1 Threats

| ID | Threat | Trace | Mitigation (candidate) | Residual or status |
|---|---|---|---|---|
| `THR-QB-001` | Key reaches a participant through API over-fetch, whole-row serialisation or a debugging endpoint | `REQ-QB-DSC-023`, `028`; AWQS section 4 | Allowlist projection, projection store, key-table policies (`ALG-QB-008`, `RLS-QB-003`, `RLS-QB-004`, `INV-QB-021`); `TST-QB-DM-016`, `017` | A defect in a new endpoint is possible; CI catalogue checks and a property test cover it |
| `THR-QB-002` | Key reaches a participant or an unauthorised staff role through the database path: reporting query, analytics export, over-granted role, view or cache | `REQ-QB-DSC-023`; AWQS section 5 | Column-listed grants; no `K` column in any view, cache or event; separate export classes (section 10.3) | Operator access follows the AWBMS operator model, not changed here |
| `THR-QB-003` | Key inferred from metadata: option identifiers that encode correctness, stable positions, the number of correct options, response timing, feedback shown too early | `REQ-QB-DSC-023`; AWQS section 4 | Opaque identifiers (`INV-QB-003`); per-attempt persisted order (`ALG-QB-007`); no disclosure of the number of correct options; feedback only by policy | Statistical inference from many attempts is out of scope; residual |
| `THR-QB-004` | Cross-tenant leak through a shared bank, clone, export package, cache, job, event payload, reused curriculum profile or a reviewer borrowed from another school | DEC-008; AWQS section 5 | No global table and no cross-tenant path (`INV-QB-001`, `INV-QB-025`, `RLS-QB-001`); clone as an independent, licensed import (`ALG-QB-011`); `TST-QB-DM-009`…`011` | Licence terms and transfer path undecided (`BLK-QB-DM-03`) |
| `THR-QB-005` | Insider author reads or changes colleagues' confidential items or keys; author and reviewer collude | `REQ-QB-DSC-008`, `009`, `013` | Own-only permissions, SoD-1, assigned reviews, audit (`PERM-QB-009`…`012`, `RLS-QB-003`, `INV-QB-010`) | Collusion is limited by the owner-set number of independent reviews (`BLK-QB-006` of the PRD) |
| `THR-QB-006` | Privileged insider (approver, publisher or tenant administrator) approves own item, publishes an unreviewed item or grants self key access | `REQ-QB-DSC-008`, `012` | Step-up for privileged permissions; contributor trigger; tenant administrator template holds no content or key permission; AWBMS role-grant approval | A school with one person in every role cannot separate duties (`OQ-QB-DM-10`) |
| `THR-QB-007` | Content changed after review or approval, by a defect, a privileged operator or a bypassed trigger | `REQ-QB-DSC-011`, `018` | Digest binding, frozen content, append-only transitions, audit (`INV-QB-006`, `INV-QB-007`, `INV-QB-009`, `RLS-QB-007`) | A database owner with DDL can alter anything; covered by the AWBMS operator and migration controls |
| `THR-QB-008` | Replay, duplicate and race on responses and final submit: two final records, a lost acknowledged answer, an old sequence overriding a new one | `REQ-QB-DSC-050`, `020` | Unique constraints on (attempt item, client sequence) and on the receipt; the current answer is the highest sequence (`INV-QB-016`) | Delivery protocol and capacity belong to issue #19 |
| `THR-QB-009` | AI-drafted content passed off as human-verified; provenance forged; instructions hidden in imported text steer an AI helper | AWQS section 3; `REQ-QB-DSC-012`, `013` | System actor cannot approve or publish (`INV-QB-026`); provenance table; human decisions only; imported text is data; no confidential content or learner data to an unapproved AI service | Provenance is self-declared at import; human review is the control |
| `THR-QB-010` | Export abuse: bulk key exfiltration, export with keys to the wrong audience, formula injection in spreadsheets, stale artefact link | AWQS section 5; `REQ-QB-DSC-038` | Export classes and privileged permission, re-authorisation at run and download, expiry, no public URL, audit, recorded item list (`INV-QB-027`, `TBL-QB-046`) | Formula-escape and rate limits are specified with issue #18 and issue #19 |
| `THR-QB-011` | Import abuse: hostile file, duplicate flood, diagnostics leaking stems or keys into logs, overwriting existing items | `REQ-QB-DSC-014`…`016`, `047`, `048` | Staging, drafts only, template keys in diagnostics, tenant-scoped fingerprint, idempotency (`INV-QB-023`, `ALG-QB-010`) | File limits and hostile-file oracles belong to issue #18 |
| `THR-QB-012` | Regrade abuse: self-approved regrade, silent lowering of released scores, no notification, rewriting pinned data | `REQ-QB-DSC-029`…`032` | Append-only revisions, `allow_lowering`, preview, SoD-3 and SoD-4, notification through the outbox (`INV-QB-018`, `INV-QB-019`, `ALG-QB-009`) | Owner policy on lowering is open (`OQ-QB-05` of the PRD) |
| `THR-QB-013` | Children's responses and scores read by unauthorised staff, exposed in small analytics cells, or seen by the wrong guardian; no retention rule | `REQ-QB-DSC-028`; AWQS sections 3 and 5 | Policies `RLS-QB-005`, `006`; guardian link predicate; small-cell suppression (issue #20); retention classes `RC-QB-05`, `RC-QB-06` | Lawful basis, guardian notice and retention are `PENDING` (`BLK-QB-DM-05`) |
| `THR-QB-014` | Audit gaps or tampering: missing audit on transitions or denials, altered audit rows | `REQ-QB-DSC-038` | Append-only audit and transition rows in the same transaction (`INV-QB-009`, `INV-QB-029`, `RLS-QB-010`) | Tamper evidence beyond append-only is an AWBMS open item |
| `THR-QB-015` | Scorer bias or identity exposure; scorer decides own appeal; scorers see each other's marks first | `REQ-QB-DSC-044`, `031` | Blind marking by omission of the attempt row, independent entries, SoD-3 (`RLS-QB-005`, `ALG-QB-006`) | Whether blind marking is mandatory is an owner policy |
| `THR-QB-016` | Reference poisoning: option, media or curriculum identifiers from another item or tenant; type changed between versions | AWQS section 4 | Composite keys, `SEM-02`, fixed item type, media registry key (`INV-QB-001`, `INV-QB-002`, `INV-QB-004`) | Media registry key waits for `BLK-QB-DM-10` |
| `THR-QB-017` | Proctoring privacy (`D`): camera or screen capture, accommodation labels exposed | `REQ-QB-DSC-051`, `052` | No such columns; no diagnosis field (`INV-QB-028`) | Label visibility to proctors undecided (`BLK-QB-018` of the UX plan) |

### 11.2 Privacy delta

Item content, options and media references are not personal data by design (authors may paste some by mistake; class `C`, `K` for keys; `RC-QB-01`; import and review checklists should flag it, issue #18). Contributors, review decisions and comments hold pseudonymous staff identifiers and free-text comments (`I`, comments `C` and `FT`; `RC-QB-02`). Responses, score revisions and manual scores are children's answers and results, the highest sensitivity in this design (`R`; `RC-QB-05`). Regrade and appeal cases hold free text about a learner's work (`R`, `FT`; `RC-QB-06`, `D`); accommodations hold a category of need and no diagnosis (`R`; `RC-QB-06`, `D`; label visibility undecided). AI provenance holds no personal data (`C`, restricted metadata; `RC-QB-08`). Import files and staged rows hold keys and stems, and a file name may contain a person's name (`K`, name `FT`; `RC-QB-03`; short life, log redaction). Export artefacts and their item lists hold keys when the class carries them (`K`; `RC-QB-04`; time-limited, storage port only). Analytics snapshots are aggregates with small cells suppressed (`C`; `RC-QB-07`, issue #20).

Lawful basis, guardian consent and notice, controller status of a school or foundation, and every retention period are not analysed here and are `PENDING` for the legal reviewer and the privacy officer (PRD `BLK-QB-004` and `BLK-QB-012`). DEC-006 records the accepted cost of AWBMS data-protection impact assessment coverage for children's data; this document does not perform that assessment.

## 12. Test oracles and executed evidence

### 12.1 Executed evidence: schema and fixture check (2026-12-10)

This is a real run of the candidate schema and its fixtures through the specification fixture check [`schema/validate_fixtures.py`](schema/validate_fixtures.py). The script is not product code and the run is not a runtime test: no product, API or database exists. It uses only the Python standard library and `jsonschema` 4.10.3 (`Draft202012Validator`) on Python 3.12.3. Date of the run: 2026-12-10 (Asia/Jakarta), after the review fixes; the command, run under the maintainers' local CI limiter from the repository root, was `python3 -I docs/slices/awqs/schema/validate_fixtures.py docs/slices/awqs/schema`.

The script calls `check_schema` on the schema; validates every fixture; applies the semantic rules `SEM-01`…`SEM-07` of section 8.1 to the fixtures (numbers read as exact decimals); and exits non-zero on any unexpected result. Result: exit code 0 and the final line `counts {'valid': 8, 'schema': 14, 'semantic': 9} RESULT OK`. The per-fixture lines appear when the command is run; the README of the schema directory lists every fixture and its expected result.

| Fixture group | Count | Result in the run | Executed |
|---|---|---|---|
| `fixtures/valid/*.json` | 8 | all accepted by the schema and by `SEM-01`…`SEM-07` | Yes |
| `fixtures/invalid/schema-*.json` | 14 | all rejected by the schema, each for its one named defect | Yes |
| `fixtures/invalid/semantic-*.json` | 9 | all passed the schema and raised exactly the expected `SEM` code (`SEM-01`…`SEM-06` once each, `SEM-07` three times) | Yes |

**What it shows.** The schema is a valid Draft 2020-12 schema; the eight valid fixtures pass; the fourteen `schema-*` fixtures are each rejected; the nine `semantic-*` fixtures each pass the schema and are rejected by exactly the expected code. **What it does not show.** It does not cover `SEM-08`, `SEM-09` and `SEM-10` (`NOT_RUN`: no fixture or no store), the scoring algorithms, the database constraints, permissions, policies or any runtime behaviour. The fixtures are synthetic.

### 12.2 Negative test oracles (`TST-QB-DM`, all runtime `NOT_RUN`)

Each oracle has a parent identifier. "Fixture check" says whether a fixture-level check was executed in section 12.1; the runtime oracle (API or database) is `NOT_RUN` in every case. Data is synthetic.

| ID | Parent | Given / When / Then | Fixture check | Runtime |
|---|---|---|---|---|
| `TST-QB-DM-001` | `INV-QB-002` | Given a document with an unknown type (`matching`), when it is validated or an item is created, then it is rejected and nothing is stored | EXECUTED (`schema-unknown-type`) | `NOT_RUN` |
| `TST-QB-DM-002` | `SEM-02`, `INV-QB-004` | Given a key naming `o9` that is not an option, when validated or stored, then a `SEM-02` finding is returned and a database insert fails on the composite key | EXECUTED (`semantic-key-references-missing-option`) | `NOT_RUN` |
| `TST-QB-DM-003` | `SEM-01`, `INV-QB-003` | Given two options with the same identifier, when validated or stored, then `SEM-01` and a unique violation | EXECUTED (`semantic-duplicate-option-ids`) | `NOT_RUN` |
| `TST-QB-DM-004` | AWQS section 4 (nonempty strings) | Given an empty stem, when validated or stored, then rejected | EXECUTED (`schema-empty-stem`) | `NOT_RUN` |
| `TST-QB-DM-005` | `ALG-QB-006` | Given an essay without a rubric, when validated, then rejected and the edge E1 is refused | EXECUTED (`schema-essay-without-rubric`) | `NOT_RUN` |
| `TST-QB-DM-006` | Lifecycle | Given a status that is not one of the seven states, when validated or stored, then rejected | EXECUTED (`schema-bad-status`) | `NOT_RUN` |
| `TST-QB-DM-007` | Schema (required `schema_version`); `SEM-10` is separate | Given a document without `schema_version`, when validated, then rejected | EXECUTED (`schema-missing-schema-version`) | `NOT_RUN` |
| `TST-QB-DM-008` | `ALG-QB-003` | Given a single-choice item with two keys, when validated or stored, then rejected | EXECUTED (`schema-single-choice-multiple-keys`) | `NOT_RUN` |
| `TST-QB-DM-009` | `INV-QB-001`, `RLS-QB-001` | Given a principal of school B and an item version of school A, when reading content or keys by identifier, then the result is the same as for a missing row and an audit row exists under school B | not applicable | `NOT_RUN` |
| `TST-QB-DM-010` | `INV-QB-001` | Given school B writes an option, key or form item that references a row of school A, when the insert runs, then it fails on the composite key | not applicable | `NOT_RUN` |
| `TST-QB-DM-011` | `INV-QB-025`, `ALG-QB-011` | Given a request that names another tenant as source, when it is made, then it is refused; given a clone package, when imported, then new identifiers and an unresolvable origin reference result | not applicable | `NOT_RUN` |
| `TST-QB-DM-012` | `INV-QB-006` | Given a published version, when its stem is updated or an option is added, then the database and the API refuse and the denial is audited | not applicable | `NOT_RUN` |
| `TST-QB-DM-013` | `INV-QB-008` | Given an approved version, when the author edits the stem, then version `n+1` exists in `draft` and version `n` is still approved | not applicable | `NOT_RUN` |
| `TST-QB-DM-014` | `INV-QB-010` | Given Guru Contoh A authored version 1, when A reviews or approves it, or an editor of version 2 does, then the decision is refused naming SoD-1 and audited | not applicable | `NOT_RUN` |
| `TST-QB-DM-015` | `INV-QB-011` | Given a summative-eligible version with an accepting reviewer R, when R approves it, then refused | not applicable | `NOT_RUN` |
| `TST-QB-DM-016` | `INV-QB-021`, `ALG-QB-008` | Given each valid fixture, when the participant projection is built and served, then no path annotated `x-awqs-class` (key-bearing, restricted-metadata or staff-only) appears in the payload or the response body | not applicable | `NOT_RUN` |
| `TST-QB-DM-017` | `RLS-QB-003` | Given a participant principal, when it selects from the key tables, then it receives no rows or a permission error | not applicable | `NOT_RUN` |
| `TST-QB-DM-018` | `INV-QB-005`, `ALG-QB-003` | Given worked example 1, when the three responses are scored, then 1.00, 0.00 and 0.00 | not applicable | `NOT_RUN` |
| `TST-QB-DM-019` | `INV-QB-015`, `ALG-QB-007` | Given a persisted order, when the attempt is reloaded or resumed, then the same order is shown; a digest test vector is added when the algorithm is frozen | not applicable | `NOT_RUN` |
| `TST-QB-DM-020` | `ALG-QB-004` | Given worked example 2, when each selection is scored, then the awards of the table result | not applicable | `NOT_RUN` |
| `TST-QB-DM-021` | `ALG-QB-005`, `ALG-QB-002` | Given worked example 3, when each response is scored, then 1.00, 0.50, pending manual and 0.00 | not applicable | `NOT_RUN` |
| `TST-QB-DM-022` | `ALG-QB-006`, `SEM-05` | Given a rubric whose criteria do not sum to `max_points`, when validated, then rejected; given a scorer level outside the pinned rubric, then refused | EXECUTED (`semantic-rubric-total-mismatch`) | `NOT_RUN` |
| `TST-QB-DM-023` | `INV-QB-023`, `ALG-QB-010` | Given worked example 6, when committed twice with the same key and once with another mode, then one set of drafts and a conflict | not applicable | `NOT_RUN` |
| `TST-QB-DM-024` | `INV-QB-016` | Given two concurrent identical final submits, when processed, then one final record and one receipt; a later submit returns the same receipt | not applicable | `NOT_RUN` |
| `TST-QB-DM-025` | `INV-QB-016` | Given a response event replayed with the same client sequence, when processed, then the same acknowledgement and no second row; an older sequence does not replace the current answer | not applicable | `NOT_RUN` |
| `TST-QB-DM-026` | `INV-QB-018`, `ALG-QB-009` | Given worked example 5, when the case is applied, then revisions 2 exist for A and B only, revisions 1 stay readable, and reason, basis and audit are recorded | not applicable | `NOT_RUN` |
| `TST-QB-DM-027` | `INV-QB-019` | Given a regrade requested by principal X, when X approves it, then refused | not applicable | `NOT_RUN` |
| `TST-QB-DM-028` | `INV-QB-018` | Given an applied case, when it is applied again, then no new revision and the same result | not applicable | `NOT_RUN` |
| `TST-QB-DM-029` | `INV-QB-019` | Given a lowered released result and `allow_lowering` false, when applying the case, then the whole case is refused and nothing is written | not applicable | `NOT_RUN` |
| `TST-QB-DM-030` | `INV-QB-014` | Given a withdrawn version, when forms are assembled, then it is not offered; an attempt started before keeps its pinned version | not applicable | `NOT_RUN` |
| `TST-QB-DM-031` | `INV-QB-012` | Given a draft form with an `in_review` version or a `pending` attachment, when publishing, then refused naming the version and the missing step | not applicable | `NOT_RUN` |
| `TST-QB-DM-032` | `INV-QB-022` | Given a version of a practice bank, when it is pinned in a summative form, then refused | not applicable | `NOT_RUN` |
| `TST-QB-DM-033` | `INV-QB-023` | Given a committed import, when the result is inspected, then only drafts exist | not applicable | `NOT_RUN` |
| `TST-QB-DM-034` | `INV-QB-027`, `PERM-QB-024`…`027` | Given a requester whose permission was revoked, when the job runs or the artefact is fetched, then the job ends `revoked` and the fetch is refused; another principal cannot fetch; an expired link fails | not applicable | `NOT_RUN` |
| `TST-QB-DM-035` | `PERM-QB-025` | Given an export with keys, when requested by an author, a participant or an approver without step-up, then refused; granted only to `AP` with step-up and only for approved or published content | not applicable | `NOT_RUN` |
| `TST-QB-DM-036` | `INV-QB-029`, `RLS-QB-010` | Given audit and transition rows, when the app role tries to update or delete them, then refused and the attempt is audited | not applicable | `NOT_RUN` |
| `TST-QB-DM-037` | `INV-QB-026` | Given an `ai_draft` without provenance, when validated, then rejected; given a system actor, when it tries edge E5 or E6, then refused | EXECUTED (`schema-ai-draft-without-provenance`) | `NOT_RUN` |
| `TST-QB-DM-038` | `INV-QB-024`, `RLS-QB-014` | Given a version referenced by a form or attempt, when a hard delete or a purge of a held row is attempted, then refused | not applicable | `NOT_RUN` |
| `TST-QB-DM-039` | `RLS-QB-006` (`D`) | Given two participants, when a guardian linked to one reads results, then only that participant's released result appears; given a guardian linked in two school tenants, then a session of school A never returns a result, link or identifier of school B (REQ-ID-004 of ADR-0003) | not applicable | `NOT_RUN` |
| `TST-QB-DM-040` | `RLS-QB-005`, `INV-QB-019` (`D`) | Given a scorer, when reading an assigned response, then no participant identity is returned; the scorer cannot decide an appeal on that response | not applicable | `NOT_RUN` |
| `TST-QB-DM-041` | `SEM-06` | Given a version with status `approved` and rights `review_pending`, when validated, then `SEM-06` | EXECUTED (`semantic-approved-rights-pending`) | `NOT_RUN` |
| `TST-QB-DM-042` | `SEM-04`, `SEM-07` | Given `max_points` 1.005, or a wrong answer scoring above no answer, when validated, then `SEM-04` or `SEM-07` | EXECUTED (`semantic-points-too-many-decimals`, `semantic-incorrect-above-unanswered`) | `NOT_RUN` |
| `TST-QB-DM-043` | `SEM-03` | Given two options equal after normalisation, when validated, then `SEM-03` | EXECUTED (`semantic-duplicate-option-text`) | `NOT_RUN` |
| `TST-QB-DM-044` | `INV-QB-021` | Given an option carrying a correctness flag, when validated, then rejected, so keys live only in scoring | EXECUTED (`schema-option-inline-key`) | `NOT_RUN` |
| `TST-QB-DM-045` | Type-specific shape | Given a true/false item with options, an image without alternative text, a partial multiple choice without a penalty, or a short answer with no accepted answer, when validated, then each is rejected | EXECUTED (four `schema-*` fixtures) | `NOT_RUN` |
| `TST-QB-DM-046` | AWQS section 3 (licence for a clone) | Given a licensed-clone source without a licence reference, when validated, then rejected | EXECUTED (`schema-licensed-clone-without-license-ref`; the valid clone is `single-choice-media-licensed-clone`) | `NOT_RUN` |
| `TST-QB-DM-047` | `ALG-QB-004` | Given a partial multiple choice whose wrong-selection penalty is above 1, when validated, then rejected | EXECUTED (`schema-partial-penalty-out-of-range`) | `NOT_RUN` |
| `TST-QB-DM-048` | `SEM-07` | Given an accepted short answer worth more than `max_points`, or a partial item whose `unanswered_points` is not 0, when validated, then `SEM-07` | EXECUTED (`semantic-accepted-answer-above-max`, `semantic-partial-unanswered-negative`) | `NOT_RUN` |

## 13. Open questions and options

Decisions belong to the named role. Options are listed with the recommended one first. None is decided by this document.

| ID | Decision | Options (recommended first) | Owner role | Status |
|---|---|---|---|---|
| `OQ-QB-DM-01` | Scope of the order seed (`REQ-QB-DSC-018` pins "seeds") | (a) form seed pinned at publish, per-attempt seed derived from it; (b) one seed per form version for everyone; (c) a random seed per attempt, stored on the attempt, no form seed | Curriculum deputy with the data-model author, consult #19 | `PENDING` |
| `OQ-QB-DM-02` | How a practice attempt gets immediate feedback without the participant holding key access | (a) worker scores asynchronously, feedback on next read; (b) an internal scoring context inside the request transaction, needing an AWBMS decision on a system actor kind; (c) grant key read to participants of practice banks (conflicts with `INV-QB-021`, not recommended) | AWBMS maintainers with the UX owner | `PENDING` |
| `OQ-QB-DM-03` | What happens to a version returned from review (PRD `OQ-QB-06`) | (a) content stays frozen, the revision is version `n+1`; (b) unfreeze the same row and number on resubmission; (c) unfreeze but snapshot content per decision | Curriculum deputy | `PENDING` |
| `OQ-QB-DM-04` | Which states are selectable into a new form | (a) `published` only, with wording of `UI-QB-005.D3` and the PRD aligned; (b) `approved` or `published` | Curriculum deputy with the UX owner | `PENDING` |
| `OQ-QB-DM-05` | Candidate edges E2 (edit voids validation) and E9 (discard) | (a) add both; (b) E2 only, superseded drafts stay `draft` flagged; (c) E2 only, hard delete of never-reviewed drafts | Curriculum deputy | `PENDING` |
| `OQ-QB-DM-06` | Vocabulary of source kinds and rights statuses | (a) the candidate sets of the schema as a start; (b) a list supplied by the legal reviewer; (c) free text with a reason (weak for filtering) | Legal reviewer | `PENDING` |
| `OQ-QB-DM-07` | Correction of a key after use for non-summative forms | (a) `practice`: new version only, old attempts keep their scores; `formative` counted by teacher policy: full regrade case; (b) full case always; (c) lightweight correction without a case | Curriculum deputy | `PENDING` |
| `OQ-QB-DM-08` | Defaults for partial credit and negative marking | (a) author chooses `p` per item, with a validator warning when selecting every option scores above zero; (b) a school-wide policy value; (c) only `exact` mode in the first slice | Curriculum deputy with a psychometric reviewer | `PENDING` |
| `OQ-QB-DM-09` | How a licensed clone package travels between schools | (a) by people, outside the system; (b) a platform-mediated transfer with consent and audit, needing an AWBMS decision; (c) no clone in the first slice | Repository owner with the foundation administrator | `PENDING` |
| `OQ-QB-DM-10` | Reviewer for a school with one teacher per subject, under DEC-008 (PRD `OQ-QB-03`) | (a) an external reviewer holds a scoped reviewer principal inside the school's tenant; (b) round trip through licensed clones (heavy); (c) single review allowed for practice and formative only, by an explicit policy flag, never summative | Foundation administrator with the head of unit | `PENDING` |
| `OQ-QB-DM-11` | Canonical serialisation for the content digest | (a) RFC 8785 then SHA-256; (b) a database-defined canonical text of normalised rows; (c) hash of the stored text (fragile) | AWBMS maintainers with the data-model author | `PENDING` |

## 14. Traceability

### 14.1 Requirements to design artefacts

Mechanism for requirements `018`, `029` and `043`, handed to issue #17 by PRD section 10.2: `018` is specified by `INV-QB-013`, `INV-QB-015`, `ALG-QB-007`, `TBL-QB-031`, `032`, `035`; `029` by `INV-QB-018`, `ALG-QB-009`, `TBL-QB-037`, `038`, `041`; `043` by `INV-QB-014`, edge E7, `PERM-QB-019`. Their tests are `TST-QB-DM-019`, `026`…`030`.

| `REQ-QB-DSC` | Tables | Invariants | Permissions | Algorithms | Tests |
|---|---|---|---|---|---|
| 001, 042 | `TBL-QB-030`, `001` | `INV-QB-022` | `PERM-QB-028` | none | `TST-QB-DM-032` |
| 002, 027 | `TBL-QB-042`, `037` | `INV-QB-020` | `PERM-QB-037` | none | `TST-QB-DM-039` |
| 003 | `TBL-QB-030` | none | `PERM-QB-028` | none | covered by `TST-QB-DSC-003` |
| 004, 013, 041 | `TBL-QB-003`, `016`, `020` | `INV-QB-007` | `PERM-QB-017` | `SEM-06` | `TST-QB-DM-041` |
| 005, 006 | `TBL-QB-027`…`029`, `031` | `INV-QB-013` | `PERM-QB-028`, `053` | none | covered by `TST-QB-DSC-005`, `006` |
| 007, 008, 009, 010, 045 | `TBL-QB-017`, `018`, `004` | `INV-QB-010`, `INV-QB-011` | `PERM-QB-015`…`017` | `ALG-QB-012` | `TST-QB-DM-014`, `015` |
| 011 | `TBL-QB-003` | `INV-QB-008`, `INV-QB-006`, `INV-QB-007` | `PERM-QB-005` | `ALG-QB-012` | `TST-QB-DM-012`, `013` |
| 012, 046 | `TBL-QB-032`, `031` | `INV-QB-012` | `PERM-QB-030` | `ALG-QB-012` | `TST-QB-DM-031` |
| 016, 048 | `TBL-QB-023`…`025` | `INV-QB-023` | `PERM-QB-021`, `022` | `ALG-QB-010` | `TST-QB-DM-023`, `033` |
| 018, 043 | `TBL-QB-031`, `032`, `035` | `INV-QB-013`, `INV-QB-014`, `INV-QB-015` | `PERM-QB-019`, `030` | `ALG-QB-007` | `TST-QB-DM-019`, `030` |
| 023 | `TBL-QB-033`, `006`…`009` | `INV-QB-021` | `PERM-QB-014` | `ALG-QB-008` | `TST-QB-DM-016`, `017` |
| 026 | `TBL-QB-031` | `INV-QB-013` | `PERM-QB-030` | none | covered by `TST-QB-DSC-026` |
| 028, 038 | `TBL-QB-037`, `038`, `042`, platform audit (`RLS-QB-006`) | `INV-QB-021`, `INV-QB-029` | `PERM-QB-038`, `044` | none | `TST-QB-DM-036`, `039` |
| 029, 030, 031, 032 | `TBL-QB-037`, `038`, `041`, `042` | `INV-QB-018`, `INV-QB-019` | `PERM-QB-039`…`043`, `051` | `ALG-QB-009` | `TST-QB-DM-026`…`029` |
| 044 | `TBL-QB-039` | `INV-QB-019` | `PERM-QB-036`, `052` | `ALG-QB-006` | `TST-QB-DM-040` |
| 047 | `TBL-QB-025` | none | `PERM-QB-023` | `ALG-QB-010` | owned by issue #18 |
| 050 | `TBL-QB-034`, `036` | `INV-QB-016` | `PERM-QB-031` | none | `TST-QB-DM-024`, `025` |
| 052 | `TBL-QB-043` | `INV-QB-028` | `PERM-QB-035` | none | covered by `TST-QB-DSC-052` |

### 14.2 Screen data needs to tables

Every data need `UI-QB-nnn.Dn` of the UX plan maps to a table, a computed result, or a gap.

| Data need | Covered by |
|---|---|
| `UI-QB-001.D1`, `D2` | `TBL-QB-002`, `003`, `005` |
| `UI-QB-001.D3` | `TBL-QB-006`…`009`, `010`…`012` (key-bearing; `PERM-QB-009`, `010`) |
| `UI-QB-001.D4` | `TBL-QB-014`, `015`, `016`; `non_curricular_reason`, `cognitive_level` on `TBL-QB-003` |
| `UI-QB-001.D5` | `TBL-QB-013`, `020`, `021` |
| `UI-QB-001.D6` | Computed by `ALG-QB-001`, returned per request, not stored |
| `UI-QB-001.D7` | `TBL-QB-017`, `018` |
| `UI-QB-002.D1`, `D2`, `D3` | `TBL-QB-023`, `024`, `025` |
| `UI-QB-002.D4` | `TBL-QB-024` (`fingerprint`, `row_state`) |
| `UI-QB-002.D5` | `TBL-QB-023`, `024` |
| `UI-QB-003.D1`, `D3` | `TBL-QB-003`, `017`, `019`, `004` (`RLS-QB-011`) |
| `UI-QB-003.D2` | Query parameters, no storage |
| `UI-QB-004.D1` | `TBL-QB-003`, `005`…`012` (keys by `PERM-QB-011`) |
| `UI-QB-004.D2` | Computed from `supersedes_version_id` and two versions |
| `UI-QB-004.D3`, `D4`, `D5` | `TBL-QB-018`, `017`, `019`, `004` |
| `UI-QB-005.D1`, `D6` | `TBL-QB-030`, `031`, `040` |
| `UI-QB-005.D2` | `TBL-QB-027`…`029` |
| `UI-QB-005.D3`, `D4` | `TBL-QB-003`, `032` (`attachment`) |
| `UI-QB-005.D5` | Computed; class group profile through `audience_ref` (`BLK-QB-DM-14`) |
| `UI-QB-006.D1` | `TBL-QB-034`, `043` |
| `UI-QB-006.D2` | `TBL-QB-033`, `035` |
| `UI-QB-006.D3`, `D4`, `D7` | `TBL-QB-036`, `035`; connectivity state is client-side |
| `UI-QB-006.D5` | Gap: time-warning thresholds (`REQ-QB-DSC-049`) have no column; to be added with issue #19 |
| `UI-QB-006.D6` | `TBL-QB-034` (`receipt_id`, `submitted_at`) |
| `UI-QB-007.D1`, `D2` | `TBL-QB-034` (`answered_count`, `last_saved_at`) |
| `UI-QB-007.D3`, `D4` | `TBL-QB-043`, `044` |
| `UI-QB-007.D5` | Issue #19 |
| `UI-QB-008.D1`, `D2`, `D3` | `TBL-QB-037`, `038`, `042` |
| `UI-QB-008.D4` | `TBL-QB-041` |
| `UI-QB-008.D5` | Guardian link in the identity model (`BLK-QB-DM-04`) |
| `UI-QB-009.D1`, `D3` | `TBL-QB-041` |
| `UI-QB-009.D2` | Computed by the preview step of `ALG-QB-009` |
| `UI-QB-009.D4`, `D5`, `D6` | `TBL-QB-037`, `038`, `042`; outbox for notifications |
| `UI-QB-010.D1`, `D2` | `TBL-QB-043` |
| `UI-QB-010.D3` | Computed from `TBL-QB-031` and `TBL-QB-043` |
| `UI-QB-010.D4` | Platform audit rows |

## 15. Blocker register

| ID | Description | Evidence | Owner role | What unblocks it | Affected issues |
|---|---|---|---|---|---|
| `BLK-QB-DM-01` | The usability tests of issue #16 are `NOT_RUN`, so screen data needs, lifecycle choices and the schema cannot be frozen | UX plan section 5.1; PRD `BLK-QB-003` | UX owner with a partner school | Sessions held, results reviewed, blockers disposed (#16) | #16, #17, #19, #21 |
| `BLK-QB-DM-02` | AWBMS admission of school domain modules is `PENDING`; table ownership, module keys and the placement of `TBL-QB` tables are proposals only | DEC-006; ADR-0002; ahliweb/awbms#136 closed by the AWBMS maintainers on 2026-12-09 (UTC) with a disposition recorded in AWBMS ADR-0022 (not at the pin; see AWSS issue #2) | AWBMS maintainers via issue #2 | AWBMS disposition and, if admitted, AWBMS Gate 9 | #2, #17, #21 |
| `BLK-QB-DM-03` | DEC-008 consequences are unresolved: a school cannot borrow a reviewer or a bank from another school, foundation-level curriculum and review pools do not exist, licence terms and the transfer path of a clone are undefined | DEC-008 ([DECISIONS.md](../../DECISIONS.md)); `OQ-QB-DM-09`, `OQ-QB-DM-10` | Repository owner with the foundation administrator | Decisions on the two open questions and a licence template | #8, #17 |
| `BLK-QB-DM-04` | Learner and guardian identity is not modelled in AWBMS v1, so `participant_id` and the guardian link have no table. DEC-012 and ADR-0003 give a guardian one federated login and one principal per school tenant; the learner identity across schools is open (`BLK-ID-04`) | AWBMS authorization matrix section 3.1 at the pin; DEC-012; [ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md) (`REQ-ID-002`, `004`, `007`; `BLK-ID-01`); academic master data readiness document | AWBMS maintainers via issue #2 | AWBMS `OQ-01` answered and an admitted identity and relationship model for learners and guardians | #2, #17, #19 |
| `BLK-QB-DM-05` | Data classification, every retention period, lawful basis, guardian notice and legal hold rules are not approved | Sections 2, 5 and 11.2 | Privacy officer with the legal reviewer | Written classification and retention schedule | #17, #19 |
| `BLK-QB-DM-06` | Scoring policy values are not set: default partial-credit penalty, negative marking, rounding, moderation tolerance, blind marking | `OQ-QB-DM-08`; `ALG-QB-004`, `ALG-QB-006` | Curriculum deputy with a psychometric reviewer | Owner decisions | #17, #20 |
| `BLK-QB-DM-07` | Order seed scope and the serialisation for the digest are not decided | `OQ-QB-DM-01`, `OQ-QB-DM-11` | Data-model author with AWBMS maintainers | Decisions and a test vector | #17, #19 |
| `BLK-QB-DM-08` | Lifecycle choices that change the state machine are open: handling of returned versions, selectable states, edges E2 and E9 | `OQ-QB-DM-03`, `04`, `05` | Curriculum deputy | Owner decisions, then a re-review of section 6 | #16, #17 |
| `BLK-QB-DM-09` | How a practice attempt gets immediate feedback without key access needs an AWBMS decision on a system actor kind or an accepted asynchronous design | `OQ-QB-DM-02` | AWBMS maintainers with the UX owner | Decision, and a usability check of the latency | #17, #19 |
| `BLK-QB-DM-10` | The media registry and approved storage port for school domains are not specified, so `media_id` has no foreign key and export artefacts have no named store | Section 2 | AWBMS maintainers | Admitted media and storage capability | #17, #19 |
| `BLK-QB-DM-11` | Vocabularies of rights status and source kind, and licence handling for third-party and AI-generated content, are not reviewed | `OQ-QB-DM-06`; PRD `BLK-QB-004`, `BLK-QB-012` | Legal reviewer | Written review | #16, #17 |
| `BLK-QB-DM-12` | The B03 release and correction interface is not specified, so `b03` releases and corrections of released results are placeholders | PRD `BLK-QB-008` | B03 process owner | B03 interface contract | #8, #17, #19 |
| `BLK-QB-DM-13` | Independent review findings F17-01…F17-21 are applied in v0.2.0; the re-review of the fixes and of the executed check has not happened | Decision OD-01 (DEC-002) | Orchestrator | Re-review of v0.2.0 | #17 |
| `BLK-QB-DM-14` | The class group and audience reference of an exam form belongs to academic master data, which is not yet a specified table | `audience_ref`; academic master data readiness document | Owner of academic master data | Specified class-group table and key | #17, #19 |

## 16. Acceptance criteria of issue #17

Issue #17 stays open: it depends on human and UX activities (`BLK-QB-DM-01`) and on the AWBMS admission disposition (`BLK-QB-DM-02`). No schema freeze is claimed.

| Clause | Status | How and with what evidence |
|---|---|---|
| Given shuffled options, then expected scoring uses stable identifiers; invalid type or reference is rejected in the oracle | Satisfied as a candidate design; runtime `NOT_RUN` | `INV-QB-005`, `ALG-QB-003` and `ALG-QB-007`, worked example 1, `TST-QB-DM-018`; invalid type and reference oracles `TST-QB-DM-001`, `002`, `010` with fixture checks executed on 2026-12-10 (section 12.1) |
| Given a published version, then the immutable invariant holds; revision through re-approval, authorised regrade and audit | Satisfied as a candidate design; runtime `NOT_RUN` | `INV-QB-006`…`009`, `018`, `019`, `029`; edges E3 to E7; `ALG-QB-009` with worked example 5; `TST-QB-DM-012`, `013`, `026`…`029`, `036` |
| Given a cross-tenant user or a student, then policy denies key access and unauthorised data; PERM covers jobs and exports | Satisfied as a candidate design for the cross-tenant, staff and delivery paths; the participant feedback path is open (`OQ-QB-DM-02`, `BLK-QB-DM-09`); runtime `NOT_RUN` | Section 9 (key access separated from item access, publication, export, delivery and regrade; jobs `PERM-QB-046`…`049`, exports `PERM-QB-024`…`027` and `050`); `RLS-QB-001`…`004`, `009`, `016`…`018`; `TST-QB-DM-009`…`011`, `016`, `017`, `034`, `035` |
| Candidate schema, ERD, dictionary, PERM, ALG and synthetic fixtures exist; no migration or frozen contract without approval | Satisfied as candidates; freeze held | Section 3 (ERD), section 4 and `schema/` (schema, 31 fixtures and the fixture check script), section 5 (dictionary), section 9 (PERM), section 8 (ALG). The schema is marked CANDIDATE, no migration exists, nothing is frozen (`BLK-QB-DM-01`, `02`, `13`) |
| Definition of done: traceable pull request with version, source and HEAD, trace IDs, evidence, expected versus actual, reviewer and blockers | Open until independent review and merge | Header and section 14 hold version, baseline and traces; section 12.1 holds the executed run; the reviewer entry is `BLK-QB-DM-13` |
| Definition of done: one issue, branch and pull request; no self-approval | Open | Branch `docs/17-awqs-schema-lifecycle`; independent review pending |
| Definition of done: no claim of testing, approval, certification or release without evidence; `NOT_RUN`, pending and deferred distinguished; synthetic data only | Satisfied for this document | Only the schema and fixture validation is marked executed; every runtime oracle is `NOT_RUN`; summative parts are `DEFERRED-by-DEC-009`; fixtures are fictional |
| Dependencies: #16 results reviewed or blockers disposed before freeze; #2 admission and ownership clear before freeze | Open | `BLK-QB-DM-01`, `BLK-QB-DM-02` |

## 17. What this document does not claim

It does not claim that any usability test, review, approval or Gate 9 has taken place or passed, nor that the schema, tables, policies or algorithms are frozen, admitted into AWBMS, implemented, tested at runtime, secure, privacy-compliant, accessible or fit for any school. The only executed evidence is the validation run of section 12.1, which checks synthetic documents against the candidate schema and seven semantic rules and says nothing about a product, database or API. It does not decide any scoring policy, retention period, classification, lifecycle choice, licence, tenant policy, or placement of a module; each is an open question or a blocker with an owner role. It does not model summative delivery in operational detail (`DEFERRED-by-DEC-009`), the import and export grammars (issue #18), the delivery protocol and capacity (issue #19), psychometrics and AI governance (issue #20), or the B03 interface. It gives no capacity, performance, availability or benchmark figure. It does not claim that the AWBMS platform capabilities named in section 2 meet these needs; they were read as documents at the pin only. Worked examples are design illustrations, not test results. No real learner, guardian, staff, exam or licence data is used.

## 18. References

| ID | Source | Status |
|---|---|---|
| REF-DM-01 | AWQS question bank standard v0.2.1 ([local document](../../AWQS-QUESTION-BANK-STANDARD.md)); its reference R21 for JSON Schema Draft 2020-12 (`https://json-schema.org/draft/2020-12`, an IETF Internet-Draft, not an RFC) | Local document `VERIFIED` on 2026-12-10; R21 was fetched on 2026-12-09 per AWQS and not re-fetched here |
| REF-DM-02 | AWQS discovery PRD v0.2.1 and UX plan v0.2.0 (local documents in this directory) | `VERIFIED` on 2026-12-10 |
| REF-DM-03 | AWBMS ERD and data dictionary v0.4.0 at `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`: [AWBMS-ERD-DATA-DICTIONARY.md](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/data/AWBMS-ERD-DATA-DICTIONARY.md) | Read from the local object database of a clone at that commit on 2026-12-10; the URL was not fetched |
| REF-DM-03a | AWBMS authorization matrix v0.2.1 at the same commit: [AWBMS-AUTHORIZATION-MATRIX.md](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/security/AWBMS-AUTHORIZATION-MATRIX.md) | As REF-DM-03 |
| REF-DM-03b | AWBMS algorithm specification v0.2.0 at the same commit: [AWBMS-ALGORITHM-SPECIFICATION.md](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/specs/AWBMS-ALGORITHM-SPECIFICATION.md) | As REF-DM-03 |
| REF-DM-04 | RFC 8785, JSON Canonicalization Scheme (JCS): `https://www.rfc-editor.org/rfc/rfc8785` | Fetched 2026-12-10 (HTTP 200); the RFC Editor page shows title, June 2020 and status Informational |
| REF-DM-05 | Owner decisions DEC-008, DEC-009 and DEC-012 of 2026-12-10: [DECISIONS.md](../../DECISIONS.md) (source: comments on `https://github.com/ahliweb/awss/issues/8`) | Local document `VERIFIED` on 2026-12-10 against main `1890815` |
| REF-DM-06 | Upstream disposition request: `https://github.com/ahliweb/awbms/issues/136` | Read on 2026-12-10 when open; closed by the AWBMS maintainers on 2026-12-09 (UTC) with a disposition recorded in AWBMS ADR-0022 (not at the pin; see AWSS issue #2) |
| REF-DM-07 | Python library `jsonschema` 4.10.3 and Python 3.12.3 used for section 12.1 | Versions as reported by the run; no further claim |

## Changelog

- v0.2.0 (2026-12-10): independent review fixes F17-01…F17-21: decision register and ADR-0003 cited (DEC-008, DEC-009, DEC-012); baseline moved to `main` `1890815`, PRD v0.2.1, awbms#136 state updated; `INV-QB-021` and per-item score visibility aligned with the feedback policy; `x-awqs-class` extended with `staff-only`; `RLS-QB-016`…`018` and `PERM-QB-050`…`053` added; `TBL-QB-046` added and ERD, `curriculum` columns and `option_order` corrected; shuffled illustrations use non-ordinal options; fixtures 25 to 31 (`TST-QB-DM-046`…`048`); `SEM-07` extended; E1 and E4 guards; fixture check moved to `schema/validate_fixtures.py`; retention and privacy tables condensed.
- v0.1.0 (2026-12-10): initial candidate design for issue #17 (Changeset QB-03): entity model `TBL-QB-001`…`045`, schema candidate with 25 synthetic fixtures, data dictionary, lifecycle with edges E1…E9, invariants `INV-QB-001`…`029`, semantic rules `SEM-01`…`10`, algorithms `ALG-QB-001`…`012`, permissions `PERM-QB-001`…`049`, row-level-security candidates `RLS-QB-001`…`015`, threats `THR-QB-001`…`017`, test oracles `TST-QB-DM-001`…`045` (runtime `NOT_RUN`), open questions `OQ-QB-DM-01`…`11`, blockers `BLK-QB-DM-01`…`14`; executed schema validation run recorded in section 12.1.
