# I02 School Library Circulation and Membership: Discovery Plan and PRD

Version: v0.4.2 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #3 | Lifecycle step(s): 2

Document Changeset: I02-01

Evidence baseline: AWSS main `e1d05d4` (includes merged PRs #13 and #15; read 2026-12-10); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (read through the local object database, 2026-12-09); UU 27/2022 official PDF from the BPK legal database (read 2026-12-09); UU 43/2007 BPK page metadata (read 2026-12-09); for v0.3.0, AWSS main `5dfe337` (owner decisions `DEC-008` to `DEC-012`) and the findings `UXF-I02-01` to `12` of the step-4 UX document (a candidate on its own branch, not yet merged; read 2026-12-10); for v0.4.0, the step 5 to 7 data design [I02-DATA-ACCESS-ALGORITHMS.md](I02-DATA-ACCESS-ALGORITHMS.md) v0.2.0 (AWSS main `3d0067c`, PR #34; a candidate) and its independent review (read 2026-12-10), AWBMS `63c018a` re-read for `ALG-12`, `REQ-039`, `time_zone` and audit retention by class (2026-12-10), and the AWBMS ADR-0022 disposition recorded in [DECISIONS.md](../../DECISIONS.md) ("Upstream dispositions"; ahliweb/awbms#136 read 2026-12-10). No interview, observation or survey has been performed.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is the discovery plan and product requirements document (PRD) for pilot slice I02 of AWSS: school library circulation and membership. Circulation means lending a physical library copy to a member and recording its return. The pilot is defined in the [master blueprint](../../MASTER-BLUEPRINT.md) as "one copy, one active loan; member eligibility and scope; reserve if applicable; transaction with constraint/lock; duplicate retry returns same result; return once, exception and audit; public OPAC no member identity". OPAC means online public access catalogue, the public search and availability view of the library catalogue.

**What it contains.** Candidate personas and jobs-to-be-done (section 3), a decision on what the first slice includes and excludes (section 4), atomic requirements `REQ-I02-001` to `REQ-I02-069` with planned tests `TST-I02-001` to `TST-I02-069` (section 6), outcome metrics `MET-I02-01` to `MET-I02-10` (section 7), a user-research protocol with an interview guide (section 8), an As-Is and To-Be standard operating procedure (SOP, section 9), process models (section 10) and a process-owner validation section that is `PENDING` (section 11). Section 17 records the changes made in v0.3.0 and v0.4.0 in answer to findings of the step-4 UX work and of the step 5 to 7 data design.

**Non-goals.** This document does not define screens (issue #4), tables or the data model (issue #5), access matrices or algorithms (issue #5), API contracts (issue #6) or the Gate 9 decision (issue #7). It authorizes no product code. Placement follows owner decision `DEC-006` in [DECISIONS.md](../../DECISIONS.md): the library module is a candidate INTERNAL AWBMS module, admitted only after AWBMS v1 Gate 9, and AWSS remains specification. The admission itself, the Gate 9 outcome and which platform capabilities can be reused remain `BLOCKED` on `BLK-I02-01`. Everything is written to be placement-neutral and refers to an "authoritative circulation service", which under [ADR-0001](../../ADR-0001-RUST-BACKEND.md) can only be the AWBMS backend once admitted.

**Relationships.** Upstream: [master blueprint](../../MASTER-BLUEPRINT.md) (pilot I02, group I), [engineering roadmap](../../ENGINEERING-ROADMAP.md) (Gate 9 checklist), [ADR-0001](../../ADR-0001-RUST-BACKEND.md), [reference register](../../REFERENCE-VALIDATION.md). Sibling: [I02-THREAT-PRIVACY.md](I02-THREAT-PRIVACY.md) (changeset `I02-02`), which supplies the threat model and the privacy analysis and traces its candidate controls to the `REQ-I02-` identifiers here. Downstream: issue #4 (UX validation), #5 (ERD, access, algorithms), #6 (contracts and mock), #7 (Gate 9 review).

## 2. Evidence base and method

Every statement about users in this document is desk research or an `ASSUMPTION`. No school, librarian, teacher, student or guardian has been consulted, and no process owner has reviewed anything.

| ID | Source | What it supports | Status |
| --- | --- | --- | --- |
| EV-I02-01 | [Master blueprint](../../MASTER-BLUEPRINT.md), pilot I02 and group I | Pilot definition, invariant "one active loan per copy", "reading privacy, rights-aware OPAC" | VERIFIED (AWSS main e1d05d4, 2026-12-10) |
| EV-I02-02 | [Roadmap](../../ENGINEERING-ROADMAP.md), Gate 9 checklist | What the process owner must confirm before Gate 9 | VERIFIED (AWSS main e1d05d4, 2026-12-10) |
| EV-I02-03 | AWBMS PRD at `63c018a`: `REQ-001`, `REQ-020` to `REQ-022`, `REQ-027`, `REQ-039` to `REQ-044` | Platform obligations I02 would inherit: tenant isolation, atomic audit, no personal data in logs, idempotency keys, retention and erasure | VERIFIED (read 2026-12-09); whether AWBMS admits a library module is `BLOCKED` on `BLK-I02-01` |
| EV-I02-04 | IFLA-UNESCO school library manifesto 2025 and Koha/INLISLite as circulation benchmarks, as recorded in the [reference register](../../REFERENCE-VALIDATION.md) rows REF-15 and REF-17 | Context only: inclusive school libraries, common circulation features | Register tier B; INLISLite page verified and Koha site unverified, per the register; not re-read for this changeset; no feature is copied |
| EV-I02-05 | [UU 27/2022](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) official PDF, Arts. 4, 22, 24, 25 | Children's data is specific personal data; consent form; parent or guardian consent for child data | VERIFIED (2026-12-09), details in the sibling document |
| EV-I02-06 | [UU 43/2007 Perpustakaan](https://peraturan.bpk.go.id/Details/39968/uu-no-43-tahun-2007) | Existence and status of the national library law; its text was not read | Metadata VERIFIED; content `UNVERIFIED` |

Method limits: there is no primary evidence about how any Indonesian school library actually runs its desk, so the As-Is process in section 9 is a hypothesis written from general library practice. Where this document names a policy parameter (loan period, loan limit, overdue threshold) it gives no value: the value is `(set by owner; not yet set)`.

## 3. Candidate personas and jobs-to-be-done

All personas are `CANDIDATE` and `ASSUMPTION` (desk research only). Roles are names of functions, not people. Persona ID prefix: `PER-I02-`. Job ID prefix: `JTBD-I02-`.

| ID | Persona (Indonesian / English) | Relationship to I02 | Evidence |
| --- | --- | --- | --- |
| PER-I02-01 | Pustakawan / librarian or library officer | Operates the circulation desk: lends, takes returns, handles exceptions | ASSUMPTION |
| PER-I02-02 | Guru / teacher | Member who borrows; may also serve as the teacher-librarian where no librarian exists | ASSUMPTION |
| PER-I02-03 | Siswa / student | Member who borrows; usually a minor; reads the public OPAC | ASSUMPTION |
| PER-I02-04 | Wali / guardian | Legal representative of a minor member; consent giver; no function in the first slice | ASSUMPTION |
| PER-I02-05 | Admin sekolah / school administrator | Maintains membership status, staff roles and library policy for one school | ASSUMPTION |
| PER-I02-06 | Auditor / internal reviewer or school supervisor | Checks that loans, returns, overrides and access are traceable; read-only | ASSUMPTION |
| PER-I02-07 | Pengunjung OPAC / anonymous OPAC visitor | Searches the public catalogue and sees availability; never identified | ASSUMPTION |

| ID | Persona | Job (when / I want / so that) | Hypothesized pain | Evidence |
| --- | --- | --- | --- | --- |
| JTBD-I02-01 | PER-I02-01 | When a member presents a book, I want to record the loan in seconds and be certain that copy is not also promised to someone else, so the queue moves and the shelf matches the record. | Paper cards or spreadsheets allow two records for one copy | ASSUMPTION |
| JTBD-I02-02 | PER-I02-01 | When a book comes back, I want to close its loan once and either shelve it or set it aside if damaged, so the record never lies about where it is. | A returned book still shown on loan; a double return | ASSUMPTION |
| JTBD-I02-03 | PER-I02-01 | When loans are late, I want a list for my school only, so I can remind members myself without any automatic penalty. | Manual searching through cards | ASSUMPTION |
| JTBD-I02-04 | PER-I02-01 | When the connection drops or a scan repeats, I want a safe way to continue without creating double or missing records. | Unclear whether the last scan counted | ASSUMPTION |
| JTBD-I02-05 | PER-I02-03 | When I want a book, I want to know before walking to the library whether any copy is available, and I want my borrowing to stay private. | Wasted trips; embarrassment if others see what I borrow | ASSUMPTION |
| JTBD-I02-06 | PER-I02-02 | When I need books for teaching, I want to borrow them under clear rules and know when they are due. | Unclear limits for teachers; class sets (see OQ-I02-03) | ASSUMPTION |
| JTBD-I02-07 | PER-I02-04 | When my child is a member, I want the school to collect no more about my child's reading than needed and to tell me what is kept. | Reading history of a child kept without explanation | ASSUMPTION |
| JTBD-I02-08 | PER-I02-05 | When the school sets library rules, I want to keep memberships current and limit who can lend or see loan data, so access follows roles. | Staff changes leave stale access; unclear who sees what | ASSUMPTION |
| JTBD-I02-09 | PER-I02-06 | When I review circulation, I want a trustworthy trail of who did what and any override reason, without seeing more personal data than needed. | Records that can be edited without trace | ASSUMPTION |
| JTBD-I02-10 | PER-I02-07 | When I search the catalogue, I want to see availability without logging in and without anything about other readers. | Catalogue shows borrower initials or due dates tied to people | ASSUMPTION |

## 4. Scope decision for the first slice

The slice is deliberately small so the invariant (one copy, one active loan) and the privacy posture can be reviewed before anything else is added. The table records a `CANDIDATE` decision for each capability and the reason. None of it is approved.

| Capability | Candidate decision | Reason |
| --- | --- | --- |
| Lend one physical copy to one eligible member | IN | Core job `JTBD-I02-01` and the pilot invariant |
| Return a copy, including damaged and lost outcomes | IN | Completes the lifecycle; exceptions are where manual libraries fail |
| Refusal cases with stable reasons | IN | Issue #4 needs refusal screens; messages are copy, not logic |
| Find a member at the desk without a card; restore a damaged copy; record a found copy | CANDIDATE | Gaps found by step 4 (`UXF-I02-04`, `05`); see `REQ-I02-055` to `058`; lookup is CANDIDATE and depends on `OQ-I02-08` |
| Membership eligibility (active, limit, overdue threshold) | IN | Named in the pilot definition; rules are policy parameters set by the school |
| Overdue status and a school-scoped overdue list | IN | Derived status only; follow-up is done by a human |
| Audit of accepted operations, overrides and refusals | IN | Pilot definition: "exception and audit" |
| Public OPAC availability without member identity | IN | Pilot definition; privacy is a first-order requirement |
| Duplicate-request safety and outage handling | IN | Pilot definition: "duplicate retry returns same result" |
| Fines, fees, payments, deposits, replacement charges | OUT | No money handling; payment belongs to group E and needs a mandate review; no custody. A lost copy is recorded as a status only |
| Reservation or hold queue ("reserve if applicable") | DEFERRED | Adds fairness rules and a queue; the blueprint says "if applicable". Trigger: process owner confirms demand and the first slice is reviewed |
| Renewal of a loan | DEFERRED | Reopens due-date and overdue rules; trigger as for reservations |
| Self-service kiosk and stocktake | DEFERRED | Belongs to I04; kiosk raises its own privacy and offline risks |
| Digital loans and digital rights | DEFERRED | Belongs to I03 |
| Catalogue and acquisition (what a "copy" is) | DEFERRED, consumed as input | Belongs to I01; the slice needs a copy identity and a lendable status supplied by it (`BLK-I02-06`) |
| Student and guardian identity and enrolment | DEFERRED, consumed as input | Belongs to A03; I02 only needs an opaque member reference and a status (`BLK-I02-06`) |
| Automatic messages to guardians or members about overdue items | OUT for now | Sends a minor's reading data to third parties; needs a privacy decision first |
| Any link from loans to discipline, grades, counselling or profiling | OUT | Blueprint group K: "no automated consequential decisions"; purpose limitation |
| Reading recommendations, member-level analytics | OUT | Reading history of a child is sensitive in effect; see the sibling document |
| Student or guardian self-view of own history | DEFERRED | Needs a verified relation and revocation per child (group D); trigger: privacy approval |
| Class-set or bulk loans to a teacher | DEFERRED | See `OQ-I02-03` |

### 4.1 Policy parameters

The school, not AWSS, decides these (except `PAR-I02-10`, which the repository owner sets). The slice only needs them to exist. All values are `(set by owner; not yet set)` and are unknown until the process owner is consulted. `PAR-I02-12` to `14` were added in v0.4.0 from step-5 findings (G6, G7, G5). For the coded lists (`PAR-I02-07`, `08`, `11`) the value is the list of codes with their Indonesian labels; no code is proposed here. `PAR-I02-10` names a level, not a list: WCAG 2.2 AA is written only as a candidate (`UNVERIFIED`: the standard was not fetched for this changeset).

| ID | Parameter | Used by |
| --- | --- | --- |
| PAR-I02-01 | Loan period in days, per member category | `REQ-I02-004` |
| PAR-I02-02 | Maximum simultaneous loans, per member category | `REQ-I02-010` |
| PAR-I02-03 | Number of overdue loans that blocks a new loan (or no block) | `REQ-I02-011` |
| PAR-I02-04 | Member categories (for example teacher, student by level) | `REQ-I02-004`, `REQ-I02-010` |
| PAR-I02-05 | Copy statuses that count as lendable | `REQ-I02-008`, `REQ-I02-019` |
| PAR-I02-06 | Which roles may see a member's loan history | `REQ-I02-037` |
| PAR-I02-07 | Coded list of reasons for overriding a limit or overdue refusal | `REQ-I02-012` |
| PAR-I02-08 | Coded list of reasons for a late entry | `REQ-I02-028` |
| PAR-I02-09 | Lookup keys allowed for finding a member without a card (or none, if the school does not want lookup) | `REQ-I02-055` |
| PAR-I02-10 | Accessibility level for staff and public screens. CANDIDATE target: WCAG 2.2 level AA, pending the owner and an accessibility reviewer; not decided | `REQ-I02-063` |
| PAR-I02-11 | Coded list of reasons for making a copy lendable again after repair or for recording a found copy | `REQ-I02-057`, `REQ-I02-058` |
| PAR-I02-12 | The school's time zone, used to decide which calendar day it is for the school (AWBMS at `63c018a` holds no tenant time zone; see `BLK-I02-15`) | `REQ-I02-022`, `REQ-I02-004` |
| PAR-I02-13 | Key retention period: how long a repeated lending or return request with the same idempotency key gets the stored outcome (upstream value of 24 hours, AWBMS `REQ-039`, `PRM-09`, `VERIFIED` at `63c018a`; not set by the school; recorded here only as the value the oracles assume) | `REQ-I02-005`, `006`, `016`, `068` |
| PAR-I02-14 | School roles, if any, designated to export member-linked circulation data (the candidate for the first slice is none) | `REQ-I02-048` |

### 4.2 Refusal reasons (candidate copy)

Stable codes and plain Indonesian messages with an English gloss. Wording is a candidate for issue #4 to test with users; it is not final copy. Every message names a next step (`UXF-I02-01`). `RSN-I02-11` is for an ended or expired staff session and is distinct from `RSN-I02-06` (`UXF-I02-07`, `REQ-I02-060`); a request after the staff member's role was revoked (`REQ-I02-046`) is refused `NOT_AUTHORIZED`, not `SESSION_ENDED`. `RSN-I02-12` to `14` are shown to anonymous visitors of the public OPAC, carry no member data and reveal nothing about another school (`UXF-I02-11`, `REQ-I02-064`). `RSN-I02-15` is given only when the active loan belongs to the member named in the request (`UXF-I02-06`, `REQ-I02-059`); for any other member the refusal stays `RSN-I02-01`. A desk lookup that finds nothing uses `RSN-I02-07`. `RSN-I02-16` is given for a copy status change that the rules do not allow (`REQ-I02-069`, G4).

| ID | Code | Indonesian message | English gloss |
| --- | --- | --- | --- |
| RSN-I02-01 | COPY_ON_LOAN | Buku ini sedang dipinjam. Silakan pilih eksemplar lain atau lihat ketersediaan di katalog. | This copy is on loan; choose another copy or check availability. |
| RSN-I02-02 | COPY_NOT_LENDABLE | Eksemplar ini tidak dapat dipinjamkan saat ini. Periksa status eksemplar. | This copy cannot be lent now; check the copy status. |
| RSN-I02-03 | MEMBER_INACTIVE | Keanggotaan tidak aktif. Hubungi admin sekolah. | Membership is not active; contact the school administrator. |
| RSN-I02-04 | LIMIT_REACHED | Batas pinjaman tercapai. Minta anggota mengembalikan satu buku terlebih dahulu, atau pertimbangkan pengecualian dengan alasan. | Loan limit reached; ask the member to return a book first, or consider an exception with a reason. |
| RSN-I02-05 | OVERDUE_BLOCK | Ada pinjaman terlambat. Minta anggota mengembalikannya, atau pertimbangkan pengecualian dengan alasan. | There are overdue loans; ask the member to return them, or consider an exception with a reason. |
| RSN-I02-06 | NOT_AUTHORIZED | Anda tidak berwenang melakukan tindakan ini. Hubungi admin sekolah bila Anda memerlukan wewenang. | You are not authorized for this action; contact the school administrator if you need authority. |
| RSN-I02-07 | NOT_FOUND | Data tidak ditemukan. Periksa kode lalu coba lagi. | Not found; check the code and try again. (Also used for another school's records, so existence is not disclosed.) |
| RSN-I02-08 | NO_ACTIVE_LOAN | Eksemplar ini tidak tercatat sedang dipinjam. Periksa apakah salah pindai; bila pernah dinyatakan hilang, catat sebagai ditemukan. | This copy is not recorded as on loan; check for a mis-scan; if it was declared lost, record it as found. |
| RSN-I02-09 | REQUEST_CONFLICT | Permintaan ini bentrok dengan permintaan sebelumnya. Mulai transaksi baru. | This request conflicts with an earlier one; start a new transaction. |
| RSN-I02-10 | POLICY_MISSING | Aturan peminjaman sekolah belum diatur. Hubungi admin sekolah. | The school's loan rules are not configured; contact the administrator. |
| RSN-I02-11 | SESSION_ENDED | Sesi Anda sudah berakhir. Masuk kembali, lalu periksa apakah permintaan terakhir sudah tercatat sebelum mengulang. | Your session has ended; sign in again, then check whether your last request was recorded before repeating it. |
| RSN-I02-12 | OPAC_RATE_LIMITED | Terlalu banyak permintaan. Tunggu sebentar, lalu coba lagi. | Too many requests; wait a moment and try again. |
| RSN-I02-13 | OPAC_NO_RESULT | Tidak ada judul yang cocok. Coba kata kunci lain atau tanyakan di meja perpustakaan. | No matching title; try other keywords or ask at the library desk. |
| RSN-I02-14 | OPAC_UNAVAILABLE | Katalog belum dapat dibuka. Coba lagi nanti atau tanyakan di meja perpustakaan. | The catalogue cannot be opened now; try later or ask at the library desk. |
| RSN-I02-15 | ALREADY_ON_LOAN_TO_MEMBER | Buku ini sudah tercatat dipinjam oleh anggota ini. Tidak ada pinjaman kedua yang dibuat; periksa tanggal kembali. | This copy is already recorded as on loan to this member; no second loan was made; check the due date. |
| RSN-I02-16 | STATUS_CHANGE_NOT_ALLOWED | Perubahan status ini tidak diizinkan untuk eksemplar ini. Periksa status eksemplar. | This status change is not allowed for this copy. Check the copy's status. |

## 5. Assumptions that discovery must test

| ID | Assumption | How it will be tested |
| --- | --- | --- |
| UA-I02-01 | Most target schools lend one copy at a time from a shelf, tracked by cards, a logbook or a spreadsheet | Observation and document walk-through (section 8) |
| UA-I02-02 | A school has one person at the desk, often a teacher with other duties | Interviews with PER-I02-01 and PER-I02-05 |
| UA-I02-03 | Connectivity at the desk is intermittent in some schools | Interview question set on connectivity (`Q-I02-18` to `Q-I02-20`) |
| UA-I02-04 | Students are identified at the desk by a printed card or a class list, not a device of their own | Observation |
| UA-I02-05 | Schools do not want automatic penalties or money handling in the first version | Interviews; process-owner validation (section 11) |
| UA-I02-06 | Schools will accept that returns are never blocked by membership status | Walk-through of `SOP-I02-04` |

## 6. Requirements and planned tests

Rules applied: one requirement, one sentence, "The system SHALL ...", no embedded solution, testable, traced to a persona and job. Accepted compounds: `REQ-I02-007` (code and message), `REQ-I02-021` (close and make not lendable) and `REQ-I02-033` (availability and count) each describe one outcome seen from two sides and are tested together. Priority is a `CANDIDATE` MoSCoW rating. "Derived from" names the source of the idea; none is an approval. `Measure` links to section 7. All `TST-` entries are `NOT_RUN`: no test exists and none has been executed.

### 6.1 Loan and the single-active-loan invariant

Terms: an active loan is a loan that is not closed; an available copy is a copy that is lendable (PAR-I02-05) and has no active loan; a member is a person with a membership in one school. Loan history means the closed loans linked to a member (`DPI-I02-06` in the sibling document); an active loan is not loan history (`UXF-I02-08`). The overdue list (`REQ-I02-023`, openings recorded under `REQ-I02-061`) and a member's active loans (`REQ-I02-065`, not recorded under the first option of `OQ-I02-10`) are active-loan views, not governed by `REQ-I02-037` or `REQ-I02-053`; the active-loan check inside a lending request is part of that request and is recorded through `REQ-I02-029` and `REQ-I02-030`. Whether this split is right is `OQ-I02-10`.

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-001 | The system SHALL allow at most one active loan for any physical copy at any time. | PER-I02-01, 06 / JTBD-I02-01, 09 | Must | Blueprint pilot I02 |
| REQ-I02-002 | The system SHALL refuse a lending request whose copy and member do not belong to the same school. | PER-I02-05, 06 / JTBD-I02-08 | Must | Blueprint tenant rule |
| REQ-I02-003 | The system SHALL refuse a lending request from a principal who is not authorized to lend in that school. | PER-I02-05 / JTBD-I02-08 | Must | Default-deny principle (ADR-0001) |
| REQ-I02-004 | The system SHALL set the due date of a new loan from the loan date in the school time zone (PAR-I02-12) and the loan period configured for the member's category (PAR-I02-01). | PER-I02-01 / JTBD-I02-01 | Must | Policy parameter |
| REQ-I02-005 | The system SHALL return the original outcome of a successful lending, and create no second loan, when a lending request repeats with the same idempotency key and the same content within the key retention period (PAR-I02-13). | PER-I02-01 / JTBD-I02-04 | Must | Pilot: duplicate retry; AWBMS `REQ-039`; G2: AWBMS `ALG-12` stores successful outcomes only |
| REQ-I02-006 | The system SHALL refuse a lending request that reuses, within the key retention period (PAR-I02-13), an idempotency key that an earlier successful lending used with different content. | PER-I02-01 / JTBD-I02-04 | Must | AWBMS `REQ-039`; G2: no key is held after a refusal, so a reuse after a refusal is not refused for its key |
| REQ-I02-067 | The system SHALL evaluate afresh, and SHALL NOT replay an earlier outcome for, a lending or return request that repeats a request that was refused. | PER-I02-01 / JTBD-I02-04 | Must | G2: AWBMS `ALG-12` stores no outcome of a refused request; `OQ-I02-14` |
| REQ-I02-007 | The system SHALL give every refused request a stable reason code and a plain-language Indonesian message that names the next step. | PER-I02-01, 03 / JTBD-I02-01 | Must | Section 4.2 |
| REQ-I02-008 | The system SHALL refuse to lend a copy whose status is not lendable (PAR-I02-05). | PER-I02-01 / JTBD-I02-02 | Must | Exceptions in the pilot |

### 6.2 Eligibility and override

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-009 | The system SHALL lend only to a member whose membership is active on the day of the request. | PER-I02-05 / JTBD-I02-08 | Must | Pilot: member eligibility |
| REQ-I02-010 | The system SHALL refuse a lending request that would exceed the member's category loan limit (PAR-I02-02). | PER-I02-05 / JTBD-I02-08 | Must | Policy parameter |
| REQ-I02-011 | The system SHALL refuse a lending request when the member's overdue loans reach the configured threshold (PAR-I02-03), if a threshold is configured. | PER-I02-05 / JTBD-I02-03 | Should | Policy parameter; `OQ-I02-04` |
| REQ-I02-012 | The system SHALL allow an authorized librarian to override a refusal under REQ-I02-010 or REQ-I02-011 only with a recorded reason code from the school's coded list (PAR-I02-07). | PER-I02-01 / JTBD-I02-01 | Should | Practical discretion; audit |
| REQ-I02-013 | The system SHALL NOT allow any override of a refusal under REQ-I02-001, REQ-I02-002, REQ-I02-003, REQ-I02-008 or REQ-I02-009. | PER-I02-06 / JTBD-I02-09 | Must | Invariant protection |
| REQ-I02-014 | The system SHALL apply a suspension or ending of membership to every lending request made after the change takes effect. | PER-I02-05 / JTBD-I02-08 | Must | Revocation (Gate 9 checklist) |
| REQ-I02-051 | The system SHALL refuse a lending request when the loan period or loan limit for the member's category is not configured. | PER-I02-05 / JTBD-I02-08 | Must | `RSN-I02-10`; PAR-I02-01, 02 |
| REQ-I02-046 | The system SHALL refuse the requests of a staff member after that staff member's library role is revoked, within a period `(set by owner; not yet set)`. | PER-I02-05 / JTBD-I02-08 | Must | Revocation (Gate 9 checklist); threat `THR-I02-001` |
| REQ-I02-055 | The system SHALL let an authorized librarian find a member of the same school by a lookup key designated by the school (PAR-I02-09) when no card is presented. | PER-I02-01 / JTBD-I02-01 | Should | `THR-I02-002`; `UXF-I02-04`; `OQ-I02-08` |
| REQ-I02-056 | The system SHALL record each member lookup made without a card with the actor, the time and the key type, and without the key value or the member's name. | PER-I02-06 / JTBD-I02-09 | Should | `THR-I02-017`, `THR-I02-033`; `UXF-I02-04` |

### 6.3 Return, damaged and lost

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-015 | The system SHALL close the active loan of a copy exactly once when the copy is returned. | PER-I02-01 / JTBD-I02-02 | Must | Pilot: return once |
| REQ-I02-016 | The system SHALL return the original outcome, and change nothing further, when a return request repeats with the same idempotency key, within the key retention period (PAR-I02-13), for a loan that request closed. | PER-I02-01 / JTBD-I02-04 | Must | Pilot: duplicate retry; G7: bounded by the key retention period |
| REQ-I02-068 | The system SHALL treat a return request that repeats after the key retention period (PAR-I02-13) has ended as a new request, so that it is refused NO_ACTIVE_LOAN when the copy has no active loan. | PER-I02-01 / JTBD-I02-04 | Must | G7; `REQ-I02-017`; when the copy has since been lent again, a stale repeat is refused because the request carries `expectedLoanId` (`OQ-I02-18` decided by `DEC-015`; the requirement wording is not yet extended) |
| REQ-I02-017 | The system SHALL refuse a return request for a copy that has no active loan, including a copy whose loan closed with a lost outcome (a found copy is handled under REQ-I02-058). | PER-I02-01 / JTBD-I02-02 | Must | Exceptions in the pilot |
| REQ-I02-018 | The system SHALL accept the return of a loan regardless of the member's current membership status. | PER-I02-01, 03 / JTBD-I02-02 | Must | `UA-I02-06` |
| REQ-I02-019 | The system SHALL make a returned copy lendable again only when its recorded condition is lendable (PAR-I02-05). | PER-I02-01 / JTBD-I02-02 | Must | Exceptions in the pilot |
| REQ-I02-020 | The system SHALL let authorized staff record a copy as damaged only at the return of that copy, which makes it not lendable. | PER-I02-01 / JTBD-I02-02 | Must | Exceptions in the pilot; damage found at another time is `OQ-I02-13` |
| REQ-I02-021 | The system SHALL let authorized staff record an unreturned copy as lost, closing its loan with a lost outcome and making the copy not lendable. | PER-I02-01 / JTBD-I02-02 | Must | Exceptions in the pilot |
| REQ-I02-057 | The system SHALL let authorized staff, with a recorded reason code (PAR-I02-11), make a copy lendable again only when the copy is damaged, or was recorded as lost and has since been recorded as found (REQ-I02-058). | PER-I02-01 / JTBD-I02-02 | Must | SOP case D "until declared fit"; `UXF-I02-05`; G4: strict two-step (found, then restore), CANDIDATE, `OQ-I02-15` |
| REQ-I02-058 | The system SHALL let authorized staff record a copy whose loan closed with a lost outcome as found, without reopening that loan and without making the copy lendable, and SHALL audit that recording. | PER-I02-01 / JTBD-I02-02 | Should | `UXF-I02-05`; `THR-I02-034` |
| REQ-I02-069 | The system SHALL refuse a copy status change that REQ-I02-021, 057 and 058 do not allow, including making a copy that is recorded as lost and not yet as found lendable, and SHALL leave the copy's status unchanged. | PER-I02-01 / JTBD-I02-02 | Must | G4; `RSN-I02-16`; `OQ-I02-15` |

### 6.4 Overdue handling and scope limits

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-022 | The system SHALL treat a loan as overdue when the current date in the school time zone (PAR-I02-12) is later than its due date and the loan is still active. | PER-I02-01 / JTBD-I02-03 | Must | Section 4; G6; `BLK-I02-15`, `OQ-I02-17` |
| REQ-I02-023 | The system SHALL show authorized staff a list of overdue loans for their own school only. | PER-I02-01 / JTBD-I02-03 | Should | Section 4; openings recorded under REQ-I02-061 |
| REQ-I02-065 | The system SHALL show authorized staff of a member's school that member's active loans. | PER-I02-01 / JTBD-I02-01, 04 | Should | SOP case H; `UXF-I02-08`; `OQ-I02-10`; CANDIDATE |
| REQ-I02-024 | The system SHALL NOT calculate, record or collect any fine, fee, deposit or payment amount. | PER-I02-04, 05 / JTBD-I02-07 | Must | Section 4 (no money handling) |
| REQ-I02-025 | The system SHALL NOT use the circulation data of an individual member for discipline, grading, counselling, profiling or recommendations. | PER-I02-04 / JTBD-I02-07 | Must | Blueprint group K; purpose limitation |

### 6.5 Connectivity and outage

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-026 | The system SHALL report a loan or return as recorded only after its authoritative record has been durably stored. | PER-I02-01 / JTBD-I02-04 | Must | No dual writer (blueprint) |
| REQ-I02-027 | The system SHALL tell the staff member when the outcome of a request is unknown. | PER-I02-01 / JTBD-I02-04 | Must | Pilot: duplicate retry |
| REQ-I02-050 | The system SHALL allow a request whose outcome is unknown to be retried safely under the same idempotency key, which is an opaque value and not member data. | PER-I02-01 / JTBD-I02-04 | Must | Pilot: duplicate retry; `UXF-I02-06` |
| REQ-I02-059 | The system SHALL, when a lending request is refused because the copy is on loan and the active loan belongs to the member named in that request, tell the staff member that the copy is already on loan to this member. | PER-I02-01 / JTBD-I02-04 | Should | `UXF-I02-06`; `RSN-I02-15`; CANDIDATE, applies only if `OQ-I02-09` option 1 is chosen |
| REQ-I02-060 | The system SHALL refuse a request made after the staff session ended or expired with a session-ended reason (RSN-I02-11) that is distinct from NOT_AUTHORIZED. | PER-I02-01 / JTBD-I02-04 | Should | `REQ-I02-007`, `046` (a revoked role stays NOT_AUTHORIZED); `UXF-I02-07` |
| REQ-I02-028 | The system SHALL let authorized staff enter, as a marked late entry with the actual date and a reason code from the school's coded list (PAR-I02-08), a loan or return that happened during an outage. | PER-I02-01 / JTBD-I02-04 | Could | Offline is resilience; `OQ-I02-05` |
| REQ-I02-045 | The system SHALL NOT keep member names or member-linked loan data (an opaque request code is neither) on a circulation desk device after the staff session ends. | PER-I02-04 / JTBD-I02-07 | Must | Sibling document, offline and kiosk risks |

### 6.6 Audit and tenant isolation

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-029 | The system SHALL record, in the same atomic outcome as the change, an audit entry for every accepted loan, return, copy status change, override and change to library policy. | PER-I02-06 / JTBD-I02-09 | Must | AWBMS `REQ-020` |
| REQ-I02-030 | The system SHALL record each refused lending, return or copy status change request with its reason code and without the member's name. | PER-I02-06 / JTBD-I02-09 | Should | AWBMS `REQ-022` (analogy) |
| REQ-I02-031 | The system SHALL NOT allow any principal to alter or delete an audit entry during its retention period. | PER-I02-06 / JTBD-I02-09 | Must | AWBMS `REQ-021` |
| REQ-I02-054 | The system SHALL record each read of audit entries. | PER-I02-06 / JTBD-I02-09 | Should | Sibling document, `AUD-I02-08` |
| REQ-I02-061 | The system SHALL record each opening of the overdue list, without the members listed. | PER-I02-06 / JTBD-I02-09 | Should | Sibling document, `AUD-I02-10`; `UXF-I02-08`; CANDIDATE, applies only if `OQ-I02-10` option 1 is chosen |
| REQ-I02-044 | The system SHALL NOT make a member identifiable from any audit entry, or from a refusal record or history-view record (if one is kept under OQP-I02-08) past its retention period, once the member reference has been removed from that member's loan records. | PER-I02-04, 06 / JTBD-I02-07, 09 | Must | Sibling document, `OQP-I02-02` |
| REQ-I02-032 | The system SHALL prevent a principal of one school from reading or changing the circulation data of another school. | PER-I02-05, 06 / JTBD-I02-08 | Must | AWBMS `REQ-001` |

### 6.7 Public OPAC

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-033 | The system SHALL show an anonymous OPAC visitor, for each title, whether at least one copy is available and how many. | PER-I02-07, 03 / JTBD-I02-05, 10 | Must | Pilot: public OPAC |
| REQ-I02-034 | The system SHALL NOT include any member identifier, member name or per-member loan data in any OPAC response, cache entry or log. | PER-I02-07, 04 / JTBD-I02-05, 07, 10 | Must | Pilot: no member identity |
| REQ-I02-035 | The system SHALL reflect a loan or return in OPAC availability within a period `(set by owner; not yet set)`. | PER-I02-03 / JTBD-I02-05 | Should | Usability hypothesis |
| REQ-I02-036 | The system SHALL limit the rate of anonymous OPAC requests per client. | PER-I02-05 / JTBD-I02-08 | Should | Abuse control; see sibling document |
| REQ-I02-064 | The system SHALL give an anonymous OPAC visitor a plain-language Indonesian message that names the next step when a request is rate limited, finds nothing or fails. | PER-I02-07, 03 / JTBD-I02-05, 10 | Should | `REQ-I02-036`; `RSN-I02-12` to `14`; `UXF-I02-11` |

### 6.8 Privacy, accessibility and low bandwidth

| ID | Requirement | Persona / Job | Pri | Derived from |
| --- | --- | --- | --- | --- |
| REQ-I02-037 | The system SHALL show a member's loan history (closed loans linked to the member, as defined in section 6.1) only to roles designated by the school (PAR-I02-06). | PER-I02-04, 05 / JTBD-I02-07 | Must | Privacy analysis, sibling document |
| REQ-I02-038 | The system SHALL provide a member's circulation data and the recorded processing trail of that data to the verified data subject or guardian on a recorded request. | PER-I02-04 / JTBD-I02-07 | Must | UU 27/2022 rights; deadlines `UNVERIFIED` for this domain |
| REQ-I02-039 | The system SHALL remove the member reference from loan records when the retention period set by the school ends, keeping only non-identifying circulation counts. | PER-I02-04 / JTBD-I02-07 | Must | Purpose limitation; AWBMS `REQ-041` |
| REQ-I02-040 | The system SHALL, when a loan closes for a school that has no retention period configured, remove the member reference from that loan record. | PER-I02-04, 05 / JTBD-I02-07 | Must | Issue #5 acceptance (retention blocked); `OQ-I02-06` |
| REQ-I02-041 | The system SHALL keep member names, member numbers and secrets out of every log, trace and metric. | PER-I02-04 / JTBD-I02-07 | Must | AWBMS `REQ-027` |
| REQ-I02-047 | The system SHALL NOT let a platform operator read member-linked circulation data except under a time-limited, recorded grant. | PER-I02-04, 06 / JTBD-I02-07, 09 | Must | Sibling document, insider risk |
| REQ-I02-048 | The system SHALL allow an export of member-linked circulation data only through the recorded data-subject request path of the platform or to a school role designated under PAR-I02-14, and SHALL record each export. | PER-I02-04, 06 / JTBD-I02-07, 09 | Must | Sibling document, access model; G5: see "How REQ-I02-048 is met" below section 6.8; `OQ-I02-16` |
| REQ-I02-053 | The system SHALL record each view of a member's loan history (as defined in section 6.1) with the viewing staff reference and the time, and, only if the owner chooses a member-linked record under OQP-I02-08, with a member reference that does not outlive the closed loans it concerns. | PER-I02-04, 06 / JTBD-I02-07, 09 | Must | Sibling document, insider risk; G3: tension with `REQ-I02-044`, `OQP-I02-08` |
| REQ-I02-052 | The system SHALL NOT reintroduce a removed member reference when state is restored from backup. | PER-I02-04 / JTBD-I02-07 | Must | `THR-I02-025`; AWBMS `REQ-044` |
| REQ-I02-042 | The system SHALL allow a lend or return to complete on a connection no faster than a bandwidth `(set by owner; not yet set)`. | PER-I02-01 / JTBD-I02-04 | Should | Issue #4 scope (low-bandwidth review); AWQS standard |
| REQ-I02-043 | The system SHALL let a lend or return be completed with a scanner or keyboard alone. | PER-I02-01 / JTBD-I02-01 | Should | Accessibility level PAR-I02-10 (issue #3 NFR; `UXF-I02-10`) |
| REQ-I02-049 | The system SHALL convey every status by text as well as color. | PER-I02-01 / JTBD-I02-01 | Should | Accessibility level PAR-I02-10 (issue #3 NFR; `UXF-I02-10`) |
| REQ-I02-062 | The system SHALL show, on a lend or return screen, only the member fields that the screen specification of issue #4 lists as needed for that task, and no list of the member's other loans. | PER-I02-01, 03, 04 / JTBD-I02-07 | Should | Sibling document, `THR-I02-016`; `UXF-I02-09` |
| REQ-I02-066 | The system SHALL remove a member's data from a circulation screen when the task that displayed it ends. | PER-I02-01, 03, 04 / JTBD-I02-07 | Should | Sibling document, `THR-I02-016`; `UXF-I02-09`; SOP-I02-02 step 7 |
| REQ-I02-063 | The system SHALL meet, on every staff and public screen of this slice, the accessibility level designated by the owner (PAR-I02-10). | PER-I02-01, 03, 07 / JTBD-I02-01, 05 | Should | Issue #3 NFR "sesuai profil"; `UXF-I02-10`; level not yet set |

**How `REQ-I02-048` is met (G5, CANDIDATE).** In the first slice no school role has an export screen: `PAR-I02-14` is designated to none unless the owner decides otherwise (`OQ-I02-16`). The only export path is the AWBMS data-subject request: the AWBMS privacy officer role (a platform role, not a school role) records and verifies the request (`RB-33`), and a different person holds execution (`RB-34`, `SOD-04`; AWBMS authorization matrix at `63c018a`, `TR-05`; `VERIFIED` 2026-12-10); the tenant administrator role holds neither. The school administrator may take the application at the school as an organizational step that the platform does not record. That path is what delivers the data to the subject under `REQ-I02-038`, and each execution is recorded by the platform. Any other export of member-linked data, for example a list for a school director, is outside the first slice until the owner designates a role and a purpose.

### 6.9 Scenarios and planned tests

Every scenario is synthetic. Names such as "Siswa Contoh A", "Eksemplar E-001" and "SD Contoh Satu" are fictional. Level is the planned level of the test: P property or concurrency, I integration, E end to end, S security or negative, U usability (issue #4). Status for every row: `NOT_RUN`.

| TST ID | REQ | Given / When / Then | Level |
| --- | --- | --- | --- |
| TST-I02-001 | 001 | Given E-001 is available, when two staff submit loans for it for Siswa Contoh A and Siswa Contoh B at the same moment, then exactly one loan is recorded and the other is refused COPY_ON_LOAN. | P |
| TST-I02-002 | 002 | Given E-001 belongs to SD Contoh Satu and Siswa Contoh C is a member of SD Contoh Dua, when a loan is requested, then it is refused NOT_FOUND and nothing is created. | S |
| TST-I02-003 | 003 | Given a principal without lending permission, when it requests a loan, then it is refused NOT_AUTHORIZED and the refusal is recorded. | S |
| TST-I02-004 | 004 | Given a loan period of N days for the member's category, when a loan is made on day D, then its due date is D plus N days. | I |
| TST-I02-005 | 005 | Given a loan made successfully with key K1, when the same request is sent again with K1 within the key retention period, then the same outcome is returned and only one loan exists. | P |
| TST-I02-006 | 006 | Given key K1 was used for a successful loan of E-001, when K1 is reused within the key retention period for E-002, then the request is refused REQUEST_CONFLICT and E-002 is not lent. | S |
| TST-I02-007 | 007 | Given each refusal cause in section 4.2, when it occurs, then the response carries the stable code and the Indonesian message with a next step. | I |
| TST-I02-008 | 008 | Given E-003 is marked damaged, when a loan is requested, then it is refused COPY_NOT_LENDABLE. | I |
| TST-I02-009 | 009 | Given Siswa Contoh A's membership ended yesterday, when a loan is requested, then it is refused MEMBER_INACTIVE. | I |
| TST-I02-010 | 010 | Given a limit of N and N active loans, when another loan is requested, then it is refused LIMIT_REACHED. | I |
| TST-I02-011 | 011 | Given a threshold of N and N overdue loans, when a loan is requested, then it is refused OVERDUE_BLOCK; with no threshold configured it is not refused for this reason. | I |
| TST-I02-012 | 012 | Given an OVERDUE_BLOCK refusal, when an authorized librarian overrides with a reason code from the configured list, then the loan is recorded and the override and reason are audited. | I |
| TST-I02-013 | 013 | Given E-001 is on loan, when a librarian tries to override COPY_ON_LOAN or MEMBER_INACTIVE, then the override is refused and no loan is created. | S |
| TST-I02-014 | 014 | Given a membership is suspended at time T, when a loan is requested after T, then it is refused MEMBER_INACTIVE; a request before T is unaffected. | I |
| TST-I02-015 | 015 | Given E-001 has an active loan, when it is returned, then the loan is closed once and E-001 becomes lendable if its condition is lendable. | I |
| TST-I02-016 | 016 | Given a return made with key K2, when the same return is sent again with K2 within the key retention period, then the same outcome is returned and nothing changes further. | P |
| TST-I02-017 | 017 | Given E-004 has no active loan, when a return is requested, then it is refused NO_ACTIVE_LOAN. | I |
| TST-I02-018 | 018 | Given the borrower's membership is suspended, when the copy is returned, then the return is accepted. | I |
| TST-I02-019 | 019 | Given a copy returned with condition damaged, when a loan is requested, then it is refused; with condition lendable it is accepted. | I |
| TST-I02-020 | 020 | Given an active loan, when staff record the return as damaged, then the loan is closed and the copy is not lendable; a request to record a copy as damaged outside a return is refused. | I |
| TST-I02-021 | 021 | Given an active loan, when staff record the copy as lost, then the loan closes with a lost outcome, the copy is not lendable and no amount is recorded. | I |
| TST-I02-022 | 022 | Given a loan due on day D and a school time zone ahead of UTC, when it is 00:30 local on D plus 1 (still D in UTC) and the loan is active, then it is overdue; at 23:30 local on D it is not. | I |
| TST-I02-023 | 023 | Given overdue loans in two schools, when staff of one school open the overdue list, then only that school's loans appear. | S |
| TST-I02-065 | 065 | Given Siswa Contoh A holds E-001 at SD Contoh Satu, when authorized staff of SD Contoh Satu ask for the member's active loans, then E-001 is listed; staff of SD Contoh Dua get NOT_FOUND; a principal without permission is refused NOT_AUTHORIZED. | S |
| TST-I02-024 | 024 | Given any loan, return, lost or damaged operation, when its data and interfaces are inspected, then no amount field or payment action exists. | I |
| TST-I02-025 | 025 | Given circulation data exists, when the interfaces and exports are inspected, then none feeds discipline, grading, counselling, profiling or recommendation functions. | S |
| TST-I02-026 | 026 | Given a failure injected before durable storage, when the request completes, then the staff member is not told the loan was recorded and no loan exists. | P |
| TST-I02-027 | 027 | Given the connection drops after a request is sent and no answer arrives, when the screen is read, then it says the outcome is unknown and does not say the loan was recorded. | P |
| TST-I02-028 | 028 | Given an outage on day D, when a late entry for a loan on day D is made, then it is marked as late with date and a reason code from the configured list, and the invariant of REQ-I02-001 still applies. | I |
| TST-I02-029 | 029 | Given a failure injected after the audit write, when the operation fails, then neither the loan nor its audit entry exists; on success both exist. | P |
| TST-I02-030 | 030 | Given a refused loan, when the audit is read, then it shows the reason code and an opaque reference and no member name. | I |
| TST-I02-031 | 031 | Given an audit entry, when any principal tries to change or delete it, then the attempt fails and is itself audited. | S |
| TST-I02-032 | 032 | Given two schools, when a principal of one requests the other's loan or copy by identifier, then it is denied without revealing existence, and a database-level check also returns no rows. | S |
| TST-I02-033 | 033 | Given title T has 3 copies and 1 is on loan, when an anonymous visitor searches, then T shows available with 2 copies. | E |
| TST-I02-034 | 034 | Given loans exist, when all OPAC responses, caches and logs are scanned for canary member names and numbers, then there are 0 matches. | S |
| TST-I02-035 | 035 | Given a loan is recorded, when the OPAC is read after the owner-set period, then availability reflects it. | I |
| TST-I02-036 | 036 | Given an anonymous client sends requests above the limit, when it continues, then it is limited and other clients are unaffected. | S |
| TST-I02-037 | 037 | Given a role not designated for history, when it requests a member's history, then it is denied; a designated role is allowed. | S |
| TST-I02-038 | 038 | Given a verified request for Siswa Contoh A, when it is processed, then the export contains only that member's circulation data. | I |
| TST-I02-039 | 039 | Given loans older than the retention period, when the purge runs, then the member reference is removed and non-identifying counts remain. | I |
| TST-I02-040 | 040 | Given a school with no retention period, when a loan closes, then the closed loan holds no member reference. | I |
| TST-I02-041 | 041 | Given canary names and numbers pushed through lend, return and OPAC paths, when logs, traces and metrics are searched, then there are 0 matches. | S |
| TST-I02-042 | 042 | Given a throttled connection at the owner-set bandwidth, when staff lend and return, then both complete. | E |
| TST-I02-043 | 043 | Given a keyboard or scanner only, when staff lend and return, then no pointer is needed. | U |
| TST-I02-044 | 044 | Given loans whose member reference was removed at retention end, and refusal records and any history-view records past their retention period, when audit entries and all stored records are searched for a link to the member, then none is found. | S |
| TST-I02-045 | 045 | Given a staff session that has ended, when the desk device storage is inspected, then no member name or member-linked loan data remains (an opaque request code may remain). | S |
| TST-I02-046 | 046 | Given a librarian whose role is revoked at time T, when the librarian submits a request after the owner-set period, then it is refused NOT_AUTHORIZED. | S |
| TST-I02-047 | 047 | Given a platform operator without a grant, when it requests member-linked loan data, then it is denied; with a time-limited grant it is allowed, recorded and expires. | S |
| TST-I02-048 | 048 | Given a school role not designated under PAR-I02-14, when it requests an export, then it is denied; a role the owner designates is allowed and recorded; the platform data-subject export by the privacy officer role is an AWBMS test, not an I02 oracle. | S |
| TST-I02-049 | 049 | Given any loan or return screen, when a status is shown, then it is also shown as text and is not carried by color alone. | U |
| TST-I02-050 | 050 | Given the connection dropped after a request was sent, when the staff member retries with the same key, then the true outcome is returned and no duplicate exists. | P |
| TST-I02-051 | 051 | Given a member category with no configured loan period or limit, when a loan is requested, then it is refused POLICY_MISSING and nothing is created. | I |
| TST-I02-052 | 052 | Given an erasure of a member reference at time T, when state is restored from a backup made before T, then the member reference is not present after the restore. | S |
| TST-I02-053 | 053 | Given a designated role views a member's history, when the audit is read, then the view is recorded with actor and time; and, where a member reference is kept under OQP-I02-08, it is gone when the closed loans' member references are removed. | S |
| TST-I02-054 | 054 | Given an auditor reads audit entries, when the audit is read by a second auditor, then the first read is recorded. | S |
| TST-I02-055 | 055 | Given Siswa Contoh A shows no card and a lookup key is designated, when an authorized librarian searches by that key, then only a matching member of the same school is offered; a key that is not designated, or a member of another school, gives NOT_FOUND. | S |
| TST-I02-056 | 056 | Given a lookup without a card, when the audit is read, then it shows actor, time and key type and neither the key value nor a member name. | S |
| TST-I02-057 | 057 | Given E-003 is damaged, when authorized staff make it lendable again with a reason code, then it is lendable and audited; without permission: NOT_AUTHORIZED. Given E-005 was recorded as lost and then as found, when authorized staff make it lendable with a reason code, then it is lendable. | I |
| TST-I02-058 | 058 | Given the loan of E-005 closed as lost, when authorized staff record it as found, then the closed loan is not reopened, no loan exists, E-005 is not lendable until restored under REQ-I02-057, and a return request is still refused NO_ACTIVE_LOAN. | I |
| TST-I02-059 | 059 | Given Siswa Contoh A holds E-001 and the request code was lost, when a new lending request for E-001 names Siswa Contoh A, then staff are told it is already on loan to this member and no second loan exists; for Siswa Contoh B the refusal is COPY_ON_LOAN, saying nothing about the holder. | I |
| TST-I02-060 | 060 | Given a staff session that ended, when a request is submitted, then it is refused with the session-ended message, not NOT_AUTHORIZED, and nothing is created; given a revoked role, the refusal is NOT_AUTHORIZED. | I |
| TST-I02-061 | 061 | Given authorized staff open the overdue list, when the audit is read, then the opening is recorded with actor and time and no member is named. | S |
| TST-I02-062 | 062 | Given a lend task in progress, when the screen is inspected, then only the member fields listed for that task are shown and no list of the member's other loans. | U |
| TST-I02-066 | 066 | Given a lend task that has ended, when the screen is inspected, then no member name or member data remains on it. | U |
| TST-I02-063 | 063 | Given an owner-designated accessibility level, when each staff and public screen is reviewed against it, then every criterion is met or the failure is recorded. | U |
| TST-I02-064 | 064 | Given an OPAC request that is rate limited, one that finds nothing and one that fails, when each is shown, then each carries its message with a next step and no member data or internal detail. | E |
| TST-I02-067 | 067 | Given a lending request refused LIMIT_REACHED under key K3, when the member returns a book and the same request is sent again with K3, then it succeeds, creates one loan, and no earlier refusal is replayed. | I |
| TST-I02-068 | 068 | Given a return closed the loan of E-001 under key K4 and the key retention period has ended, when the same return is sent again with K4, then it is refused NO_ACTIVE_LOAN and nothing changes. | I |
| TST-I02-069 | 069 | Given E-005 is recorded as lost and not yet as found, when authorized staff try to make it lendable, then the request is refused STATUS_CHANGE_NOT_ALLOWED, the status is unchanged and the refusal is recorded. | I |

## 7. Outcome baseline metrics

Baselines are measured before any target is set. All baselines are `(to be measured)`. All targets are `(set by owner; not yet set)`. Member-level reports are never produced: aggregate figures hide any group smaller than a size `(set by owner; not yet set)`.

| ID | Metric | Definition and unit | Collection before the product | Baseline | Links |
| --- | --- | --- | --- | --- | --- |
| MET-I02-01 | Desk lend time | Median seconds from scan of the member card to handing over the book | Timed observation of a sample of transactions, no names recorded | (to be measured) | REQ-I02-043 |
| MET-I02-02 | Desk return time | Median seconds per return | As above | (to be measured) | REQ-I02-015 |
| MET-I02-03 | Copy conflict count | Number of cases per term where one copy was recorded as lent twice or found on shelf while on loan | Librarian interview and logbook review | (to be measured) | REQ-I02-001 |
| MET-I02-04 | Overdue share | Loans past due as a share of active loans on a chosen date | Count from the existing record | (to be measured) | REQ-I02-022 |
| MET-I02-05 | Overdue follow-up effort | Minutes per week the librarian spends finding and listing late loans | Interview and diary sample | (to be measured) | REQ-I02-023 |
| MET-I02-06 | Refusal rate by cause | Refused requests as a share of requests, by reason code | Not available in a paper process; first product measure | (to be measured) | REQ-I02-007 |
| MET-I02-07 | Availability lookup time | Seconds for a member to learn whether a title is available | Timed observation | (to be measured) | REQ-I02-033 |
| MET-I02-08 | Reach | Share of enrolled members who borrowed at least once in a term, aggregate only | Existing counts, if any | (to be measured) | Equity of access |
| MET-I02-09 | Unassisted desk completion | Share of lend and return tasks completed without help (usability, issue #4) | Usability sessions in issue #4 | NOT_RUN | REQ-I02-043 |
| MET-I02-10 | Reconciliation effort | Hours per term to reconcile the shelf with the loan record | Interview | (to be measured) | REQ-I02-001 |

Metrics measure operating outcomes, not learning outcomes. This document makes no claim that circulation software improves reading or learning.

## 8. User-research protocol

### 8.1 Objectives and questions

| ID | Research question | Informs |
| --- | --- | --- |
| RQ-I02-01 | How do schools of different levels and sizes record loans and returns today, and where does the single-copy rule break? | REQ-I02-001, 015, MET-I02-03 |
| RQ-I02-02 | Which eligibility rules do schools actually apply, and who decides exceptions? | REQ-I02-009 to 014, PAR-I02-01 to 04 |
| RQ-I02-03 | What happens at the desk when a book is damaged, lost, scanned twice or the connection fails? | REQ-I02-016 to 028 |
| RQ-I02-04 | What do members, guardians and staff expect to be private about borrowing? | REQ-I02-034, 037 |
| RQ-I02-05 | What availability information do members need before visiting? | REQ-I02-033, 035 |
| RQ-I02-06 | Who is the real process owner of library rules in a school, and what can they approve? | Section 11 |

### 8.2 Recruitment criteria (CANDIDATE)

| Criterion | Candidate value |
| --- | --- |
| Schools | At least three schools covering at least two profiles from PAUD/TK/RA, SD/MI, SMP/MTs, SMA/MA/SMK/MAK and boarding (count `(set by owner; not yet set)`) |
| Variation | At least one school with a dedicated librarian, one where a teacher covers the desk, one with unreliable connectivity |
| Roles per school | A librarian or desk officer, a school administrator, a teacher who borrows; the person who decides library rules |
| Exclusions | Anyone who cannot give free consent, or who reports to the researcher |
| Students | Not recruited by default (section 8.3) |

### 8.3 Consent and ethics

| Topic | Approach |
| --- | --- |
| Adult participants | Informed consent in writing or recorded, in plain Indonesian, stating purpose, what is noted, who sees it, retention and the right to withdraw at any time. This mirrors UU 27/2022 Art. 22 (verified 2026-12-09); whether it applies to research notes is for the privacy reviewer. |
| Recording | No audio or video unless the participant agrees separately; default is handwritten notes |
| Observation at the desk | Observe the librarian's practice only. Record no borrower names, card numbers or book-and-borrower pairs. If a borrower's data is visible, it is not noted |
| Minors | Not interviewed or observed as participants unless the process owner approves, the school consents, a parent or guardian gives consent (UU 27/2022 Art. 25(2), verified 2026-12-09) and the child assents. Student needs are first sought through librarians and teachers. Status: `PENDING` (`BLK-I02-04`) |
| Data handling | Participants get codes (for example `P-A1`). Raw notes stay outside this public repository in storage that the researching organization controls. Retention of raw notes: `(set by owner; not yet set)` |
| Synthetic data | Only synthetic examples go into the repository |
| Ethics review | Whether an institutional ethics review is required: `UNVERIFIED`; ask the process owner and the privacy reviewer |

### 8.4 Methods

Contextual observation of the circulation desk for a sample period, a walk-through of the school's existing forms (blank templates only), semi-structured interviews (guide below), and a joint review of the draft SOP in section 9. After each session the researcher writes an evidence record `EVD-I02-nnn` with participant code, date, method, finding and the `REQ-I02-` or `PAR-I02-` it affects. A requirement stays `CANDIDATE` until an evidence record and a process-owner decision exist (section 11).

### 8.5 Interview guide (Panduan wawancara)

Opening script (Pembuka): "Terima kasih bersedia berbicara. Kami mempelajari cara sekolah mengelola peminjaman buku. Ini bukan penilaian terhadap Anda. Anda boleh berhenti atau melewatkan pertanyaan kapan saja. Kami tidak mencatat nama anak atau data pribadi." (Thank you for talking with us. We are studying how schools manage lending. This is not an evaluation of you. You may stop or skip any question at any time. We do not note children's names or personal data.)

| ID | Pertanyaan (Indonesian) | English gloss |
| --- | --- | --- |
| Q-I02-01 | Ceritakan bagaimana peminjaman buku berjalan di sekolah ini dari awal sampai buku kembali. | Walk me through lending from start to the book's return. |
| Q-I02-02 | Alat apa yang dipakai untuk mencatat: kartu, buku catatan, lembar kerja, atau aplikasi? | What do you record with: cards, logbook, spreadsheet or an application? |
| Q-I02-03 | Siapa saja yang boleh meminjamkan dan menerima pengembalian? | Who may lend and take returns? |
| Q-I02-04 | Pernahkah satu buku tercatat dipinjam dua orang atau tidak ditemukan di rak? Ceritakan kejadian terakhir. | Has one book been recorded as lent twice or not found on the shelf? Tell me about the last time. |
| Q-I02-05 | Siapa yang boleh meminjam? Apa syaratnya? | Who may borrow, and on what conditions? |
| Q-I02-06 | Berapa buku boleh dipinjam sekaligus dan untuk berapa lama? Apakah berbeda untuk guru dan siswa? | How many books at once and for how long; does it differ for teachers and students? |
| Q-I02-07 | Apa yang terjadi bila anggota punya pinjaman terlambat dan ingin meminjam lagi? | What happens if a member with late loans wants to borrow again? |
| Q-I02-08 | Siapa yang memutuskan pengecualian, dan bagaimana alasannya dicatat? | Who decides exceptions and how is the reason recorded? |
| Q-I02-09 | Bagaimana buku terlambat diketahui dan ditindaklanjuti? | How are late books found and followed up? |
| Q-I02-10 | Apakah ada denda atau penggantian? Bagaimana dikelola dan oleh siapa? | Are there fines or replacements; how and by whom are they handled? (Asked only to learn current practice; not to design money handling.) |
| Q-I02-11 | Apa yang dilakukan bila buku rusak saat dikembalikan? | What is done if a book returns damaged? |
| Q-I02-12 | Apa yang dilakukan bila buku dinyatakan hilang? | What is done if a book is declared lost? |
| Q-I02-13 | Apa yang terjadi bila anggota sudah lulus, pindah, atau berhenti tetapi masih membawa buku? | What happens if a member has left but still holds a book? |
| Q-I02-14 | Bagaimana anggota tahu apakah buku tersedia? | How do members learn whether a book is available? |
| Q-I02-15 | Siapa yang boleh melihat riwayat pinjam seorang anggota, dan untuk apa? | Who may see a member's borrowing history, and why? |
| Q-I02-16 | Apakah ada kekhawatiran tentang kerahasiaan bacaan siswa? | Are there concerns about the privacy of students' reading? |
| Q-I02-17 | Berapa lama catatan pinjaman disimpan sekarang, dan siapa yang menetapkan? | How long are loan records kept now, and who decides? |
| Q-I02-18 | Seberapa sering koneksi internet di meja perpustakaan terputus? | How often does the connection at the desk fail? |
| Q-I02-19 | Apa yang Anda lakukan saat koneksi atau listrik mati? | What do you do when the connection or power fails? |
| Q-I02-20 | Perangkat apa yang ada di meja (komputer, ponsel, pemindai kode)? | What devices are at the desk (computer, phone, code scanner)? |
| Q-I02-21 | Apa yang paling menyita waktu atau paling sering salah? | What takes most time or goes wrong most often? |
| Q-I02-22 | Siapa yang berwenang menyetujui aturan perpustakaan di sekolah ini? | Who has authority to approve library rules in this school? |
| Q-I02-23 | Hal apa yang tidak boleh dilakukan sistem otomatis? | What must an automated system never do? |
| Q-I02-24 | Apa saja alasan yang dipakai untuk pengecualian pinjaman dan untuk catatan susulan? | Which reasons are used for loan exceptions and late entries? |
| Q-I02-25 | Bagaimana anggota dikenali di meja bila kartu tidak dibawa, dan siapa yang memeriksa? | How is a member recognized at the desk without a card, and who checks? |
| Q-I02-26 | Bagaimana buku rusak dinyatakan layak lagi, dan apa yang dilakukan bila buku hilang ditemukan? | How is a damaged book declared fit again, and what is done when a lost book is found? |

Observation checklist (Daftar periksa observasi): number of staff at the desk, scan or write steps, repeated steps, queue length at peak, what is visible to people waiting, and what happens in a refusal. Notes record counts and timings, never names.

## 9. Standard operating procedure

SOP step names are Indonesian with an English gloss. The As-Is procedure is a hypothesis (`UA-I02-01`). The To-Be procedures are `CANDIDATE` and need process-owner review. Roles: Pustakawan (librarian), Peminjam (borrower), Admin sekolah (school administrator), Sistem (authoritative circulation service).

### 9.1 SOP-I02-01 As-Is (hypothesis)

| Step | Actor | Langkah (Indonesian) | English gloss |
| --- | --- | --- | --- |
| 1 | Peminjam | Membawa buku dan kartu anggota ke meja | Brings the book and member card to the desk |
| 2 | Pustakawan | Memeriksa kartu atau daftar anggota | Checks the card or member list |
| 3 | Pustakawan | Menulis judul, nama, tanggal pinjam, dan tanggal kembali di kartu atau buku | Writes title, name and dates on a card or logbook |
| 4 | Pustakawan | Menyerahkan buku | Hands over the book |
| 5 | Peminjam | Mengembalikan buku | Returns the book |
| 6 | Pustakawan | Mencari catatan dan mencoretnya | Finds the record and strikes it through |
| 7 | Pustakawan | Menata kembali buku di rak | Reshelves the book |

Hypothesized weaknesses: no check that the copy is already lent, no uniform eligibility check, overdue found by hand, no trace of who changed a record.

### 9.2 SOP-I02-02 To-Be: lend (Meminjamkan)

| Step | Actor | Langkah | English gloss | Exception |
| --- | --- | --- | --- | --- |
| 1 | Pustakawan | Pindai tanda anggota; bila tidak dibawa, cari anggota dengan kunci yang ditetapkan sekolah (PAR-I02-09) | Scan the member's identification; if it is not brought, find the member by a key the school designates | Not found: NOT_FOUND refusal (section 4.2); no lookup configured: ask the member to return with the card |
| 1a | Pustakawan | Pastikan orang di meja sesuai dengan anggota yang tampil, dengan cara yang ditetapkan sekolah | Check that the person at the desk matches the member shown, by a method the school sets | Mismatch: do not lend; refer to the school administrator |
| 2 | Pustakawan | Pindai kode eksemplar buku | Scan the copy code | Not found: NOT_FOUND refusal |
| 3 | Pustakawan | Kirim permintaan pinjam | Submit the lending request | Connection lost: SOP-I02-05 |
| 4 | Sistem | Memeriksa wewenang, sekolah, anggota, eksemplar, dan batas | Checks authority, school, member, copy and limits | Refusal: case A, B |
| 5 | Sistem | Mencatat pinjaman dan jejak audit dalam satu hasil | Records the loan and audit as one outcome | |
| 6 | Pustakawan | Sebutkan tanggal kembali dan serahkan buku | States the due date and hands over the book | |
| 7 | Pustakawan | Selesaikan transaksi agar data anggota hilang dari layar (`REQ-I02-066`) | Finish the transaction so the member data clears from the screen | |

### 9.3 SOP-I02-03 To-Be: return (Menerima pengembalian)

| Step | Actor | Langkah | English gloss | Exception |
| --- | --- | --- | --- | --- |
| 1 | Pustakawan | Pindai kode eksemplar | Scan the copy code | |
| 2 | Pustakawan | Periksa kondisi buku | Inspect the book's condition | Damaged: case D |
| 3 | Pustakawan | Kirim permintaan kembali | Submit the return request | Connection lost: SOP-I02-05 |
| 4 | Sistem | Menutup pinjaman aktif satu kali | Closes the active loan once | No loan: case E |
| 5 | Pustakawan | Tata buku di rak atau pisahkan bila rusak | Reshelve or set aside if damaged | |

### 9.4 SOP-I02-04 To-Be: exceptions (Pengecualian)

| Case | Situation | Langkah | English gloss |
| --- | --- | --- | --- |
| A | Copy already on loan (Eksemplar sedang dipinjam) | Tampilkan alasan; tawarkan eksemplar lain atau lihat katalog. Tidak ada pengecualian. | Show the reason; offer another copy or the catalogue. No override exists. |
| B | Member ineligible (Anggota tidak layak) | Tampilkan alasan; untuk batas atau keterlambatan, pustakawan boleh mengecualikan dengan alasan tertulis; untuk keanggotaan tidak aktif, rujuk ke admin sekolah. | Show the reason; for limit or overdue, the librarian may override with a written reason; for inactive membership, refer to the administrator. |
| C | Duplicate scan or retry (Pindaian ganda) | Ulangi permintaan yang sama (sistem memakai kode permintaan yang sama); hasil pertama dikembalikan, tidak ada pinjaman kedua. Bila kode hilang (misalnya halaman dimuat ulang), lihat kasus H. | Retry the same request (the system reuses the same request code); the first result returns, no second loan. If the code is lost, for example after a page reload, see case H. |
| D | Damaged copy (Buku rusak) | Catat kondisi rusak saat pengembalian (`REQ-I02-020`); buku tidak dapat dipinjam sampai dinyatakan layak. Setelah diperbaiki, petugas berwenang memulihkannya dengan kode alasan (`REQ-I02-057`). Tidak ada biaya dicatat. | Record damaged at the return; not lendable until fit again. After repair, authorized staff restore it with a reason code. No charge is recorded. |
| E | Return without active loan (Tidak ada pinjaman aktif) | Tampilkan alasan; periksa apakah salah pindai; bila pernah dinyatakan hilang, lihat kasus G. | Show the reason; check for a mis-scan; if it was declared lost, see case G. |
| F | Lost copy (Buku hilang) | Catat hilang; pinjaman ditutup dengan hasil hilang; tindak lanjut di luar sistem. | Record lost; loan closes with a lost outcome; follow-up happens outside the system. |
| G | Lost copy found (Buku hilang ditemukan) | Jangan proses sebagai pengembalian. Catat sebagai ditemukan (`REQ-I02-058`); pinjaman lama tetap tertutup; buku dipinjamkan lagi hanya setelah dipulihkan dengan kode alasan (`REQ-I02-057`). | Do not process it as a return. Record it as found; the old loan stays closed; it is lent again only after restoration with a reason code. |
| H | Retry after the request code was lost (Kode permintaan hilang) | Ajukan permintaan pinjam yang sama untuk anggota yang sama. Bila sistem menyatakan buku sudah dipinjam anggota ini (`RSN-I02-15`), pinjaman pertama sudah tercatat; jangan ulangi. Bila tidak, periksa pinjaman aktif anggota (`REQ-I02-065`) sebelum membuat permintaan baru. | Submit the same lending request for the same member. If the system says the copy is already on loan to this member, the first loan was recorded; do not repeat. Otherwise check the member's active loans before a new request. |

### 9.5 SOP-I02-05 To-Be: outage (Gangguan koneksi)

| Step | Actor | Langkah | English gloss |
| --- | --- | --- | --- |
| 1 | Pustakawan | Jika hasil permintaan tidak pasti, jangan menganggap berhasil; tekan "Coba lagi" setelah koneksi pulih (sistem memakai kode permintaan yang sama; kode itu bukan data anggota dan boleh disimpan untuk percobaan ulang). | If the outcome is unknown, do not assume success; press "Try again" once the connection returns (the system reuses the same request code; the code is not member data and may be kept for the retry). |
| 1a | Pustakawan | Jika sesi berakhir, masuk kembali dan periksa apakah permintaan terakhir sudah tercatat sebelum mengulang (kasus H bila kode hilang). | If the session ended, sign in again and check whether the last request was recorded before repeating it (case H if the code is lost). |
| 2 | Pustakawan | Jika koneksi mati lama, catat di buku darurat: kode eksemplar, kode anggota, tanggal, jam. | If the outage is long, note copy code, member code, date and time in an emergency logbook. |
| 3 | Pustakawan | Setelah pulih, masukkan sebagai entri susulan dengan tanggal sebenarnya dan alasan (`REQ-I02-028`). | After recovery, enter it as a late entry with the actual date and a reason. |
| 4 | Admin sekolah | Tinjau entri susulan dan musnahkan buku darurat sesuai aturan sekolah. | Review late entries and dispose of the emergency logbook under school rules. |

The emergency logbook holds member data on paper, so its storage and disposal need the same privacy review as digital records (sibling document, `THR-I02-` entries on offline use).

### 9.6 SOP-I02-06 To-Be: overdue follow-up (Tindak lanjut keterlambatan)

| Step | Actor | Langkah | English gloss |
| --- | --- | --- | --- |
| 1 | Pustakawan | Pastikan layar tidak terlihat oleh orang yang menunggu atau orang lain | Make sure the screen cannot be seen by people waiting or others |
| 2 | Pustakawan | Buka daftar pinjaman terlambat sekolah sendiri | Open the school's overdue list |
| 3 | Pustakawan | Hubungi peminjam secara langsung dan sopan; jangan umumkan di depan umum | Contact the borrower directly and politely; never announce it publicly |
| 4 | Pustakawan | Terima pengembalian (SOP-I02-03) atau catat hilang (case F) | Accept the return or record lost |
| 5 | Admin sekolah | Tinjau keterlambatan berulang sebagai masalah layanan, bukan hukuman | Review repeated lateness as a service issue, not a punishment |

## 10. Process models

These are Mermaid approximations of swim lanes (subgraphs). They are not BPMN 2.0 XML and have not been validated by a modeler or schema; that is scoped to issue #5.

### 10.1 BPM-I02-01 As-Is lending and return (hypothesis)

```mermaid
flowchart TD
  subgraph B["Lajur Peminjam"]
    B1["Bawa buku dan kartu"]
    B2["Kembalikan buku"]
  end
  subgraph L["Lajur Pustakawan"]
    L1["Periksa kartu anggota"]
    L2["Tulis catatan pinjam"]
    L3["Serahkan buku"]
    L4["Cari dan coret catatan"]
    L5["Tata di rak"]
  end
  B1 --> L1 --> L2 --> L3 --> B2 --> L4 --> L5
```

The diagram shows the assumed paper process in which nothing prevents a second record for the same copy.

### 10.2 BPM-I02-02 To-Be lending with exception paths

```mermaid
flowchart TD
  subgraph A["Lajur Admin sekolah"]
    A0["Atur kebijakan dan status anggota"]
    A9["Tinjau pengecualian dan entri susulan"]
  end
  subgraph P["Lajur Peminjam"]
    P1["Bawa buku dan tanda anggota"]
  end
  subgraph L["Lajur Pustakawan"]
    L1["Pindai anggota dan eksemplar"]
    L2["Kirim permintaan"]
    L3["Serahkan buku dan sebut tanggal kembali"]
    L4["Tampilkan alasan penolakan"]
    L5["Catat di buku darurat"]
    L6["Pertimbangkan pengecualian dengan alasan"]
    L7["Ulangi permintaan yang sama"]
    L8["Masukkan entri susulan"]
  end
  subgraph S["Lajur Sistem"]
    S0{"Layanan terjangkau?"}
    S2{"Berwenang dan satu sekolah?"}
    S1{"Permintaan sudah pernah diproses?"}
    S8{"Isi permintaan sama?"}
    S3{"Eksemplar boleh dipinjam?"}
    S4{"Eksemplar sedang dipinjam?"}
    S5{"Anggota layak?"}
    S6["Catat pinjaman dan audit satu hasil"]
    S7["Kembalikan hasil sebelumnya"]
  end
  subgraph U["Lajur Auditor"]
    U1["Periksa jejak audit contoh"]
  end
  A0 --> P1 --> L1 --> L2 --> S0
  S0 -- "tidak" --> L5 --> L8 --> S2
  S0 -- "ya" --> S2
  S2 -- "tidak" --> L4
  S2 -- "ya" --> S1
  S1 -- "ya" --> S8
  S8 -- "ya" --> S7 --> L3
  S8 -- "tidak" --> L4
  S1 -- "tidak" --> S3
  S3 -- "tidak" --> L4
  S3 -- "ya" --> S4
  S4 -- "ya" --> L4
  S4 -- "tidak" --> S5
  S5 -- "ya" --> S6 --> L3
  S5 -- "tidak, batas atau terlambat" --> L6
  S5 -- "tidak, keanggotaan" --> L4
  L6 -- "disetujui" --> S6
  L6 -- "ditolak" --> L4
  L7 --> S2
  L2 -. "hasil tidak pasti" .-> L7
  S6 --> A9
  S6 --> U1
```

The diagram shows the lending flow, in which authorization is checked before the request key, a repeated key with the same content returns the earlier result, a repeated key with different content is refused, a copy already on loan can never be overridden, only limit or overdue refusals can be overridden with a reason, and an outage leads to a paper note and a later marked entry.

### 10.3 BPM-I02-03 To-Be return with exception paths

```mermaid
flowchart TD
  subgraph P["Lajur Peminjam"]
    P1["Kembalikan buku"]
  end
  subgraph L["Lajur Pustakawan"]
    L1["Pindai eksemplar"]
    L2["Periksa kondisi"]
    L3["Kirim permintaan kembali"]
    L4["Tata di rak"]
    L5["Pisahkan buku rusak"]
    L6["Tampilkan alasan: tidak ada pinjaman aktif"]
    L7["Catat hilang bila tidak kembali"]
  end
  subgraph S["Lajur Sistem"]
    S1{"Permintaan sudah pernah diproses?"}
    S2{"Ada pinjaman aktif?"}
    S3["Tutup pinjaman satu kali dan catat audit"]
    S4["Kembalikan hasil sebelumnya"]
    S5["Tandai eksemplar tidak dapat dipinjam"]
    S6["Tutup pinjaman dengan hasil hilang, catat audit, tandai tidak dapat dipinjam, tanpa langkah biaya"]
  end
  P1 --> L1 --> L2 --> L3 --> S1
  S1 -- "ya" --> S4
  S1 -- "tidak" --> S2
  S2 -- "tidak" --> L6
  S2 -- "ya" --> S3
  S3 -- "kondisi layak" --> L4
  S3 -- "kondisi rusak" --> S5 --> L5
  L7 --> S6
```

The diagram shows that a return closes the loan once, that a repeated return gives the earlier result, that a return never depends on membership status, and that damaged or lost outcomes make the copy not lendable without any monetary step.

## 11. Process owner validation

Status: `PENDING`. No process owner has been identified, contacted or has validated anything. Nothing in this document is a process-owner decision. Under owner decision DEC-003 in [DECISIONS.md](../../DECISIONS.md) (issue #1 comment, OD-02), work continues as candidates, and issue #3 stays open for the human activities below.

Role that can satisfy it: the person with authority over library rules in a participating school or foundation, typically the head of the school library or the principal (`UA-I02-02`, `Q-I02-22`). The role is confirmed in discovery.

| ID | Evidence that would satisfy validation | Status |
| --- | --- | --- |
| PV-I02-01 | A named role confirms the single-active-loan rule for a physical copy, and that no override is ever allowed | PENDING |
| PV-I02-02 | The role confirms or corrects membership eligibility rules and the twelve policy parameters PAR-I02-01 to 09, 11, 12 (school time zone) and 14 (export roles), including the coded reason lists; `PAR-I02-10` is for the repository owner and `PAR-I02-13` is the platform value, fixed | PENDING |
| PV-I02-03 | The role confirms the exception list (cases A to H) and the outage procedure by walking through `SOP-I02-02` to `SOP-I02-06` | PENDING |
| PV-I02-04 | The role confirms that fines, payments and automatic sanctions stay out of the first slice | PENDING |
| PV-I02-05 | The role confirms the OPAC rule: availability only, no member identity, and decides whether due dates may ever be shown | PENDING |
| PV-I02-06 | A dated record names the role, the document identifier and version reviewed, and the decision for each item, kept in the repository as a decision record without personal data | PENDING |
| PV-I02-07 | Evidence records `EVD-I02-nnn` from at least the sessions in section 8, linked to the requirements they confirm or change | NOT_RUN |

Until these exist, every `REQ-I02-` stays `CANDIDATE` and the Gate 9 checklist item "Process owner confirms one active loan per copy and membership eligibility" is not satisfied.

## 12. Dependencies and open questions

Placement: `DEC-006` makes the library a candidate internal AWBMS module admitted after AWBMS v1 Gate 9; whether AWBMS admits it, and which platform capabilities (tenancy, access, audit, idempotency, retention) can be reused, remains `BLOCKED` on `BLK-I02-01`. AWBMS ADR-0022 (ahliweb/awbms#136, closed 2026-12-10) accepted school-domain admission as a candidate path that opens only after the v1 Gate 9 decision in ahliweb/awbms#124, through a post-v1 PRD delta and ADR; admission itself stays `PENDING` (G10; [DECISIONS.md](../../DECISIONS.md), "Upstream dispositions"). AWBMS v1 also excludes `reporting`, `workflow`, `sync_storage` and `form_drafts` (`BLK-FND-01`, issue #2 `BLK-ADM-04`), while I02 needs overdue lists and aggregate counts, and the owner of school staff screens is undecided (`BLK-I02-13`). Not-yet-existing inputs: copy identity and status from I01, and member identity and status from A03 (`BLK-I02-06`).

| ID | Open question | Options (recommended first) | Consequence |
| --- | --- | --- | --- |
| OQ-I02-01 | Who is the process owner for the pilot? | 1. A school library head in a pilot school. 2. The principal. 3. A foundation-level library coordinator. | Option 1 knows the desk but may lack authority over privacy; option 2 can approve policy but not practice; option 3 gives consistency across schools but distance |
| OQ-I02-02 | Are students involved directly in research? | 1. No, through librarians and teachers only. 2. Yes, with guardian consent and school approval. | Option 1 loses direct voice; option 2 adds consent work and child-data risk |
| OQ-I02-03 | Are class-set or bulk loans to teachers in the first slice? | 1. Deferred. 2. In, as a separate member category. | Option 1 keeps the slice small; option 2 may be needed for adoption |
| OQ-I02-04 | Is an automatic overdue block (REQ-I02-011) wanted at all? | 1. Configurable, off by default. 2. Always on. 3. Not in the slice. | Option 1 respects "no automated consequential decisions" and lets schools choose |
| OQ-I02-05 | Is late entry (REQ-I02-028) worth its risk (past-dated records)? | 1. Include as Could and review in issue #5. 2. Replace by paper only, no late entry. | Option 2 weakens traceability of outage transactions |
| OQ-I02-06 | What happens to closed loans of a school that has set no retention period (`REQ-I02-040`)? | 1. Remove the member reference at closing, as the requirement states. 2. Keep a short default period set by the programme owner. | Option 1 is the most private but removes lost-copy follow-up for that school; option 2 needs a decision on the default |
| OQ-I02-07 | What if an outage lasts longer than the idempotency key lifetime (`REQ-I02-005`)? | 1. Handle through a marked late entry (`REQ-I02-028`). 2. Set the key lifetime longer than the longest planned outage (needs an AWBMS change). | Option 1 reuses an existing path; option 2 stores keys longer |
| OQ-I02-08 | Is lookup of a member without a card wanted, and by which key (`REQ-I02-055`, `UXF-I02-04`)? | 1. Yes, by member number only, recorded. 2. Yes, also by name within the school, recorded. 3. No; the member returns with the card or the administrator helps. | Option 1 limits browsing; option 2 helps small schools but widens browsing risk (`THR-I02-033`); option 3 is most private and slows the desk |
| OQ-I02-09 | How does staff recover when the request code is lost after a page reload (`REQ-I02-059`, `UXF-I02-06`)? | 1. The system confirms when the active loan is the same member's, as written. 2. Keep the code only in the open page and accept loss on reload. 3. Staff check the member's active loans by hand. | Option 1 is least error-prone but tells the staff member a fact about that member's loan; option 3 adds steps |
| OQ-I02-10 | Are views of active loans (overdue list, per-member active loans) recorded like loan history (`UXF-I02-08`)? | 1. Record each opening of the overdue list (`REQ-I02-061`); the per-member view (`REQ-I02-065`) is not recorded under this option; the check inside a lending request is part of that request. 2. Record every view of any member's active loans. 3. Record none. | Option 1 gives a trail without a second log of members but leaves per-member browsing untraced; option 2 is stricter and noisier; option 3 leaves all browsing of active loans untraced |
| OQ-I02-11 | Under `DEC-008` a person who staffs the libraries of two schools has a principal in each school tenant; `DEC-012` and [ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md) federate guardians only. Are staff accounts federated or separate (`UXF-I02-12`)? | 1. Federated single login per person, as for guardians, if the owner extends `DEC-012`. 2. Separate accounts per school with desk switching by signing out. 3. Separate accounts plus a written switching and revocation checklist. | Not decided here. Option 1 fits `DEC-012` but needs an owner decision and an AWBMS capability; options 2 and 3 keep tenants isolated but leave two credentials to revoke (`REQ-I02-046`, `THR-I02-035`) |
| OQ-I02-12 | Which accessibility level applies (`REQ-I02-063`, `PAR-I02-10`, `UXF-I02-10`)? | 1. WCAG 2.2 level AA as the target (candidate; matches the AWCMS patterns as noted in step 4). 2. WCAG 2.1 level AA. 3. No stated level. | The owner and an accessibility reviewer decide; option 3 leaves `REQ-I02-043`, `049` and `063` untestable. The standard was not fetched here (`UNVERIFIED`) |
| OQ-I02-13 | May damage be recorded outside a return, for example when a copy is found damaged on the shelf or while on loan (`REQ-I02-020`)? | 1. Only at return, as written. 2. Also for a copy not on loan, by authorized staff. 3. Also for a copy on loan, without closing the loan. | Option 1 is simplest but a damaged copy on the shelf stays lendable; options 2 and 3 add a status change that needs audit (`REQ-I02-029`) |
| OQ-I02-14 | A repeated request that was refused is evaluated afresh (`REQ-I02-067`), so its key is not protected against reuse with different content (`REQ-I02-006`) and a repeat may get a different answer (G2). Is that acceptable? | 1. Accept it: the refusal is cheap to re-ask and nothing is created (matches AWBMS `ALG-12`; recommended). 2. Ask AWBMS to store refusal outcomes under the key. 3. Store a small I02-owned refusal outcome keyed the same way, with its own retention. | Option 1 needs no new data; option 2 changes the platform; option 3 adds a retained record that needs a retention row |
| OQ-I02-15 | May a copy recorded as lost be made lendable in one step, without a separate found recording (`REQ-I02-057`, `069`, G4)? | 1. No: found first, then restore, as in SOP case G (CANDIDATE; recommended). 2. Yes, with a reason code, recording "found" implicitly. | Option 1 keeps two audited steps and an explicit trail for `THR-I02-034`; option 2 saves a step at the desk and merges two facts |
| OQ-I02-16 | Does any school role need to export member-linked data outside a data-subject request (`REQ-I02-048`, `PAR-I02-14`, G5)? | 1. No role in the first slice; only the platform data-subject path (CANDIDATE; recommended). 2. The school administrator, for a named purpose, recorded. 3. A designated role per school. | Option 1 adds no export screen and no insider export path; options 2 and 3 need a purpose, a screen and an audit design |
| OQ-I02-17 | Where does the school time zone live (`PAR-I02-12`, `REQ-I02-022`, G6)? | 1. An I02 policy parameter per school, as written (CANDIDATE; recommended). 2. An AWBMS tenant attribute, if AWBMS adds one (`BLK-I02-15`). 3. The staff member's own profile time zone. | Option 3 would give two staff of one school different overdue days and is not recommended; option 2 is cleanest but depends on AWBMS |
| OQ-I02-18 | After the key retention period, a repeated return of a copy that has been lent again would close the new loan (`REQ-I02-068`, G7). How is that prevented? | 1. A return request names the loan it closes, so a stale repeat is refused (DECIDED, `DEC-015`, 2026-12-10: option 1b, copy plus `expectedLoanId`; not frozen). 2. Accept the risk; the desk confirms the member. 3. Not available while the platform key period is fixed at 24 hours (AWBMS `PRM-09`). | Option 1 is the safest and changes the request shape; option 3 needs an AWBMS change (`OQ-I02-07`) |

## 13. Traceability to the pilot definition

| Pilot element (blueprint) | Requirements | Tests |
| --- | --- | --- |
| One copy, one active loan | REQ-I02-001, 013 | TST-I02-001, 013 |
| Member eligibility and scope | REQ-I02-002, 009, 010, 011, 014, 032, 046, 051, 055, 056 | TST-I02-002, 009, 010, 011, 014, 032, 046, 051, 055, 056 |
| Transaction with constraint or lock | REQ-I02-001, 026 | TST-I02-001, 026 |
| Duplicate retry returns same result | REQ-I02-005, 006, 016, 027, 050, 059, 060, 067, 068 | TST-I02-005, 006, 016, 027, 050, 059, 060, 067, 068 |
| Return once, exception | REQ-I02-015 to 021, 057, 058, 069 | TST-I02-015 to 021, 057, 058, 069 |
| Audit | REQ-I02-029 to 031, 044, 054, 061 | TST-I02-029 to 031, 044, 054, 061 |
| Public OPAC without member identity | REQ-I02-033 to 036, 064 | TST-I02-033 to 036, 064 |
| Reading privacy | REQ-I02-025, 034, 037 to 041, 044, 045, 047, 048, 052, 053, 062, 065, 066 | TST-I02-025, 034, 037 to 041, 044, 045, 047, 048, 052, 053, 062, 065, 066 |
| Accessibility (issue #3 non-functional note) | REQ-I02-043, 049, 063 | TST-I02-043, 049, 063 |
| Reserve if applicable | Deferred (section 4) | n/a |

## 14. Blocker register

| ID | Description | Evidence | Owner role | What unblocks it | Affects |
| --- | --- | --- | --- | --- | --- |
| BLK-I02-01 | AWBMS v1 Gate 9 has not passed and no AWBMS admission record exists for a library module; placement as a candidate internal module is decided by `DEC-006`, so admission, capability reuse and the v1 scope gaps are open | `DEC-006`; AWBMS `PD-22` at 63c018a; AWBMS ADR-0022 (ahliweb/awbms#136, closed 2026-12-10): candidate path only, after the v1 Gate 9 decision in ahliweb/awbms#124, via a post-v1 PRD delta and ADR (G10; DECISIONS.md "Upstream dispositions"); no admission record | AWBMS maintainers and repository owner | The AWBMS v1 Gate 9 outcome, then the post-v1 PRD delta, ADR and an AWBMS admission record | #3, #5, #6, #7 |
| BLK-I02-02 | No school process owner identified or available | No contact exists; issue #3 scope | Programme owner, to name a school or foundation role | A named role and a review session (section 11) | #3, #4, #7 |
| BLK-I02-03 | No user research has been performed; personas and the As-Is process are hypotheses | Section 2 | Research lead with the process owner | Sessions per section 8 and evidence records | #3, #4 |
| BLK-I02-04 | Participation of minors needs approval and a guardian consent mechanism | UU 27/2022 Art. 25(2) | Process owner and privacy or legal reviewer | A written decision, or confirmation that minors are not involved | #3, #4 |
| BLK-I02-05 | Retention periods for loan history, refusal records and audit are not set | Sibling document | Process owner and privacy or legal reviewer | Retention decision per data class | #3, #5, #7 |
| BLK-I02-06 | Copy identity (I01) and member identity (A03) are not specified by any slice | Blueprint groups A and I | Owners of the readiness maps (issues #8 and #10) | A defined input contract for I02 | #5, #6 |
| BLK-I02-07 | Policy parameter values and the coded reason lists are unknown | Section 4.1 (`PAR-I02-01` to `14`) | Process owner | Values and lists from the school | #3, #4, #5 |
| BLK-I02-08 | Connectivity profile and offline policy are undecided | Roadmap: offline is resilience, no dual writer | Operations planning (issue #11) with the process owner | Business impact analysis and decision | #3, #5, #11 |
| BLK-I02-13 | AWBMS v1 does not include `reporting`, `workflow`, `sync_storage` or `form_drafts` (`BLK-FND-01`) and has no admitted home for school staff screens (ADR-0001 note 2, AWBMS ADR-0013); I02 depends on overdue lists, aggregate counts and a librarian screen surface | MASTER-BLUEPRINT `BLK-FND-01` and group I row; issue #2 `BLK-ADM-04` and `BLK-ADM-13` | AWBMS repository owner | A recorded capability disposition and an admin-surface decision in issue #2 | #4, #5, #6, #7 |
| BLK-I02-14 | No accessibility level is set and no accessibility reviewer is named | `PAR-I02-10`; `OQ-I02-12`; `UXF-I02-10` | Repository owner with an accessibility reviewer | A set level and a named reviewer | #4, #7 |
| BLK-I02-15 | AWBMS at `63c018a` has no tenant-level time zone (only a nullable per-principal `time_zone`), so the school-local day of `REQ-I02-022` has no platform source | AWBMS ERD and data dictionary at `63c018a` (`time_zone` column of the profile table; `VERIFIED` 2026-12-10); `PAR-I02-12`; `OQ-I02-17` | AWBMS maintainers, with the process owner for the school value | A tenant attribute in AWBMS or a recorded decision to keep the time zone as an I02 policy parameter | #5, #6, #7 |

## 15. Acceptance criteria for issue #3 (this document's contribution)

The privacy-side clauses are satisfied, or not, in [I02-THREAT-PRIVACY.md](I02-THREAT-PRIVACY.md). This table covers every clause of the issue.

| Clause | Status in this document | Evidence or reason |
| --- | --- | --- |
| AC1: Given the single-loan REQ, when reviewed, then one outcome and a related TST | Drafted; review `PENDING` | `REQ-I02-001` states one outcome; `TST-I02-001` is its test; independent review not yet done |
| AC2: Given child data, then minimization, basis and retention are approved | OPEN | Proposals are in the sibling document; approval is `PENDING` (privacy or legal reviewer, process owner) |
| AC3: Given the user is unavailable, then status is pending | Satisfied as recorded | Section 11 and `BLK-I02-02` record `PENDING` |
| Architecture addition: AWBMS sole backend, AWCMS frontend only, no dual write, missing prerequisites explicit | Satisfied in text; review `PENDING` | Section 1, `REQ-I02-026`, `BLK-I02-01`, `BLK-I02-06`, `BLK-I02-13` |
| Scope: user and librarian discovery | Plan only | Section 8; execution `NOT_RUN` |
| Scope: atomic PRD | Drafted, `CANDIDATE` | Section 6 |
| Scope: SOP and BPMN As-Is and To-Be | Drafted, `CANDIDATE` | Sections 9 and 10; owner review `PENDING` |
| Scope: legal mandate, DPIA, data lifecycle, access | In sibling document | `I02-THREAT-PRIVACY.md` |
| Scope: outcome baseline | Defined; values not measured | Section 7 |
| Scope: synthetic data; blocker if the owner is unavailable | Satisfied | Synthetic names only; `BLK-I02-02` |
| DoD: evidence and source versions recorded | Drafted; independent review `PENDING` | Header and section 2 |
| DoD: applicable checks pass | See pull request | Documentation checker result is reported on the pull request |
| DoD: human review per authority | `PENDING` | Independent reviewer (DEC-002) and process owner |
| DoD: no claim of unexecuted tests or approvals | Drafted; independent review `PENDING` | All `TST-` are `NOT_RUN`; approvals are `PENDING` |
| DoD: single issue, branch, PR, `Closes #<number>` | Not applicable here | Handled when the pull request is opened; issue #3 must stay open per DEC-003 because human activities remain |
| Dependency: issue #2 disposed | `BLOCKED` | `BLK-I02-01`; upstream disposition recorded (ADR-0022, candidate path, G10), AWBMS admission still `PENDING` |
| Findings of step 4 returned to this step | Drafted; review `PENDING` | Section 17 maps `UXF-I02-01` to `12` to changes; owner and reviewer decisions remain open (`OQ-I02-08` to `12`) |
| Findings of step 5 to 7 returned to this step | Drafted; review `PENDING` | Section 17 maps G1 to G10 to changes; owner decisions remain open (`OQ-I02-14` to `18`, `OQP-I02-08`, `09`) |

## 16. What this document does not claim

It does not claim that any process owner, school, librarian, teacher, student or guardian was consulted or validated anything; that any persona, job, As-Is process or requirement is true or approved; that any test exists or was run; that AWBMS has admitted or can host a library module; that any API, table or screen is defined; that any legal basis, consent route or retention period is approved; that any outcome metric has a value; or that the design is compliant, certified, usable or ready for implementation. It authorizes no product code and does not pass any Gate 9 or Gate 15.

## 17. Changes from step-4 and step-5 findings

Version v0.3.0 answers the findings `UXF-I02-01` to `12` of the step-4 UX document ([I02-03](I02-UX-PROTOTYPE-UXT.md), section 9; the table restates each finding). Two further gaps from the parallel step-4 review (damage recorded while a copy is on loan; SOP case E naming another school's book) are also handled. Every change is a `CANDIDATE`; none is a decision. No identifier was renumbered. The matching changes in the sibling document are listed in its section 20.

| Finding | Change in this document |
| --- | --- |
| UXF-I02-01 | Next step added to `RSN-I02-06` and `RSN-I02-08`; section 4.2 states that every message names one, so `REQ-I02-007` holds |
| UXF-I02-02 | `RSN-I02-04` now mentions the exception, matching `REQ-I02-012`, `RSN-I02-05` and `SOP-I02-04` case B |
| UXF-I02-03 | `PAR-I02-07` (override reasons), `PAR-I02-08` (late-entry reasons) and `PAR-I02-11` (restoration and found-copy reasons) defined; `REQ-I02-012` and `REQ-I02-028` cite them; `Q-I02-24`; `BLK-I02-07` widened |
| UXF-I02-04 | `REQ-I02-055`, `056`, `PAR-I02-09`, `SOP-I02-02` steps 1 and 1a (desk identity check), `Q-I02-25`, `OQ-I02-08`; whether lookup exists stays open |
| UXF-I02-05 | `REQ-I02-057` (also for a found copy) and `058`, `PAR-I02-11`, `SOP-I02-04` cases D, E and G, `REQ-I02-017` clarified, `RSN-I02-08` points to "found", `Q-I02-26`; damage only at return (`REQ-I02-020`, `OQ-I02-13`); case E matches `RSN-I02-07` |
| UXF-I02-06 | `REQ-I02-050` and `045` clarified (a request code is not member data and may be kept; member data may not); `REQ-I02-059`, `RSN-I02-15`, `SOP-I02-04` case H, `OQ-I02-09` |
| UXF-I02-07 | `RSN-I02-11` and `REQ-I02-060`; `SOP-I02-05` step 1a |
| UXF-I02-08 | "Loan history" defined in section 6.1 as closed loans; `REQ-I02-065` for a member's active loans (unrecorded under `OQ-I02-10` option 1); `REQ-I02-037` and `053` reworded; `REQ-I02-061` records overdue-list openings; `OQ-I02-10` |
| UXF-I02-09 | `REQ-I02-062` (fields shown) and `066` (cleared when the task ends); `SOP-I02-02` step 7 and `SOP-I02-06` step 1a; sibling trace of `THR-I02-016` updated |
| UXF-I02-10 | `PAR-I02-10`, `REQ-I02-063` (candidate WCAG 2.2 AA, pending owner and reviewer), `OQ-I02-12`, `BLK-I02-14`; `REQ-I02-043` and `049` now cite `PAR-I02-10` |
| UXF-I02-11 | `RSN-I02-12` to `14` and `REQ-I02-064` for the public OPAC |
| UXF-I02-12 | `OQ-I02-11` recorded as an open question; nothing decided; sibling `OQP-I02-07` and `THR-I02-035` |

### 17.1 Findings from the step 5 to 7 data design and its review (v0.4.0)

Version v0.4.0 answers the findings G1 to G10 that the [#5 data design](I02-DATA-ACCESS-ALGORITHMS.md) (I02-04, section 8.1) and its independent review returned to steps 2 and 3. Mapping to the data design's list: G1=`F5-R01`, G2=`F5-R02`, G3=`F5-R04`, G4=`F5-R05`, G5=`F5-R06`, G6=`F5-R07`, G7=`F5-R03`, G8=`F5-R10`, G9=`F5-R09`, G10=`F5-R08`; `F5-R11` belongs to the step-4 UX document (returned to #4, which still lists "damaged" as a status-change target in `DN-I02-18` and needs the `RSN-I02-16` copy). Returned to #5: the `refusal_records` reason-code check and `ALG-I02-009` must add `RSN-I02-16` and the recording of refused copy status changes (`REQ-I02-030`); the stale-repeat-return case of `OQ-I02-18` is not covered by `FM-I02-15`. Every change is a `CANDIDATE`; no owner question is decided and no identifier was renumbered. AWBMS statements were re-read at `63c018a` on 2026-12-10.

| Finding | Change in this document |
| --- | --- |
| G1 | No requirement change here; retention rows `RET-I02-12` and `13` and the new `DPI-I02-18` (copy status history, which carries a staff reference) are in the sibling document |
| G2 | `REQ-I02-005` and `006` reworded to successful outcomes within `PAR-I02-13`; new `REQ-I02-067` (a refused request is evaluated afresh) and `TST-I02-067`; `OQ-I02-14`. Basis: AWBMS `ALG-12` stores only 2xx outcomes and removes the claim row otherwise (`VERIFIED`) |
| G3 | `REQ-I02-053` and `044` reworded (actor and time; a member reference only if the owner chooses it, and it must not outlive the closed loans); `OQP-I02-08` in the sibling document (three options) |
| G4 | `REQ-I02-057` reworded to the strict two-step; new `REQ-I02-069`, `RSN-I02-16` (STATUS_CHANGE_NOT_ALLOWED) and `TST-I02-069`; `TST-I02-057` reworded; `OQ-I02-15` keeps the single-step alternative open |
| G5 | `REQ-I02-048` reworded; paragraph "How `REQ-I02-048` is met" below section 6.8; `PAR-I02-14`; `OQ-I02-16`; `TST-I02-048` reworded. The AWBMS privacy officer role, not a school role, executes the subject-request export |
| G6 | `REQ-I02-022` reworded to the school-local date; `PAR-I02-12`; `BLK-I02-15`; `OQ-I02-17`; `TST-I02-022` reworded. Basis: AWBMS holds only a nullable per-principal `time_zone` (`VERIFIED`) |
| G7 | `REQ-I02-016` bounded by `PAR-I02-13`; new `REQ-I02-068` and `TST-I02-068`; `OQ-I02-18` for a stale repeat after the copy was lent again. Basis: AWBMS `REQ-039` (24 hours) and `ALG-12` (`VERIFIED`) |
| G8 | No requirement change here; the access rows are decided as a candidate in the sibling document (`ACC-I02-05`, `OQP-I02-09`) |
| G9 | No requirement change here; `AUD-I02-03` reworded in the sibling document; `REQ-I02-044` also covers a history-view record |
| G10 | `BLK-I02-01` and the placement paragraph of section 12 updated to the AWBMS ADR-0022 disposition; the acceptance row for issue #2 updated |

## Changelog

- v0.4.2 (2026-12-10): `OQ-I02-18` decided by the owner (`DEC-015`, option 1b); note of `REQ-I02-068` aligned; requirement text unchanged.
- v0.4.1 (2026-12-10): consistency sweep 2026-12-10: `PV-I02-02` extended to the school-value parameters `PAR-I02-12` and `PAR-I02-14` added in v0.4.0; `PAR-I02-10` (owner) and `PAR-I02-13` (platform value) unchanged.
- v0.4.0 (2026-12-10): findings of step 5 to 7 returned to step 2 (G1 to G10): `REQ-I02-067` to `069` and `TST-I02-067` to `069` (`NOT_RUN`); `PAR-I02-12` to `14`; `RSN-I02-16`; `REQ-I02-005`, `006`, `016`, `022`, `044`, `048`, `053`, `057` reworded (G2, G7, G6, G3, G5, G4); `OQ-I02-14` to `18`; `BLK-I02-15`; `BLK-I02-01` updated (G10); section 17 extended (17.1); after review: privacy-officer path corrected (`RB-33`, `SOD-04`), `REQ-I02-030` extended to refused copy status changes, `REQ-I02-004` uses the school time zone, `OQ-I02-18` and `PAR-I02-13` reframed, F5-R mapping added.
- v0.3.0 (2026-12-10): findings of step 4 returned to step 2 (`UXF-I02-01` to `12`): `REQ-I02-055` to `066` and `TST-I02-055` to `066` (`NOT_RUN`); `PAR-I02-07` to `11`; `RSN-I02-04`, `06`, `08` reworded and `RSN-I02-11` to `15` added; `REQ-I02-012`, `017`, `023`, `028`, `037`, `045`, `050`, `053` reworded; loan history defined; `SOP-I02-02`, `04`, `05`, `06` steps and cases G and H; `Q-I02-24` to `26`; `OQ-I02-08` to `13`; `BLK-I02-14`; section 17 added; review fixes F3b-01 to 11 applied.
- v0.2.0 (2026-12-10): independent review fixes F3-01…F3-26: current pins and `REF-nn`/`DEC-nnn` names; placement per DEC-006; `BLK-I02-13`; compound requirements split; `REQ-I02-049` to `054` and `TST-I02-049` to `054` added; `OQ-I02-06`, `OQ-I02-07`; refusal copy, SOP and diagram wording; American spelling.
- v0.1.0 (2026-12-09): First candidate discovery plan and PRD for pilot I02 (Document Changeset `I02-01`): personas, scope decision, `REQ-I02-001` to `048`, `TST-I02-001` to `048` (`NOT_RUN`), `MET-I02-01` to `10`, research protocol, `SOP-I02-01` to `06`, `BPM-I02-01` to `03`, process-owner validation `PENDING`, blockers `BLK-I02-01` to `08`.
