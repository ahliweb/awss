# AWSS — Academic and master data readiness map (groups A, B, D)
Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #8 | Lifecycle step(s): 1–3
Document Changeset: RDY-A
Evidence baseline: AWSS main e1d05d4 (read 2026-12-10); AWBMS 63c018a8b89f8a4cc883194cdf7d15bf2c1e2953 (read through the object database, 2026-12-10); AWQS standard v0.2.0 on AWSS main; issue #2 analysis (admission and frontend compatibility document, [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md) and [DEC-006](../DECISIONS.md)) read on the #2 branch on 2026-12-10; the links assume the #2 PR is merged before this one. No other repository was read for this document.

IDs introduced here are namespaced: `VF-RDY-A-nn` (verified facts), `SLC-RDY-A-nn` (candidate slices), `DSC-RDY-A-nn` (draft discovery issues), `XC-RDY-A-nn` (cross-cutting controls), `INV-RDY-A-nn` (candidate invariants), `ACC-RDY-A-nn` (acceptance clauses), `BLK-RDY-A-nn` (blockers). Capability IDs `A01`…`D03` come from the [Master Blueprint](../MASTER-BLUEPRINT.md).

## 1. Purpose, scope, non-goals and relations

**Purpose.** This document is the readiness package for the master data and academic capabilities of AWSS: the institution and student records (group A, six capabilities), the academic processes (group B, six) and guardian access (group D, three). For every capability it records who would own the process, how sensitive the data is, which legal authority is needed, which AWBMS foundation it depends on, the key control, a disposition and the earliest lifecycle step that is feasible. It then groups the capabilities into small vertical slices, drafts the discovery issues that each slice would need before its own Gate 9, and states the cross-cutting controls (tenant and foundation delegation, children's data, grade integrity).

**Scope.** Capabilities A01–A06, B01–B06 and D01–D03. B06 (computer-based testing, CBT) is mapped only: ownership, dependencies and disposition. Its requirements, design and tests belong to the AWQS backlog (#14, #16–#21) and are not duplicated here.

**Non-goals.** No product code, schema, migration, endpoint, deployment or implementation issue. No requirement is frozen: atomic `REQ-` identifiers are assigned only after discovery. No claim that any slice is ready, approved, tested or compliant. No real learner, guardian or staff data; examples use fictional names such as "Siswa Contoh A" and "SD Contoh Satu".

**Relations.** Upstream: the [Master Blueprint](../MASTER-BLUEPRINT.md) (capability catalogue and blocker `BLK-FND-01`), [ADR-0001](../ADR-0001-RUST-BACKEND.md) (AWBMS is the sole target system of record), the [AWQS standard](../AWQS-QUESTION-BANK-STANDARD.md), and the issue #2 analysis, whose blocker IDs `BLK-ADM-nn` are cited rather than re-derived. Downstream: the per-slice discovery issues of section 7, which would produce PRD, SOP, threat model, ERD, access matrix, algorithms and contracts for each slice (lifecycle steps 2–8) and then a slice-specific Gate 9. Sibling maps for other groups are issues #9, #10 and #11.

**Governing rules carried in from the programme.** AWBMS is still at specification stage. Product code needs both the applicable AWBMS platform Gate 9 and the school-slice Gate 9; release needs Gate 15. Owner decision [DEC-006](../DECISIONS.md) (2026-12-10, with [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md)) directs that school domain modules are candidate internal AWBMS modules owned by the AWBMS maintainers and opened only after AWBMS v1 Gate 9; this is a placement direction, not an admission. A reference to the "AWBMS upstream admission issue (linked from #2)" below means that issue, whose number is not yet known.

## 2. Verified facts used by this document

| ID | Fact | Source and date | Status |
| --- | --- | --- | --- |
| VF-RDY-A-01 | A principal belongs to exactly one tenant; a person who works in two tenants has two principals; there is no global identity table. | AWBMS ADR-0014 group A (option A1), and ERD section on identity, at 63c018a, 2026-12-10 | VERIFIED |
| VF-RDY-A-02 | Offices (organisational units) are listed as "not modelled; scope unconfirmed" in the ERD scope table; so is any partner or managed-tenant structure. | AWBMS ERD and data dictionary v0.4.0, scope table, at 63c018a | VERIFIED |
| VF-RDY-A-03 | `delegated_access_grants`, `registration_requests` and `invitation_policies` are "not modelled" in the ERD. | AWBMS ERD legacy-mapping table, at 63c018a | VERIFIED |
| VF-RDY-A-04 | Cross-tenant access is a denial that is audited (`REQ-001`); all tenants of an environment share one deployment (`REQ-002`, `OD-05`). | AWBMS PRD, at 63c018a | VERIFIED |
| VF-RDY-A-05 | Capacity assumptions of the PRD: 25 concurrent authenticated users per tenant at S1 (peak 50) and 100 at S2 (peak 200), "editors and administrators only"; all figures are assumptions (marked [A]) and no workload has been measured. | AWBMS PRD section 8 and `PD-05`, at 63c018a | VERIFIED |
| VF-RDY-A-06 | A research note assumes 10,000 simultaneous students for CBT and states that "all numeric CBT values are assumptions/proposed gates" and that no benchmark was executed; the note is not an accepted ADR. | AWBMS research note on CBT capacity (2026-11-28), at 63c018a | VERIFIED |
| VF-RDY-A-07 | Privacy requirement `PPRQ-20`: each module descriptor must state whether the module can hold specific or children's personal data, and a completed impact assessment is required before admitting a module that can. The AWBMS threat model and privacy analysis are drafted, awaiting human review. | AWBMS privacy analysis, at 63c018a; Blueprint source baseline | VERIFIED |
| VF-RDY-A-08 | AWBMS v1 slices are contract-only (ADR-0013); `PD-22` keeps module developers out of v1; workflow, reporting and form drafts are v1 "Won't have". | AWBMS ADR-0013, PRD `PD-22`; AWSS Blueprint `BLK-FND-01` | VERIFIED |
| VF-RDY-A-09 | The AWQS standard names "B03 grade release integration" in its scope line only; a search of the document for B03 and grade finds no interface definition. | AWSS docs/AWQS-QUESTION-BANK-STANDARD.md v0.2.0, 2026-12-10 | VERIFIED |
| VF-RDY-A-10 | The public site `emis.kemenag.go.id` returned HTTP 200 with a script-rendered page titled "EMIS"; no content about mandate, data format or access was read. The Dapodik address tried (`dapo.dikdasmen.go.id`) gave no HTTP response from this environment. Neither supports any claim about mandate. | Fetch attempts, 2026-12-10 | NOT_RUN for content; see `BLK-RDY-A-07` |

## 3. Tenant versus foundation (yayasan) delegation

### 3.1 The question

AWSS serves foundations that run several schools ("multi-unit"). A foundation and each school may be separate legal entities, separate personal-data controllers, or one controller with several units. The Blueprint requires that "school and legal entity scopes [are] explicit" and that there are "no cross-tenant enrollments". AWBMS gives the isolation unit as the tenant (VF-RDY-A-01, VF-RDY-A-04) and does not model any organisational hierarchy (VF-RDY-A-02). Delegation between a foundation and its schools therefore has no home in AWBMS today. This is a candidate analysis; the decision belongs to the repository owner and the AWBMS maintainers, with counsel on the controller question (`BLK-RDY-A-01`, extending `BLK-ADM-10`). Decided on 2026-12-10: DEC-008.

### 3.2 Options (owner selected T-B on 2026-12-10, DEC-008; the table stays as the record)

| Option | Description | Strengths | Weaknesses |
| --- | --- | --- | --- |
| T-A | The tenant is the data-controller boundary. A foundation that is one controller of all its schools is one tenant and its schools are scope units inside it; independent schools are separate tenants. Delegation is a scoped role grant inside a tenant, never across tenants. | Keeps `REQ-001` and the one-tenant-per-principal rule intact; one guardian with children in two schools of the same foundation has one identity; foundation reports need no cross-tenant read. | Needs a unit hierarchy AWBMS does not model (`BLK-ADM-10`) and a unit row-scope fence separate from the tenant fence; controller boundary unconfirmed; a tenant administrator or defect reaches every school; unsuitable for separate controllers. |
| T-B | Every school is a tenant; the foundation is a tenant that holds only aggregates. | Uses the AWBMS model as it stands; strongest isolation between schools. | (Superseded for the guardian by DEC-012.) Two principals for a guardian with children in two schools; oversight needs a cross-tenant read (denied by VF-RDY-A-04) or aggregates each school tenant exports itself, with a consent and audit design; A05 transfers cross a tenant boundary. |
| T-C | Schools are tenants and a new cross-tenant delegation grant lets a foundation role act in them. | Mirrors a governance pattern that some foundations may use (ASSUMPTION, not evidenced). | Contradicts ADR-0014 group A and the absence of `delegated_access_grants` (VF-RDY-A-03); creates the cross-tenant path the AWBMS threat model is built to deny. Not recommended unless AWBMS maintainers reopen ADR-0014. |

Owner decision (2026-12-10, [DEC-008](../DECISIONS.md)): the owner selected "Satu tenant per sekolah", which is option T-B; the earlier candidate recommendation was T-A. Remaining consequences: foundation oversight works only through aggregates that each school exports or publishes, which needs a consent and audit design (no cross-tenant read). The first draft consequence "two identities for a guardian with children in two schools" is superseded by [DEC-012](../DECISIONS.md) and [ADR-0003](../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md): one federated guardian identity, tenant model unchanged. Statements that describe T-A are the superseded analysis, kept as the record. Earlier candidate recommendation (superseded): assess T-A first, because it needs no change to AWBMS identity rules, and confirm with counsel whether each pilot foundation is one controller. Consequence of T-A: a new admitted notion of "school unit within a tenant" with row-level scope, which is a data-model extension for the AWBMS maintainers. Consequence of T-B: simpler platform, harder academic flows. T-C is shown only for completeness.

### 3.3 Delegation rules that hold under any option (CANDIDATE)

| ID | Rule | Parent |
| --- | --- | --- |
| INV-RDY-A-01 | Every academic and master-data record carries its tenant and, where units exist, its school unit; no record is readable outside the scope of the acting grant. | A01, all |
| INV-RDY-A-02 | A foundation role can only read or act on a unit through a grant that names the unit, the permission set and an expiry; a grant never widens by default. | A01, D01 |
| INV-RDY-A-03 | A foundation role sees aggregates by default; individual student records need an explicit, audited grant with a recorded purpose. | A01, A03 |
| INV-RDY-A-04 | An enrolment, a transfer or a promotion never links records across two tenants; a transfer between tenants is an export-and-new-record flow with consent and audit, not a shared row. | A05 |

### 3.4 Who acts at which level (CANDIDATE, process owners PENDING)

| Actor (role) | Indonesian label | Tenant level | Foundation unit level | School unit level | Rombel level |
| --- | --- | --- | --- | --- | --- |
| Platform operator | Operator platform | Provisions tenant, suspends | none | none | none |
| Foundation administrator | Admin yayasan | Configures units, delegates | Reads aggregates; delegated actions only | By grant only | none |
| School administrator | Admin sekolah | none | none | Master data, calendar, roles | Creates rombel |
| Academic officer | Tata usaha / petugas kurikulum | none | none | Imports, rosters, report-card assembly | Assigns students |
| Homeroom teacher | Wali kelas | none | none | none | Attendance, report-card remarks for own rombel |
| Subject teacher | Guru mata pelajaran | none | none | none | Grades for own subject and rombel only |
| Student | Siswa | none | none | Own record, read only | Own rombel schedule |
| Guardian | Wali murid | none | none | Linked children only, per child | none |

The table is a hypothesis for process-owner review (`BLK-RDY-A-02`). It is not a role template and not an authorisation matrix; that is lifecycle step 6 of each slice.

```mermaid
flowchart TD
  OP["Platform operator"] --> T["Tenant: data-controller boundary"]
  T --> F["Foundation scope"]
  F --> S1["School unit 1"]
  F --> S2["School unit 2"]
  S1 --> R1["Rombel: class group"]
  G["Guardian identity"] -. "per-child verified relation" .-> ST["Student record"]
  R1 --> ST
  F -. "aggregates only by default" .-> S1
```
The diagram shows the superseded candidate T-A structure (DEC-008 selected T-B): one tenant per controller, units inside it, a guardian linked to a student record per child, and a foundation that sees aggregates unless a grant says otherwise.

## 4. Capability register

Conventions. Sensitivity classes: `public`, `internal`, `personal`, `sensitive-in-effect` (data that is ordinary on its face but harms a person if exposed or wrong, such as grades or attendance), `special-category` (health, child-specific safeguarding or other categories of specific personal data). All data about students is data about children; section 5.1 treats that as an overlay on every row. Process owner for every row is `PENDING`: no school process owner has been identified. Legal mandate is `UNVERIFIED` wherever no primary source was read; the education ministry and religious-affairs ministry rules named below are described by kind only, with no regulation number given. Foundation status uses `BLK-ADM-nn` from the #2 analysis and `BLK-FND-01` from the Blueprint. Where a description here is wider than the Blueprint row (A03 adds staff records, A06 adds export, A01 adds education-level profiles), the addition is a CANDIDATE scope extension to be confirmed in discovery; the Blueprint wording is unchanged.

### 4.1 Group A — Institution, admission, student and guardian, curriculum

| ID | Description | Process owner (role) | Sensitivity | Legal mandate needed |
| --- | --- | --- | --- | --- |
| A01 | Institution: foundation, school, unit, education level profile (PAUD/TK/RA, SD/MI, SMP/MTs, SMA/MA/SMK/MAK, boarding) | School administrator and foundation administrator — PENDING | internal; personal for officeholder names | UNVERIFIED: school operating permit and national school identifier rules |
| A02 | Admission (PPDB): application, selection, acceptance | Admissions committee — PENDING | personal, special-category (child), sensitive-in-effect (ranking) | UNVERIFIED: national and regional admission rules (quota, zoning) |
| A03 | Master identity: student, guardian, staff records and their links | Academic officer — PENDING | personal, special-category (child) | UNVERIFIED: personal data protection law basis for children; counsel needed |
| A04 | Curriculum, class group (rombel), academic year, term and calendar | Curriculum coordinator — PENDING | internal | UNVERIFIED: national curriculum structure and academic calendar rules |
| A05 | Transfer in and out, grade promotion, alumni | Academic officer — PENDING | personal, sensitive-in-effect | UNVERIFIED: transfer and record-handover rules |
| A06 | Bulk import and export of master data | Academic officer — PENDING | personal, special-category (child) | UNVERIFIED: national data-system exchange mandate (section 5.4) |

| ID | AWBMS foundation dependency and status | External dependency | Key control (candidate) | Disposition | Earliest step now | Blockers |
| --- | --- | --- | --- | --- | --- | --- |
| A01 | `tenant_admin` (CAP-01) planned; unit hierarchy absent | none | INV-RDY-A-01, -02: explicit tenant and unit scope | candidate slice SLC-RDY-A-01 | 1–3 | BLK-RDY-A-01, -02; BLK-ADM-10 |
| A02 | `form_drafts` and `workflow` absent (BLK-FND-01); identity planned | optional online payment of fees is out of scope (group E) | Selection rules versioned and explainable; no automated final decision | deferred: needs admitted workflow and an admission mandate; trigger: SLC-RDY-A-02 reviewed and `BLK-RDY-A-08` resolved | 1 | BLK-RDY-A-08, -03; BLK-ADM-04 |
| A03 | `profile_identity` (CAP-02), `identity_access` (CAP-03) planned; no school attributes, no guardian link | none | One person, one master record per tenant; child data minimised; no national population identifier by default | candidate slice SLC-RDY-A-02 | 1–3 | BLK-RDY-A-03, -04; BLK-ADM-09, -16 |
| A04 | `tenant_admin` planned; no academic domain | none | Calendar and rombel versioned; a closed academic year is read-only except by correction | candidate slice SLC-RDY-A-01 | 1–3 | BLK-RDY-A-02, -05 |
| A05 | `identity_access`, `data_lifecycle` (wave 2); `workflow` absent | none | INV-RDY-A-04; promotion preserves history; transfer is consented | deferred: needs SLC-RDY-A-01, -02, -06 and the tenant decision; trigger: section 3 decided | 1 | BLK-RDY-A-01, -08 |
| A06 | `form_drafts` and `sync_storage` absent; `data_lifecycle` wave 2 | possible Dapodik or EMIS exchange: UNVERIFIED candidates | Staged import with preview, dry run, idempotency, no partial silent write, per-row diagnostics | deferred: trigger: SLC-RDY-A-02 reviewed; national exchange needs a mandate (`BLK-RDY-A-07`) | 1 | BLK-RDY-A-07, -03; BLK-ADM-04, -11 |

### 4.2 Group B — Academic and assessment

| ID | Description | Process owner (role) | Sensitivity | Legal mandate needed |
| --- | --- | --- | --- | --- |
| B01 | Timetable: lesson slots, teachers, rooms, rombel | Curriculum coordinator — PENDING | internal | UNVERIFIED: instructional hours rules |
| B02 | Attendance and teaching journal | Homeroom and subject teachers; school administrator — PENDING | sensitive-in-effect; special-category when a health reason is recorded | UNVERIFIED: attendance recording and retention rules |
| B03 | Grades: component scores, final grade, release to student and guardian | Subject teacher, homeroom teacher, curriculum coordinator — PENDING | sensitive-in-effect, personal | UNVERIFIED: assessment, grading-scale and record-keeping rules |
| B04 | Remedial and enrichment follow-up | Subject teacher — PENDING | sensitive-in-effect | UNVERIFIED |
| B05 | Report cards (rapor), graduation decision | Homeroom teacher, principal — PENDING | sensitive-in-effect, personal | UNVERIFIED: report card format, graduation and certificate rules |
| B06 | CBT: scheduled computer-based exams | School and subject teachers, exam committee — PENDING; detail by AWQS #16 | sensitive-in-effect; exam content confidential | UNVERIFIED: exam administration rules; AWQS holds the discovery |

| ID | AWBMS foundation dependency and status | External dependency | Key control (candidate) | Disposition | Earliest step now | Blockers |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | `workflow`, `reporting` absent; calendar from A04 | none | Conflict detection (teacher, room, rombel) with one overlapping lesson refused | deferred: scheduling-solver scope unknown; trigger: SLC-RDY-A-01 reviewed and a user need shown by research | 1 | BLK-RDY-A-02, -08 |
| B02 | `identity_access` planned; `reporting` absent; push absent | none | One attendance record per student, session and day; late edits by correction with reason; teacher scope limited to own rombel | candidate slice SLC-RDY-A-04 | 1–3 | BLK-RDY-A-06, -03, -13; BLK-ADM-04 |
| B03 | `workflow` and `reporting` absent; `audit` (CAP-05) planned | AWQS (B06/C03) as optional score source; interface undefined | INV-RDY-A-05…-08: finalised grades immutable, corrected only by a new version with approver and reason; release is an explicit audited act | candidate slice SLC-RDY-A-05 | 1–3 | BLK-RDY-A-05, -11; BLK-ADM-04 |
| B04 | Depends on B03; `workflow` absent | none | Follow-up never edits the original grade | deferred: trigger: SLC-RDY-A-05 reviewed and a process owner identified | 1 | BLK-RDY-A-08 |
| B05 | `reporting` absent; private media delivery absent | document rendering and delivery channel undecided | Report card assembled only from finalised grades; issued copies carry the version used | candidate slice SLC-RDY-A-06 | 1–3 | BLK-RDY-A-05, -15; BLK-ADM-04, -15 |
| B06 | Not a v1 capability; workload beyond AWBMS assumptions (VF-RDY-A-05) | AWQS backlog #14, #16–#21 | Owned and designed by AWQS; this map only fixes ownership, dependencies and disposition (section 6) | mapped to AWQS; deferred for slicing until AWQS Gate 9 and the capacity decision | 1–3 (AWQS) | BLK-RDY-A-11, -12; BLK-ADM-11 |

### 4.3 Group D — Guardian and communication

| ID | Description | Process owner (role) | Sensitivity | Legal mandate needed |
| --- | --- | --- | --- | --- |
| D01 | Guardian account with several children (one federated identity across schools, DEC-012), access verified and revocable per child | School administrator and academic officer — PENDING | personal, special-category (child) | UNVERIFIED: who counts as a guardian; custody and restriction orders; counsel needed |
| D02 | Permits and requests (leave, pick-up, documents) | Homeroom teacher, school administrator — PENDING | personal, sensitive-in-effect (pick-up authority is a safety control) | UNVERIFIED |
| D03 | Communications and complaints | School administrator; complaints officer — PENDING | personal; special-category when a complaint concerns harm to a child | UNVERIFIED: complaint handling and child-protection duties |

| ID | AWBMS foundation dependency and status | External dependency | Key control (candidate) | Disposition | Earliest step now | Blockers |
| --- | --- | --- | --- | --- | --- | --- |
| D01 | `identity_access` planned; guardian delegation absent (VF-RDY-A-03); native session model undefined | Lynx guardian persona (frontend, not verified as AWBMS client) | INV-RDY-A-09…-12: per-child relation, verified by a named staff member, revocable at once, no access by guessing a child identifier | candidate slice SLC-RDY-A-03 | 1–3 | BLK-RDY-A-04, -03, -10; BLK-ADM-08, -09, -12 |
| D02 | `workflow` absent; push and messaging absent | none | Pick-up authority changes need staff confirmation and are never silently approved | deferred: trigger: SLC-RDY-A-03 reviewed and an admitted workflow or a module-owned state machine is chosen | 1 | BLK-RDY-A-08, -09 |
| D03 | Email (CAP-08) planned; push and messaging absent | possible messaging providers: not evidenced | Complaints are access-restricted to a named handler; no broadcast to a minor's own channel without a rule | deferred: trigger: notification capability admitted and a safeguarding owner named | 1 | BLK-RDY-A-09, -03; BLK-ADM-05 |

## 5. Cross-cutting concerns and candidate controls

### 5.1 Children's data (XC-RDY-A-01)

Every row in section 4 holds data about children. AWBMS `PPRQ-20` requires a module descriptor to state this and requires a completed impact assessment before admission (VF-RDY-A-07), and the AWBMS privacy analysis is not yet reviewed. Candidate controls: collect only the attributes a slice needs; hold no national population identifier unless a mandate and a retention rule exist; show a student only to those whose role and rombel scope allow it; keep health reasons for absence out of free-text fields visible to all teachers; synthetic data only in all fixtures. Retention classes for academic records are UNVERIFIED and need legal input (`BLK-RDY-A-14`).

### 5.2 Grade integrity (XC-RDY-A-02)

Grades are sensitive in effect and have legal and educational consequences, so the Blueprint invariant "immutable finalized grades via correction" is refined into candidate invariants:

| ID | Candidate invariant | Parent |
| --- | --- | --- |
| INV-RDY-A-05 | A grade has the states draft, submitted, finalised and, after correction, superseded; a finalised grade row is never updated or deleted. Release to a student or guardian is recorded as a separate release record that names the finalised version, so release never modifies the grade row. | B03 |
| INV-RDY-A-06 | A correction creates a new version that references the superseded one, a reason and an approver who is not the author; both versions stay readable by authorised roles. | B03 |
| INV-RDY-A-07 | A grade is visible to a student or guardian only after an explicit release act, and a release records who, when and which version. | B03, D01 |
| INV-RDY-A-08 | A report card is assembled only from finalised grade versions and records the versions used; a later correction produces a new report card version and never rewrites an issued one. | B05 |

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Submitted: "teacher submits"
  Submitted --> Draft: "reviewer rejects with reason"
  Submitted --> Finalised: "approved by authorised role"
  Finalised --> Released: "explicit release act"
  Finalised --> Superseded: "correction creates new version"
  Released --> Superseded: "correction after release, guardian notified"
```
The diagram shows the candidate grade lifecycle: rejection returns to draft, finalisation is the point of immutability, and any later change is a correction that supersedes rather than edits. `Released` in the diagram is a release record, not a state of the grade row.

Whether the review step (Submitted to Finalised) is mandatory and who the approver is depends on school policy and any ministry rule (`BLK-RDY-A-05`). The state names are candidates and are not a data model.

### 5.3 Guardian multi-child access (XC-RDY-A-03)

| ID | Candidate invariant | Parent |
| --- | --- | --- |
| INV-RDY-A-09 | A guardian reads a child's data only through a relation record between that guardian and that child; having a guardian account grants nothing by itself. | D01 |
| INV-RDY-A-10 | A relation becomes active only after a named staff member verifies it against evidence kept outside the public repository; the verifier and the time are recorded. | D01 |
| INV-RDY-A-11 | Revoking one relation removes access to that child at once and leaves the guardian's other children unaffected; the revocation is audited. | D01 |
| INV-RDY-A-12 | A restriction recorded by the school (for example a pick-up or contact restriction) overrides a relation and is never visible to the restricted person. | D01, D02 |

Under the selected tenant option T-B (section 3.2, DEC-008) a guardian with children in two schools keeps one federated identity (DEC-012, ADR-0003), with one tenant-bound principal per school; the relation to each child stays per school and needs AWBMS `OQ-01`. The revocation latency target is `(set by owner; not yet set)`; AWBMS `PD-07` sets 5 seconds for sessions and credentials and does not cover relations.

### 5.4 National data systems — Dapodik and EMIS (XC-RDY-A-04)

The national education data application Dapodik and EMIS are named here only as **UNVERIFIED candidates** for A06 exchange; which ministry operates each and which institutions they cover are also UNVERIFIED. The mandate, the legal basis, the data format, the access method and whether any API exists are all unknown to this document (VF-RDY-A-10, `BLK-RDY-A-07`). Candidate stance: no integration slice before an owner records a mandate; AWBMS would remain the system of record, with exchange as an adapter that never makes the national system a second writer; file export of a reviewed roster is the least-risk fallback; no live credential is stored in the public repository.

### 5.5 CBT concurrency (XC-RDY-A-05)

The figure of 10,000 simultaneous students is a hypothesis, not a benchmark. It comes from a research note that calls every number an assumption (VF-RDY-A-06). The AWBMS PRD sizes 25 concurrent users per tenant at S1 for editors and administrators (VF-RDY-A-05), so a school exam load of the hypothesised size is roughly two orders of magnitude above the AWBMS design assumptions (400 times the S1 figure per tenant, 100 times the S2 figure), and it concerns students, not the editors and administrators the PRD sizes for. Nothing in this document sets a target. Candidate handling: AWQS #19 models the load as a hypothesis; a capacity profile and a deployment decision are owner decisions (`BLK-RDY-A-12`, `BLK-ADM-11`); a figure becomes a target only after a decision and a measured baseline. Options for the owner: (1) keep CBT out of any early slice and run practice tests only (recommended: lowest risk, matches the AWQS split of practice from summative); (2) admit a small summative pilot with a stated maximum cohort; (3) pursue a school-edge deployment through an AWBMS exception ADR (highest cost, not accepted today).

### 5.6 Other concerns

| ID | Concern | Position in this map |
| --- | --- | --- |
| XC-RDY-A-06 | Money | Fees, scholarships and payments are group E and out of scope; A02 admission fees are not specified here. |
| XC-RDY-A-07 | Health | Absence reasons, sick notes and special-needs accommodations are special-category; B02 stores a coded reason class only, to be confirmed in discovery. |
| XC-RDY-A-08 | Religious services | Out of scope for A/B/D; religious subjects are ordinary curriculum entries in A04. |
| XC-RDY-A-09 | AI | No AI feature in any A/B/D slice; AI-assisted items belong to AWQS #20 and the deferred AWBMS capability (`BLK-ADM-18`). |
| XC-RDY-A-10 | Accessibility and low bandwidth | Every UXT includes keyboard and screen-reader paths and a low-bandwidth profile; PAUD and early grades may use non-numeric assessment, so grading scales are configuration, never hard-coded. |
| XC-RDY-A-11 | Offline | Online-first profile; paper fallback for attendance during an outage is an SOP question, not a second writer (`BLK-ADM-11`). |

## 6. B06 CBT — ownership, dependencies and disposition (mapping only)

| Item | Mapping |
| --- | --- |
| Detailed work | AWQS standard (#14, PR #15 merged at e1d05d4) and backlog: #16 discovery and UX, #17 schema and scoring, #18 format adapters, #19 CBT security and continuity, #20 psychometrics and AI, #21 independent Gate 9 handoff. This document does not repeat their content and does not wait for their Gate 9. |
| Capability ownership | B06 is owned by AWQS in AWSS; C03 question bank by #9. The system of record for attempts, scores and exam forms would be an AWBMS module after admission, not AWSS and not a frontend. |
| Dependencies from A/B/D | Participants and rombel from A03 and A04; guardian visibility from D01; grade release from B03 (below). |
| Disposition | Deferred for slicing here; not in the first academic slices. Owner decision DEC-009 (2026-12-10): the first AWQS slice is the question bank and formative practice only; summative CBT follows a workload profile and AWBMS Gate 9 (section 5.5). |
| Earliest step | Lifecycle steps 1–3 are AWQS discovery work (#16, #19). |

### B03 and AWQS grade-release interface (CANDIDATE, for coordination)

| ID | Candidate rule | Parent |
| --- | --- | --- |
| INV-RDY-A-13 | AWQS supplies a score proposal per participant with provenance (exam form version, scoring rule version, attempt receipt); it never writes a grade record. | B03, B06 |
| INV-RDY-A-14 | B03 owns the grade, its finalisation and its release; accepting a proposal is an audited teacher act, not automatic. | B03 |
| INV-RDY-A-15 | A regrade in AWQS produces a new proposal (with old and new result, reason and audit trail, as the AWQS standard requires, including notification and appeal) and enters B03 through the correction path of INV-RDY-A-06; it never edits a finalised grade. | B03, B06 |
| INV-RDY-A-16 | Exam content and answer keys never travel with the proposal; the interface carries scores and identifiers only. | B03, B06 |

VF-RDY-A-09 shows AWQS defines no interface yet. This is a coordination request to the AWQS authors, recorded as `BLK-RDY-A-11`; this document does not edit AWQS.

## 7. Proposed vertical slices, order and discovery issues

### 7.1 Slices (CANDIDATE; each has its own Gate 9, all PENDING; no implementation issue before that gate)

| ID | Slice | Capabilities | Value | Risk | Depends on | Lifecycle step now |
| --- | --- | --- | --- | --- | --- | --- |
| SLC-RDY-A-01 | School structure: units, academic year, term, calendar, rombel | A01, A04 | Foundation for every other slice; low personal-data content | Low data risk; tenant model risk (high) | Tenant decision (resolved by DEC-008; consequences in `BLK-RDY-A-01`) | 1–3 |
| SLC-RDY-A-02 | Master identity and roster: student, guardian and staff records, enrolment in rombel | A03 | Single source of people; unblocks all academic flows | High: children's data | SLC-RDY-A-01; impact assessment | 1–3 |
| SLC-RDY-A-03 | Guardian access: per-child relation, verification, revocation | D01 | Parent visibility; first persona beyond staff | High: safety and custody questions | SLC-RDY-A-02; native session decision | 1–3 |
| SLC-RDY-A-04 | Attendance and journal | B02 | Daily, high-frequency use; good for early UX evidence | Medium: sensitive-in-effect, low-bandwidth use | SLC-RDY-A-01, -02 | 1–3 |
| SLC-RDY-A-05 | Grades with finalisation, correction and release; AWQS score-proposal interface | B03 | Core academic record; defines integrity pattern | High: legal weight; AWQS coordination | SLC-RDY-A-02; AWQS interface | 1–3 |
| SLC-RDY-A-06 | Report cards and graduation decision | B05 | Visible output for guardians | High: format rules, private document delivery | SLC-RDY-A-05, -03 | 1–3 |
| SLC-RDY-A-07 | Import and national data exchange | A06 | Faster onboarding | Medium to high: mandate, data quality | SLC-RDY-A-02; mandate | 1 (deferred) |
| SLC-RDY-A-08 | Admission, transfer, promotion, alumni | A02, A05 | Lifecycle completeness | High: selection fairness, cross-tenant transfer | SLC-RDY-A-01, -02, -06; workflow | 1 (deferred) |
| SLC-RDY-A-09 | Timetable and remedial follow-up | B01, B04 | Efficiency | Medium; need not shown | SLC-RDY-A-01, -05 | 1 (deferred) |
| SLC-RDY-A-10 | Requests, permits, communications and complaints | D02, D03 | Parent communication | High: safeguarding; channels absent | SLC-RDY-A-03; notification capability | 1 (deferred) |
| (AWQS track) | CBT | B06 | See section 6 | See section 6 | AWQS backlog | AWQS |

Order and rationale: 01 then 02 then 03 and 04 in parallel, then 05, then 06. Structure and identity come first because every other slice references them; guardian access and attendance follow because both need only identity and rombel; grades come after the identity pattern is reviewed because they carry the strictest integrity rule; report cards depend on grades and on guardian access. The deferred slices wait on a named trigger in section 4. The pilot I02 (library circulation) is a separate track and does not open any slice here.

```mermaid
flowchart LR
  S1["01 Structure"] --> S2["02 Identity"]
  S2 --> S3["03 Guardian access"]
  S1 --> S4["04 Attendance"]
  S2 --> S4
  S2 --> S5["05 Grades"]
  S5 --> S6["06 Report cards"]
  S3 --> S6
  S5 -. "score proposal" .- Q["AWQS track B06"]
```
The diagram shows the proposed slice dependencies, with the AWQS track joined to grades only through the score-proposal interface.

### 7.2 Draft discovery issues (text only; the orchestrator decides whether to file)

| ID | Draft title | Scope in one line | Depends on |
| --- | --- | --- | --- |
| DSC-RDY-A-01 | docs: tenant and foundation delegation model for multi-unit schools | Tenant model decided: DEC-008; identity: DEC-012. Remaining: counsel on controller boundary, AWBMS maintainers, foundation aggregates with consent and audit. | #2, upstream admission issue |
| DSC-RDY-A-02 | docs: PRD, SOP and BPMN for school structure and calendar (A01, A04) | Process owners, rombel and calendar flows, configuration per education level. | DSC-RDY-A-01 |
| DSC-RDY-A-03 | docs: PRD, SOP, threat and privacy analysis for master identity (A03) | Student, guardian, staff data minimisation, children's data basis, retention classes. | DSC-RDY-A-01 |
| DSC-RDY-A-04 | docs: guardian relation verification SOP, threat model and UXT plan (D01) | Verification evidence, revocation, restrictions, custody questions, accessible UX. | DSC-RDY-A-03 |
| DSC-RDY-A-05 | docs: attendance and journal PRD, SOP, UXT plan including low bandwidth (B02) | Daily flows, corrections, outage fallback, health-reason handling. | DSC-RDY-A-02, -03 |
| DSC-RDY-A-06 | docs: grade lifecycle, correction and release specification (B03) | States, approver rules, release, audit, grading scales per level. | DSC-RDY-A-03 |
| DSC-RDY-A-07 | docs: B03 and AWQS score-proposal interface | Joint contract candidate with #17 and #19 authors; provenance and regrade path. | DSC-RDY-A-06; #17, #19 |
| DSC-RDY-A-08 | docs: report card and graduation process and document delivery (B05) | Format rules, issuance, versioning, private delivery. | DSC-RDY-A-06 |
| DSC-RDY-A-09 | docs: national data systems mandate and format discovery (A06) | Confirm mandate, format and access for Dapodik and EMIS or record non-applicability. | DSC-RDY-A-03 |
| DSC-RDY-A-10 | docs: academic record retention and legal basis | Retention classes and legal basis for A/B/D data; counsel review. | DSC-RDY-A-03 |
| DSC-RDY-A-11 | docs: PRD for admission, transfer and promotion (A02, A05) | Deferred; opens when its trigger in section 4 is met. | DSC-RDY-A-01, -03 |
| DSC-RDY-A-12 | docs: independent Gate 9 review per slice (one per SLC) | Evidence register and Go or No-Go per slice, written after artefacts exist. | slice artefacts; AWBMS platform Gate 9 status |

## 8. Disposition summary

| Disposition | Capabilities |
| --- | --- |
| candidate slice | A01, A03, A04, B02, B03, B05, D01 |
| deferred (reason and trigger in section 4) | A02, A05, A06, B01, B04, D02, D03 |
| mapped to another track | B06 (AWQS) |
| out of scope | none in A/B/D; fees and payments are group E |

Legacy AWCMS capability mapping only: `workflow`, `reporting`, `form_drafts` and `sync_storage` are v1 "Won't have" and remain in AWCMS (`BLK-FND-01`); no slice in this document relies on an AWCMS runtime. Slices SLC-RDY-A-01 to -06 are written to avoid a generic workflow and reporting dependency by using module-owned state machines and authorised views; whether AWBMS maintainers accept that is open (`BLK-RDY-A-08`).

## 9. Blocker register

| ID | Description | Evidence | Owner (role) | What unblocks it | Affected |
| --- | --- | --- | --- | --- | --- |
| BLK-RDY-A-01 | Tenant versus foundation delegation model undecided; controller boundary per foundation unconfirmed | VF-RDY-A-01, -02, -03; BLK-ADM-10 | Repository owner; AWBMS maintainers; counsel | RESOLVED by DEC-008 (T-B, 2026-12-10). Remaining: guardian identity per DEC-012 (one federated identity, AWBMS `OQ-01` pending); foundation oversight only via school-exported aggregates, needing a consent and audit design; controller boundary still to confirm with counsel | SLC-01…10, #8, #9 |
| BLK-RDY-A-02 | No school process owner named for A, B or D; the role table of section 3.4 is unvalidated | No named owner in any source read | School process owner (PENDING) | Named owners and a first interview round | All slices |
| BLK-RDY-A-03 | Children's-data impact assessment and legal basis not done; AWBMS privacy analysis not yet reviewed | VF-RDY-A-07; BLK-ADM-16 | AWBMS maintainers; privacy reviewer; counsel | Reviewed AWBMS analysis plus school delta | A03, B02, B03, D01 |
| BLK-RDY-A-04 | Guardian definition and relation verification rules (custody, restrictions) unknown; no guardian link in AWBMS | VF-RDY-A-03; BLK-ADM-09 | School process owner; counsel; AWBMS maintainers | SOP validated by owner; identity extension admitted | D01, D02, B03 release |
| BLK-RDY-A-05 | Grading, finalisation, report card and graduation rules not verified; no ministry source read | All mandate cells UNVERIFIED | Curriculum coordinator; legal reviewer | Cited primary sources or owner policy | A04, B03, B05 |
| BLK-RDY-A-06 | Attendance recording and retention rules not verified | Mandate cell UNVERIFIED | School process owner; legal reviewer | Cited sources or owner policy | B02 |
| BLK-RDY-A-07 | Dapodik and EMIS mandate, format and access unverified; fetch gave no usable evidence | VF-RDY-A-10 | School process owner; counsel | Official documentation read and cited, or non-applicability recorded | A06 |
| BLK-RDY-A-08 | `workflow`, `reporting` and `form_drafts` absent from AWBMS v1 | VF-RDY-A-08; BLK-ADM-04 | AWBMS maintainers; repository owner | Admission, or maintainer acceptance of module-owned state machines | A02, A05, B01, B04, D02 |
| BLK-RDY-A-09 | Notification beyond email absent | BLK-ADM-05 | AWBMS maintainers | Admitted notification capability | D02, D03, release notices |
| BLK-RDY-A-10 | Native-client session model and school staff admin surface undecided | BLK-ADM-08, -13 | AWBMS maintainers; frontend maintainers; repository owner | AWBMS and frontend decisions | D01 and all personas |
| BLK-RDY-A-11 | B03 and AWQS grade-release interface not defined | VF-RDY-A-09 | AWQS authors (#17, #19); this map's reviewers | Jointly reviewed candidate (DSC-RDY-A-07) | B03, B06 |
| BLK-RDY-A-12 | CBT capacity profile and deployment topology undecided; 10,000 is a hypothesis | VF-RDY-A-05, -06; BLK-ADM-11 | Repository owner; AWBMS maintainers | Scope settled by DEC-009 (practice first); summative needs a workload profile and measured baseline | B06 |
| BLK-RDY-A-13 | No usability research with real teachers, administrators or guardians; every UXT is NOT_RUN | DEC-003 (candidate mode) | School process owner; research participants | Real sessions, anonymised evidence | All slices |
| BLK-RDY-A-14 | Retention classes for academic records not set | BLK-ADM-16 | Counsel; school process owner | Recorded retention schedule (DSC-RDY-A-10) | A03, B02, B03, B05 |
| BLK-RDY-A-15 | Report card rendering and private document delivery absent from AWBMS contract | BLK-ADM-15 | AWBMS maintainers | Admitted private-media capability | B05, D01 |

## 10. Acceptance criteria of issue #8

| ID | Clause | Status | How satisfied, with evidence, or why open |
| --- | --- | --- | --- |
| ACC-RDY-A-01 | Given multi-unit, then tenant and foundation delegation is explicit | Satisfied as a candidate analysis | Section 3 gives options T-A to T-C, delegation rules INV-RDY-A-01…-04 and an actor table; the owner selected T-B on 2026-12-10 (DEC-008; `BLK-RDY-A-01` resolved with remaining consequences). |
| ACC-RDY-A-02 | Given grades and CBT, then integrity and audit are stated and load targets are only hypotheses | Satisfied as a candidate analysis | Section 5.2 (INV-RDY-A-05…-08), section 5.5 and section 6 (INV-RDY-A-13…-16); no target is set (VF-RDY-A-05, -06). |
| ACC-RDY-A-03 | No implementation issue before each slice's Gate 9 | Satisfied | Section 7.1 header; section 7.2 lists discovery issues only. Every slice Gate 9 is PENDING. |
| ACC-RDY-A-04 | Scope A01–A06, B01–B06, D01–D03 mapped | Satisfied | Section 4, all 15 capabilities with owner, sensitivity, mandate, dependencies, control, disposition, step, blockers. |
| ACC-RDY-A-05 | Group into vertical slices; master identity, rombel, attendance, grade release, guardian access, CBT concurrency, AWBMS linkage | Satisfied | Section 7.1 (slices), 4.1–4.3 (AWBMS dependencies), 5.5 (CBT). |
| ACC-RDY-A-06 | AWCMS legacy capability mapping only | Satisfied | Section 8 and the dependency columns cite `BLK-FND-01`; no AWCMS runtime is assumed. |
| ACC-RDY-A-07 | Split specification issues per slice before Gate 9 | Satisfied as draft text | Section 7.2; filing is the orchestrator's decision. |
| ACC-RDY-A-08 | Architecture addition: AWBMS sole backend, approved frontend only, no dual write, missing prerequisites explicit | Satisfied | Section 1 relations, section 5.4 (no second writer), blockers in section 9. |
| ACC-RDY-A-09 | AWQS coordination: map B06 ownership, dependencies, disposition; coordinate B03 interface; no duplicated AWQS work | Satisfied; coordination open | Section 6; AWQS authors have not yet responded (`BLK-RDY-A-11`). |
| ACC-RDY-A-10 | Sources and versions recorded | Satisfied | Evidence baseline and section 2 with pins and dates. |
| ACC-RDY-A-11 | Checks applicable pass | See report | Documentation checker run recorded in the executor report, not claimed here. |
| ACC-RDY-A-12 | Review by process owner and security | PENDING | No process owner named (`BLK-RDY-A-02`); independent agent review follows under OD-01; no security reviewer has signed anything. |
| ACC-RDY-A-13 | No claim of test result or approval; no private data | Satisfied | Synthetic examples only; all test and usability statuses NOT_RUN or PENDING. |
| ACC-RDY-A-14 | Dependency #2 completed or blocker validly dispositioned | Open | [DEC-006](../DECISIONS.md) and [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md) are recorded through the #2 PR (merge order assumed); the AWBMS admission itself is PENDING (`BLK-ADM-02`). |

## 11. What this document does not claim

- It does not claim that any slice, capability or option is approved, decided, ready, tested, validated or compliant with any law or standard.
- It does not claim that Gate 9 or Gate 15 has passed for anything; every slice Gate 9 is PENDING and no implementation issue is authorised.
- It cites no regulation, article or decree number; every legal mandate is UNVERIFIED and needs counsel or a named primary source.
- It does not claim that Dapodik or EMIS may or can be integrated, or that either offers an interface; they are unverified candidates.
- It does not claim a capacity target; 10,000 concurrent CBT users is a hypothesis from a research note, not a benchmark, and the AWBMS PRD capacity figures are themselves assumptions.
- It does not claim that real teachers, administrators, guardians or students were consulted; user testing is NOT_RUN and process owners are unnamed.
- It does not itself decide the tenant model (the owner selected T-B in DEC-008), the AWBMS admission, the licence, or the owner of staff admin screens.
- It does not contain or imply any change to AWQS, to the Master Blueprint or to any AWBMS document.

## Changelog
- v0.2.1 (2026-12-10): record owner decisions DEC-008…DEC-012; stale wording aligned (FD-09).
- v0.2.0 (2026-12-10): independent review fixes F8-01…F8-08 (capacity ratio wording, even-handed T-A/T-B/T-C assessment, grade release as a separate record, Dapodik and EMIS attributions marked UNVERIFIED, Blueprint-extension note, AWQS regrade wording, BLK-ADM-12 on D01, DEC-006 and ADR-0002 linked).
- v0.1.0 (2026-12-10): initial readiness map for issue #8, changeset RDY-A. Capability register for A01–A06, B01–B06, D01–D03; tenant and foundation delegation options; candidate invariants INV-RDY-A-01…16; slices SLC-RDY-A-01…10; draft discovery issues DSC-RDY-A-01…12; blockers BLK-RDY-A-01…15.
