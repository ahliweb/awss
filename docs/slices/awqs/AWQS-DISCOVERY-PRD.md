# AWQS Discovery PRD, SOP and Process Models (B06 CBT / C03 Question Bank)

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, independent-review findings applied, re-review pending | Issue #16 | Lifecycle step(s): 2
Document Changeset: QB-02
Evidence baseline: AWSS `main` at `e1d05d4` (foundation v0.3.0 merged in PR #13; AWQS v0.2.0 merged in PR #15; AWQS v0.2.1 corrections travel in the same pull request as this document); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` read from the object database on 2026-12-09; external pages fetched on 2026-12-09 and re-checked by independent review on 2026-12-10 (see section 16).

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is the discovery-level product requirements document (PRD) for two capabilities of the AWSS capability catalogue: B06 (computer-based test, "CBT") and C03 (question bank and practice). It also holds the standard operating procedures (SOP) and the process models (diagrams in the spirit of BPMN, Business Process Model and Notation) that describe the human processes around them. It is the evidence for lifecycle step 2 of issue #16, a basis for usability testing (UXT), and an input to the cross-specification review at lifecycle Gate 9 (the Definition of Ready, not verification gate VG-09). Everything here is a CANDIDATE written from desk research. No process owner, teacher, reviewer, participant or guardian has been interviewed or has confirmed anything.

**Scope.** B03 (grades and report cards) is the downstream capability that receives released results. Process owners and decision rights; personas; assessment purposes and how each changes requirements; curriculum mapping; an item-writing checklist mapped to AWQS section 3; the approval workflow with separation of duties, rejection, correction, appeal and regrade; accessibility accommodations; atomic requirements `REQ-QB-DSC-001`…; four SOPs and four process models; outcome metrics; and the legal-applicability position.

**Non-goals.** Product code, database migrations, API contracts, deployment, real exam content, personal data, and any change to an architecture decision record. The data model, scoring invariants and API belong to issue #17 and issue #19; format grammars belong to issue #18; psychometrics and AI governance belong to issue #20. This document does not choose a UI host (`BLK-QB-011`) and does not place B06/C03 inside AWBMS.

**Relationships.**

| Document | Relationship |
|---|---|
| [AWQS question bank standard](../../AWQS-QUESTION-BANK-STANDARD.md) (issue #14, merged PR #15) | Upstream candidate standard (v0.2.1). This PRD refines its `REQ-QB-AIK/ACA/DATA/SEC/CBT` groups with discovery-level requirements. AWQS section numbers cited here are those of v0.2.x and may move. |
| [AWQS UX prototype and usability-test plan](AWQS-UX-PROTOTYPE-UXT-PLAN.md) (Changeset QB-02a) | Downstream. Screens `UI-QB-…` and tasks `UXT-QB-…` trace to the requirements below. |
| [Master blueprint](../../MASTER-BLUEPRINT.md), [ADR-0001](../../ADR-0001-RUST-BACKEND.md) | Foundation (merged in PR #13, v0.3.0, documents still DRAFT), read-only. AWBMS is the sole target system of record; AWCMS-family frontends only consume it. |
| Issues #17, #18, #19, #20, #21 | Downstream consumers of the requirement and process identifiers defined here. |

**Placement in AWBMS is a candidate, not an admission.** The owner decision of 2026-12-10, recorded as DEC-006 in [DECISIONS.md](../../DECISIONS.md), classifies school domain modules, including B06/C03, as candidate internal AWBMS modules admitted only after AWBMS v1 Gate 9. This document admits nothing: `BLK-QB-001` tracks the admission itself (issue #2) and the CBT workload profile. Two facts at AWBMS `63c018a` bear on it: the AWBMS PRD sizes capacity for editors and administrators only (25 concurrent authenticated users per tenant at scale S1 and 100 at S2, PRD section 8), and a non-binding AWBMS research note dated 2026-11-28 states that CBT "is not admitted into AWBMS v1 by this note" and proposes a separate workload profile. Both are `VERIFIED` readings of those files; neither is a decision about B06/C03.

Owner decision DEC-009 (2026-12-10, [DECISIONS.md](../../DECISIONS.md)): the first slice is the question bank and formative practice only; summative and high-stakes CBT come later, after a workload profile and AWBMS Gate 9. Summative requirements in this document stay as candidates for that later slice.

Identifiers `SRC-QB-nn` (sources) and `OQ-QB-nn` (open questions) are local to this slice. They are not entries of the foundation `REF-nn`, `CON-nn` or `DEC-nnn` registers, and an `OQ-QB` item is an open question for a school role, not a recorded decision.

## 2. Scope and legal applicability

This section separates what was read in a primary source from what still needs a legal reviewer. It is not a legal opinion and no compliance is claimed. "BPK" below means the legal documentation network (JDIH) of the Indonesian Audit Board (Badan Pemeriksa Keuangan), which publishes regulation metadata and copies of the text.

| Topic | Position | Status |
|---|---|---|
| Assessment forms in regulation | Permendikbudristek 21/2022 (assessment standard for early childhood, basic and secondary education) distinguishes formative and summative assessment. Article 9 applies formative assessment at all three levels and summative assessment only at basic and secondary levels. | `VERIFIED` (full text read, SRC-QB-01) |
| PAUD (early childhood education) | Early-childhood reports include growth and development information (Article 8(4)); summative assessment is not prescribed for early childhood (Article 9(2)–(3)). "PAUD is non-CBT" is a scope item of issue #16, not a regulation; AWQS section 3 says only "not forced into CBT". | `VERIFIED` (text); scope item `CANDIDATE` |
| Regulation does not mandate CBT or an item format | The text of Permendikbudristek 21/2022 contains no requirement for computer-based testing, Aiken or any item format. | `VERIFIED` (full text read) |
| Local mechanisms for promotion and graduation | Articles 11–12 delegate guidelines to the head of the main unit for curriculum and assessment. Those guidelines were not read. | `PENDING` (legal reviewer) |
| Content standard | Permendikdasmen 12/2025 (standard of content) is in force from 2025-07-15 and replaced Permendikbudristek 8/2024 (BPK metadata). Its text contains no occurrence of "capaian pembelajaran" or "tujuan pembelajaran", so it is not the source for CP/TP terminology (section 6). | `VERIFIED` (metadata and text search) |
| Personal data protection | UU 27/2022 is in force (BPK metadata). The BPK page records Constitutional Court decision 151/PUU-XXII/2024 on Article 53(1)(b). Controller status of a school or foundation, lawful basis, children's data, guardian consent and retention were not analysed. | `PENDING` (legal reviewer and privacy officer) |
| National education standards | PP 57/2021 and PP 4/2022 are in force (BPK metadata). Clause-level obligations for the assessment standard were not mapped beyond Permendikbudristek 21/2022. | `PENDING` |
| Madrasah, pondok and other profiles | Rules from the religious-affairs ministry or pesantren-specific rules were not read. AWQS section 3 requires profiles to be versioned separately. | `UNVERIFIED` / `PENDING` |
| Child protection and digital services | The foundation register lists PP 17/2025 and Permenkomdigi 9/2026 as candidates. They were not re-verified for this document. | `UNVERIFIED` here; see foundation register |
| Copyright and licensing of item content | Applicable copyright rules and licence terms for teacher-written and third-party items were not identified. The national written-test guide (AWQS R9) is CC BY-NC 4.0 (Creative Commons Attribution-NonCommercial) per its repository page (`VERIFIED`, SRC-QB-05); it is paraphrased, never copied. | `PENDING` (legal reviewer) |
| Appeal rights and result disclosure | No regulation granting a learner or guardian a right of appeal against an assessment result, or setting disclosure rules, was identified. The appeal process below is a process proposal. | `PENDING` |

Pending items are tracked as `BLK-QB-004` and `BLK-QB-012`. Until they are resolved the specification freeze is held, as issue #16 requires.

## 3. Process owners and decision rights

All owners are identified by role only. No named person has accepted a role or confirmed a decision, so every status is `PENDING`.

| Area | Candidate owner role | Decision needed | Status |
|---|---|---|---|
| Assessment policy of a school unit | Kepala sekolah / head of unit | Which purposes are used, grading policy, appeal policy | `PENDING` |
| Curriculum version, blueprint policy, approval of summative exams | Wakil kepala sekolah bidang kurikulum (deputy head, curriculum) | Curriculum references, blueprint rules, approver structure | `PENDING` |
| Subject content and item quality | Guru mata pelajaran / ketua MGMP (subject teacher forum lead) | Checklist ownership, reviewer pool per subject | `PENDING` |
| Exam administration | Panitia ujian / exam committee and exam administrator | Schedules, rooms, devices, accommodation logistics | `PENDING` |
| Proctoring rules | Exam committee with the head of unit | Allowed monitoring, incident handling | `PENDING` |
| Accommodation eligibility | Inclusion or counselling coordinator with the head of unit | Who may request, who approves, what evidence is kept | `PENDING` |
| Grade release interface (B03) | B03 process owner (grades and report cards) | Release timing, correction of finalised grades | `PENDING` |
| Privacy, retention and guardian notice | Privacy officer of the school or foundation | Lawful basis, retention classes, notices | `PENDING` |
| Multi-school delegation | Yayasan / foundation administrator | Which policies are set at foundation level | `PENDING` |
| Platform administration of the tenant | Tenant administrator (AWBMS persona P-04) | Role grants, module enablement | `PENDING` (depends on `BLK-QB-001`) |
| Content rights | Rights owner designated by the head of unit | Source and licence rules for items and media | `PENDING` |

```mermaid
flowchart LR
  H["Head of unit"] --> W["Deputy head, curriculum"]
  H --> E["Exam committee"]
  H --> P["Privacy officer"]
  W --> T["Subject teachers"]
  E --> X["Proctors"]
  T --> R["Reviewers"]
  W --> B3["B03 grade process owner"]
  F["Foundation"] -.->|"delegates policy"| H
```

The diagram shows candidate reporting and decision lines between the owner roles; it is a hypothesis for validation, not an organisation chart of any school.

## 4. Personas (CANDIDATE)

Evidence status for every persona: none. These are hypotheses from the issue text, AWQS and general practice, to be replaced by interview evidence. They are not the AWBMS personas `P-01`…`P-08`.

| ID | Persona (Indonesian / English) | Job to be done (hypothesis) | Context and constraints (hypothesis) |
|---|---|---|---|
| `PER-QB-01` | Guru penulis soal / item-writing teacher | Produce correct, aligned items quickly, reuse a colleague's items, import existing files | Little time; items often live in word-processor files; mixed device quality at home |
| `PER-QB-02` | Reviewer atau validator / reviewer | Judge material, construction and language fast; send back with clear reasons | Does this beside teaching; must not review own items |
| `PER-QB-03` | Kepala sekolah atau wakasek kurikulum / approver | Assure that an exam form matches the blueprint and policy before it opens | Needs a short, trustworthy summary; accountable for the result |
| `PER-QB-04` | Proktor atau pengawas / proctor | Know who has started, who is stuck or disconnected; handle incidents fairly | In a room with many learners; little time to read dashboards |
| `PER-QB-05` | Peserta didik / participant (learner) | Answer, know the answer was saved, know the time left, finish without fear of losing work | Age range wide; shared or low-end devices; unstable network; some use assistive technology |
| `PER-QB-06` | Wali / guardian | See an authorised result and know how to ask about it | Reads on a phone; limited time; needs plain language |
| `PER-QB-07` | Admin ujian / exam administrator | Set up forms, schedules, accommodations and release results | Peak workload before and after exams |
| `PER-QB-08` | Penilai / scorer | Score constructed responses against the pinned rubric without seeing who the participant is, if policy says so | Marks many responses in a short window; must not score responses of their own appeal cases |

Inclusion note: accessibility needs are a property of people in any persona above, not a separate persona. The accommodation model is in section 9. The AWQS auditor role is `DEFERRED` (no discovery requirement yet; trigger: the role matrix of issue #17).

## 5. Assessment purposes and how they change requirements

"Formative" and "summative" are the regulatory terms of Permendikbudristek 21/2022 Article 9 (`VERIFIED`). "Practice" and "high-stakes" are AWQS labels (AWQS section 3), not regulatory categories, and the definition of high-stakes is `(set by owner; not yet set)`. Every cell below is a `CANDIDATE`.

| Dimension | Formative | Practice (C03) | Summative | High-stakes |
|---|---|---|---|---|
| Typical use | Monitor and improve learning (Article 9(4)) | Self-directed rehearsal from the public practice bank | Basis for promotion or graduation (Article 9(7)) | Consequential selection or certification, as defined by the owner |
| Count towards a grade in B03 | Only if the teacher's policy says so | Never | Yes, only after authorised release | Yes, only after authorised release |
| Item source | Approved bank items or teacher-only drafts | Public practice content, separate from confidential pools | Approved items from the confidential exam pool | Approved items, tighter exposure control |
| Review before use | Reviewer optional (owner decision) | Reviewer recommended before publishing | Independent reviewer required | Independent reviewer and separate approver required |
| Answer feedback to the participant | May be immediate | Immediate allowed | After release only | After release only, per policy |
| Attempts | Many | Unlimited by default | Policy-bound, normally one | One, with documented exceptions |
| Proctoring | None | None | Minimal monitoring (`REQ-QB-DSC-024`, `051`) | Proportionate, privacy-reviewed |
| Accommodations | Recorded | Self-service display settings only | Recorded and approved before start | Recorded and approved before start |
| Item exposure and analytics | Low concern | Item statistics are informational | Exposure limits, post-use analysis (issue #20) | Strict exposure limits |
| Retention class | Short (set by owner) | Short, no personal results kept beyond learner view (set by owner) | Per school records policy (set by owner) | Per owner policy |

**Separation of practice from summative.** Practice content and results live in a separate scope from confidential exam pools (`REQ-QB-DSC-042`). A practice attempt never produces a B03 grade input (`REQ-QB-DSC-002`). Reusing a practice item in a summative form requires a new reviewed version through the normal lifecycle.

**PAUD is non-CBT (candidate scope item).** For early childhood education, B06 CBT delivery is out of scope (`REQ-QB-DSC-003`). Early-childhood reports include information on growth and development (Permendikbudristek 21/2022 Article 8(4), `VERIFIED`), and the regulation prescribes formative but not summative assessment at that level (Article 9(2)–(3), `VERIFIED`). That early-childhood assessment is observation and performance based is an AWQS assumption (AWQS section 3) that the regulation text does not state (`UNVERIFIED`). Digital capture of observation notes, if ever wanted, is `DEFERRED` to a separate slice: reason, it is a different process and data model; trigger, an owner request with a named process owner.

## 6. Curriculum mapping

The programme must not hard-code a curriculum (foundation blueprint). Each school configures one or more versioned curriculum profiles. Items and blueprint cells then reference elements of the configured profile.

| Term | Use in this document | Source and status |
|---|---|---|
| Capaian Pembelajaran (CP, learning outcomes) | National outcomes per subject. Teachers translate them into classroom practice and planning. | `VERIFIED`: national curriculum site pages "Panduan Mata Pelajaran" and "Pengembangan Kurikulum", read 2026-12-09 (SRC-QB-03) |
| Tujuan pembelajaran (TP, learning objectives; the site also says "tujuan belajar") | Objectives a teacher derives from CP in the planning document; assessment objectives must align with them. | Term `VERIFIED` in Permendikbudristek 21/2022 Articles 4 and 9 and on the curriculum site; the abbreviation "TP" as an official abbreviation is `UNVERIFIED` |
| Alur tujuan pembelajaran (ATP, objective flow) | Possible ordering of TP across a phase. | `UNVERIFIED`: the term was not found in the pages read |
| Fase (phase) | Possible grouping of grades for CP. AWQS section 3 uses "grade/phase". | `UNVERIFIED`: not found in the pages read |
| Kompetensi dasar (KD, basic competence) | Term of an older curriculum, used by the 2019 written-test guide. | `VERIFIED` in the guide text (SRC-QB-05); older curriculum, so the guide's indicator derivation must be adapted |
| Curriculum regulation currently in force | The curriculum site banner announces Permendikdasmen 13/2025 on curriculum adjustment. Its text was not read. | Banner `VERIFIED` on the site root page (see SRC-QB-03); content `PENDING` |

**Candidate mapping rule.** An item version carries one or more references of the form `curriculum_profile_id` + `element_id`, where the profile and its element types (CP, TP, or another type for non-Merdeka profiles) are school configuration, not hard-coded. Approval requires at least one reference or an explicit reason code such as `non_curricular_practice` (`REQ-QB-DSC-004`). The literal identifiers `DEMO-CP-01` in AWQS examples are synthetic.

**Candidate blueprint (kisi-kisi) example, synthetic.** SD Contoh Satu, Matematika, ten items, one point each.

| Cell | Curriculum reference (synthetic) | Cognitive level | Items | Marks |
|---|---|---|---|---|
| 1 | DEMO-CP-01 / DEMO-TP-01 | C1 remember | 3 | 3 |
| 2 | DEMO-CP-01 / DEMO-TP-02 | C2 understand | 3 | 3 |
| 3 | DEMO-CP-02 / DEMO-TP-03 | C3 apply | 4 | 4 |

Cognitive levels follow Anderson and Krathwohl (2001) as cited in AWQS section 3 and the 2019 guide; the level describes the thinking process, not empirical difficulty.

## 7. Item-writing checklist mapped to AWQS section 3

The checklist below is original wording that paraphrases the structure of the national written-test guide (AWQS R9, section "Soal Pilihan Ganda" and the review form in "Telaah dan Revisi Soal"). That guide groups its criteria into material, construction and language, and classifies review outcomes as accepted, to be revised, or rejected. The guide is CC BY-NC 4.0 and predates the current curriculum, so every criterion is a `CANDIDATE` for owner and reviewer validation. The reviewer records pass, fail or not-applicable per criterion (`REQ-QB-DSC-007`).

| ID | Group | Criterion (paraphrased) | AWQS section 3 element |
|---|---|---|---|
| CHK-01 | Material | The item measures the stated curriculum element and cognitive level | blueprint alignment |
| CHK-02 | Material | For single choice there is exactly one defensible key | key validity |
| CHK-03 | Material | Distractors are plausible, distinct and of similar type | distractor quality |
| CHK-04 | Material | Facts, calculations and citations are correct and independently checked | factual accuracy |
| CHK-05 | Construction | The stem is clear and complete without reading the options | clear stem |
| CHK-06 | Construction | Nothing in stem or options gives away the key (length, grammar, wording) | no cues |
| CHK-07 | Construction | No double negatives; no "all/none of the above" options | no irrelevant complexity |
| CHK-08 | Construction | Numeric or chronological options are ordered | consistent presentation |
| CHK-09 | Construction | The item does not depend on the answer to another item | independence |
| CHK-10 | Construction | Stimulus media is necessary, legible and has a text equivalent | justified media, accessible equivalent |
| CHK-11 | Language | Language is correct, easy to understand and free of local idiom that blocks other regions | language |
| CHK-12 | Language | No bias, offence or promotion of products or groups | bias review |
| CHK-13 | Scoring | Scoring rule, option set and (for essays) rubric are complete and consistent | scoring review |
| CHK-14 | Rights | Source and licence status is recorded; no unlicensed third-party text | source and licence |
| CHK-15 | Accessibility | Content works with keyboard and screen reader; alternatives exist for visual or drag tasks | accessibility review |

AWQS section 3 asks for subject accuracy, language, accessibility, rights and scoring to be reviewed separately. This document treats that as separate checklist groups that one or several reviewers may cover; the number of reviewers is open decision `OQ-QB-02`.

## 8. Approval workflow, separation of duties, rejection and correction

The item lifecycle uses the AWQS states: `draft`, `structurally_validated`, `in_review`, `approved`, `published`, `retired`, `archived`. Rejection returns an item to `draft` with a recorded reason; a changed version invalidates earlier approval; a published version is immutable.

```mermaid
stateDiagram-v2
  [*] --> draft
  draft --> structurally_validated : validation passes
  structurally_validated --> in_review : author submits
  in_review --> approved : accepted by reviewer and approver
  in_review --> draft : revise or reject with reason
  approved --> published : authorised publish
  published --> retired : withdrawn
  retired --> archived : retention rule
```

The diagram shows the allowed transitions of one item version; published content never moves back, and a change to an approved or published version creates the next version, which starts at `draft` while the earlier version is unchanged.

**Separation of duties (SoD, candidate rules).**

| Rule | Statement |
|---|---|
| SoD-1 | A person who authored or edited a version cannot review or approve that version. |
| SoD-2 | An exam administrator who assembled an exam form cannot be the approver of that form for summative or high-stakes purposes. |
| SoD-3 | A scorer who graded a response cannot decide an appeal on that response. |
| SoD-4 | The requester of a regrade cannot approve it. |
| SoD-5 | For summative and high-stakes items, the reviewer and the approver are different people (open decision `OQ-QB-02`). |

AWBMS has a platform-level separation-of-duties mechanism (PRD `REQ-018`, `VERIFIED` at `63c018a`) and step-up authentication for privileged operations (`REQ-008`). Whether B06/C03 reuse them is part of `BLK-QB-001`.

**Rejection and rework.** The reviewer records an outcome per submission: accepted, revise, or reject. In this model both revise and reject return the item to `draft` and differ only in the reason code (`needs_revision` or `not_aligned`, candidate codes), mirroring the guide's three-way classification within the AWQS lifecycle. The author sees the per-criterion result and the comment, edits the returned draft, and resubmits; a returned draft may be edited in place until it is resubmitted, and resubmission creates the next version number that needs a fresh review (`REQ-QB-DSC-010`, `011`, `045`; `OQ-QB-06`, candidate, to be settled in issue #17).

**Publication guard.** A request to publish an item version, or an exam form containing one, that is not `approved` is refused with the missing step named, and the author or administrator is routed back to review (`REQ-QB-DSC-012`).

**Correction, appeal and regrade.** After use, an error may surface through a participant or guardian appeal, a teacher's observation, or item analysis. The process is `SOP-QB-004` and `BPM-QB-004`. In short: a case is opened and triaged; if an item is faulty a corrected version goes through review and approval; an authorised regrade creates new score revisions and keeps the old ones with the reason; affected participants and guardians are notified; the appeal outcome is recorded with a reason; the correction reaches B03 through its correction interface (`BLK-QB-008`). The appeal window and decision authority are `(set by owner; not yet set)`.

## 9. Accessibility accommodations

Accommodations are recorded before the exam starts, by an authorised administrator, as a category and not as a diagnosis (`REQ-QB-DSC-033`). Eligibility rules and approvers are `(set by owner; not yet set)` (`BLK-QB-010`).

| Accommodation | Candidate behaviour | Verification need |
|---|---|---|
| Additional time | A per-participant multiplier or fixed extra minutes added to the server-held deadline; visible to the participant and the proctor (`REQ-QB-DSC-034`) | Accessibility session with a participant using extra time |
| Keyboard-only operation | Every participant task completable with keyboard alone, visible focus, no trap (`REQ-QB-DSC-035`) | Keyboard-only usability session |
| Screen reader | Names, roles and states for questions, answer options, timer, save state and navigation (`REQ-QB-DSC-035`) | Screen-reader session on at least two reader and browser pairs (set by owner) |
| Display adjustments | Text size, contrast and reduced motion, within the page without losing function | Zoom and reflow check |
| Alternative to dragging | Any interaction that normally drags also offers a non-drag way (`REQ-QB-DSC-037`) | Keyboard and pointer check |
| Low bandwidth | Question text first, optional media later, answering possible while media loads (`REQ-QB-DSC-036`); autosave retries with a visible state | Constrained-network session |
| Separate room or supervised support | Organised by the exam committee outside the system; recorded as a note only | Not a system feature |

The time-limit success criterion of WCAG 2.2 (2.2.1, level A) lists exceptions, including an "essential exception". This document does not decide whether an exam timer qualifies for it; the accessibility reviewer decides, and the design assumption is that time can be adjusted per participant before the start.

## 10. Requirements (CANDIDATE)

Persona numbers refer to `PER-QB-nn` of section 4. Requirements `041`…`053` were added after the first independent review, either to cover gaps against AWQS or to split compound requirements; the numbers of earlier requirements are unchanged. "Pri" is a proposed priority in MoSCoW terms (Must, Should), not a decision. Thresholds that need an owner value say so.

| ID | Requirement | Persona | AWQS | Pri |
|---|---|---|---|---|
| `REQ-QB-DSC-001` | The system SHALL require every exam form and practice set to declare exactly one assessment purpose from formative, practice, summative and high-stakes. | 01, 03 | §3 | Must |
| `REQ-QB-DSC-002` | The system SHALL NOT release a practice attempt result to the B03 grade interface. | 03, 07 | §3 | Must |
| `REQ-QB-DSC-003` | The system SHALL refuse to create a CBT exam form for a class group whose education level profile is early childhood (PAUD). | 03, 07 | §3 | Must |
| `REQ-QB-DSC-004` | The system SHALL require each item version to carry at least one curriculum reference, or a recorded non-curricular reason, before it can be approved. | 01, 02 | §3 | Must |
| `REQ-QB-DSC-005` | The system SHALL require every exam form to be assembled against a blueprint whose cells state curriculum reference, cognitive level, item count and marks. | 03, 07 | §3 | Must |
| `REQ-QB-DSC-006` | The system SHALL report each blueprint cell that approved items cannot fill, before the exam form can be submitted for approval. | 03, 07 | §3 | Should |
| `REQ-QB-DSC-007` | The system SHALL record one outcome (pass, fail or not applicable) per checklist criterion with each review decision. | 02 | §3 | Must |
| `REQ-QB-DSC-008` | The system SHALL refuse a review or approval decision on an item version from a principal who authored or edited that version. | 02, 03 | §3 | Must |
| `REQ-QB-DSC-009` | The system SHALL require at least the owner-set number of independent accepted reviews before an item version eligible for summative or high-stakes use can be approved. | 02, 03 | §3 | Must |
| `REQ-QB-DSC-010` | The system SHALL require a reason code and a comment for every revise or reject decision. | 01, 02 | §3 | Must |
| `REQ-QB-DSC-011` | The system SHALL treat any change to an approved or in-review item as a new version that needs its own review. | 01, 02 | §3 | Must |
| `REQ-QB-DSC-012` | The system SHALL refuse to publish an item version or an exam form that contains a version not in state approved. | 01, 03 | §3 | Must |
| `REQ-QB-DSC-013` | The system SHALL require a recorded source and rights status for an item version before it can be approved. | 02, 03 | §3 | Must |
| `REQ-QB-DSC-014` | The system SHALL place every uploaded Aiken or XLSX file in a staging area and show a preview with diagnostics before any item is committed. | 01 | §2 | Must |
| `REQ-QB-DSC-015` | The system SHALL report each import diagnostic with its location, severity and code. | 01 | §2 | Must |
| `REQ-QB-DSC-016` | The system SHALL create only draft item versions from an import commit. | 01 | §2 | Must |
| `REQ-QB-DSC-017` | The system SHALL require the author to choose, before commit, between committing all records or only valid records. | 01 | §2 | Should |
| `REQ-QB-DSC-018` | The system SHALL pin the item versions, scoring rules, blueprint, question-order seed and option-order seed when an exam form is published. | 03, 07 | §3, §5 | Must |
| `REQ-QB-DSC-019` | The system SHALL show the participant the remaining time derived from a server-held deadline. | 05 | §5 | Must |
| `REQ-QB-DSC-020` | The system SHALL show the participant, for the current question, whether the latest answer is saved, being saved or not yet saved. | 05 | §5 | Must |
| `REQ-QB-DSC-021` | The system SHALL let the participant flag a question for review and SHALL list unanswered and flagged questions before final submission. | 05 | §5 | Must |
| `REQ-QB-DSC-022` | The system SHALL require an explicit confirmation before final submission. | 05 | §5 | Must |
| `REQ-QB-DSC-023` | The system SHALL NOT show answer keys, explanations or rubrics to the participant before authorised release, except where the purpose is practice or formative and the form's feedback policy allows immediate feedback. | 05 | §4, §5 | Must |
| `REQ-QB-DSC-024` | The system SHALL show the proctor each participant's status (not started, in progress, disconnected, submitted). | 04 | §5 | Must |
| `REQ-QB-DSC-025` | The system SHALL record every proctor action that changes an attempt, with actor, reason and time. | 04 | §5 | Must |
| `REQ-QB-DSC-026` | The system SHALL refuse to open an exam to participants until a retention class and a participant notice version are recorded for it. | 07 | §5 | Should |
| `REQ-QB-DSC-027` | The system SHALL keep results of summative and high-stakes forms provisional until an authorised role releases them, and SHALL pass a result to B03 only on release. | 03, 07 | §3 | Must |
| `REQ-QB-DSC-028` | The system SHALL show a participant or guardian only released results of that participant. | 05, 06 | §5 | Must |
| `REQ-QB-DSC-029` | The system SHALL create a new score revision for each regrade, keep the earlier revisions and record the reason. | 03, 07 | §3 | Must |
| `REQ-QB-DSC-030` | The system SHALL notify each affected participant or guardian when a released result is revised. | 05, 06 | §3 | Must |
| `REQ-QB-DSC-031` | The system SHALL let an authorised participant or guardian open an appeal case within the owner-set window and SHALL assign it to a reviewer who did not score the response. | 05, 06 | §3 | Should |
| `REQ-QB-DSC-032` | The system SHALL refuse a regrade approval from the principal who requested the regrade. | 03, 07 | §3 | Must |
| `REQ-QB-DSC-033` | The system SHALL let an authorised administrator record accommodations for a participant before the exam starts, as a category with an approver. | 07 | §5 | Must |
| `REQ-QB-DSC-034` | The system SHALL apply additional time to the server-held deadline and SHALL show the adjusted deadline to the participant and the proctor. | 05, 04 | §5 | Must |
| `REQ-QB-DSC-035` | The system SHALL let a participant complete every participant task with keyboard alone. | 05 | §5 | Must |
| `REQ-QB-DSC-036` | The system SHALL present each question's text before its optional media and SHALL keep answering possible while media loads. | 05 | §5 | Should |
| `REQ-QB-DSC-037` | The system SHALL provide a non-dragging way to complete any interaction that is otherwise completed by dragging. | 05 | §4 | Should |
| `REQ-QB-DSC-038` | The system SHALL record in the audit trail every approval decision, publication, import commit, result release, regrade, appeal decision and accommodation change. | 03, 07 | §3, §5 | Must |
| `REQ-QB-DSC-039` | The system SHALL show a reviewer only the submissions that the reviewer is permitted to review, with purpose and waiting time. | 02 | §3 | Should |
| `REQ-QB-DSC-040` | The system SHALL show a reviewer the differences between an item version and its previous version at decision time. | 02 | §3 | Should |
| `REQ-QB-DSC-041` | The system SHALL record on each item version the assessment purposes it is eligible for. | 01, 02 | §3 | Must |
| `REQ-QB-DSC-042` | The system SHALL refuse to select a practice-scope item version into a summative or high-stakes exam form. | 03, 07 | §3 | Must |
| `REQ-QB-DSC-043` | The system SHALL let an authorised role withdraw a published item version so that it is no longer offered for new selection while attempts started earlier keep their pinned version. | 03 | §3 | Should |
| `REQ-QB-DSC-044` | The system SHALL let a scorer score a constructed response against the rubric pinned to the exam form. | 08 | §3, §5 | Should |
| `REQ-QB-DSC-045` | The system SHALL return an item version to draft on a revise or reject decision and make the recorded reason visible to its author. | 01, 02 | §3 | Must |
| `REQ-QB-DSC-046` | The system SHALL name the blocking version and the missing step when it refuses a publication. | 01, 03 | §3 | Must |
| `REQ-QB-DSC-047` | The system SHALL NOT invent a location for an import diagnostic: it reports a line, else a byte offset, else states that the location is unknown. | 01 | §2 | Must |
| `REQ-QB-DSC-048` | The system SHALL treat a retry of the same import commit as the same result. | 01 | §2 | Must |
| `REQ-QB-DSC-049` | The system SHALL warn the participant at owner-set remaining-time thresholds. | 05 | §5 | Must |
| `REQ-QB-DSC-050` | The system SHALL show the same receipt on every repeated final submission. | 05 | §5 | Must |
| `REQ-QB-DSC-051` | The system SHALL NOT capture camera, screen or biometric data by default. | 04 | §5 | Must |
| `REQ-QB-DSC-052` | The system SHALL NOT record a diagnosis or medical detail with an accommodation. | 07 | §5 | Must |
| `REQ-QB-DSC-053` | The system SHALL expose the name, role and state of every participant control to screen readers. | 05 | §5 | Must |

### 10.1 Scenarios and tests (all `NOT_RUN`)

Each `TST-QB-DSC-nnn` verifies the `REQ-QB-DSC-nnn` with the same number. Synthetic data only.

| TST | Given / When / Then | Status |
|---|---|---|
| `TST-QB-DSC-001` | Given a new exam form with no purpose chosen, when it is saved, then the save is refused naming the purpose; given purpose "summative", then it is saved. | `NOT_RUN` |
| `TST-QB-DSC-002` | Given a completed practice attempt, when release to B03 is requested, then it is refused and no grade input exists. | `NOT_RUN` |
| `TST-QB-DSC-003` | Given class group "PAUD Contoh" with early-childhood profile, when an exam form is created for it, then creation is refused with the reason. | `NOT_RUN` |
| `TST-QB-DSC-004` | Given an item with no curriculum reference and no reason, when approval is attempted, then it is refused; with reason `non_curricular_practice` it proceeds. | `NOT_RUN` |
| `TST-QB-DSC-005` | Given a form with no blueprint, when submitted for approval, then it is refused; given a blueprint with the three cells of section 6, then accepted. | `NOT_RUN` |
| `TST-QB-DSC-006` | Given cell 3 needs 4 items and the bank has 2 approved matching items, when assembling, then the shortfall of 2 is reported on that cell. | `NOT_RUN` |
| `TST-QB-DSC-007` | Given a reviewer deciding, when the decision is submitted with checklist items unanswered, then it is refused; with all 15 answered, then stored per criterion. | `NOT_RUN` |
| `TST-QB-DSC-008` | Given "Guru Contoh A" authored version 1, when Guru Contoh A reviews it, then the decision is refused; given an editor of version 2, then also refused. | `NOT_RUN` |
| `TST-QB-DSC-009` | Given the owner-set minimum is N and N-1 accepted reviews exist on an item version eligible for summative use, when approval is attempted, then it is refused. | `NOT_RUN` |
| `TST-QB-DSC-010` | Given a revise decision without a reason code or without a comment, then it is refused; with both, then it is accepted. | `NOT_RUN` |
| `TST-QB-DSC-011` | Given an approved version, when the author edits stem text, then a new version in draft exists and the old approval does not carry over. | `NOT_RUN` |
| `TST-QB-DSC-012` | Given a draft form with one attached version in `in_review`, when publish is requested, then it is refused and the form stays unpublished. | `NOT_RUN` |
| `TST-QB-DSC-013` | Given an item whose rights status is `review_pending`, when approval is attempted, then it is refused until a rights status is recorded. | `NOT_RUN` |
| `TST-QB-DSC-014` | Given the five-item file of `UXT-QB-002`, when uploaded, then a preview with diagnostics is shown and no item version exists yet. | `NOT_RUN` |
| `TST-QB-DSC-015` | Given that file, then diagnostics anchor at line 8 (record range lines 8–12, no ANSWER line), line 17 (duplicate label B) and line 24 (lowercase key), each with severity and code. | `NOT_RUN` |
| `TST-QB-DSC-016` | Given a valid staged file, when committed, then only draft versions exist and no published version. | `NOT_RUN` |
| `TST-QB-DSC-017` | Given 2 valid and 3 invalid records, when commit is attempted without choosing a mode, then it is refused; choosing "valid only" commits 2 drafts and leaves 3 staged. | `NOT_RUN` |
| `TST-QB-DSC-018` | Given a published form, when an item is later revised, then the form still shows its pinned version, the same question order and the same option order for the same participant after reload. | `NOT_RUN` |
| `TST-QB-DSC-019` | Given a 30-minute deadline held by the server, when the participant's device clock is changed, then the displayed remaining time stays consistent with the server deadline. | `NOT_RUN` |
| `TST-QB-DSC-020` | Given the network is cut after an answer, when the participant looks at the question, then the state reads "not yet saved" and returns to "saved" after reconnection. | `NOT_RUN` |
| `TST-QB-DSC-021` | Given 6 questions with 2 unanswered and 1 flagged, when the participant opens the submission review, then those 3 are listed and reachable. | `NOT_RUN` |
| `TST-QB-DSC-022` | Given a participant who has not confirmed, when final submission is requested, then no final record is created; after confirmation, a receipt is shown. | `NOT_RUN` |
| `TST-QB-DSC-023` | Given an open summative attempt, when the page content and network responses are inspected, then no key, explanation or rubric appears; given a practice form whose policy allows immediate feedback, then feedback appears after each answer. | `NOT_RUN` |
| `TST-QB-DSC-024` | Given 10 synthetic attempts, when the proctor opens the dashboard, then each shows one of four statuses. | `NOT_RUN` |
| `TST-QB-DSC-025` | Given the proctor grants 10 extra minutes with a reason, then an audit record names actor, reason, time and participant. | `NOT_RUN` |
| `TST-QB-DSC-026` | Given a form with no retention class, when opening it to participants, then it is refused until class and notice version are set. | `NOT_RUN` |
| `TST-QB-DSC-027` | Given scored summative results, when no release was authorised, then a participant sees none and B03 receives none; after authorised release both do. | `NOT_RUN` |
| `TST-QB-DSC-028` | Given two participants, when a guardian linked to one opens results, then only that participant's released result appears. | `NOT_RUN` |
| `TST-QB-DSC-029` | Given a key correction and a regrade, then score revision 2 exists with a reason and revision 1 is still readable. | `NOT_RUN` |
| `TST-QB-DSC-030` | Given revision 2 is released, then each affected participant or guardian has a notification record. | `NOT_RUN` |
| `TST-QB-DSC-031` | Given an appeal inside the window, then a case is assigned to a reviewer other than the scorer; given a request after the window, then it is refused or routed to an exception path (owner decides). | `NOT_RUN` |
| `TST-QB-DSC-032` | Given a regrade requested by principal X, when X approves it, then it is refused. | `NOT_RUN` |
| `TST-QB-DSC-033` | Given an administrator, when recording additional time with reason category and approver, then it is stored. | `NOT_RUN` |
| `TST-QB-DSC-034` | Given a 60-minute exam and a 50 percent extension, then the participant and the proctor see a 90-minute deadline. | `NOT_RUN` |
| `TST-QB-DSC-035` | Given keyboard alone, when the participant takes the six-item exam, then all tasks complete. | `NOT_RUN` |
| `TST-QB-DSC-036` | Given a throttled connection and an item with a large image, then the question text and options are usable before the image loads. | `NOT_RUN` |
| `TST-QB-DSC-037` | Given an ordering item, when no pointer drag is possible, then the order can still be set with keyboard. | `NOT_RUN` |
| `TST-QB-DSC-038` | Given each listed event, then an audit record exists naming actor, tenant, operation, target and outcome. | `NOT_RUN` |
| `TST-QB-DSC-039` | Given an author who also holds the reviewer role, when opening the queue, then the author's own submissions are not listed. | `NOT_RUN` |
| `TST-QB-DSC-040` | Given version 2 of an item, when the reviewer opens the decision screen, then changed fields are marked against version 1. | `NOT_RUN` |
| `TST-QB-DSC-041` | Given an item version with no eligible purpose, when it is submitted for review, then it is refused; with "summative" recorded, then it proceeds. | `NOT_RUN` |
| `TST-QB-DSC-042` | Given a practice-scope item version, when it is selected into a summative form, then it is refused; given a new reviewed version in the confidential pool, then it is selectable. | `NOT_RUN` |
| `TST-QB-DSC-043` | Given a withdrawn version, when items are chosen for a new form, then it is not offered; given an attempt started before withdrawal, then it keeps the pinned version. | `NOT_RUN` |
| `TST-QB-DSC-044` | Given a pinned rubric and an essay response, when the scorer scores it, then the score is stored with the scorer identity and rubric version. | `NOT_RUN` |
| `TST-QB-DSC-045` | Given a revise decision with code and comment, then the item is in draft and the author sees both. | `NOT_RUN` |
| `TST-QB-DSC-046` | Given a publish refusal for a form with an `in_review` version, then the message names that version and the missing approval. | `NOT_RUN` |
| `TST-QB-DSC-047` | Given invalid UTF-8 at byte N, then the diagnostic gives byte offset N; given a failure with no recoverable offset, then it says "location unknown"; no line number is invented. | `NOT_RUN` |
| `TST-QB-DSC-048` | Given a valid staged file, when committed twice with the same idempotency key, then one set of draft versions exists. | `NOT_RUN` |
| `TST-QB-DSC-049` | Given a threshold of T minutes, when the remaining time reaches T, then a warning is shown once. | `NOT_RUN` |
| `TST-QB-DSC-050` | Given a confirmed submission, when submit is sent again, then the same receipt identifier is shown and no second final record exists. | `NOT_RUN` |
| `TST-QB-DSC-051` | Given a participant attempt and a proctor session, then no camera or screen capture control exists by default and no such data appears in network requests. | `NOT_RUN` |
| `TST-QB-DSC-052` | Given the accommodation record, then no free-text diagnosis or medical field exists. | `NOT_RUN` |
| `TST-QB-DSC-053` | Given a screen reader, when the participant takes the six-item exam, then each control announces name, role and state. | `NOT_RUN` |

### 10.2 Normative owner of overlapping requirements

These requirements state the discovery-level need. Where a later issue specifies the mechanism, that issue's reviewed text refines or splits the requirement; a conflict is resolved at its review, not silently.

| Requirements | Mechanism specified in |
|---|---|
| `016`, `047`, `048` (import commit, locations, retry) | Issue #18 (grammar, diagnostics, idempotency) |
| `018`, `029`, `043` (pinning, score revisions, withdrawal) | Issue #17 (data model, invariants) |
| `019`–`023`, `049`, `050`, `053`, `034` (timer, autosave, submit, DTO, accessibility oracles) | Issue #19 (delivery contract, accessibility and recovery oracles) |
| `024`, `051`, `038` (monitoring, audit) | Issues #19 and the threat and privacy work |

## 11. Standard operating procedures

Step names are Indonesian with an English gloss. Owner confirmation of every SOP is `PENDING` (`BLK-QB-002`).

### SOP-QB-001 Penulisan, telaah, persetujuan dan penerbitan soal (Item authoring, review, approval and publication)

Roles: author, reviewer, approver. Trigger: a need for new or revised items. Model: `BPM-QB-001`. Requirements: `REQ-QB-DSC-004`, `007`–`013`, `038`–`041`, `043`, `045`, `046`.

| Step | Role | Action |
|---|---|---|
| 1 | Author | Susun draf soal dan acuan kurikulum (Draft the item and curriculum reference) |
| 2 | Author | Isi sumber dan status hak (Record source and rights status) |
| 3 | System | Periksa struktur soal (Run structural validation); on errors return to step 1 |
| 4 | Author | Ajukan untuk telaah (Submit for review) |
| 5 | Reviewer | Telaah dengan daftar periksa (Review with the checklist) |
| 6 | Reviewer | Putuskan: terima, revisi atau tolak, dengan alasan (Decide: accept, revise or reject, with reason) |
| 7 | Author | If revised or rejected, baca alasan lalu perbaiki sebagai versi baru (Read the reason, correct the draft and resubmit; resubmission creates the next version); go to step 3 |
| 8 | Approver | If the policy requires, setujui atau kembalikan (Approve or return) |
| 9 | Publisher role | Terbitkan versi yang disetujui (Publish the approved version); a request for a version not in state approved is refused with the missing step named, and the requester is routed to step 4 or 5 |

Exceptions: an author is also the only reviewer in a small school, then the item cannot be approved (SoD-1) and the exam committee must assign a reviewer from another subject team or school (`OQ-QB-03`). Records: checklist outcomes, reasons, version history, audit events.

### SOP-QB-002 Impor Aiken atau XLSX melalui area tahap, pratinjau dan penyimpanan (Aiken or XLSX import through staging, preview and commit)

Roles: author. Trigger: existing items in a file. Model: `BPM-QB-002`. Requirements: `REQ-QB-DSC-014`–`017`, `038`, `047`, `048`.

| Step | Role | Action |
|---|---|---|
| 1 | Author | Pilih berkas dan format (Choose file and format) |
| 2 | System | Periksa ukuran dan batas (Check size and limits); refuse if exceeded |
| 3 | System | Baca ke area tahap dan hasilkan diagnostik (Parse into staging and produce diagnostics) |
| 4 | Author | Tinjau pratinjau dan diagnostik per baris atau per sel (Review preview and per-line or per-cell diagnostics) |
| 5 | Author | If errors, perbaiki berkas dan unggah ulang (Fix the file and upload again); the earlier staging stays unused |
| 6 | Author | Pilih mode simpan: semua atau hanya yang valid (Choose commit mode: all or valid only) |
| 7 | Author | Konfirmasi simpan (Confirm commit) |
| 8 | System | Buat versi draf dan laporan hasil (Create draft versions and a result report) |
| 9 | Author | Lanjutkan ke SOP-QB-001 untuk telaah (Continue to SOP-QB-001 for review) |

Exceptions: duplicate candidates are flagged for the author to decide; a repeated upload with the same payload digest returns the earlier result. Format grammars are in issue #18.

### SOP-QB-003 Perakitan ujian, pelaksanaan, penilaian dan rilis nilai ke B03 (Exam assembly, delivery, scoring and release of results to the B03 grade interface)

Roles: exam planner, approver, exam administrator, participant, proctor, scorer. Model: `BPM-QB-003`. Requirements: `REQ-QB-DSC-001`–`003`, `005`, `006`, `012`, `018`–`028`, `033`, `034`, `038`, `042`, `044`, `046`, `049`–`053`.

| Step | Role | Action |
|---|---|---|
| 1 | Exam planner | Tetapkan tujuan asesmen dan kisi-kisi (Set purpose and blueprint) |
| 2 | Exam planner | Pilih soal yang disetujui, atau lampirkan soal yang masih menunggu, sesuai sel kisi-kisi (Select approved items per blueprint cell, or attach pending ones that do not fill the cell) |
| 3 | System | Laporkan sel yang belum terpenuhi (Report unfilled cells) |
| 4 | Approver | Setujui atau kembalikan bentuk ujian (Approve or return the form) |
| 5 | Exam administrator | Atur jadwal, kelompok peserta, kelas retensi dan akomodasi (Set schedule, groups, retention class and accommodations) |
| 6 | System | Terbitkan bentuk ujian dan kunci versi soal (Publish the form and pin item versions); a form that contains a version not in state approved is refused with the version and missing step named |
| 7 | Participant | Mulai, jawab, tandai dan kirim (Start, answer, flag and submit) |
| 8 | Proctor | Pantau status dan catat insiden (Monitor status and record incidents) |
| 9 | System | Nilai jawaban objektif (Score objective answers) |
| 10 | Scorer | Nilai jawaban uraian dengan rubrik (Score essays against the rubric) |
| 11 | Approver or administrator | Tinjau hasil sementara lalu setujui rilis (Review provisional results and authorise release) |
| 12 | System | Tampilkan hasil kepada peserta atau wali dan kirim ke antarmuka B03 (Show results to participant or guardian and send to the B03 interface) |

Exceptions: connection loss (recovery rules in issue #19); late submission policy (owner decision); proctor extension with audit. The B03 interface contract is `BLOCKED` on the B03 process owner (`BLK-QB-008`).

### SOP-QB-004 Koreksi, penilaian ulang dan banding (Correction, regrade and appeal)

Roles: participant or guardian, exam administrator, reviewer, approver, scorer. Model: `BPM-QB-004`. Requirements: `REQ-QB-DSC-027`, `029`–`032`, `038`.

| Step | Role | Action |
|---|---|---|
| 1 | Participant or guardian, or staff | Ajukan banding atau laporkan dugaan kesalahan (Open an appeal or report a suspected error) |
| 2 | Exam administrator | Catat dan pilah kasus (Log and triage the case) |
| 3 | Reviewer not involved in scoring | Periksa kunci, rubrik dan penilaian (Examine key, rubric and scoring) |
| 4 | Reviewer | Putuskan: tidak ada kesalahan, kesalahan penilaian, atau kesalahan soal (Decide: no error, scoring error or item error) |
| 5 | Author and reviewer | If item error, buat versi soal terkoreksi dan telaah (Create and review a corrected item version) |
| 6 | Requester | Ajukan penilaian ulang (Request the regrade) |
| 7 | Approver other than requester | Setujui penilaian ulang (Approve the regrade) |
| 8 | System | Hitung revisi nilai baru, simpan revisi lama dan alasan (Compute new score revisions; keep old ones and the reason) |
| 9 | Approver | Setujui rilis revisi (Authorise release of the revision) |
| 10 | System | Beri tahu peserta atau wali dan kirim koreksi ke B03 (Notify and send the correction to B03) |
| 11 | Exam administrator | Catat hasil banding dan alasan (Record the appeal outcome and reason) |

Exceptions: appeal outside the window is handled by the exam committee (`OQ-QB-05`); a regrade that lowers a released score needs explicit owner policy before use (`OQ-QB-05`).

## 12. Process models

The diagrams are Mermaid flowcharts that borrow BPMN conventions loosely (lanes, gateways). They are not BPMN 2.0 XML and have not been checked with a process modeller. A BPMN XML export is `DEFERRED`; reason, the process owners have not confirmed the flows; trigger, `BLK-QB-002` resolved.

### BPM-QB-001 Authoring, review, approval and publication

```mermaid
flowchart TD
  subgraph AUT["Author"]
    A1["Draft item with curriculum reference and rights status"] --> A2["Run structural validation"]
    A2 -->|"errors"| A1
    A2 -->|"valid"| A3["Submit for review"]
  end
  subgraph REV["Independent reviewer"]
    R1["Review with checklist"] --> R2{"Outcome"}
  end
  subgraph APP["Approver"]
    P1{"Approval step required by policy"}
    P2["Approve or return"]
  end
  A3 --> R1
  R2 -->|"revise or reject with reason"| A4["New version in draft"]
  A4 --> A2
  R2 -->|"accepted"| P1
  P1 -->|"yes"| P2
  P1 -->|"no"| S1["Approved"]
  P2 -->|"return with reason"| A4
  P2 -->|"approve"| S1
  S1 --> Z0["Publish requested"]
  Z0 --> Z1{"Version state is approved"}
  Z1 -->|"yes"| PUB["Publish by authorised role"]
  Z1 -->|"no"| Z2["Refuse and name the missing step"]
  Z2 --> R1
  PUB --> IMM["Published version is immutable"]
  IMM -->|"error found after use"| COR["Open correction case, see BPM-QB-004"]
```

The diagram shows that rejection never ends the item but sends it back to the author, that a publish request on a version that is not approved is refused and routed back to review, and that only an approved version is published.

### BPM-QB-002 Import staging, preview and commit

```mermaid
flowchart TD
  U1["Author chooses file and format"] --> U2["System checks size and limits"]
  U2 -->|"exceeded"| U9["Refuse with reason"]
  U2 -->|"within limits"| U3["Parse into staging with diagnostics"]
  U3 --> U4["Author reviews preview and diagnostics"]
  U4 -->|"errors to fix"| U5["Author fixes file and uploads again"]
  U5 --> U2
  U4 -->|"acceptable"| U6["Author chooses mode: all or valid only"]
  U6 --> U7["Author confirms commit with idempotency key"]
  U7 --> U8["System creates draft versions and result report"]
  U8 --> U10["Continue with BPM-QB-001 review"]
```

The diagram shows that nothing reaches the bank until the author has seen the diagnostics and confirmed, and that the result is drafts only.

### BPM-QB-003 Exam assembly, delivery, scoring and release to B03

```mermaid
flowchart TD
  subgraph PLAN["Planner and approver"]
    E1["Set purpose and blueprint"] --> E2["Select approved items"]
    E2 --> E3{"Any blueprint cell unfilled"}
    E3 -->|"yes"| E2
    E3 -->|"no"| E4["Submit form for approval"]
    E4 --> E5{"Approver decision"}
    E5 -->|"return with reason"| E2
  end
  subgraph ADM["Exam administrator"]
    A1["Set schedule, groups, retention class, accommodations"]
  end
  subgraph RUN["Participant and proctor"]
    R1["Participant starts, answers, flags, submits"]
    R2["Proctor monitors status and records incidents"]
  end
  subgraph SCO["Scoring"]
    S1["Score objective answers"] --> S2["Score essays against rubric"]
    S2 --> S3["Provisional results"]
  end
  E5 -->|"approve"| A1
  A1 --> G1{"Every version in the form is approved"}
  G1 -->|"yes"| P1["Publish form and pin versions"]
  G1 -->|"no"| G2["Refuse and name the version and missing step"]
  G2 --> E2
  P1 --> R1
  R1 --> R2
  R1 --> S1
  S3 --> Q1{"Release authorised"}
  Q1 -->|"no"| Q2["Hold and review"]
  Q1 -->|"yes"| Q3["Show to participant or guardian"]
  Q3 --> Q4["Send to B03 grade interface, contract pending"]
```

The diagram shows the path from blueprint to B03 release and that results stay provisional until release is authorised; for practice purpose the path ends before the B03 step.

### BPM-QB-004 Correction, regrade and appeal

```mermaid
flowchart TD
  C1["Appeal or error report opened"] --> C2["Exam administrator logs and triages"]
  C2 --> C3["Independent reviewer examines key, rubric and scoring"]
  C3 --> C4{"Finding"}
  C4 -->|"no error"| C9["Record outcome and reason, notify requester"]
  C4 -->|"scoring error"| C6["Request regrade"]
  C4 -->|"item error"| C5["Create corrected item version, review and approve"]
  C5 --> C6
  C6 --> C7{"Approver other than requester"}
  C7 -->|"reject"| C9
  C7 -->|"approve"| C8["System creates new score revisions and keeps old ones"]
  C8 --> C10["Authorise release of revision"]
  C10 --> C11["Notify participants or guardians and send correction to B03"]
  C11 --> C9
```

The diagram shows that every regrade passes an independent finding and an approver who is not the requester, and that old results are kept.

## 13. Outcome metrics

All values are `(to be measured)`: no baseline exists, and an unknown value is not zero. Targets are `(set by owner; not yet set)`.

| ID | Outcome metric | Source | Owner role | Value |
|---|---|---|---|---|
| `MET-QB-001` | Median time for an author to import and commit a 50-item file as drafts | UXT session timing, later events | Curriculum deputy | (to be measured) |
| `MET-QB-002` | Share of authors who find and fix all seeded errors in the synthetic import file unaided | `UXT-QB-002` | UX owner | (to be measured) |
| `MET-QB-003` | Median time from submission to review decision | Lifecycle events | Curriculum deputy | (to be measured) |
| `MET-QB-004` | Share of submitted versions returned on first review | Lifecycle events | Curriculum deputy | (to be measured) |
| `MET-QB-005` | Share of reviews with every checklist criterion answered | Review records | Curriculum deputy | (to be measured) |
| `MET-QB-006` | Participants who correctly state the remaining time and the save state when asked | `UXT-QB-010` | UX owner | (to be measured) |
| `MET-QB-007` | Count of answers shown as saved that are missing after recovery; hypothesis: zero | Rehearsal and `UXT-QB-011` | Platform owner | (to be measured) |
| `MET-QB-008` | Lead time from accommodation request to approved record | Accommodation records | Exam administrator | (to be measured) |
| `MET-QB-009` | Time from appeal opened to outcome recorded | Case records | Head of unit | (to be measured) |
| `MET-QB-010` | Regrades per 100 exam forms (a signal of item or key quality, not a target) | Regrade records | Curriculum deputy | (to be measured) |
| `MET-QB-011` | Accessibility defects found in accessibility sessions, by severity | `UXT-QB-012`, `013` | Accessibility reviewer | (to be measured) |
| `MET-QB-012` | Task completion under the low-bandwidth condition against the normal condition | `UXT-QB-004`, `011` | UX owner | (to be measured) |

## 14. Traceability (requirement to test and process)

Each `TST-QB-DSC-nnn` verifies the `REQ-QB-DSC-nnn` with the same number. The screen and usability-task trace is held once, in the reverse trace of the companion UX document (section 6), to avoid two diverging copies.

| REQ-QB-DSC | SOP / BPM |
|---|---|
| 001, 002, 003, 005, 006, 042 | SOP-003 / BPM-003 |
| 004, 007–011, 013, 039–041, 043, 045 | SOP-001 / BPM-001 |
| 012, 046 | SOP-001, 003 / BPM-001, 003 |
| 014–017, 047, 048 | SOP-002 / BPM-002 |
| 018–028, 033–037, 044, 049–053 | SOP-003 / BPM-003 |
| 029–032 | SOP-004 / BPM-004 |
| 038 | SOP-001–004 |

Requirements 002, 003, 038, 042, 043 and 044 have no usability task; `UI-QB` and `UXT-QB` identifiers are defined in the companion UX document.

## 15. Open decisions

Decisions belong to the named role. Options are listed with the recommended one first.

| ID | Decision | Options (recommended first) | Owner role | Status |
|---|---|---|---|---|
| `OQ-QB-01` | Definition of high-stakes in this programme | (a) owner-written list of exam types; (b) treat all summative as high-stakes; (c) no separate class | Head of unit | `PENDING` |
| `OQ-QB-02` | Reviewer and approver structure for summative items | (a) one or more reviewers plus a separate approver; (b) reviewers only, approver at exam-form level; (c) single reviewer | Curriculum deputy | `PENDING` |
| `OQ-QB-03` | Reviewer source when a school has one teacher per subject | (a) reviewer from another school of the same foundation; (b) another subject teacher on construction and language only; (c) external reviewer pool | Foundation administrator | `PENDING` |
| `OQ-QB-04` | Who approves accommodations | (a) inclusion coordinator with head of unit; (b) homeroom teacher with deputy head; (c) exam committee | Head of unit | `PENDING` |
| `OQ-QB-05` | Appeal window, late-appeal path, and whether a regrade may lower a released score | (a) fixed window, late path via committee, no lowering without explicit policy; (b) no window; (c) no appeals in the system | Head of unit | `PENDING` |
| `OQ-QB-06` | Whether a draft returned from review is edited in place and numbered on resubmission, or copied to a new version at once | (a) edit in place, next version number on resubmission; (b) new version at once; settle in issue #17 | Curriculum deputy with the data-model author | `PENDING` |

## 16. References

External references were fetched on 2026-12-09 and read before citing.

| ID | Source | What was verified |
|---|---|---|
| SRC-QB-01 | Permendikbudristek 21/2022, BPK JDIH page and the official PDF copy: `https://peraturan.bpk.go.id/Details/224425/permendikbudriset-no-21-tahun-2022` | Title, in force from 2022-04-28, status "Berlaku", full text read: Articles 2, 3, 4, 8, 9, 11, 12 |
| SRC-QB-02 | Permendikdasmen 12/2025, BPK JDIH page and PDF: `https://peraturan.bpk.go.id/Details/322494/permendikdasmen-no-12-tahun-2025` | Title, in force from 2025-07-15, replaces Permendikbudristek 8/2024; text search for CP/TP strings |
| SRC-QB-03 | National curriculum information system pages "Pengembangan Kurikulum" and "Panduan Mata Pelajaran": `https://kurikulum.kemendikdasmen.go.id/pengembangan-kurikulum`, `https://kurikulum.kemendikdasmen.go.id/panduan-mapel`; banner: site root | Use of "Capaian Pembelajaran" and "tujuan belajar"; the 13/2025 announcement banner is on the site root `https://kurikulum.kemendikdasmen.go.id/` (text not read) |
| SRC-QB-04 | UU 27/2022 on BPK JDIH: `https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022` | Title, in force from 2022-10-17, note of Constitutional Court decision 151/PUU-XXII/2024 |
| SRC-QB-05 | Pusat Penilaian Pendidikan (2019), Panduan Penilaian Tes Tertulis: `https://repositori.kemendikdasmen.go.id/18344/` | Catalogue page and PDF read: licence CC BY-NC 4.0; structure of item-writing criteria and review outcomes; terminology of the older curriculum |
| SRC-QB-06 | W3C WCAG 2.2 Recommendation of 12 December 2024: `https://www.w3.org/TR/WCAG22/` | Titles and levels of the success criteria cited in the UX document |
| SRC-QB-07 | AWBMS `63c018a`: `docs/product/AWBMS-PRD.md` (section 8, `REQ-008`, `REQ-018`, `PD-03`, `PD-22`), `docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md`, `docs/product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md`, ADR-0013 | Capacity assumptions; CBT not admitted by the research note; ADR-0013 (PD-03) makes every v1 slice contract-only, so no AWBMS screen |

## 17. Blocker register

| ID | Description | Evidence | Owner role | What unblocks it | Affected issues |
|---|---|---|---|---|---|
| `BLK-QB-001` | AWBMS has not admitted B06/C03: candidate internal module per DEC-006 after AWBMS v1 Gate 9, and a CBT workload profile is not decided | AWBMS PRD section 8, the research note, Master Blueprint BLK-FND-01; DEC-006 in [DECISIONS.md](../../DECISIONS.md) | AWBMS maintainers via repository owner | AWBMS v1 Gate 9 PASS, admission through the AWBMS maintainer process, workload-profile decision | #2, #8, #9, #17, #19, #21 |
| `BLK-QB-002` | No process owner has been named or has confirmed any SOP | Section 3 | Head of unit | Named owners confirm or amend SOP-QB-001…004 | #16, #21 |
| `BLK-QB-003` | No real user has been interviewed or tested; all UXT is `NOT_RUN` | UX document section 8 | UX owner with a partner school | Sessions held and anonymised evidence recorded | #16, #17, #19, #21 |
| `BLK-QB-004` | Legal applicability review not done | Section 2 | Legal reviewer | Written review of the rows marked `PENDING` | #16, #19, #21 |
| `BLK-QB-005` | Assessment purpose taxonomy and high-stakes definition not set | `OQ-QB-01` | Head of unit | Owner decision | #16, #17 |
| `BLK-QB-006` | Reviewer and approver structure not set | `OQ-QB-02`, `OQ-QB-03` | Curriculum deputy | Owner decision | #16, #17 |
| `BLK-QB-007` | Curriculum profile per school not set; ATP and phase terminology unverified | Section 6 | Curriculum deputy | Chosen profiles; official source read for ATP and phase | #16, #17, #18 |
| `BLK-QB-008` | B03 release and correction interface not specified | Blueprint states finalised grades change by correction only | B03 process owner | B03 interface contract | #8, #17, #19 |
| `BLK-QB-009` | RESOLVED 2026-12-10: AWQS PR #15 merged (`e1d05d4`); AWQS links resolve; citations re-checked against v0.2.0 by the independent review. Kept for ID stability | AWQS v0.2.x on `main` | Orchestrator | Nothing further; re-check section numbers when AWQS changes | #14, #16 |
| `BLK-QB-010` | Accommodation eligibility, approvers and evidence rules not defined | Section 9 | Head of unit | `OQ-QB-04` and policy text | #16, #19 |
| `BLK-QB-011` | The host and owner of the author, reviewer, proctor and participant screens are undecided. AWBMS ADR-0013 (PD-03) makes every v1 slice contract-only with no AWBMS-owned screen, and the Master Blueprint records that AWSS has no admitted home for school screens | ADR-0013 and `docs/product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md` at `63c018a`; Master Blueprint, BLK-FND-01 and its ADR-0013 paragraph | Repository owner and AWBMS maintainers via #2 | Decision on which consumer (Astro, Lynx or reviewed admin patterns) hosts each screen | #2, #16, #19 |
| `BLK-QB-012` | Retention, lawful basis, guardian notice and appeal rights not decided | Section 2 | Privacy officer | Privacy assessment and `OQ-QB-05` | #16, #19 |
| `BLK-QB-013` | First independent review done on 2026-12-10 and its findings applied in v0.2.0; review of the corrected text and the human validations listed in section 18 are still pending | Governance decision OD-01 (DEC-002) | Orchestrator | Independent re-review of this version | #16 |

The companion UX document continues the sequence from `BLK-QB-014`.

## 18. Acceptance criteria of issue #16 (clause by clause)

This is the single authoritative table for both documents of issue #16.

| Clause | Status | Evidence or reason still open |
|---|---|---|
| UXT with guru, reviewer, peserta: task, actual result, problems and anonymous evidence recorded; if not done, `NOT_RUN` | Open: `NOT_RUN` | Tasks, evidence template and results register exist in the UX document; no session, participant or prototype exists (`BLK-QB-003`, `014`, `015`). Human-dependent; this PR cannot satisfy it |
| Unapproved item at publication: flow refuses and offers re-review | Satisfied as a model only | `BPM-QB-001` and `BPM-QB-003` (refusal gateway), `SOP-QB-001` step 9, `REQ-QB-DSC-012`, `046`, `TST-QB-DSC-012` (`NOT_RUN`); behaviour not tested |
| Accommodation need: alternative interaction and exam time defined; practice separate from summative; PAUD non-CBT | Partially satisfied (candidate) | Interaction alternatives drafted (section 9, `REQ-QB-DSC-033`…`037`, `052`, `053`). Exam-time rule, eligibility and approvers `PENDING` (`OQ-QB-04`, `BLK-QB-010`). Practice separation in section 5, `REQ-QB-DSC-002`, `042`. PAUD non-CBT is a candidate scope item (`REQ-QB-DSC-003`) |
| PRD, SOP, BPMN, UXT and REQ/UI/UXT trace exist; freeze held if scope not approved | Partially satisfied; freeze held | PRD, SOP and trace exist (sections 10–14; UX section 6). BPMN is Mermaid only, XML `DEFERRED`; UXT is a plan, `NOT_RUN`. Freeze held by `BLK-QB-001`, `002`, `003`, `004`, `011` |
| Map Aiken/XLSX author flows, low bandwidth and reviewer screens | Satisfied as design | `UI-QB-002`…`004`, `UXT-QB-004`, condition "Low bandwidth" (UX document); not validated with people |
| Definition of done: traceable PR with version, source/HEAD, trace IDs, evidence, expected versus actual, reviewer, blockers | Open until review and merge | Headers, sections 14 and 17 hold version, HEAD, trace and blockers; independent re-review pending (`BLK-QB-013`) |
| Scope and legal applicability confirmed | Open | Section 2: assessment regulation read and `VERIFIED`; remaining rows `PENDING` (`BLK-QB-004`, `012`) |

## 19. What this document does not claim

It does not claim that any process owner, user or reviewer has validated anything, that any usability test, accessibility test or other test has been run, that any requirement is approved or frozen, or that B06 or C03 is admitted to AWBMS or authorised for implementation. It does not claim legal compliance, regulatory conformance, certification, QTI or standards conformance, performance, or readiness. It does not decide the placement of the capabilities, the approver structure, the appeal policy, the accommodation eligibility, the retention periods or the definition of high-stakes. The AWQS section numbers are cited against a draft that is still changing. The cited regulations were read only as far as stated in section 16.

## Changelog

- v0.2.1 (2026-12-10): record owner decisions DEC-008…DEC-011.
- v0.2.0 (2026-12-10): applied independent-review findings F16-01…F16-19: baseline moved to `main` `e1d05d4` and placement text aligned with DEC-006; local identifier prefixes renamed to `SRC-QB` (sources) and `OQ-QB` (open questions) to avoid collision with the foundation `REF-nn` and `DEC-nnn` registers; PAUD attribution corrected; refusal path added to `BPM-QB-001` and `BPM-QB-003`; `REQ-QB-DSC-023` and `027` aligned with the purpose table; compound requirements split; adds `REQ-QB-DSC-041`…`053` with `TST-QB-DSC-041`…`053`, `PER-QB-08`, `OQ-QB-06` and section 10.2; trace reduced to one reverse trace in the UX document; acceptance-criteria statuses made partial where owner or human input is missing; `BLK-QB-009` marked resolved.
- v0.1.0 (2026-12-09): initial candidate discovery PRD, SOP and process models for B06/C03 (Changeset QB-02), written from desk research with no user evidence; introduced `REQ-QB-DSC-001`…`040`, `TST-QB-DSC-001`…`040`, `PER-QB-01`…`07`, `CHK-01`…`15`, `SOP-QB-001`…`004`, `BPM-QB-001`…`004`, `MET-QB-001`…`012`, five open decisions, `BLK-QB-001`…`013` and seven source references (their prefixes were renamed in v0.2.0).
