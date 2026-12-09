# I02 School Library Circulation and Membership: Threat Model and Privacy Analysis

Version: v0.4.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #3 | Lifecycle step(s): 3

Document Changeset: I02-02

Evidence baseline: AWSS main `e1d05d4` (includes merged PRs #13 and #15; read 2026-12-10); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (read through the local object database, 2026-12-09); UU 27/2022 official PDF from the BPK legal database (read 2026-12-09); sibling document [I02-DISCOVERY-PRD.md](I02-DISCOVERY-PRD.md) at the same changeset date; for v0.3.0, AWSS main `5dfe337` (owner decisions `DEC-008` to `DEC-012`) and the findings `UXF-I02-01` to `12` of the step-4 UX document (a candidate on its own branch, not yet merged; read 2026-12-10); for v0.4.0, the step 5 to 7 data design [I02-DATA-ACCESS-ALGORITHMS.md](I02-DATA-ACCESS-ALGORITHMS.md) v0.2.0 (AWSS main `3d0067c`, PR #34; a candidate) and its independent review (read 2026-12-10), AWBMS `63c018a` re-read for audit retention by class and the subject-request roles (2026-12-10), and the AWBMS ADR-0022 disposition in [DECISIONS.md](../../DECISIONS.md) ("Upstream dispositions"). No security reviewer, privacy reviewer, lawyer or process owner has reviewed this document.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is the threat model (STRIDE) and the data protection impact assessment (DPIA) style privacy analysis for pilot slice I02, school library circulation and membership, as defined in the [master blueprint](../../MASTER-BLUEPRINT.md). STRIDE is a method that checks each part of a system for Spoofing, Tampering, Repudiation, Information disclosure, Denial of service and Elevation of privilege. The privacy analysis exists because the slice records which book a person borrowed, and many borrowers are children.

**Scope.** The circulation desk, the authoritative circulation service, its data stores, the public OPAC (online public access catalogue), audit, logs, backups, the paper emergency logbook, and the people who use or administer them. Candidate mitigations are written as candidate requirements and traced to the `REQ-I02-` identifiers of the sibling PRD, which this changeset extended with `REQ-I02-044` to `048` (in v0.2.0, `049` to `054`; in v0.3.0, `055` to `066`, mostly from step-4 findings) where the threats exposed a gap.

**Non-goals.** This is not legal advice and gives no legal conclusion. It does not decide a lawful basis, a retention period or an access matrix: it proposes candidates and lists approvals that do not yet exist. It does not define tables, permission rows or algorithms (issue #5), screens (issue #4) or contracts (issue #6). It does not decide admission: under `DEC-006` in [DECISIONS.md](../../DECISIONS.md) the module is a candidate internal AWBMS module admitted only after AWBMS v1 Gate 9, and admission and capability reuse remain `BLOCKED` on `BLK-I02-01`; controls are written placement-neutral and name AWBMS platform capabilities only as inputs to be confirmed.

**Relationships.** Upstream: [ADR-0001](../../ADR-0001-RUST-BACKEND.md) (AWBMS is the sole target backend; AWCMS family supplies frontends only), [master blueprint](../../MASTER-BLUEPRINT.md), [roadmap](../../ENGINEERING-ROADMAP.md) Gate 9 checklist ("lawful basis and retention", "access allow/deny and revocation"), [reference register](../../REFERENCE-VALIDATION.md). Structure and vocabulary follow the AWBMS threat model and privacy analysis at `63c018a` (STRIDE, likelihood and impact ratings, five data classification levels, retention schedule), reused without copying text. Downstream: issue #4 (the sibling's refusal copy and privacy cues), #5 (data classification per column, access matrix, retention classes), #6 (public projection contract), #7 (Gate 9).

**Status vocabulary.** `VERIFIED`, `CANDIDATE`, `ASSUMPTION`, `NOT_RUN`, `PENDING`, `BLOCKED`, `DEFERRED`, `N/A` as in the repository conventions. Every approval in section 12 is `PENDING`.

## 2. Method, ratings and legal reference frame

**Rating.** Likelihood (L) and impact (I) are rated H, M or L by the author's judgement (`ASSUMPTION`); no incident data exists. Inherent risk is the rating before any listed mitigation.

| Likelihood / impact | I = H | I = M | I = L |
| --- | --- | --- | --- |
| L = H | High | High | Medium |
| L = M | High | Medium | Low |
| L = L | Medium | Low | Low |

Residual risk is not rated: no control is specified in enough detail to assess it, and none is implemented.

**Threat status.** `needs-approval` means the mitigation depends on a decision by a named role. `candidate-control` means the control is proposed as a requirement and awaits review and a test. `accepted-pending` means the residual risk would need an owner's acceptance, which has not happened.

**Legal reference frame (UU 27/2022).** The articles below were read in the official PDF of Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi on the [BPK legal database page](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) on 2026-12-09. The PDF's text layer has scanning noise in places, so each article was read for meaning and a human reviewer must confirm the wording. Applicability to a given school or foundation is a legal question that is `PENDING`.

| ID | Article | What the text says (paraphrase) | Status |
| --- | --- | --- | --- |
| LEG-I02-01 | Art. 4(2)(e) | "Data anak" (children's data) is specific personal data, alongside health, biometric, genetic, crime-record and personal financial data | VERIFIED |
| LEG-I02-02 | Art. 16(2) | Processing principles: limited and specific, lawful, transparent; purpose-bound; rights guaranteed; accurate; secure; notified; destroyed or deleted after retention or on request; accountable | VERIFIED |
| LEG-I02-03 | Art. 20(1)-(2) | A controller must have a basis; listed bases are explicit consent, contract, legal obligation, vital interests, public-interest task or public service or statutory authority, and other legitimate interests with balancing | VERIFIED |
| LEG-I02-04 | Arts. 21, 22, 24 | Consent-based processing needs prior information (purpose, data type, retention, rights; Art. 21); consent is written or recorded (22(1)) and, if it covers other purposes, distinguishable and plain (22(4)); non-conforming consent is void (22(5)); proof is required (24) | VERIFIED |
| LEG-I02-05 | Art. 25 | Processing of children's data is carried out "secara khusus" (specially), and requires consent of the child's parent and/or guardian in accordance with legislation | VERIFIED; the age defining a "child" is not stated in this article and is `UNVERIFIED` |
| LEG-I02-06 | Arts. 27, 28, 29 | Processing limited and specific, lawful, transparent; in line with purpose; accurate, complete, consistent | VERIFIED |
| LEG-I02-07 | Art. 31 | Controller must keep a record of all processing activities | VERIFIED |
| LEG-I02-08 | Art. 34(1)-(2) | A protection impact assessment is required for processing with high-risk potential, including processing of specific personal data, large-scale processing, systematic evaluation, scoring or monitoring, and automated decisions with significant effect | VERIFIED |
| LEG-I02-09 | Arts. 35, 36, 38, 39 | Controller must secure data (technical measures, security level by nature and risk), keep it confidential, protect it from unlawful processing and from unauthorized access | VERIFIED |
| LEG-I02-10 | Arts. 42, 43, 44, 45 | Controller must end processing at retention end, purpose met or on request (Art. 42); delete (Art. 43); destroy after retention per the archive schedule (Art. 44); and notify the data subject (Art. 45) | VERIFIED |
| LEG-I02-11 | Art. 46 | On a protection failure the controller gives written notice within 3 x 24 hours to the data subject and the authority | VERIFIED |
| LEG-I02-12 | Arts. 5-13, 14 | Rights to information, correction, access and copy, ending or deletion, withdrawing consent, objecting to automated decisions, restriction, redress and portability; Arts. 6 to 11 are exercised by recorded application | VERIFIED |
| LEG-I02-13 | Arts. 30(1), 32(2), 40(2), 41(1) | 3 x 24 hours from receipt for correction, access and copy, stopping after consent withdrawal, and restriction | VERIFIED; matches the interpretation recorded in AWBMS ADR-0010 at `63c018a` |
| LEG-I02-14 | Art. 33 | A controller must refuse access if it would endanger the safety or physical or mental health of the data subject or others, or disclose another person's data | VERIFIED |
| LEG-I02-15 | Art. 53(1) | A data protection officer is required in cases including public-service processing; the BPK page notes constitutional court decision 151/PUU-XXII/2024 on the word "dan" in Art. 53(1)(b) | VERIFIED as a statement on that page; applicability to a school is `UNVERIFIED` |

Not read and therefore `UNVERIFIED`: the government regulations implementing UU 27/2022, PP 71/2019, PP 17/2025 (child protection) and Permenkomdigi 9/2026 (listed in the [reference register](../../REFERENCE-VALIDATION.md) rows REF-21 and REF-22 at metadata level), the text of UU 43/2007 on libraries (existence and status verified on the [BPK page](https://peraturan.bpk.go.id/Details/39968/uu-no-43-tahun-2007); any provision on borrower privacy or school-library duties not read), national school-library standards, sector rules on records retention, and the legal definition of the age of a child.

## 3. System context and trust boundaries

The diagram is placement-neutral. "Authoritative circulation service" stands for the AWBMS backend once admitted (`BLK-I02-01`); frontends are candidates only (Astro for the public OPAC; the staff screen surface has no admitted home, see `BLK-I02-13`) and need contract adaptation (issue #6).

```mermaid
flowchart LR
  subgraph PUB["Internet - untrusted"]
    V["EL-01 Anonymous OPAC visitor"]
  end
  subgraph SCH["School premises - semi-trusted"]
    D["EL-02 Circulation desk device and scanner"]
    PL["EL-03 Paper emergency logbook"]
    M["EL-04 Member at the desk"]
  end
  subgraph ADM["Administration"]
    A["EL-05 School administrator"]
    U["EL-06 Auditor"]
  end
  subgraph FE["Frontends - candidates"]
    OP["EL-07 Public OPAC page"]
    SF["EL-08 Staff screens"]
  end
  subgraph SVC["Authoritative circulation service - TB-02"]
    API["EL-09 Request handling and authorization"]
    subgraph TEN["School boundary - TB-03"]
      DB[("DS-01 Loans, copies, members reference")]
      AU[("DS-02 Audit entries")]
      PR[("DS-03 Public availability projection")]
    end
    LG[("DS-04 Logs, traces, metrics")]
    BK[("DS-05 Backups")]
  end
  subgraph OPS["Platform operation - TB-04"]
    OPR["EL-10 Platform operator"]
  end
  V -->|"DF-01"| OP
  OP -->|"DF-02 availability only"| PR
  M --> D
  D -->|"DF-03"| SF
  SF -->|"DF-04 staff session"| API
  A -->|"DF-05"| SF
  U -->|"DF-06"| SF
  API <-->|"DF-07"| DB
  API -->|"DF-08"| AU
  DB -->|"DF-09 derive"| PR
  API -->|"DF-10"| LG
  DB -->|"DF-11"| BK
  D -.->|"DF-12 outage"| PL
  OPR -->|"DF-13"| DB
```

The diagram shows that the public OPAC reads only a derived projection, that every staff request passes one authorization point before the school-bounded stores, and that the paper logbook and the operator are paths outside the normal request flow.

| Boundary | Description |
| --- | --- |
| TB-01 | Internet to the public OPAC: anonymous, hostile by default |
| TB-02 | Frontends and desk devices to the authoritative service: authenticated staff session, server-side policy on every request |
| TB-03 | School to school inside the shared service: no cross-school access even if one layer fails |
| TB-04 | Platform operators to tenant data: no routine read access |
| TB-05 | Service to backups and telemetry: personal data must not leak into either |

## 4. Data inventory and classification

Classification uses the five-level vocabulary of the AWBMS privacy analysis at `63c018a` (Public, Internal, Confidential, Restricted-personal, Secret-credential), plus its overlay for specific personal data. "Per-column classification is completed at step 5" (issue #5) and these rows are only the starting point. "Specific" below means children's data under Art. 4(2)(e) (LEG-I02-01).

| ID | Data | Subject | Source | Purpose | Class | Minimization (CANDIDATE) |
| --- | --- | --- | --- | --- | --- | --- |
| DPI-I02-01 | Opaque member reference | Member | Identity source (group A) | Link loans to a member | Restricted-personal (specific if child) | Circulation stores the reference only, not name or class; the name is resolved for display from the identity source |
| DPI-I02-02 | Member name, class, photo | Member | Identity source | Recognize the member at the desk | Restricted-personal (specific if child) | Not copied into circulation records; shown only for the task in progress and only during a staff session (`REQ-I02-062`); never in logs |
| DPI-I02-03 | Membership status and category | Member | Admin or identity source | Eligibility and limits | Restricted-personal | Status and category only; no reason for suspension |
| DPI-I02-04 | Copy code, title reference, current status, condition | None | Catalogue (I01) | Identify the item | Internal | No personal data in the copy record itself; shelf location allowed; the history of status changes is `DPI-I02-18`, which does carry a staff reference |
| DPI-I02-05 | Active loan (member reference, copy, loan date, due date, staff reference) | Member, staff | Created by lending | Run circulation; find overdue | Restricted-personal (specific if child) | Exists only while the loan is active, then moves to history |
| DPI-I02-06 | Loan history (closed loans) | Member | Active loans on closing | Settle disputes and loss follow-up; circulation counts | Restricted-personal (specific if child); sensitive in effect | Keep member-linked only for a short period, then keep counts without the member |
| DPI-I02-07 | Refusal record (reason code, opaque references) | Member, staff | Refused request | Detect desk problems | Restricted-personal | Reason code and opaque reference; short retention |
| DPI-I02-08 | Override reason | Member, staff | Librarian entry | Accountability | Restricted-personal | Coded reason first (lists `PAR-I02-07`, `08`, `11` in the PRD); free text discouraged because it may contain personal facts; excluded from logs |
| DPI-I02-09 | Staff identity and actions | Staff | Identity source | Accountability | Restricted-personal | Opaque staff reference in audit |
| DPI-I02-10 | Audit entries | Staff, member | Each operation | Traceability | Restricted-personal | Reference the loan, not the member (`OQP-I02-02`) |
| DPI-I02-11 | Public availability projection | None | Derived | OPAC | Public | Title, availability, number of available copies; no dates, no member |
| DPI-I02-12 | OPAC request records (client address, query) | Visitor | Edge, logs | Abuse control | Restricted-personal (an address can identify) | Short retention; query text not stored with an address |
| DPI-I02-13 | Idempotency keys and request metadata | Staff | Client | Safe retry | Internal | Opaque keys, never containing member data; may stay on the desk device for a retry because they are not member data (`REQ-I02-045`, `050`); expire (AWBMS `REQ-039` uses 24 hours, `VERIFIED` at `63c018a`); retention `RET-I02-15`; a refused request leaves no key (PRD `REQ-I02-067`) |
| DPI-I02-14 | Paper emergency logbook | Member | Staff note | Outage continuity | Restricted-personal (specific if child) | Copy code and member code only; locked storage; disposal after entry |
| DPI-I02-15 | Data-subject request records | Requester | Intake | Evidence of handling | Restricted-personal | Minimal; separate retention |
| DPI-I02-16 | Backups | All above | Backup job | Recovery | Same as source | Encrypted; erasure not reintroduced (AWBMS `REQ-044`, `VERIFIED` at `63c018a`) |
| DPI-I02-17 | Lookup record (actor, time, key type; no key value) | Staff | Lookup without a card | Accountability for finding members | Restricted-personal | Never the key value or name (`REQ-I02-056`); retention `RET-I02-11` |
| DPI-I02-18 | Copy status history (copy code, old and new status, reason code, time, acting staff reference, opaque loan reference) | Staff | Each copy status change | Trace lost, found and restored copies | Restricted-personal (a staff reference); no member data | Reason code only; no member reference and no free text; the opaque loan reference links indirectly to a member while the loan exists and goes when the loan's member reference is removed or the row is purged; retention `RET-I02-13` (G1) |
| DPI-I02-19 | History-view record (staff reference, time, and a member reference only if the owner chooses it under `OQP-I02-08`) | Staff, member | Each view of a member's loan history | Detect browsing of children's history | Restricted-personal (specific if child, when a member reference is kept) | Only if `OQP-I02-08` option 3 is chosen; retention `RET-I02-14` aligned to `RET-I02-02` (G3) |

### 4.1 Why reading history of a minor is sensitive in effect

A borrowing record is a record of what a person chose to read. Even where no single title is "sensitive", titles can indicate religion, health, family circumstances, sexuality, beliefs or learning difficulty, and a child may be reading material that a guardian, teacher or peer would judge. In a small school the combination of title, date and class can single out one child. Children are less able to assess or object to this use. The law treats children's data as specific personal data (LEG-I02-01) and Art. 34(2)(b) lists processing of specific personal data among the high-risk cases (LEG-I02-08), so this analysis is written as a candidate DPIA input even though the data is not "health" or "biometric" data. Whether and how the duty applies to a given school or foundation is `PENDING` with the privacy or legal reviewer. The proportionate response proposed here is minimization by design: keep only what circulation needs, only as long as it needs it, visible to as few roles as possible, and never reused for another purpose.

## 5. Purposes and lawful basis candidates

### 5.1 Purpose limitation

| ID | Purpose (CANDIDATE) | Data used | Allowed |
| --- | --- | --- | --- |
| PUR-I02-01 | Operate lending and return | DPI-01, 03, 04, 05 | Yes |
| PUR-I02-02 | Follow up overdue and lost items by a human | DPI-05, 06 | Yes, by designated staff |
| PUR-I02-03 | Accountability and audit of operations | DPI-09, 10, 07, 08, 17 | Yes |
| PUR-I02-04 | Show public availability | DPI-11 | Yes |
| PUR-I02-05 | Aggregate service statistics (counts of loans per copy or per class group) | DPI-06 without member | Yes, small groups suppressed |
| PUR-I02-06 | Answer data-subject requests | DPI-15 and the subject's records | Yes |
| PUR-I02-X | Discipline, grading, counselling, profiling, recommendations, marketing, sharing with third parties, any member-level analytics | Any | No (`REQ-I02-025`); a disclosure demanded by law goes through the school's legal process, not through a product feature |

### 5.2 Lawful basis candidates

Controller and processor roles are not yet allocated between the school, the foundation and the platform operator (`BLK-I02-10`, `OQP-I02-06`). Art. 20(2) lists the possible bases (LEG-I02-03). The candidates below are proposals for the privacy or legal reviewer; none is decided.

| ID | Candidate basis | Fit for circulation records | Concerns |
| --- | --- | --- | --- |
| LB-I02-01 | Explicit consent (Art. 20(2)(a)); for a child, consent of parent or guardian (Art. 25(2)) | Needed in any case for child data per Art. 25(2) as read; recorded and provable (Arts. 22, 24) | Withdrawal (Art. 9, Art. 40) would stop lending for that child; guardians may not respond; consent must not be bundled with enrolment unfairly |
| LB-I02-02 | Public service or statutory task (Art. 20(2)(e)) | May suit a public school providing a library service by law | Whether a given school is covered, and whether the library duty is statutory, is `UNVERIFIED`; private schools may not qualify |
| LB-I02-03 | Contract (Art. 20(2)(b)) | Possible for a private school with an enrolment agreement that includes library services | The agreement terms are unknown; Art. 23 voids clauses that request processing without valid explicit consent |
| LB-I02-04 | Legitimate interests with balancing (Art. 20(2)(f)) | Could cover minimal circulation records | Balancing against a child's interests is delicate; reading history is the data most likely to tip it |

Options for the approach (`OQP-I02-01`), recommended first:

1. Treat guardian consent (per Art. 25(2) as read) as the baseline for member-linked records of children, collected once by the school with the plain-language information of Art. 21, recorded and withdrawable, and ask counsel whether a second basis from the list is also needed or can substitute. This is the most conservative reading of the text.
2. Rely on a public-service or contract basis for the narrow active-loan record and use consent only for anything optional. Cheaper to run, but depends on a legal opinion that Art. 25(2) does not apply separately.
3. Collect no member-linked history for children at all: store active loans only, keep counts after return. Strongest privacy; weakens loss follow-up and dispute handling.

Whatever is chosen: the approval is `PENDING` (privacy or legal reviewer, process owner, controller) and `BLK-I02-09`, `BLK-I02-10` and `BLK-I02-11` apply.

## 6. Retention candidates and data lifecycle

AWBMS audit rows are append-only and are purged by retention class from their creation time, never per row (AWBMS ERD and data dictionary at `63c018a`, `RC-04`, `VERIFIED` 2026-12-10); I02 therefore cannot make one audit row expire earlier than the rest. Retention values are `(set by owner; not yet set)` throughout: the process owner and the privacy or legal reviewer decide, and `REQ-I02-040` blocks member-linked history until a school has set them. The rationale column states the principle that should size the period, not a number. AWBMS values at `63c018a` (audit 2 years, operational logs 30 days, idempotency keys 24 hours, from its PRD `PD-11` and `REQ-039`, "subject to legal review") are upstream platform defaults to be reconciled, not decisions for I02.

| ID | Data class | Candidate period | Rationale | Trigger and disposal |
| --- | --- | --- | --- | --- |
| RET-I02-01 | Active loan | While the loan is active | Needed to run circulation | Loan closes: move to history |
| RET-I02-02 | Closed loan, member-linked | `(set by owner; not yet set)` | Shortest period that supports return disputes and lost-copy follow-up; shorter for minors | End of period: remove the member reference, keep non-identifying counts (`REQ-I02-039`) |
| RET-I02-03 | Circulation counts without member | `(set by owner; not yet set)` | Collection management; no personal data | Review at school-year end |
| RET-I02-04 | Refusal record | `(set by owner; not yet set)` | Only long enough to detect desk problems | Delete |
| RET-I02-05 | Override record | `(set by owner; not yet set)` | Accountability; may be longer than loan history | Delete; no member reference once RET-I02-02 ends |
| RET-I02-06 | Audit entries | `(set by owner; not yet set)`; reconcile with the AWBMS platform audit period | Accountability; immutability within the period (`REQ-I02-031`) | Delete after period; entries must not identify a member after RET-I02-02 (`REQ-I02-044`); AWBMS audit rows expire by class, not per row, so entries hold no member reference (`AUD-I02-03`, G9) |
| RET-I02-07 | OPAC request records | `(set by owner; not yet set)` | Abuse control only | Delete or aggregate |
| RET-I02-08 | Paper emergency logbook | `(set by owner; not yet set)` | Bridge to late entry | Destroy after the late entry is reviewed (`SOP-I02-05`) |
| RET-I02-09 | Data-subject request records | `(set by owner; not yet set)` | Evidence of handling | Delete after closure period |
| RET-I02-10 | Backups | `(set by owner; not yet set)` | Recovery | Expire; erasure ledger prevents return of erased data |
| RET-I02-11 | Lookup records | `(set by owner; not yet set)` | Accountability for lookups; may follow the override record | Delete |
| RET-I02-12 | Membership record (member reference, category, status; `DPI-I02-01`, `03`) | `(set by owner; not yet set)` | Needed while the person is a member and for return after the membership ends (`REQ-I02-018`); decide whether it ends with membership or with the last closed loan | End of period: remove the member reference and the category, keep nothing that identifies the member (G1) |
| RET-I02-13 | Copy status history (`DPI-I02-18`) | `(set by owner; not yet set)` | Accountability for lost, found and restored copies; carries a staff reference, so not unlimited | Delete or remove the staff reference after the period (G1) |
| RET-I02-14 | History-view record (`DPI-I02-19`; exists only under `OQP-I02-08` option 3) | `(set by owner; not yet set)`; aligned to `RET-I02-02` | A member reference in it must not outlive the closed loans it concerns | Remove the member reference with `RET-I02-02`; delete the record after its own period (G3) |
| RET-I02-15 | Idempotency keys and stored outcomes (`DPI-I02-13`) | 24 hours (the AWBMS platform value; `PAR-I02-13` in the PRD) | Safe retry only | Expire; a refused request stores nothing (G2, G7) |

A legal hold suspends disposal and is itself audited (AWBMS `REQ-042` at `63c018a`, `VERIFIED`; whether and when AWBMS admits the domain is `BLOCKED` on `BLK-I02-01`).

| Stage | Candidate rule |
| --- | --- |
| Collection | Only the fields of section 4; information given to members and guardians before processing (Art. 21 as read); no collection of reading preferences |
| Use | Only for the purposes of PUR-I02-01 to 06 |
| Sharing | No third-party sharing; no transfer to guardians or other functions in the first slice |
| Storage | Within the authoritative service only; no member-linked data on desk devices after the session (`REQ-I02-045`) |
| Disposal | By the retention rules above; the loan reference is removed, counts remain |
| Erasure on request | Through the rights path (section 11); backups must not reintroduce erased data |
| Non-production | Synthetic data only |

## 7. Access model candidates

This is input to issue #5 (permission and row-level policy), not a matrix. Default is deny. Each row is a `CANDIDATE`; `PAR-I02-06` lets the school designate who sees history.

| ID | Role | Active loans | Closed loan history | Audit | Config and members | Export |
| --- | --- | --- | --- | --- | --- | --- |
| ACC-I02-01 | Pustakawan (librarian) | Own school, needed at the desk; opening the overdue list and lookup without a card are recorded (`REQ-I02-061`, `056`); a member's active loans are shown on request (`REQ-I02-065`) and not recorded under the first option of PRD `OQ-I02-10`; "loan history" means closed loans, not active ones | Only if designated; each view recorded (`REQ-I02-053`) | No | No | No |
| ACC-I02-02 | Teacher as member | Own loans only | Own only (deferred) | No | No | No |
| ACC-I02-03 | Student as member | Own loans only (deferred) | Own only (deferred) | No | No | No |
| ACC-I02-04 | Guardian | None in the first slice | None in the first slice (`OQP-I02-03`) | No | No | No |
| ACC-I02-05 | Admin sekolah | Counts, overdue list (openings recorded, `REQ-I02-061`) and a member's active loans of the own school (`REQ-I02-065`; G8, CANDIDATE) | Only if designated | Own school's configuration changes | Yes: policy and membership status | None in the first slice; only the platform data-subject path unless the owner designates a role (`REQ-I02-048`, PRD `OQ-I02-16`) |
| ACC-I02-06 | Auditor | No member names | No | Read, pseudonymous | No | No |
| ACC-I02-07 | Platform operator | No by default | No by default | No by default | Platform only | No; time-limited recorded grant only (`REQ-I02-047`) |
| ACC-I02-08 | Anonymous visitor | Projection only | No | No | No | No |

**Copy status changes (G8, CANDIDATE).** The librarian may record a copy lost, found or restored (`REQ-I02-021`, `057`, `058`), each audited (`REQ-I02-029`). The #5 data design (I02-04) also gives these three operations to the school administrator, so that a school with one librarian still has a second holder; this document records that as a candidate and asks the owner in `OQP-I02-09` whether to keep it. The auditor and the teacher, student and guardian rows have none of them.

Revocation: a staff member's access ends when their library role is revoked (`REQ-I02-046`), and membership suspension applies to requests after the change (`REQ-I02-014`).

## 8. OPAC public projection rules

| ID | Rule (CANDIDATE) | Trace |
| --- | --- | --- |
| OPR-I02-01 | The OPAC reads a derived projection, never the master circulation records | `REQ-I02-033`, `THR-I02-015` |
| OPR-I02-02 | Allowed fields: title metadata, whether any copy is available, the number of available copies, shelf location | `REQ-I02-033` |
| OPR-I02-03 | Prohibited fields: member identifier or name, loan date, due date, staff, copy code, any per-copy timeline | `REQ-I02-034` |
| OPR-I02-04 | No due dates in the public view, because with few copies they enable inference about one member (`OQP-I02-04`) | `REQ-I02-034` |
| OPR-I02-05 | Public responses, caches and logs contain no member data and no session identifiers | `REQ-I02-034`, `041` |
| OPR-I02-06 | Anonymous requests are rate limited per client | `REQ-I02-036` |
| OPR-I02-07 | Each school's catalogue is separate; no public cross-school union view in the first slice | `REQ-I02-032` |
| OPR-I02-08 | Projection freshness is bounded by a period `(set by owner; not yet set)` | `REQ-I02-035` |

Residual inference risk: a visitor who watches one title's availability change and knows who was at the desk may still infer something. This is `accepted-pending` and is reduced, not removed, by OPR-I02-04.

## 9. Audit requirements

| ID | Requirement (CANDIDATE) | Trace |
| --- | --- | --- |
| AUD-I02-01 | Record, in the same atomic outcome as the change: loan, return, copy status change (including recording a lost copy as found), override, library policy change | `REQ-I02-029` |
| AUD-I02-02 | Each entry names school, acting staff reference, operation, target identifiers (loan or copy), outcome, reason code and a correlation identifier | `REQ-I02-029` |
| AUD-I02-03 | Entries of accepted operations reference the loan, not the member, so that removing the member reference from the loan record also removes the link (`OQP-I02-02`); refusal entries are covered by `AUD-I02-11` | `REQ-I02-044` |
| AUD-I02-04 | Entries never hold names, free-text personal facts, tokens or secrets | `REQ-I02-041` |
| AUD-I02-05 | Refused requests are recorded with a reason code and without the member's name | `REQ-I02-030` |
| AUD-I02-06 | Each view of a member's loan history (closed loans) is recorded with actor and time, and each export is recorded; whether the view record also holds a member reference is open (`OQP-I02-08`) | `REQ-I02-053`, `048` |
| AUD-I02-07 | Entries cannot be changed or deleted by any principal during retention; an attempt is itself recorded | `REQ-I02-031` |
| AUD-I02-08 | Auditors read pseudonymously; reading the audit is itself recorded | `REQ-I02-054` |
| AUD-I02-09 | Operator access to member-linked data is by time-limited grant, recorded | `REQ-I02-047` |
| AUD-I02-10 | Each lookup without a card and each opening of the overdue list is recorded without key values or member names; the active-loan check inside a lending request is recorded as part of that request (`OQ-I02-10` in the PRD) | `REQ-I02-056`, `061`, `029`, `030` |
| AUD-I02-11 | Refusal audit entries hold school, staff reference, operation and reason code, and no member reference, because AWBMS audit rows expire by class, not per row; member-linked refusal facts live only in the refusal record (`DPI-I02-07`, `RET-I02-04`) (G9) | `REQ-I02-030`, `044` |

## 10. Threat register

STRIDE categories: S spoofing, T tampering, R repudiation, I information disclosure, D denial of service, E elevation of privilege. "L/I" is likelihood and impact. Mitigation text is a candidate; the requirement it traces to is in the sibling PRD. All ratings are the author's `ASSUMPTION`.

| ID | Cat | Threat | L/I | Risk | Candidate mitigation | Trace | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| THR-I02-001 | S | Staff credential shared or stolen, or still valid after the staff member left | M/H | High | Individual accounts; revocation takes effect quickly; every action attributed | REQ-I02-003, 029, 046 | candidate-control |
| THR-I02-002 | S | A member borrows using another member's identity to hide reading or to put overdue items on someone else | M/M | Medium | Desk identity check (`SOP-I02-02` step 1a); lookup without a card limited and recorded; audit of who lent | REQ-I02-029, 055, 056; SOP-I02-02 | needs-approval (process owner) |
| THR-I02-003 | S | Requests from an unauthorized client or device that holds a stolen staff session | L/H | Medium | Server-side authorization on every request; no member data kept on devices | REQ-I02-003, 045 | candidate-control |
| THR-I02-004 | S | Someone poses as a guardian to obtain a child's reading data through a rights request | M/H | High | Verify the relation before release; deny by default; record the request | REQ-I02-038, 037, 053 | needs-approval |
| THR-I02-005 | T | Insider edits or deletes loan or audit records to hide a loss or an override | L/H | Medium | Immutable audit; no override of the invariant | REQ-I02-031, 029, 013 | candidate-control |
| THR-I02-006 | T | Two simultaneous requests create two active loans for one copy | M/H | High | One-active-loan guarantee under concurrency; durable store before confirmation | REQ-I02-001, 026 | candidate-control |
| THR-I02-007 | T | Back-dated late entries used to erase overdue status or hide loans | L/M | Low | Late entries are marked, reasoned, audited and subject to the invariant | REQ-I02-028, 029 | candidate-control |
| THR-I02-008 | T | An idempotency key is replayed or reused to change an outcome | L/M | Low | Same key and content returns the original result; different content is refused | REQ-I02-005, 006 | candidate-control |
| THR-I02-009 | T | Public availability is stale or manipulated | M/L | Low | Bounded freshness; projection derived only from authoritative records | REQ-I02-035, 033 | candidate-control |
| THR-I02-010 | T | The paper logbook is altered, lost or photographed | M/M | Medium | Locked storage; copy and member codes only; review and destroy after late entry | REQ-I02-028; SOP-I02-05 | needs-approval (process owner) |
| THR-I02-011 | R | Staff denies a loan, return or status change | M/M | Medium | Attributed audit | REQ-I02-029, 003 | candidate-control |
| THR-I02-012 | R | An override is made without a genuine reason | M/M | Medium | Mandatory coded reason; reviewed by the administrator; recorded | REQ-I02-012, 029, 030 | candidate-control |
| THR-I02-013 | R | Dispute about whether a loan was recorded after a dropped connection | H/L | Medium | Confirm only after durable storage; unknown outcome is shown; safe retry; recovery when the request code is lost | REQ-I02-026, 027, 050, 059, 060 | candidate-control |
| THR-I02-014 | I | Staff or a client of one school reads another school's loans or copies | M/H | High | Isolation that holds even if one layer fails; denial without revealing existence | REQ-I02-032, 002, 023 | candidate-control |
| THR-I02-015 | I | OPAC reveals identity, or allows inference of one member's borrowing | M/H | High | Projection rules OPR-I02-01 to 05 | REQ-I02-033, 034 | candidate-control; residual accepted-pending |
| THR-I02-016 | I | Desk screen, overdue list or an announcement exposes borrowing to bystanders | H/M | High | Show only what the task needs and clear it when the task ends; no public announcements; SOP steps on screen position and direct contact | REQ-I02-062, 023, 061, 043; SOP-I02-02, 06 | needs-approval (process owner); `BLK-I02-12` |
| THR-I02-017 | I | An insider browses a child's reading history without need | M/H | High | Designated roles only; every view of closed-loan history recorded; periodic audit review; the per-member active-loan view is school-scoped and its recording is open (PRD `OQ-I02-10`) | REQ-I02-037, 053, 029, 065 | candidate-control |
| THR-I02-018 | I | Function creep: history used for discipline, profiling or passed to third parties | M/H | High | Purpose limitation; no feed to other functions; disclosures by legal process only | REQ-I02-025, 037, 048 | candidate-control |
| THR-I02-019 | I | Logs, traces, metrics, error messages or analytics hold member data | M/H | High | Keep personal data out of telemetry; canary tests | REQ-I02-041, 034 | candidate-control |
| THR-I02-020 | I | Identifiers in URLs, idempotency keys or cache keys leak through logs and caches | M/M | Medium | Opaque keys and identifiers; no member data in request addressing | REQ-I02-034, 041 | candidate-control |
| THR-I02-021 | I | Real data enters non-production systems, screenshots, research notes or this repository | M/H | High | Synthetic data only; research notes kept outside the repository with codes | REQ-I02-041; organizational | needs-approval |
| THR-I02-022 | I | A bulk export or report exposes many members' history | M/H | High | Export only for designated roles and recorded; aggregates suppress small groups | REQ-I02-048, 037, 053 | candidate-control |
| THR-I02-023 | I | Member data left on a shared desk device or a kiosk | M/M | Medium | Nothing member-linked persists after the session | REQ-I02-045 | candidate-control |
| THR-I02-024 | I | An operator or administrator with platform access reads member-linked data | L/H | Medium | No routine access; time-limited recorded grant | REQ-I02-047 | candidate-control (platform capability `BLOCKED` on `BLK-I02-01`) |
| THR-I02-025 | I | Backups or restores reintroduce history that should be gone | M/H | High | Erasure is not undone by restore; dissociation applies to copies | REQ-I02-039, 040, 052 | candidate-control |
| THR-I02-026 | D | OPAC scraping or flooding slows the desk | M/M | Medium | Per-client rate limit; separate public path; clear message for the visitor | REQ-I02-036, 042, 064 | candidate-control |
| THR-I02-027 | D | Connectivity or service loss halts lending | H/M | High | Safe retry, outage procedure, late entry | REQ-I02-027, 028, 042, 050; SOP-I02-05 | needs-approval; `BLK-I02-08` |
| THR-I02-028 | D | A member or script hoards many copies to block others | L/M | Low | Category loan limits; audit | REQ-I02-010, 029 | candidate-control |
| THR-I02-029 | E | A librarian uses an override to bypass eligibility beyond policy or to bypass the invariant | M/H | High | Override only for limit and overdue, with reason; never for the invariant | REQ-I02-012, 013 | candidate-control |
| THR-I02-030 | E | Client-side checks are trusted and the interface is called directly to skip rules | M/H | High | All rules enforced by the service | REQ-I02-003, 001, 009 | candidate-control |
| THR-I02-031 | E | An administrator changes policy or membership to enable improper lending without trace | L/M | Low | Policy changes are audited | REQ-I02-029, 014 | candidate-control |
| THR-I02-032 | E | A role defined across schools, for example at foundation level, widens access beyond intent | L/H | Medium | Roles are school-bound; cross-school views are aggregate only | REQ-I02-032, 002 | needs-approval |
| THR-I02-033 | I | Lookup without a card is used to browse members or to test whether a person is a member | M/M | Medium | Lookup only by keys the school designates, own school only, recorded without key values; may be switched off | REQ-I02-055, 056, 037 | needs-approval (process owner); `OQ-I02-08` |
| THR-I02-034 | T | Restoring a damaged copy or recording a lost copy as found is used to hide a loss or to put an unfit copy back | M/M | Medium | Restoration only by authorized staff with a coded reason; found copy not lendable until restored; audited; a closed loan is never reopened | REQ-I02-057, 058, 029, 013 | candidate-control |
| THR-I02-035 | S | A person who staffs two schools holds two identities (`DEC-008`): a session stays open at the wrong desk, or revocation in one school misses the other | M/M | Medium | Per-identity revocation; school-bound sessions; federation of staff identity is an open owner question | REQ-I02-046, 003, 032, 060 | needs-approval; `OQP-I02-07` |
| THR-I02-036 | I | The same-member confirmation after a lost request code is used to learn who holds a copy | L/M | Low | Confirm only when the request names the holder; otherwise the generic refusal; requests are recorded | REQ-I02-059, 029, 030 | candidate-control; `OQ-I02-09` in the PRD |

Summary: 36 threats; 15 rated High at the inherent level, none mitigated by an implemented control. No threat is closed. `THR-I02-033` to `036` were added in v0.3.0 from step-4 findings (`UXF-I02-04`, `05`, `06`, `12`) and are rated Medium or Low by the author's assumption.

## 11. Data-subject rights path

The controller is expected to be the school or foundation and the platform operator its processor (`OQP-I02-06`, `BLK-I02-10`; role allocation under UU 27/2022 is `UNVERIFIED`). For a child the guardian acts; whether and when a child may act alone depends on the age rule (`UNVERIFIED`).

| Right | Basis (Art.) | Time limit | What I02 must make possible | Gap |
| --- | --- | --- | --- | --- |
| Information | 5, 21 | None stated | Plain-language notice of purpose, data, retention and rights | Notice text not drafted |
| Correction | 6, 30 | 3 x 24 hours | Correct membership or loan data errors | Who may correct |
| Access and copy | 7, 32 | 3 x 24 hours | Provide the subject's circulation data and the processing trail (Art. 32(1)); refuse if it would endanger or expose another (Art. 33) | Verification of guardian |
| End, delete, destroy | 8, 42, 43, 44 | None stated in the articles read | Remove the member reference and linked records, subject to a legal hold; AWBMS `REQ-043` uses 14 days (owner value) as a platform default to reconcile | Backup interaction |
| Withdraw consent | 9, 40 | 3 x 24 hours to stop | Stop member-linked processing; lending for that member then needs another route | Service impact for children |
| Restrict | 11, 41 | 3 x 24 hours | Mark data as stored but unused | Mechanism |
| Object to automated decisions | 10 | Deferred to regulation | The slice has no automated consequential decision (`REQ-I02-025`); overdue refusal is overridable | None |
| Portability | 13 | None stated | Export in a structured form | Format |
| Complaint or redress | 12 | n/a | Out of system | School procedure |

Rights under Arts. 6 to 11 are exercised by recorded application, electronic or not (Art. 14). The 3 x 24 hours limits follow the reading of AWBMS ADR-0010 at `63c018a`, whose reading of Arts. 30, 32, 40 and 41 was confirmed against the official text on 2026-12-09.

| Step | Action | Role |
| --- | --- | --- |
| DSR-I02-01 | Receive the application at the school, record it and start the clock (organizational; the platform record is made by the privacy officer, AWBMS `RB-33`) | School administrator; privacy officer for the platform record |
| DSR-I02-02 | Verify the requester: the member, or the guardian's relation to the child, without confirming that data exists (platform verification by the privacy officer, `RB-33`; the verifier does not execute, `SOD-04`) | School administrator (at the school); privacy officer (platform) |
| DSR-I02-03 | Scope to one school; a person in two schools is two requests | School administrator |
| DSR-I02-04 | Find every location: records, history, audit, projections, backups, paper logbook | Privacy officer or administrator |
| DSR-I02-05 | Check legal holds and the exceptions of Art. 33 | Privacy officer |
| DSR-I02-06 | Execute: export and erasure through the AWBMS privacy officer role (a platform role, not a school role; `SOD-04`); candidate: I02 tables not yet registered with the platform behaviour; correction and restriction by the administrator | Privacy officer; administrator with operator help |
| DSR-I02-07 | Respond within the limit and notify (Art. 45 for deletion) | Administrator |
| DSR-I02-08 | Record the handling without personal data in the record | Administrator |

The export that satisfies a request for access or portability is therefore the platform data-subject export executed by the privacy officer role; the school has no export screen of its own in the first slice (G5, PRD `REQ-I02-048`, `OQ-I02-16`; AWBMS authorization matrix `RB-33`, `RB-34`, `TR-05` at `63c018a`, `VERIFIED` 2026-12-10).

## 12. Cross-school, insider and offline or kiosk risks

**Cross-school (tenant) risks.** A shared service serves many schools, and a foundation may own several. Risks: reading another school's loans or copies by identifier (`THR-I02-014`); roles that span schools (`THR-I02-032`); a student who transfers (group A05) bringing history to the new school, which must not happen; one person who is a member in two schools; a person who staffs two schools and so holds two identities under `DEC-008` (`THR-I02-035`, `OQP-I02-07`); foundation-level reports that reveal small groups; a public union catalogue that leaks which school holds a book. Candidate stance: roles are school-bound; reports above school level are aggregate with small-group suppression; a transfer does not move history; no union catalogue in the first slice. Planned tests: `TST-I02-002`, `023`, `032`.

**Insider risk.** Insiders are the librarian who is curious about a student, a teacher who asks a librarian to look, an administrator who exports everything, a former staff member whose access lingers, and a platform operator or database administrator. Candidate stance: reading history is visible only to designated roles; every view and export is recorded; the audit is immutable and reviewed periodically; operator access is by time-limited grant; revocation is prompt. Planned tests: `TST-I02-031`, `037`, `046` to `048`.

**Offline and kiosk risks.** A desk device may be shared and stolen. An offline queue would become a second writer and could create two loans for one copy, which the blueprint rules out ("offline is resilience, not permission for dual writers"; a local store with separate authority needs an ADR and restore evidence). A paper emergency logbook holds member data outside any control. A future self-service kiosk (group I04, deferred) exposes the screen to bystanders. Candidate stance: no confirmation without durable storage (`REQ-I02-026`); nothing member-linked kept on the device (`REQ-I02-045`); outage handled by retry and a marked late entry (`REQ-I02-027`, `028`, `050`); the logbook is a controlled paper record with its own retention (`RET-I02-08`). The connectivity profile is `BLOCKED` on `BLK-I02-08`.

## 13. DPIA-style analysis

### 13.1 Processing description

| Activity | What happens | Who decides purposes | Systems |
| --- | --- | --- | --- |
| A. Circulation | Staff record loans and returns for members | School (likely controller; `OQP-I02-06`) | Authoritative service; desk devices |
| B. Overdue follow-up | Staff list late loans and contact borrowers | School | Same |
| C. Audit | Operations are recorded for accountability | School and platform operator | Audit store |
| D. Public OPAC | Visitors see availability | School | Projection; public page |
| E. Rights handling | Members or guardians ask about their data | School | Intake and records |

### 13.2 Necessity and proportionality

| Activity | Necessity | Minimization proposed | Proportionality concern |
| --- | --- | --- | --- |
| A | A loan must link a member and a copy to enforce the single-loan and eligibility rules | Opaque reference; no names in records | Closed-loan history is not needed for the invariant; justify its period |
| B | Staff need to know who holds late items | Active loans only; no public announcement | Lists may be seen by bystanders |
| C | Accountability needs actor and target | Reference the loan not the member | Immutability conflicts with erasure (`OQP-I02-02`) |
| D | Availability is a public service need | Title and count only | Small-school inference |
| E | Law requires the rights path | Minimal request records | Verifying guardians |

### 13.3 Risks to data subjects

Likelihood and severity are L, M or H by the author's judgement (`ASSUMPTION`). Measures cite candidate requirements.

| ID | Risk | L | Sev | Inherent | Measures | Status |
| --- | --- | --- | --- | --- | --- | --- |
| DPIA-I02-01 | A durable reading profile of a child builds up | H | H | High | Minimized history, retention, purpose limit; REQ-I02-025, 039, 040 | needs-approval |
| DPIA-I02-02 | Records kept longer than needed | M | M | Medium | Retention set per class; REQ-I02-039, 040 | `BLK-I02-05` |
| DPIA-I02-03 | Disclosure through the public OPAC | M | H | High | OPR-I02-01 to 08; REQ-I02-033, 034 | candidate-control |
| DPIA-I02-04 | Insiders browse a child's history | M | H | High | Designated roles, recorded views; REQ-I02-037, 053 | candidate-control |
| DPIA-I02-05 | History used for discipline or profiling | M | H | High | REQ-I02-025; no feed to other functions | candidate-control |
| DPIA-I02-06 | Guardian sees an older child's reading and harms the child | L | H | Medium | Guardian view deferred; Art. 33 exception considered; `OQP-I02-03` | DEFERRED |
| DPIA-I02-07 | Children cannot understand or refuse consent | H | M | High | Guardian consent per Art. 25(2); plain-language notice; school offers a no-history route (option 3) | needs-approval |
| DPIA-I02-08 | Guardian impersonation or wrong release in a rights request | M | H | High | Verification before release; REQ-I02-038 | needs-approval |
| DPIA-I02-09 | Breach exposes loan data | L | H | Medium | Telemetry hygiene, isolation, backups encrypted; 3 x 24 hours notice (LEG-I02-11); organizational response plan | needs-approval |
| DPIA-I02-10 | Real children's data enters research notes or this repository | M | H | High | Synthetic only; consent and coding in the research protocol | needs-approval |
| DPIA-I02-11 | Foundation aggregation re-identifies small groups | L | M | Low | Small-group suppression; school-bound roles | candidate-control |
| DPIA-I02-12 | Paper logbook exposes members | M | M | Medium | Controlled storage; destroy after late entry | needs-approval |

### 13.4 Conclusion

Not concluded. Art. 34(2)(b) lists processing of specific personal data as a high-risk case that triggers a DPIA (Art. 34(1)-(2) as read, LEG-I02-08); applicability to a given controller is `PENDING`. This document is structured input for the privacy or legal reviewer. It is not the formal assessment, it is not approved by the controller, and the pre-implementation position is the inherent column. The slice proposes data minimization, retention-first enablement and purpose limits so that approval, if given, is on a small and defensible footprint.

## 14. Open questions and options

| ID | Question | Options (recommended first) | Consequence |
| --- | --- | --- | --- |
| OQP-I02-01 | Which lawful basis approach for child members | 1. Guardian consent baseline plus counsel review. 2. Public-service or contract basis for the narrow record. 3. No member-linked history for children. | See section 5.2 |
| OQP-I02-02 | How to reconcile immutable audit with erasing a member's link | 1. Audit references the loan, not the member; erasing the loan's member reference severs the link. 2. Audit holds the member reference and is kept no longer than loan history. 3. Per-member encryption keys destroyed on erasure. | Option 1 is simplest and needs `REQ-I02-044`; option 2 shortens audit; option 3 is complex and a design decision for issue #5 |
| OQP-I02-03 | May guardians see a child's history (later slice) | 1. Not in the first slice; revisit with privacy approval. 2. Summary of overdue items only. 3. Full history. | Option 1 avoids harm to older children; option 3 is the highest risk |
| OQP-I02-04 | May the OPAC show due dates | 1. No. 2. Only a coarse "available from" band. | Option 1 removes an inference path |
| OQP-I02-05 | What age defines a child, and may an older student consent alone | 1. Counsel states the rule before any real data. 2. Treat all students as children. | Option 2 is simpler and conservative |
| OQP-I02-06 | Who is controller and processor | 1. School as controller, foundation and operator as processors by written terms. 2. Foundation as controller. 3. Joint controllers. | Drives rights handling and notification duties |
| OQP-I02-07 | Under `DEC-008` a person who staffs two schools has two identities and `DEC-012` covers guardians only: are staff accounts federated or separate (`UXF-I02-12`; PRD `OQ-I02-11`)? | 1. Federated single login per person, if the owner extends `DEC-012`. 2. Separate accounts per school with desk switching by signing out. 3. Separate accounts plus a written switching and revocation checklist. | Not decided here. Option 1 reduces forgotten credentials but needs an owner decision and an AWBMS capability; options 2 and 3 keep tenants isolated and leave two accounts to revoke (`THR-I02-035`) |
| OQP-I02-08 | Recording each view of a member's history (`REQ-I02-053`) conflicts with audit unlinkability (`REQ-I02-044`): naming the member keeps the member identifiable; actor and time alone weakens detection (G3). Which record? | 1. Actor and time only, in the audit (weaker detection). 2. An opaque membership id in the audit (no per-row expiry, so it cannot be removed later). 3. An I02-owned history-view record with a membership reference, retention aligned to `RET-I02-02` (`DPI-I02-19`, `RET-I02-14`). | Not decided here. Option 1 adds no data; option 2 breaks `REQ-I02-044` for that entry; option 3 keeps both goals and adds a retained record |
| OQP-I02-09 | Should the school administrator hold the copy lost, found and restore operations and a member's active-loan view, as the #5 data design role template has it (G8)? | 1. Yes, as a recorded candidate, so that a one-librarian school has a second holder (matches the data design). 2. Only the librarian, and the administrator on designation. 3. Not the administrator at all. | Not decided here. Option 1 serves small schools and widens who can touch copy status; option 3 leaves a one-librarian school without a second holder (`THR-I02-034`) |

## 15. Approvals needed

All approvals are `PENDING`. None has been requested through any channel by this document, and none is implied.

| ID | Approval | Role that decides | Status |
| --- | --- | --- | --- |
| APR-I02-01 | Process owner confirms purposes, retention scope and access model for the library | Process owner (school library head or principal) | PENDING |
| APR-I02-02 | Lawful basis and the child consent route (`OQP-I02-01`, `OQP-I02-05`) | Privacy or legal reviewer, with the controller | PENDING |
| APR-I02-03 | Retention periods per class (`RET-I02-01` to `15`) | Process owner and privacy or legal reviewer | PENDING |
| APR-I02-04 | DPIA conclusion (section 13.4) and the DPO question (Art. 53) | Privacy or legal reviewer; DPO if appointed | PENDING |
| APR-I02-05 | Threat model review and acceptance of residual risks | Security reviewer | PENDING |
| APR-I02-06 | Controller and processor allocation (`OQP-I02-06`) | School or foundation leadership | PENDING |
| APR-I02-07 | Platform capabilities: audit, operator access grants, retention hooks, admission | AWBMS maintainers (`BLK-I02-01`) | PENDING |
| APR-I02-08 | Independent review of this documentation changeset (DEC-002 in [DECISIONS.md](../../DECISIONS.md)) | Independent reviewer | PENDING |
| APR-I02-09 | Privacy and security review of screen disclosure and member lookup (`REQ-I02-055`, `062`; `THR-I02-016`, `033`) | Process owner with privacy and security reviewers | PENDING |

## 16. Candidate requirement trace

Requirements added by this changeset to the sibling PRD: `REQ-I02-044` (audit unlinkability), `045` (no member data on desk devices), `046` (staff revocation), `047` (operator access), `048` (export); added in v0.2.0 after independent review: `049` (status by text), `050` (safe retry), `051` (policy not configured), `052` (restore), `053` (view recording), `054` (audit reads); added in v0.3.0 from step-4 findings: `055` (lookup without a card), `056` (lookup record), `057` (restore a damaged copy), `058` (found copy), `059` (same-member confirmation), `060` (session ended), `061` (overdue-list openings), `062` (fields shown on a screen), `063` (accessibility level), `064` (OPAC messages), `065` (a member's active loans), `066` (screen cleared when the task ends); added in v0.4.0 from step-5 findings: `067` (a refused request is evaluated afresh), `068` (a repeated return after the key period), `069` (a status change that is not allowed). Existing requirements are traced from the threat register. Every threat has at least one requirement or an organizational control; the organizational controls (`THR-I02-002`, `010`, `016`, `021`, `035`) need the process owner and appear in the SOP.

| Requirement | Threats | Test |
| --- | --- | --- |
| REQ-I02-001 | THR-I02-006, 030 | TST-I02-001 |
| REQ-I02-002, 032 | THR-I02-014, 032 | TST-I02-002, 032 |
| REQ-I02-003 | THR-I02-001, 003, 011, 030 | TST-I02-003 |
| REQ-I02-025 | THR-I02-018 | TST-I02-025 |
| REQ-I02-031 | THR-I02-005 | TST-I02-031 |
| REQ-I02-033, 034 | THR-I02-009, 015, 020 | TST-I02-033, 034 |
| REQ-I02-037, 053 | THR-I02-004, 017, 022 | TST-I02-037, 053 |
| REQ-I02-039, 040 | THR-I02-025; DPIA-I02-01, 02 | TST-I02-039, 040 |
| REQ-I02-041 | THR-I02-019, 020, 021 | TST-I02-041 |
| REQ-I02-044 | THR-I02-025; `OQP-I02-02` | TST-I02-044 |
| REQ-I02-045 | THR-I02-003, 023 | TST-I02-045 |
| REQ-I02-046 | THR-I02-001 | TST-I02-046 |
| REQ-I02-047 | THR-I02-024 | TST-I02-047 |
| REQ-I02-049 | THR-I02-016 | TST-I02-049 |
| REQ-I02-050 | THR-I02-013, 027 | TST-I02-050 |
| REQ-I02-051 | THR-I02-030 | TST-I02-051 |
| REQ-I02-052 | THR-I02-025 | TST-I02-052 |
| REQ-I02-054 | THR-I02-005, 017 | TST-I02-054 |
| REQ-I02-048 | THR-I02-018, 022 | TST-I02-048 |
| REQ-I02-055, 056 | THR-I02-002, 033 | TST-I02-055, 056 |
| REQ-I02-057, 058 | THR-I02-034 | TST-I02-057, 058 |
| REQ-I02-059 | THR-I02-013, 036 | TST-I02-059 |
| REQ-I02-060 | THR-I02-013, 035 | TST-I02-060 |
| REQ-I02-061, 062, 066 | THR-I02-016 | TST-I02-061, 062, 066 |
| REQ-I02-065 | THR-I02-017, 036 | TST-I02-065 |
| REQ-I02-064 | THR-I02-026 | TST-I02-064 |
| REQ-I02-067, 068 | THR-I02-013, 027 | TST-I02-067, 068 |
| REQ-I02-069 | THR-I02-034 | TST-I02-069 |

All tests are `NOT_RUN`.

## 17. Blocker register

Blockers `BLK-I02-01` to `08`, `13`, `14` and `15` (tenant time zone, G6) are defined in the sibling PRD and apply here, in particular `01` (placement), `02` (no process owner), `05` (retention), `07` (policy values) and `08` (connectivity). New blockers:

| ID | Description | Evidence | Owner role | What unblocks it | Affects |
| --- | --- | --- | --- | --- | --- |
| BLK-I02-09 | No privacy or legal reviewer is available to review lawful basis, child consent and the DPIA | None assigned | Privacy or legal reviewer, nominated by the programme owner | A named reviewer and a dated written opinion | #3, #5, #7 |
| BLK-I02-10 | Controller and processor allocation between school, foundation and platform operator is undecided | `OQP-I02-06` | School or foundation leadership with legal advice | A written allocation | #3, #5 |
| BLK-I02-11 | No guardian consent mechanism or age-of-child rule exists, and group A and D prerequisites are not specified | `LEG-I02-05` | Privacy or legal reviewer with owners of A03 and D01 | A consent design and age rule | #3, #5, #6 |
| BLK-I02-12 | No security reviewer has been assigned to this threat model | None assigned | Security reviewer | A named reviewer | #3, #7 |

## 18. Acceptance criteria for issue #3 (this document's contribution)

| Clause | Status in this document | Evidence or reason |
| --- | --- | --- |
| AC1: single-loan REQ has one outcome and a related TST | Drafted in the sibling; review `PENDING` | `REQ-I02-001`, `TST-I02-001`, `THR-I02-006` |
| AC2: Given child data, minimization, basis and retention are approved | OPEN: proposals made, approvals `PENDING` | Sections 4, 5, 6; `APR-I02-02`, `APR-I02-03`; `BLK-I02-05`, `BLK-I02-09` |
| AC3: Given the user is unavailable, then status is pending | Satisfied as recorded | Section 15; `BLK-I02-02` in the sibling |
| Architecture addition: AWBMS sole backend, no dual write, no direct database, missing prerequisites explicit | Satisfied in text; review `PENDING` | Sections 1, 3, 12; `REQ-I02-026`; `BLK-I02-01` |
| Scope: legal mandate | Drafted with verification limits | Section 2; applicability `UNVERIFIED` |
| Scope: DPIA | Drafted, not concluded | Section 13 |
| Scope: data lifecycle | Candidate; periods not set | Section 6 |
| Scope: access | Candidate input for issue #5 | Section 7 |
| Scope: discovery, PRD, SOP and BPMN, outcome baseline | In the sibling PRD | [I02-DISCOVERY-PRD.md](I02-DISCOVERY-PRD.md) |
| Scope: synthetic data; blocker if the owner is unavailable | Satisfied | Synthetic examples only; `BLK-I02-02`, `BLK-I02-09` |
| DoD: evidence and source versions recorded | Drafted; independent review `PENDING` | Header, section 2 |
| DoD: applicable checks pass | See pull request | Documentation checker result is reported on the pull request |
| DoD: human review per authority | `PENDING` | Section 15 |
| DoD: no claim of unexecuted tests or approvals | Drafted; independent review `PENDING` | All `TST-` `NOT_RUN`; all approvals `PENDING` |
| DoD: single issue, branch, PR, `Closes #<number>` | Not applicable here | Issue #3 must stay open (DEC-003) because human activities remain |
| Dependency: issue #2 disposed | `BLOCKED` | `BLK-I02-01`; upstream disposition recorded (ADR-0022, candidate path, G10), AWBMS admission still `PENDING` |
| Findings of step 4 returned to this step | Drafted; review `PENDING` | Section 20; `APR-I02-09`; `OQP-I02-07` |
| Findings of step 5 to 7 returned to this step | Drafted; review `PENDING` | Section 20.1; `OQP-I02-08`, `09`; `RET-I02-12` to `15` |

## 19. What this document does not claim

It does not claim legal advice, a legal conclusion, compliance with UU 27/2022 or any other regulation, a completed or approved DPIA, an approved lawful basis, consent route or retention period, a reviewed or accepted threat model, any security or privacy certification, or that any control is implemented or tested. It does not claim that AWBMS admits the module or provides the platform capabilities named as inputs. It does not claim that the likelihood and impact ratings are anything but the author's assumptions. It authorizes no product code and does not pass any Gate 9 or Gate 15.

## 20. Changes from step-4 and step-5 findings

Version v0.3.0 answers the findings `UXF-I02-01` to `12` of the step-4 UX document ([I02-03](I02-UX-PROTOTYPE-UXT.md), section 9; the table restates each finding) so far as they touch threats and privacy. Every change is a `CANDIDATE`. No identifier was renumbered. The requirement-side changes are listed in section 17 of the sibling PRD.

| Finding | Change in this document |
| --- | --- |
| UXF-I02-01, 02, 03 | No change here; the copy and reason-code lists belong to the PRD (`RSN-I02-04`, `06`, `08`, `PAR-I02-07`, `08`); `DPI-I02-08` now names the coded lists |
| UXF-I02-04 | `THR-I02-002` mitigation now names the desk identity check (`SOP-I02-02` step 1a) and the lookup requirements; new `THR-I02-033`, `DPI-I02-17`, `RET-I02-11`, `AUD-I02-10`, `APR-I02-09` |
| UXF-I02-05 | New `THR-I02-034` for misuse of restoration and of the found-copy path |
| UXF-I02-06 | `DPI-I02-13` states that the request code may stay on the desk device; `THR-I02-013` traced to `REQ-I02-059`, `060`; new `THR-I02-036` for probing through the confirmation |
| UXF-I02-07 | `THR-I02-013` and `035` traced to `REQ-I02-060` |
| UXF-I02-08 | `REQ-I02-065`; `THR-I02-017` traced to it; `ACC-I02-01`, `ACC-I02-05` and `AUD-I02-06` distinguish closed-loan history from active-loan views; `AUD-I02-10` and `REQ-I02-061` record overdue-list openings |
| UXF-I02-09 | `THR-I02-016` now traces to `REQ-I02-062` and `061` and to `SOP-I02-02`, `06`; `DPI-I02-02` refers to `REQ-I02-062` |
| UXF-I02-10 | No threat added; accessibility is a PRD parameter (`PAR-I02-10`, `REQ-I02-063`, `BLK-I02-14`) |
| UXF-I02-11 | `THR-I02-026` traced to `REQ-I02-064` |
| UXF-I02-12 | `OQP-I02-07` recorded as an open question, not decided; new `THR-I02-035`; mention added to the cross-school risks |

### 20.1 Findings from the step 5 to 7 data design and its review (v0.4.0)

Version v0.4.0 answers the findings G1 to G10 that the [#5 data design](I02-DATA-ACCESS-ALGORITHMS.md) (I02-04, section 8.1) and its independent review returned to steps 2 and 3. Mapping to its list: G1=`F5-R01`, G2=`F5-R02`, G3=`F5-R04`, G4=`F5-R05`, G5=`F5-R06`, G6=`F5-R07`, G7=`F5-R03`, G8=`F5-R10`, G9=`F5-R09`, G10=`F5-R08`; `F5-R11` belongs to the UX document. Every change is a `CANDIDATE`; no owner question is decided and no identifier was renumbered. The requirement-side changes are in section 17.1 of the sibling PRD.

| Finding | Change in this document |
| --- | --- |
| G1 | New `RET-I02-12` (membership record) and `RET-I02-13` (copy status history); `DPI-I02-04` no longer says the whole copy trail has no personal data; new `DPI-I02-18` for the status history with its staff reference; `APR-I02-03` range extended |
| G2 | `DPI-I02-13` and new `RET-I02-15` state that a refused request leaves no key and that outcomes are stored for successes only (PRD `REQ-I02-005`, `006`, `067`, `OQ-I02-14`) |
| G3 | `OQP-I02-08` with the three options; new `DPI-I02-19` and `RET-I02-14` (exist only under option 3); `AUD-I02-06` reworded |
| G4 | No change here beyond the trace of `REQ-I02-069` to `THR-I02-034`; the rule is in the PRD |
| G5 | `ACC-I02-05` export cell, `DSR-I02-06` role and a sentence after the rights path table: the platform privacy officer executes the export; no school export screen in the first slice |
| G6 | No change here; time zone is a PRD parameter (`PAR-I02-12`, `BLK-I02-15`) |
| G7 | `RET-I02-15` and the trace of `REQ-I02-068` to `THR-I02-013` and `027` |
| G8 | `ACC-I02-05` extended and a paragraph on copy status changes under the access table; `OQP-I02-09` asks the owner |
| G9 | `AUD-I02-03` reworded and new `AUD-I02-11` (refusal audit entries hold no member reference; member-linked refusal facts live in the I02 refusal record); the AWBMS by-class audit expiry is stated in section 6 and in `RET-I02-06` |
| G10 | The issue #2 row of the acceptance table updated to the AWBMS ADR-0022 disposition; `BLK-I02-01` is in the PRD |

## Changelog

- v0.4.0 (2026-12-10): findings of step 5 to 7 returned to step 3 (G1 to G10): `DPI-I02-18`, `19`; `RET-I02-12` to `15`; `OQP-I02-08`, `09`; `ACC-I02-05` and `DSR-I02-06` reworded; paragraph on copy status changes; `AUD-I02-03` and `06` reworded, `AUD-I02-11` added; `DPI-I02-04` and `13` reworded; trace extended to `REQ-I02-067` to `069`; section 20 extended (20.1); after review: `DSR-I02-01`, `02`, `06` corrected to the privacy-officer path and `SOD-04`, `DPI-I02-18` lists the loan reference, `RET-I02-15` is the 24-hour platform value, F5-R mapping added.
- v0.3.0 (2026-12-10): findings of step 4 returned to step 3 (`UXF-I02-01` to `12`): threats `THR-I02-033` to `036`; `DPI-I02-17`; `RET-I02-11`; `AUD-I02-10`; `OQP-I02-07`; `APR-I02-09`; traces of `THR-I02-002`, `013`, `016`, `026` and the requirement trace extended to `REQ-I02-055` to `066`; review fixes F3b-01 to 11 applied; access rows and audit rows distinguish loan history from active-loan views; section 20 added.
- v0.2.0 (2026-12-10): independent review fixes F3-01…F3-26: current pins and `REF-nn`/`DEC-nnn` names; placement per DEC-006; legal wording softened and article citations corrected (Arts. 22, 32, 42); audit and refusal-record unlinkability; trace updates for `REQ-I02-049` to `054`; American spelling.
- v0.1.0 (2026-12-09): First candidate threat model and privacy analysis for pilot I02 (Document Changeset `I02-02`): legal frame (verified articles and unverified items), data inventory `DPI-I02-01` to `16`, purposes `PUR-I02-01` to `06`, lawful basis candidates `LB-I02-01` to `04`, retention candidates `RET-I02-01` to `10`, access candidates `ACC-I02-01` to `08`, OPAC rules `OPR-I02-01` to `08`, audit requirements `AUD-I02-01` to `09`, threats `THR-I02-001` to `032`, DPIA risks `DPIA-I02-01` to `12`, rights path `DSR-I02-01` to `08`, questions `OQP-I02-01` to `06`, approvals `APR-I02-01` to `08` (all `PENDING`), blockers `BLK-I02-09` to `12`.
