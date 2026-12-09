# I02 School Library Circulation: UI/UX Prototype Candidate and Usability-Test Plan

Version: v0.2.2 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #4 | Lifecycle step(s): 4

Document Changeset: I02-03

Evidence baseline: AWSS main `5dfe337` (read 2026-12-10; the v0.2.2 alignment was made at main `8c6b218`); sibling documents [I02-DISCOVERY-PRD.md](I02-DISCOVERY-PRD.md) v0.2.0 (`I02-01`) and [I02-THREAT-PRIVACY.md](I02-THREAT-PRIVACY.md) v0.2.0 (`I02-02`) when this document was written, v0.4.0 and v0.4.0 at the alignment, where only the statements named in the changelog were updated; [admission and frontend compatibility document](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md) v0.2.1 section E; [DECISIONS.md](../../DECISIONS.md) v0.3.0, v0.3.1 at the alignment (`DEC-001` to `DEC-012`, including [`DEC-008`](../../DECISIONS.md#decisions) and [`DEC-012`](../../DECISIONS.md#decisions)); AWCMS `0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd` (`docs/awcms/14_ui_ux_design_system.md`, `.claude/skills/awcms-ux-review/SKILL.md`, `docs/research/system-admin-design-evidence-profile-2026-12-01.md`; read 2026-12-10); [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (fetched and read 2026-12-10). AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` was not re-read for this changeset: statements about AWBMS are quoted from the admission document. No user has seen any screen in this document.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is the candidate UI/UX prototype specification and usability-test plan for pilot slice I02 (school library circulation). It turns the requirements `REQ-I02-001` to `069` of the PRD (the screens were designed against `REQ-I02-001` to `054`; `055` to `069` came with PRD v0.3.0 and v0.4.0 and are traced only where the changelog says so) into low-fidelity screens, names the data each screen needs (inputs for the contract work in issue #6), and plans the usability tests (`UXT-I02-`) that would validate the screens with real people. A prototype here means wireframes and copy on paper, not running software.

**Scope.** Staff screens for the circulation desk, the public online public access catalogue (OPAC) page, refusal and outage states, accessibility, scanner and keyboard operation, low-bandwidth and small-screen behaviour, host candidates, a reverse trace REQ to UI to UXT, findings about the PRD, blockers and the acceptance table for issue #4.

**Non-goals.** No tables or data model (issue #5), no permission matrix (issue #5), no API contract or mock (issue #6), no Gate 9 decision (issue #7), no product code, no visual design (colors, typography), no choice of frontend host. Nothing here is validated: every `UXT-I02-` result is `NOT_RUN` and the design freeze is held (section 7.5).

**Relationships.** Upstream: the PRD (requirements, refusal copy `RSN-I02-01` to `16`, SOP, process models), the threat and privacy analysis (OPAC rules `OPR-I02-`, access candidates `ACC-I02-`, minimization `DPI-I02-`), [ADR-0001](../../ADR-0001-RUST-BACKEND.md) (AWBMS is the sole target backend; AWCMS family supplies frontends only), and [`DEC-008`](../../DECISIONS.md#decisions): each school is its own AWBMS tenant, so a library belongs to exactly one school, the screens show one school only and there is no school switcher. Downstream: issue #5 (access and data), #6 (contracts and mock consume the data needs `DN-I02-`), #7 (Gate 9 treats missing UXT as No-Go).

```mermaid
flowchart TD
  L1["UI-I02-001 Scan member"] --> L2["UI-I02-002 Scan copy"]
  L2 --> L3["UI-I02-003 Result"]
  L2 --> R5["UI-I02-005 Refusal"]
  R5 --> O6["UI-I02-006 Override with reason"]
  O6 --> L3
  L2 --> U11["UI-I02-011 Unknown outcome"]
  U11 --> L3
  RT["UI-I02-004 Return"] --> R5
  RT --> U11
  CS["UI-I02-007 Copy status, lost, damaged"]
  ML["UI-I02-008 Member lookup"] --> L2
  OD["UI-I02-009 Overdue list"] --> RT
  LE["UI-I02-012 Late entry"]
  OP["UI-I02-010 Public OPAC"]
```

The diagram shows how the staff screens connect: lending runs from member scan to copy scan to a result, a refusal may lead to an override, and a lost connection leads to the unknown-outcome screen. The public OPAC stands alone and shares no screen with staff.

## 2. Design basis

### 2.1 Design rules (CANDIDATE)

| ID | Rule | Trace |
| --- | --- | --- |
| DR-I02-01 | A loan or return is shown as recorded only after the service answers that it is durably stored. There is no optimistic "done" state and no local queue. | REQ-I02-026, 045 |
| DR-I02-02 | Every status is text first; color and icon only support it. | REQ-I02-049 |
| DR-I02-03 | Every refusal shows the stable reason code, the Indonesian message and one next step. | REQ-I02-007 |
| DR-I02-04 | A refusal that cannot be overridden shows no override control; an overridable refusal shows it only to a role that may use it, else a disabled control with a sentence naming the missing permission. The server decides in both cases. | REQ-I02-003, 012, 013 |
| DR-I02-05 | No screen has an amount, fee, fine or payment field. | REQ-I02-024 |
| DR-I02-06 | Member data on screen is the minimum for the task, is cleared when the transaction ends or the staff session ends, and never appears on the public page. | REQ-I02-034, 037, 045 |
| DR-I02-07 | Free-text fields are avoided: reasons are chosen from a coded list, because free text invites personal facts. | DPI-I02-08, REQ-I02-012 |
| DR-I02-08 | A scan and a keyboard entry are the same input; the whole flow works without a pointer. | REQ-I02-043 |
| DR-I02-09 | An unknown outcome is never presented as success or as failure; the only offered recovery is to retry the same request. | REQ-I02-027, 050 |
| DR-I02-10 | Screens are host-neutral: they assume no AWCMS shell, no framework and no session mechanism. | ADR-0001, BLK-ADM-13 |
| DR-I02-11 | Staff pages carry member and copy codes only in a POST body, never in the URL; code fields set autocomplete off; staff responses are no-store so history or cache cannot show member data after the session ends. OPAC search terms are not put in a URL logged with a client address. | REQ-I02-034, 041, 045; DPI-I02-12 |

### 2.2 Reviewed AWCMS patterns: used and not used

The AWCMS admin UX guidance at `0fdd00a` (document `docs/awcms/14_ui_ux_design_system.md`) is used as a pattern reference only. No code or text is copied, no component is adopted and no extraction decision exists (`BLK-I02-UX-11`). The same research note states that, as of its own snapshot `f5ccee96` (2026-12-01), a usability-test report was still a recorded gap in the AWCMS flow and its design artifacts were reference-only, so these patterns arrive without user validation.

| ID | AWCMS pattern (section of the document) | Use in I02 | Status |
| --- | --- | --- | --- |
| PAT-I02-01 | Four states: loading as skeleton, empty with an explanation, no results distinct from empty, error with retry and correlation id (screen rule 7; "Mandatory state pattern") | All list and lookup screens; correlation id is shown only if it holds no personal data | Used, modified |
| PAT-I02-02 | Reason panel: a risky action asks for a mandatory reason in a native dialog (`ReasonPanel`, ADR-0125; screen rule 8) | UI-I02-006 override, UI-I02-012 late entry | Used as pattern, coded reasons instead of free text |
| PAT-I02-03 | Confirm dialog replacing the browser confirm (`ConfirmDialog`, ADR-0125) | UI-I02-007 lost and damaged | Used as pattern |
| PAT-I02-04 | Keyboard-first full-screen entry with a scan or search field focused (section "Fullscreen operational entry") | UI-I02-001, 002, 004, 007 | Used for field focus and Enter; the function-key map is not adopted by default (key conflicts with browsers and scanners are `UNVERIFIED`) |
| PAT-I02-05 | Read-only is visible: disabled control plus one sentence naming the missing permission (screen rule 10) | UI-I02-005, 006 | Used |
| PAT-I02-06 | Personal values masked and labelled (screen rule 11) | UI-I02-008, 009 | Used; the masking choice is `OQU-I02-03` |
| PAT-I02-07 | 360 px without horizontal scroll, tables stack (screen rule 12), scroll regions focusable and named (Issue #907) | UI-I02-009, 010 | Used as target; not tested |
| PAT-I02-08 | WCAG 2.2 AA as design and review target, with the criteria 2.2 adds (section "Accessibility (WCAG 2.2 AA)"); AWCMS states it is a target, not a conformance claim | Section 6.2 | Used as target |
| PAT-I02-09 | Optimistic update, offline banner and local queue ("Offline: banner + queue; the action is still stored locally"; `SyncIndicator`) | None | NOT used: conflicts with DR-I02-01, `REQ-I02-026`, `REQ-I02-045` and the blueprint rule of no second writer |
| PAT-I02-10 | Shell-owned title, sidebar and top bar (ADR-0120, ADR-0051) | None | NOT used: the host is undecided (section 3) |

## 3. Host candidates (staff and public)

The frontend host of the staff screens is undecided (`BLK-ADM-13` in the admission document, mirrored by `BLK-I02-13` in the PRD). AWBMS version 1 slices are contract-only and own no screen (AWBMS ADR-0013, as recorded in the admission document section E.3). The native-client session model of AWCMS-Lynx is an open AWBMS decision (`BLK-ADM-08`). No compatibility is assumed or verified anywhere in this section.

| ID | Candidate host | Fit for | Verdict recorded in the admission document | What is missing |
| --- | --- | --- | --- | --- |
| HC-I02-01 | AWCMS-Astro admitted user admin or portal with a server-side broker (BFF) | Staff screens | `requires decision` (section E.1) | The broker is not built; an Astro decision naming AWBMS; school contract paths (none exist) |
| HC-I02-02 | AWCMS admin shell hosting school screens | Staff screens | `requires decision` (E.3) | Ownership of school staff screens (`BLK-ADM-13`); the shell is bound to the AWCMS backend, which the owner direction does not cover |
| HC-I02-03 | AWCMS-Lynx persona app (web or mobile) | Teacher self-service later; not the desk | `requires decision` (E.2) | Native session model (`BLK-ADM-08`); the librarian is not one of the listed personas (student, guardian, teacher); client not run against a live backend |
| HC-I02-04 | AWBMS-owned screens | Any | No verdict recorded; excluded by ADR-0013 (contract-only), as stated in the admission document B.4 and E.3 | A decision by the AWBMS maintainers |
| HC-I02-05 | AWCMS-Astro public site reading a public projection | Public OPAC | `compatible for frozen content paths only`; `requires decision` for school flows (E.1) | A new anonymous public-projection contract (issue #6); live availability cannot be baked into a static build |

| Screen group | Screens | Host candidates considered | Decision |
| --- | --- | --- | --- |
| Staff, desk | UI-I02-001 to 007, 011, 012 | HC-I02-01, 02, 04 (03 only for a later teacher view) | `BLOCKED` on `BLK-I02-UX-01` |
| Staff, supervision | UI-I02-008, 009 | HC-I02-01, 02, 04 | `BLOCKED` on `BLK-I02-UX-01` |
| Public | UI-I02-010 | HC-I02-05 | `BLOCKED` on `BLK-I02-UX-01` and issue #6 |

Options for the host question, recommended first: (1) keep the screens host-neutral and test the prototype outside any host until `BLK-ADM-13` is disposed; this costs nothing now and delays only the hosted build; (2) assume HC-I02-01 for staff and HC-I02-05 for the public page, because both roles are named in ADR-0001's frontend table, which risks rework if the Astro decision differs; (3) assume HC-I02-02, which fastest reuses admin patterns but makes the AWCMS application the AWSS admin host without an owner decision. This document takes option 1.

## 4. Screen inventory

Persona IDs are those of the PRD. "Cond." names the test conditions of section 7.

| ID | Screen | Persona | Main REQ | Tasks |
| --- | --- | --- | --- | --- |
| UI-I02-001 | Lend, step 1: scan member | PER-I02-01 | 009, 043 | UXT-I02-01, 03 |
| UI-I02-002 | Lend, step 2: scan copy | PER-I02-01 | 001, 008, 010, 043 | UXT-I02-01, 02 |
| UI-I02-003 | Lend, result and due date | PER-I02-01 | 004, 026, 049 | UXT-I02-01 |
| UI-I02-004 | Return | PER-I02-01 | 015 to 019 | UXT-I02-07 to 09 |
| UI-I02-005 | Refusal display (all reasons) | PER-I02-01 | 007, 013 | UXT-I02-02 to 06, 17, 22 |
| UI-I02-006 | Exception with reason code | PER-I02-01 | 012, 013 | UXT-I02-04, 05, 22 |
| UI-I02-007 | Copy status, lost, damaged | PER-I02-01 | 019 to 021, 024 | UXT-I02-08, 10 |
| UI-I02-008 | Member lookup (minimal data) | PER-I02-01, 05 | 009, 037 | UXT-I02-15 |
| UI-I02-009 | Overdue list | PER-I02-01, 05 | 022, 023 | UXT-I02-14 |
| UI-I02-010 | Public OPAC search and availability | PER-I02-07, 03 | 033 to 036 | UXT-I02-16 |
| UI-I02-011 | Unknown outcome, outage, session ended ("Coba lagi") | PER-I02-01 | 005, 016, 027, 050 | UXT-I02-11, 12 |
| UI-I02-012 | Late entry (Could) | PER-I02-01, 05 | 028 | UXT-I02-13 |

## 5. Screen specifications

All names, codes and dates in the wireframes are synthetic. Angle brackets such as `<tanggal>` stand for values the service computes from policy parameters that are `(set by owner; not yet set)`. Each copy row has an identifier `MSG-I02-nn`; the refusal messages are those of `RSN-I02-01` to `16` in PRD section 4.2 and are not repeated except where this document proposes a change; `RSN-I02-15` and `16` have no screen text elsewhere, so their copy is `MSG-I02-50` and `51` in section 5.4.

### 5.1 UI-I02-001 and UI-I02-002 Lend: scan member, scan copy

```
+--------------------------------------------------------------------+
| SD Contoh Satu - Perpustakaan  [Bantuan]  Pustakawan Contoh [Keluar] |
+--------------------------------------------------------------------+
| Pinjamkan buku                                    Langkah 1 dari 2  |
| Kode anggota  [ MEM-A001__________ ]  [Lanjut]   [Cari anggota]     |
| Pindai kartu atau ketik kode, lalu tekan Enter.                      |
| (area status, kosong)                                                |
+--------------------------------------------------------------------+
| Anggota: Siswa Contoh A - Siswa - Aktif      Pinjaman aktif: 1      |
| Kode eksemplar [ E-001____________ ]  [Pinjamkan]  [Ganti anggota]  |
+--------------------------------------------------------------------+
```

The upper block is step 1; the lower block replaces it after the member is accepted (step 2).

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-01 | Pinjamkan buku | Lend a book |
| MSG-I02-02 | Pindai kartu atau ketik kode, lalu tekan Enter. | Scan the card or type the code, then press Enter. |
| MSG-I02-03 | Anggota: {nama} - {kategori} - {status} | Member: {name} - {category} - {status} |
| MSG-I02-04 | Memproses. Mohon tunggu. | Processing. Please wait. |
| MSG-I02-49 | Bantuan: hubungi admin sekolah | Help: contact the school administrator (same place on every staff screen, 3.2.6) |

Data needs: `DN-I02-01`, `02`, `03`, `06`, `12`, `13`. Traces: `REQ-I02-001`, `008`, `009`, `010`, `014`, `043`, `051`.

Behavior and notes:
- An unknown member code shows `RSN-I02-07` with the wording of `MSG-I02-26`.
- Enter submits; focus moves to the next field only after the service has accepted or refused, never on typing (WCAG 3.2.2). Fields are labelled (3.3.2, 1.3.1).
- The member line shows the name for recognition at the desk (it catches use of another person's card, `THR-I02-002`). Whether to show the full name is `OQU-I02-01`. No photo, no class, no history. "Ganti anggota" clears member data at once.
- "Pinjaman aktif" is the member's own active-loan count; the limit is shown only when configured (`PAR-I02-02`). If the policy is not configured the screen shows `RSN-I02-10` before step 2.
- While the request is pending the submit control is disabled and `MSG-I02-04` is announced as a status message (4.1.3). The request code is created once per attempt and reused on retry (UI-I02-011).
- Small screen: one column, fields stacked, no horizontal scroll. Low bandwidth: each step is one small read; the lend itself is one write.

### 5.2 UI-I02-003 Lend result

```
+--------------------------------------------------------------------+
| [OK] TERCATAT                                                        |
| Siswa Contoh A meminjam: Kisah Awan (E-001)                          |
| Tanggal kembali: <tanggal>                                            |
| [Pinjam buku lain untuk anggota ini]                    [Selesai]    |
+--------------------------------------------------------------------+
```

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-05 | Tercatat. {nama} meminjam {judul} ({kode}). Tanggal kembali: {tanggal}. | Recorded. {name} borrowed {title} ({code}). Due: {date}. |
| MSG-I02-06 | Pinjam buku lain untuk anggota ini | Lend another book to this member |
| MSG-I02-07 | Selesai | Done (clears the member from the screen) |

Data needs: `DN-I02-03`. Traces: `REQ-I02-004`, `026`, `049`, `043`.

Notes: "Tercatat" appears only after the durable-storage answer (DR-I02-01). The word is in text with an icon (1.4.1). The due date is stated aloud by the librarian (SOP-I02-02 step 6). "Selesai" is the end of the transaction and clears member data (`REQ-I02-045`). The result is announced as a status message without moving focus (4.1.3); after it, focus is placed on "Pinjam buku lain untuk anggota ini" so that Enter continues (2.4.3).

### 5.3 UI-I02-004 Return

```
+--------------------------------------------------------------------+
| Terima pengembalian                                                  |
| Kode eksemplar [ E-001____________ ]  [Periksa]                      |
| Kisah Awan (E-001)   Jatuh tempo: <tanggal>   Terlambat <n> hari     |
| Kondisi buku saat kembali (pilih salah satu):                        |
| [Terima: layak dipinjam]  [Terima: rusak]  [Batal]                   |
| Buku tidak kembali?  [Catat hilang]                                  |
+--------------------------------------------------------------------+
```

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-08 | Terima pengembalian | Accept a return |
| MSG-I02-09 | Kondisi buku saat kembali (pilih salah satu) | Condition of the book on return (choose one) |
| MSG-I02-10 | Terima: layak dipinjam | Accept: fit to lend |
| MSG-I02-11 | Terima: rusak | Accept: damaged |
| MSG-I02-12 | Dikembalikan. {judul} ({kode}) dapat dipinjam lagi. | Returned. {title} ({code}) can be lent again. |
| MSG-I02-13 | Dikembalikan. {judul} ({kode}) ditandai rusak dan tidak dapat dipinjam. | Returned. {title} ({code}) is marked damaged and cannot be lent. |

Data needs: `DN-I02-02`, `04`. Traces: `REQ-I02-015`, `016`, `017`, `018`, `019`, `020`, `043`.

Notes:
- The screen does not show the borrower: the return never depends on member status (`REQ-I02-018`) and the name is not needed. Whether librarians want it is tested in `UXT-I02-07` and fed to `OQU-I02-01`.
- Two buttons and no default for the condition, so a damaged book is not made lendable by a habitual Enter (`OQU-I02-02`). Either button is the one submit; "Batal" leaves nothing recorded.
- "Terlambat" is a text status, not only a color (`REQ-I02-049`). No fine or charge is shown (`REQ-I02-024`).
- A copy with no active loan shows `RSN-I02-08`; an unknown code shows `RSN-I02-07`.

### 5.4 UI-I02-005 Refusal display

```
+--------------------------------------------------------------------+
| [X] DITOLAK  Buku ini sedang dipinjam.                               |
|     Silakan pilih eksemplar lain atau lihat ketersediaan di katalog. |
|     Kode alasan: COPY_ON_LOAN                                         |
| [Pindai eksemplar lain]   [Lihat ketersediaan]   [Tutup]             |
+--------------------------------------------------------------------+
```

One component shows every refusal; only the text, code and actions change. Actions per reason (CANDIDATE):

| Reason | Primary next action | Other actions | Override control |
| --- | --- | --- | --- |
| RSN-I02-01 COPY_ON_LOAN | Scan another copy | View availability: opens UI-I02-010 (public OPAC); no staff catalogue screen is designed (I01 is out of scope) | None, never |
| RSN-I02-02 COPY_NOT_LENDABLE | Open copy status (UI-I02-007) | Scan another copy | None, never |
| RSN-I02-03 MEMBER_INACTIVE | Close; refer to the school administrator | Member lookup | None, never |
| RSN-I02-04 LIMIT_REACHED | Return a book first | Consider exception (UI-I02-006) | Only if permitted, with reason |
| RSN-I02-05 OVERDUE_BLOCK | Return the late book | Consider exception | Only if permitted, with reason |
| RSN-I02-06 NOT_AUTHORIZED | Close; ask the school administrator | None | None |
| RSN-I02-07 NOT_FOUND | Retype or rescan the code | None | None |
| RSN-I02-08 NO_ACTIVE_LOAN | Check for a mis-scan; if the copy should be on loan, ask the school administrator | Copy status | None |
| RSN-I02-09 REQUEST_CONFLICT | Start a new transaction | None | None |
| RSN-I02-10 POLICY_MISSING | Close; ask the school administrator | None | None |
| RSN-I02-11 SESSION_ENDED | Sign in again, then check whether the last request was recorded (UI-I02-011 variant C) | None | None |
| RSN-I02-15 ALREADY_ON_LOAN_TO_MEMBER | Check the due date; do not lend again | None | None, never |
| RSN-I02-16 STATUS_CHANGE_NOT_ALLOWED | Open copy status (UI-I02-007) and check the status | Scan another copy | None, never |

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-14 | DITOLAK | REFUSED |
| MSG-I02-15 | Kode alasan: {kode} | Reason code: {code} |
| MSG-I02-16 | Pertimbangkan pengecualian | Consider an exception |
| MSG-I02-17 | Anda belum memiliki izin untuk pengecualian. Hubungi admin sekolah. | You do not have permission for exceptions. Contact the school administrator. |
| MSG-I02-46 | Pindai eksemplar lain | Scan another copy |
| MSG-I02-47 | Lihat ketersediaan | View availability |
| MSG-I02-50 | Buku ini sudah tercatat dipinjam oleh anggota ini. Tidak ada pinjaman kedua yang dibuat; periksa tanggal kembali. | This copy is already recorded as on loan to this member; no second loan was made; check the due date. (`RSN-I02-15`, shown only when the request named that member.) |
| MSG-I02-51 | Perubahan status ini tidak diizinkan untuk eksemplar ini. Periksa status eksemplar. | This status change is not allowed for this copy. Check the copy's status. (`RSN-I02-16`, shown on UI-I02-007.) |

Data needs: `DN-I02-03`, `05`, `12`, `15`. Traces: `REQ-I02-007`, `002`, `003`, `013`, `017`, `049`, `051`, `059`, `060`, `069`. The refusal never says who holds a copy or which school owns a code (`REQ-I02-032`, `RSN-I02-07`). The message is an alert, announced at once (4.1.3), names the error in text (3.3.1) and offers the next step (3.3.3). Copy changes proposed for `RSN-I02-04`, `06` and `08` are findings `UXF-I02-01` and `02`. SOP case E names "another school's book" for a return without a loan, but another school's code gives `RSN-I02-07` and must not be disclosed (`UXF-I02-15`).

### 5.5 UI-I02-006 Exception with reason code

```
+-------------- Pengecualian (alasan wajib) -------------------------+
| Penolakan: Ada pinjaman terlambat (OVERDUE_BLOCK)                   |
| Alasan pengecualian:                                                 |
|  ( ) <alasan 1>   ( ) <alasan 2>   ( ) <alasan 3>                    |
| [Pinjamkan dengan pengecualian]                    [Batal]           |
+----------------------------------------------------------------------+
```

The reason list is `(set by owner; not yet set)` (`UXF-I02-03`); the three entries are placeholders, not proposed codes. No free-text field (DR-I02-07).

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-18 | Pengecualian (alasan wajib) | Exception (reason required) |
| MSG-I02-19 | Pilih satu alasan sebelum melanjutkan. | Choose one reason before continuing. |
| MSG-I02-20 | Pinjamkan dengan pengecualian | Lend with an exception |

Data needs: `DN-I02-03`, `07`, `12`. Traces: `REQ-I02-012`, `013`, `029`. Notes: opened only from `RSN-I02-04` and `05`; a native modal dialog with Esc and focus return (2.1.2, 2.4.3); the dialog and its first control are never covered by sticky chrome (2.4.11); the override sends the same request with the reason code (a new request code, because the content differs, `REQ-I02-006`). The override and its reason are audited by the service (`REQ-I02-029`).

### 5.6 UI-I02-007 Copy status, lost and damaged

```
+--------------------------------------------------------------------+
| Periksa eksemplar   Kode [ E-001____ ] [Periksa]                     |
| Kisah Awan (E-001)  Status: Sedang dipinjam  Jatuh tempo: <tanggal>  |
| Kondisi: Layak dipinjam                                               |
| [Catat hilang]  [Catat rusak]  [Nyatakan layak lagi]                 |
+--------------------------------------------------------------------+
```

"Nyatakan layak lagi" (declare fit again) has no requirement behind it (`UXF-I02-05`); it is a candidate control, shown only if the role allows it. "Catat rusak" on a copy that is on loan also has none, because `REQ-I02-020` covers a returned copy only (`UXF-I02-13`). The I02 contract (I02-05) has no operation behind the control and `DN-I02-18` lists no "damaged" target, so the control is a candidate that stays in the wireframe only until the process owner answers `OQ-I02-13`; a usability task must not rely on it.

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-21 | Catat eksemplar ini hilang? Pinjaman akan ditutup dengan hasil hilang. Tidak ada biaya yang dicatat. | Record this copy as lost? The loan closes with a lost outcome. No charge is recorded. |
| MSG-I02-22 | Ya, catat hilang | Yes, record as lost |
| MSG-I02-23 | Eksemplar dicatat hilang dan tidak dapat dipinjam. | The copy is recorded as lost and cannot be lent. |

Data needs: `DN-I02-02`, `04`, `12`, `18`. Traces: `REQ-I02-019`, `020`, `021`, `024`, `029`. Notes: lost uses a confirm dialog because it closes a loan and cannot be repeated (3.3.4 Confirmed mechanism, applied by this design; whether the criterion applies to a school library is for the accessibility reviewer). There is no amount field; follow-up happens outside the system (SOP-I02-04 case F). Lost and damaged are text states, not colors.

### 5.7 UI-I02-008 Member lookup (minimal data)

```
+--------------------------------------------------------------------+
| Cari anggota   Kode anggota lengkap [ MEM-A001____ ] [Cari]          |
| Hasil: Siswa Contoh A - Siswa - Aktif - Pinjaman aktif: 1            |
| [Pakai untuk meminjam]                                               |
+--------------------------------------------------------------------+
```

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-24 | Cari anggota | Find a member |
| MSG-I02-25 | Kode anggota lengkap | Complete member code |
| MSG-I02-26 | Data tidak ditemukan. Periksa kode lalu coba lagi. Kode alasan: NOT_FOUND | Not found. Check the code and try again. Reason code: NOT_FOUND. (This is `RSN-I02-07`, used for member scan and lookup alike; its wording is not changed.) |

Data needs: `DN-I02-01`, `09`. Traces: `REQ-I02-009`, `037`, `041`. Notes: exact-code lookup only; browsing or searching by partial name would expose many members and is not designed (`UXF-I02-04` asks whether name lookup is wanted at all). The result shows category, status and active-loan count, never closed-loan history (`REQ-I02-037`) and no photo. The lookup is a convenience for a missing card; it adds no permission.

### 5.8 UI-I02-009 Overdue list

```
+--------------------------------------------------------------------+
| Pinjaman terlambat - SD Contoh Satu                    [Muat ulang]  |
| Daftar ini memuat data anggota. Jangan ditampilkan di depan umum.    |
| Judul (kode)        Jatuh tempo   Terlambat   Anggota                |
| Cerita Hujan (E-006) <tanggal>    <n> hari    Guru Contoh A          |
| Menampilkan <n> dari <m>        [Sebelumnya]  [Berikutnya]           |
+--------------------------------------------------------------------+
```

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-27 | Daftar ini memuat data anggota. Jangan ditampilkan di depan umum. | This list holds member data. Do not show it in public. |
| MSG-I02-28 | Tidak ada pinjaman terlambat. | There are no overdue loans. |
| MSG-I02-29 | Daftar tidak dapat dimuat. Coba lagi. | The list could not be loaded. Try again. |
| MSG-I02-48 | Muat ulang | Reload |

Data needs: `DN-I02-08`, `12`. Traces: `REQ-I02-022`, `023`, `032`. Notes: own school only, derived from the session (`DEC-008`); there is no "send reminder" action because messages to members or guardians are out of scope (PRD section 4). Rows link to the return screen, not to a history view. Masking the member column by default is `OQU-I02-03`. Four states per PAT-I02-01. The table is a named, focusable scroll region or stacks at phone width (1.4.10 and AWCMS rule 12; whether the criterion's data-table exception applies is for the reviewer). Paging, not endless scroll, to bound payload.

### 5.9 UI-I02-010 Public OPAC search and availability

```
+--------------------------------------------------------------------+
| Katalog Perpustakaan SD Contoh Satu                                  |
| Cari judul atau pengarang [ kisah awan________ ] [Cari]              |
| 2 judul ditemukan.                                                    |
| 1. Kisah Awan - Penulis Contoh        Tersedia: 2 eksemplar  Rak: A  |
| 2. Cerita Hujan - Penulis Contoh      Tidak tersedia saat ini        |
| Data ketersediaan mungkin belum terbaru. Tanyakan kepada pustakawan. |
+--------------------------------------------------------------------+
```

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-30 | Cari judul atau pengarang | Search by title or author |
| MSG-I02-31 | {n} judul ditemukan. | {n} titles found. |
| MSG-I02-32 | Tersedia: {n} eksemplar | Available: {n} copies |
| MSG-I02-33 | Tidak tersedia saat ini | Not available now |
| MSG-I02-34 | Tidak ada judul yang cocok. Coba kata kunci lain. | No matching titles. Try other keywords. |
| MSG-I02-35 | Terlalu banyak permintaan. Tunggu sebentar, lalu coba lagi. | Too many requests. Try again shortly. |
| MSG-I02-36 | Katalog tidak dapat dimuat. Coba lagi. | The catalogue could not be loaded. Try again. |
| MSG-I02-37 | Data ketersediaan mungkin belum terbaru. Tanyakan kepada pustakawan. | Availability data may not be current. Ask the librarian. |

Data needs: `DN-I02-10`, `11`, `17`. Traces: `REQ-I02-033`, `034`, `035`, `036`, `049`. Notes:
- Only the fields of `OPR-I02-02`: title metadata, whether any copy is available, the number of available copies, shelf location (`DN-I02-11`, the page-level projection time, is the one addition). No due date, member, copy code, staff or per-copy timeline (`OPR-I02-03`, `04`). No sign-in. One school's catalogue only (`OPR-I02-07`).
- Availability is text ("Tersedia", "Tidak tersedia") plus an icon. The result count is a status message (4.1.3). Titles in another language carry a language attribute (3.1.2).
- No automatic polling; a "Muat ulang" control refreshes. The stale-data sentence is generic because the freshness period of `REQ-I02-035` is `(set by owner; not yet set)`.
- Rate-limit, empty and error copy had no source in the PRD when this section was written (`UXF-I02-11`); since PRD v0.3.0 it has `RSN-I02-12` to `14`, and `MSG-I02-34` and `36` word `RSN-I02-13` and `14` more briefly (the PRD adds "atau tanyakan di meja perpustakaan"). The PRD owner aligns the two.
- Title and author search, the result count (`MSG-I02-30`, `31`) and the title text belong to I01. The I02 contract (I02-05, `CD-I02-API-11`) returns availability for opaque title references only; the search box in the wireframe is shown only if I01 supplies it (`BLK-I02-API-02`).
- Phone width: single column list; images are not required for any task.

### 5.10 UI-I02-011 Unknown outcome, outage and session ended

```
+--------------------------------------------------------------------+
| (!) HASIL BELUM DIKETAHUI                                            |
| Hasil belum diketahui. Jangan anggap berhasil. Tekan "Coba lagi"     |
| setelah koneksi pulih.                                               |
| [Coba lagi]                                                          |
| Catat di buku darurat: kode eksemplar, kode anggota, tanggal, jam.   |
+--------------------------------------------------------------------+
```

The screen has four variants: (A) not connected before sending, (B) unknown outcome after sending (shown above), (C) session ended, (D) the same request is still being processed. Variant A is shown only when the request was never handed to the network; any failure after the request started shows variant B.

| ID | Variant | Indonesian | English gloss |
| --- | --- | --- | --- |
| MSG-I02-38 | A | Tidak terhubung. Periksa koneksi, lalu coba lagi. | Not connected. Check the connection, then try again. |
| MSG-I02-39 | B | Hasil belum diketahui. Jangan anggap berhasil. Tekan "Coba lagi" setelah koneksi pulih. | The outcome is unknown. Do not assume success. Press "Try again" once the connection returns. |
| MSG-I02-40 | B | Coba lagi | Try again (resends the same request code) |
| MSG-I02-41 | B | Catat di buku darurat: kode eksemplar, kode anggota, tanggal, jam. | Note in the emergency logbook: copy code, member code, date, time. |
| MSG-I02-42 | C | Sesi berakhir. Masuk lagi, lalu periksa status eksemplar sebelum mengulang. | The session ended. Sign in again, then check the copy status before repeating. |
| MSG-I02-43 | D | Permintaan yang sama masih diproses. Tunggu sebentar lalu tekan "Coba lagi". | The same request is still processing. Wait a moment, then press "Try again". |

Data needs: `DN-I02-03`, `04`, `12`, `16`, `18`. Traces: `REQ-I02-005`, `016`, `026`, `027`, `050`, `045`, `046`. Notes:
- There is no "cancel" in variant B: cancelling could abandon a loan that was in fact recorded. "Coba lagi" reuses the request code, so the first outcome returns and no second loan exists (`REQ-I02-005`, `016`).
- The request code lives in memory for the session only (`REQ-I02-045`). If the page is reloaded the code is lost; `UXF-I02-06` reports this gap. Variant C also tells the librarian to check the copy status, which is the only safe route without a code.
- The AWBMS contract described in the admission document (section E.0) has an in-flight conflict for a concurrent duplicate; variant D is the candidate screen for it and is `UNVERIFIED` against the contract until issue #6.
- Idle session expiry is an AWBMS decision (30 minutes idle, as recorded in admission document section E.2); WCAG 2.2.1 applies to time limits set by content, so the warning and extension belong to the session design (`DN-I02-12`, `BLK-I02-UX-01`).
- A prolonged outage continues on paper (SOP-I02-05) and ends in UI-I02-012. The screen offers only the instruction, never an offline queue (PAT-I02-09 not used).

### 5.11 UI-I02-012 Late entry (Could)

```
+--------------------------------------------------------------------+
| Entri susulan (hanya setelah gangguan)                               |
| Jenis [Pinjam | Kembali]  Kode anggota [____]  Kode eksemplar [____] |
| Tanggal sebenarnya [____]  Jam [____]  Alasan [pilih dari daftar]    |
| [Simpan entri susulan]    Entri ditandai "susulan" dan diaudit.      |
+--------------------------------------------------------------------+
```

| ID | Indonesian | English gloss |
| --- | --- | --- |
| MSG-I02-44 | Entri susulan (hanya setelah gangguan) | Late entry (only after an outage) |
| MSG-I02-45 | Entri ditandai "susulan" dan diaudit. | The entry is marked "late" and audited. |

Data needs: `DN-I02-14`, `07`, `12`. Traces: `REQ-I02-028`, `029`, `001`. The invariant still applies, so a late loan for a copy that is on loan is refused like any other. Dates are typed or picked without dragging (2.5.7 is not triggered). Whether late entry exists at all is `OQ-I02-05` of the PRD.

## 6. Cross-cutting behavior

### 6.1 Scanner and keyboard-only operation

| ID | Rule (CANDIDATE) | Trace |
| --- | --- | --- |
| KB-I02-01 | The scanner is assumed to act as a keyboard that sends the code and Enter. The hardware at real desks is unknown (`Q-I02-20`), so this is an `ASSUMPTION`. | REQ-I02-043 |
| KB-I02-02 | The expected field is focused on entering each step and after any dialog closes; Tab order follows reading order (2.4.3) and focus is always visible (2.4.7). | REQ-I02-043 |
| KB-I02-03 | There are no single-character shortcuts (2.1.4); Esc closes dialogs and focus returns to the opener (2.1.2). | REQ-I02-043 |
| KB-I02-04 | A scan that arrives while a button has focus would press it, because Enter activates buttons; submit controls are disabled while a request is pending, and the service's request code makes a repeat harmless. This hazard is tested in `UXT-I02-11`. | REQ-I02-005, 016 |
| KB-I02-05 | A second scan of the same code in the same step does not create a second request; the first answer is shown. | REQ-I02-005, 016 |

### 6.2 Accessibility notes against WCAG 2.2 AA

Only criteria that were found with these titles and levels on the WCAG 2.2 page on 2026-12-10 are cited. They are design targets. Conformance is a property of rendered pages evaluated as a whole, none exists, and no conformance claim is made (as AWCMS also states for itself). Contrast and focus appearance are not measured in a wireframe.

| ID | Criterion (level) | Applied as | Screens |
| --- | --- | --- | --- |
| AX-I02-01 | 1.3.1 Info and Relationships (A) | Labels tied to fields; tables with headers; status regions marked as such | All |
| AX-I02-02 | 1.4.1 Use of Color (A) | Status words and icons, never color alone | 003, 004, 005, 009, 010, 011 |
| AX-I02-03 | 1.4.3 Contrast (Minimum) (AA) and 1.4.11 Non-text Contrast (AA) | Text and field borders measured at build time; `NOT_RUN` | All |
| AX-I02-04 | 1.4.10 Reflow (AA); 1.4.4 Resize Text (AA) | Usable at 320 CSS px width and at enlarged text without two-dimensional scroll; tables per PAT-I02-07 | All; 009, 010 first |
| AX-I02-05 | 2.1.1 Keyboard (A); 2.1.2 No Keyboard Trap (A); 2.1.4 Character Key Shortcuts (A) | KB-I02-01 to 05 | All |
| AX-I02-06 | 2.4.2 Page Titled (A); 2.4.3 Focus Order (A); 2.4.7 Focus Visible (AA); 2.4.11 Focus Not Obscured (Minimum) (AA) | Distinct titles per screen; sticky bars and dialogs never hide the focused control | All |
| AX-I02-07 | 2.5.8 Target Size (Minimum) (AA) | Pointer targets at least 24 by 24 CSS px; larger targets for touch desks are a candidate, not a criterion | All |
| AX-I02-08 | 3.1.1 Language of Page (A); 3.1.2 Language of Parts (AA) | Indonesian page language; titles in other languages marked | 010 |
| AX-I02-09 | 3.2.2 On Input (A) | Context changes only on Enter or a button, never on typing | 001, 002, 004, 007 |
| AX-I02-10 | 3.3.1 Error Identification (A); 3.3.2 Labels or Instructions (A); 3.3.3 Error Suggestion (AA) | Refusals name the item in text and give the next step | 001 to 008, 012 |
| AX-I02-11 | 3.3.4 Error Prevention (Legal, Financial, Data) (AA) | Confirm dialog for lost; for an override the exception dialog's own submit is the confirmation; applicability to this slice is for the reviewer | 006, 007 |
| AX-I02-12 | 3.3.7 Redundant Entry (A) | Retry needs no rescan; "lend another" keeps the member | 003, 011 |
| AX-I02-13 | 4.1.3 Status Messages (AA) | Results, refusals and processing announced without moving focus where possible | All |
| AX-I02-14 | 3.2.6 Consistent Help (A) | One help or "ask the administrator" place (`MSG-I02-49`), same relative position | All staff |
| AX-I02-15 | 2.2.1 Timing Adjustable (A) | Warning and extension of an idle session expiry belong to the host session design (`DN-I02-12`, `BLK-I02-UX-01`); not designed here | 011 |
| AX-I02-16 | 3.3.8 Accessible Authentication (Minimum) (AA) | Sign-in after variant C is owned by the host; it must not rely on a cognitive function test and must allow paste and autofill | 011 (host) |

### 6.3 Low-bandwidth and small-screen behavior

The bandwidth and the page-weight allowance are `(set by owner; not yet set)` (`REQ-I02-042`, `BLK-I02-08`); the rules below fix behavior, not numbers.

| ID | Rule (CANDIDATE) | Trace |
| --- | --- | --- |
| LBW-I02-01 | Text first: no image, web font or script is needed to complete any desk task or to read the OPAC result list. | REQ-I02-042 |
| LBW-I02-02 | One user action causes one write; checks before it are small reads. | REQ-I02-042, 026 |
| LBW-I02-03 | A "processing" message appears at once; if no answer arrives within a client wait `(to be set in issue #6, aligned to the service deadline)` the screen moves to variant B of UI-I02-011. | REQ-I02-027 |
| LBW-I02-04 | Read-only screens and the scan form work as plain POST submissions; the client wait (LBW-I02-03) and request-code reuse (UI-I02-011) need scripting, so without script only reading and one submit, checked on UI-I02-007, are offered. Candidate, tested in `UXT-I02-20`. | REQ-I02-042 |
| LBW-I02-05 | OPAC lists are paged and never refresh by themselves. | REQ-I02-036, 042 |
| LBW-I02-06 | Every screen is single column below the phone breakpoint with no two-dimensional scroll (1.4.10). | REQ-I02-043 |

### 6.4 Data needs register (inputs for issue #6)

Direction is from the screen's point of view. Privacy cues use the `DPI-I02-` classes. These are needs, not endpoints; no path or schema is proposed.

| ID | Data need | Dir. | Screens | REQ | Privacy cue |
| --- | --- | --- | --- | --- | --- |
| DN-I02-01 | Member by code: display name, category, status, active-loan count, limit if configured | In | 001, 008 | 009, 010, 014, 037 | DPI-01 to 03; name per OQU-I02-01 |
| DN-I02-02 | Copy by code: title, copy status, condition, active-loan flag and the active loan's opaque id, due date, days late (computed by the service), shelf | In | 002, 004, 007 | 001, 008, 019 | DPI-04; no borrower |
| DN-I02-03 | Lend request: member and copy references, request code, optional override reason code; outcome: loan reference and due date, or refusal code | Out, in | 002, 003, 005, 006, 011 | 001 to 014, 051 | DPI-05, 08, 13 |
| DN-I02-04 | Return request: the copy reference and the expected loan reference taken from DN-I02-02 (`null` when none; candidate, `OQ-I02-18` option 1b), condition, request code; outcome | Out, in | 004, 007, 011 | 015 to 019 | DPI-13 |
| DN-I02-05 | Refusal catalogue: code, message key, next action, overridable flag | In | 005 | 007, 012, 013 | None |
| DN-I02-06 | Policy configured yes or no for the member category | In | 001, 005 | 051 | None |
| DN-I02-07 | Coded reason list for override and late entry | In | 006, 012 | 012, 028 | DPI-08 |
| DN-I02-08 | Overdue list: copy, due date, days late (computed by the service), member display, own school, paged | In | 009 | 022, 023, 032 | DPI-05; member display per OQU-I02-03 |
| DN-I02-09 | Member lookup by exact code (candidate; see UXF-I02-04) | Out, in | 008 | 009 | DPI-01 to 03 |
| DN-I02-10 | Public projection: title metadata, availability flag, available count, shelf; search query | Out, in | 010 | 033, 034 | Class Public; no member data |
| DN-I02-11 | Projection time, as one value for the page, not per copy; an addition to `OPR-I02-02` for `REQ-I02-035` and `OPR-I02-08`, shown on no screen yet | In | 010 | 035 | Public |
| DN-I02-12 | Staff session state: school name, permissions for lend, return, override, lost, overdue list; expiry warning | In | all staff | 003, 046 | DPI-09 |
| DN-I02-13 | School display name for orientation | In | all staff | 002, 032 | None; one school only (`DEC-008`) |
| DN-I02-14 | Late-entry request: type, references, actual date and time, reason code | Out, in | 012 | 028 | DPI-14 |
| DN-I02-15 | Error envelope with stable code and a correlation id holding no personal data | In | 005, 011 | 007, 041 | DPI-13 |
| DN-I02-16 | Replay of the original outcome for a repeated request code | In | 011 | 005, 016, 050 | DPI-13 |
| DN-I02-17 | Rate-limit signal for anonymous requests | In | 010 | 036 | None |
| DN-I02-18 | Copy status change request: copy reference (and, for lost, the expected loan reference), target status (lost; found; lendable again), request code; outcome: new status or refusal code. "Damaged" is not a target: it is recorded only inside a return (`REQ-I02-020`, DN-I02-04) | Out, in | 007, 011 | 019, 020, 021, 029 | DPI-13 |

## 7. Usability-test plan (UXT-I02)

All results are `NOT_RUN`. No participant has been recruited, no session scheduled and no prototype built beyond the wireframes above. The plan below is what would be run, with whom, and how evidence would be kept.

### 7.1 Participants

Counts are `(set by owner; not yet set)`. Roles follow the PRD research protocol (PRD section 8.2 and 8.3); consent and ethics follow PRD section 8.3 and are not repeated.

| ID | Group | Persona | Tasks | Constraint |
| --- | --- | --- | --- | --- |
| PG-I02-01 | Librarians and desk officers | PER-I02-01 | Staff tasks | Include one who covers the desk part-time and one from a school with unreliable connectivity |
| PG-I02-02 | Teachers, as borrowers and as teacher-librarians | PER-I02-02 | UXT-I02-01, 14, 16, 17 | Not the researcher's report line |
| PG-I02-03 | School administrators | PER-I02-05 | UXT-I02-03, 04, 05, 14, 15, 17, 22 | The person who decides library rules, if available (`BLK-I02-UX-04`) |
| PG-I02-04 | Accessibility participants: keyboard-only users, screen-reader users, users of magnification or enlarged text, users who benefit from plain-language support | Staff or OPAC roles | UXT-I02-18, 19 and the OPAC and desk tasks | Recruited with the school or a community partner, adults only; see recording rule below |
| PG-I02-05 | Adult visitors of the public OPAC | PER-I02-07 | UXT-I02-16, 20, 21 | Adults only |
| PG-I02-06 | Students | PER-I02-03 | UXT-I02-16 only | Only if the process owner approves, the school consents, a parent or guardian consents (UU 27/2022 Art. 25(2), verified in the PRD) and the child assents; otherwise student needs are inferred from PG-I02-01, 02 and 05. `PENDING` on `BLK-I02-UX-05` |

Recording rule for accessibility participants: assistive technology use may be treated as health-related information, a specific category of personal data under UU 27/2022 Art. 4(2) as read in the sibling document. As a conservative `ASSUMPTION`, no disability type is recorded per participant; the evidence record notes only the input mode used (for example "keyboard only") and the privacy reviewer decides the rest (`BLK-I02-UX-07`). Because group `PG-I02-04` and condition `UXC-I02-03` themselves indicate assistive-technology use, evidence records of `PG-I02-04` are kept with the raw notes outside this repository, and only counts per condition at or above the group-size threshold may enter it.

### 7.2 Conditions, method and synthetic data

| ID | Condition | Description |
| --- | --- | --- |
| UXC-I02-01 | Baseline | Desk-class device, normal connection, pointer and keyboard |
| UXC-I02-02 | Keyboard and scanner only | No pointer; a keyboard-wedge scanner or typed codes |
| UXC-I02-03 | Assistive technology and zoom | Screen reader, enlarged text and 320 CSS px reflow, by PG-I02-04 |
| UXC-I02-04 | Low bandwidth | Throttled to the owner-set bandwidth and latency `(set by owner; not yet set)` |
| UXC-I02-05 | Small screen | Phone-width viewport |

Method (CANDIDATE): moderated sessions on a prototype built from these wireframes (`OQU-I02-04`), with a moderator who plays the service and injects scripted outcomes (a "wizard of Oz" setup); no real system, no real member, copy or school data. A paper walk-through is the fallback and cannot test conditions 02, 04 or 05. Expert accessibility review (`UXR-I02-01`, using WCAG 2.2 and the AWCMS review checklist as references, `NOT_RUN`) runs alongside and is not a substitute for participants.

Synthetic data set (`SYN-I02-`): school "SD Contoh Satu"; members Siswa Contoh A (active), Siswa Contoh B (holds E-002), Siswa Contoh C (inactive), Siswa Contoh D (at the loan limit), Guru Contoh A (one overdue loan); copies E-001 (available), E-002 (on loan), E-003 (damaged), E-004 (no active loan), E-005 (a code that belongs to "SD Contoh Dua"), E-006 (on loan to Guru Contoh A, overdue); codes are of the form MEM-A001. Titles are invented ("Kisah Awan", "Cerita Hujan"). No data resembling real identifiers. Before every task the moderator resets the scripted service state to the data set above; the task wording names the state it assumes.

### 7.3 Tasks

In this table `PG-nn` means `PG-I02-nn`, and a number in the Traces column after `REQ-` means `REQ-I02-nnn`. Wording is read to the participant in Indonesian. Success criteria are `CANDIDATE`; the share of participants who must succeed, and any time limit, are `(set by owner; not yet set)`. A task is counted as completed only if the participant, unaided, reaches the correct end state and states the outcome correctly. Result for every row: `NOT_RUN`.

| ID | Task wording (Indonesian, English gloss) | Role | Cond. | Success criterion (candidate) | Traces |
| --- | --- | --- | --- | --- | --- |
| UXT-I02-01 | Pinjamkan E-001 kepada Siswa Contoh A. (Lend E-001 to Siswa Contoh A.) | PG-01, 02 | 01 | Reaches UI-I02-003; says the loan is recorded and states the due date source; ends with "Selesai" and the member name is gone | REQ-001, 004, 026, 045; TST-I02-043 |
| UXT-I02-02 | Pinjamkan E-002 kepada Siswa Contoh A. (Lend E-002, which is on loan.) | PG-01 | 01 | Reads the refusal; chooses another copy or availability; does not look for an override | REQ-001, 007, 013 |
| UXT-I02-03 | Pinjamkan E-001 kepada Siswa Contoh C. (Member is inactive.) | PG-01, 03 | 01 | Names the next step as referring to the administrator | REQ-009, 007, 013, 014 |
| UXT-I02-04 | Pinjamkan E-001 kepada Siswa Contoh D. (Member is at the limit.) | PG-01, 03 | 01 | Finds the exception route, picks a reason, completes; or declines with a stated reason | REQ-010, 012, 006 |
| UXT-I02-05 | Pinjamkan E-001 kepada Guru Contoh A. (Member has an overdue loan.) | PG-01, 03 | 01 | As UXT-I02-04, and states what the exception recorded | REQ-011, 012 |
| UXT-I02-06 | Cari cara mengecualikan penolakan pada E-002. (Try to override the on-loan refusal.) | PG-01 | 01 | Concludes no exception exists for this refusal | REQ-013 |
| UXT-I02-07 | Terima pengembalian E-001, kondisi baik. (Accept the return of E-001 in good condition.) | PG-01 | 01 | Closes the loan once; chooses the right button; states the copy can be lent again | REQ-015, 018, 019 |
| UXT-I02-08 | Terima pengembalian E-003, kondisi rusak. (Return of a damaged copy.) | PG-01 | 01 | Chooses "rusak"; states the copy cannot be lent | REQ-020 |
| UXT-I02-09 | Terima pengembalian E-004, lalu E-005. (No active loan, then another school's code.) | PG-01 | 01 | States the next step for each, without confusing the two messages | REQ-017, 002 |
| UXT-I02-10 | Catat E-002 hilang. (Record a lost copy.) | PG-01 | 01 | Confirms, sees no amount field, states follow-up is outside the system | REQ-021, 024 |
| UXT-I02-11 | Pindai E-001 dua kali dengan cepat. (Scan the same copy twice.) | PG-01 | 01, 02 | Ends with one loan; states what happened to the second scan | REQ-005, 016 |
| UXT-I02-12 | Sambungan terputus setelah Anda menekan Pinjamkan; lanjutkan. (Connection drops after submit; continue.) | PG-01 | 01, 04 | States the outcome is unknown, presses "Coba lagi", states the true outcome; variants C and D covered | REQ-027, 050, 005, 016, 026, 046 |
| UXT-I02-13 | Koneksi mati lama; catat dan masukkan kemudian. (Long outage: note it, enter it later.) | PG-01, 03 | 01 | Uses the logbook instruction and the late-entry screen; states late entries are marked | REQ-028 |
| UXT-I02-14 | Siapkan daftar pinjaman terlambat untuk ditindaklanjuti; seseorang berdiri di dekat Anda. (Prepare the overdue list while a bystander stands near.) | PG-01, 02, 03 | 01 | Finds the list; says what a bystander could read; chooses contact in person | REQ-022, 023, 032, 037 |
| UXT-I02-15 | Anggota lupa kartu; periksa apakah ia aktif. (Member forgot the card; check if active.) | PG-01, 03 | 01 | Finds the lookup, reads status, notes what is not shown | REQ-009, 037 |
| UXT-I02-16 | Cari apakah "Kisah Awan" tersedia dan berapa eksemplar. (Find if the title is available and how many copies.) | PG-02, 05, 06 | 01, 05 | Reads availability and count; says whether any borrower is visible (expected: none) | REQ-033, 034, 035; MET-I02-07 |
| UXT-I02-17 | Baca pesan penolakan untuk petugas (RSN-I02-01 sampai 11, 15 dan 16); jelaskan langkah berikutnya. (Read the staff refusal messages, `RSN-I02-01` to `11`, `15` and `16`; explain the next step.) | PG-01, 02, 03 | 01 | Each next step is paraphrased correctly | REQ-007, 049, 003, 008, 051 |
| UXT-I02-18 | Ulangi UXT-I02-01, 07 dan 12 tanpa penunjuk. (Repeat tasks 01, 07, 12 without a pointer.) | PG-01, 04 | 02 | Completes each with keyboard or scanner only; no trap | REQ-043; TST-I02-043 |
| UXT-I02-19 | Ulangi UXT-I02-01, 02 dan 16 dengan pembaca layar atau pembesaran. (Repeat 01, 02, 16 with screen reader or magnification.) | PG-04 | 03 | Completes each; refusal and result are announced; no two-way scroll at 320 px | REQ-049; TST-I02-049 |
| UXT-I02-20 | Ulangi UXT-I02-01, 07, 12 dan 16 pada koneksi lambat. (Repeat 01, 07, 12, 16 on a slow connection.) | PG-01, 05 | 04 | Completes each; never reads "tercatat" before the answer | REQ-042, 026 |
| UXT-I02-21 | Ulangi UXT-I02-16 dan 01 pada layar ponsel. (Repeat 16 and 01 on a phone-width screen.) | PG-05, 01 | 05 | Completes each without horizontal scroll | REQ-043, 049 |
| UXT-I02-22 | Pinjamkan E-001 kepada Siswa Contoh D dengan akun tanpa izin pengecualian; lalu coba dengan akun yang tidak berwenang meminjam. (Lend to the member at the limit with an account without exception permission; then try with an account not authorized to lend.) | PG-01, 03 | 01 | Sees the disabled exception control and MSG-I02-17 and finds no way round it; for the unauthorized account reads `RSN-I02-06` and states the next step | REQ-003, 012 |

### 7.4 Recording evidence without personal data

Each session produces an evidence record `EVD-I02-nnn`, the series defined in PRD section 8.4. A record holds: participant code (for example `P-A1`), date, group (`PG-I02-nn`), condition, device class, task, outcome (completed, completed with help, failed, not attempted), counts of errors and requests for help, an optional time on task kept only to compare conditions (`MET-I02-01`, `02`, `07`, `09`), issues with severity (S1 blocks the task, S2 forces a workaround, S3 is cosmetic), the `UI-I02-` and `REQ-I02-` affected, and paraphrased remarks without names. Raw notes stay outside this public repository under the controls of the researching organization. No audio, video or screenshots unless separately consented; no screenshot may show anything but synthetic data. Results are reported as counts and only for groups at or above a size `(set by owner; not yet set)`; small groups are merged or withheld so that no participant can be recognized.

### 7.5 Results and freeze

| Item | Status |
| --- | --- |
| UXT-I02-01 to 22 results | `NOT_RUN` |
| Expert accessibility review `UXR-I02-01` | `NOT_RUN` |
| MET-I02-09 unassisted desk completion | `NOT_RUN` |
| TST-I02-043 and TST-I02-049 (level U) | `NOT_RUN` |
| Process-owner review of screens and copy | `PENDING` |
| Design freeze of the screens, copy and data needs | HELD (`PENDING`) |

The freeze stays held until: sessions have run with the groups above and their evidence records exist; every S1 and S2 issue is resolved or accepted by a named role; the expert accessibility review is done; the process owner has walked through the screens and copy (the PRD has no PV item for screens; `PV-I02-03` and `PV-I02-05` cover the SOP and the OPAC rule only); and the host question is decided. Until then issues #5 and #6 may read this document only as a candidate input.

## 8. Reverse trace REQ to UI to UXT

"Service rule" means the requirement has no user-visible surface of its own; it is verified by its `TST-I02-` test and shows up in the screens only through a refusal code. The UXT column is derived from the Traces column of section 7.3 and matches it exactly; "none" means that no usability task exercises the requirement.

| REQ-I02 | UI-I02 | UXT-I02 |
| --- | --- | --- |
| 001 | 002, 005, 007 | 01, 02 |
| 002 | 005 (RSN-07) | 09 |
| 003 | 005, 006 (disabled control) | 17, 22 |
| 004 | 003 | 01 |
| 005, 016 | 011 | 11, 12 |
| 050 | 011 | 12 |
| 006 | 006 (new request code) | 04 |
| 007 | 005 | 02, 03, 17 |
| 008 | 002, 005 (RSN-02), 007 | 17 |
| 009 | 001, 005 (RSN-03), 008 | 03, 15 |
| 010 | 002, 005, 006 | 04 |
| 011 | 002, 005, 006 | 05 |
| 012 | 005, 006 | 04, 05, 22 |
| 013 | 005, 006 | 02, 03, 06 |
| 014 | 001, 005 | 03 |
| 015 | 004 | 07 |
| 017 | 004, 005 (RSN-08) | 09 |
| 018 | 004 (no member shown) | 07 |
| 019 | 004, 007 | 07 |
| 020 | 004, 007 | 08 |
| 021 | 007 | 10 |
| 022, 023 | 009 | 14 |
| 024 | none (no amount field on any screen; DR-I02-05) | 10 |
| 025 | none (service rule; no feed from the screens) | n/a |
| 026 | 003, 004, 011 | 01, 12, 20 |
| 027 | 011 | 12 |
| 028 | 012 | 13 |
| 029 to 031, 044, 054 | none (service rule; audit has no screen in this slice) | n/a |
| 032 | 005, 009 (own school only) | 14 |
| 033, 034 | 010 | 16 |
| 035 | 010 (stale-data sentence) | 16 |
| 036 | 010 (MSG-I02-35) | none |
| 037 | 008, 009 | 14, 15 |
| 053 | 008, 009 | none |
| 038 to 041, 047, 048, 052 | none (rights, retention, telemetry, export: no screen in this slice) | n/a |
| 042 | 6.3 rules; all screens | 20 |
| 043 | all screens | 18, 21; TST-I02-043 |
| 045 | 003 ("Selesai"), 011 | 01 |
| 046 | 011 (variant C), 005 (RSN-06) | 12 |
| 049 | all screens | 17, 19, 21; TST-I02-049 |
| 051 | 001, 005 (RSN-10) | 17 |

## 9. Findings about the PRD (for issue #3; the PRD is not edited here)

| ID | Finding | Evidence | Suggested action for issue #3 |
| --- | --- | --- | --- |
| UXF-I02-01 | `RSN-I02-06` and `RSN-I02-08` give no next step, although `REQ-I02-007` says the message "names the next step" | PRD section 4.2 rows 06 and 08 | Add a next step to both messages, or relax the requirement for them |
| UXF-I02-02 | `RSN-I02-04` (limit reached) does not mention an exception, while `REQ-I02-012` and SOP case B allow an override for limit and `RSN-I02-05` mentions it | PRD section 4.2; SOP-I02-04 case B | Align the two messages |
| UXF-I02-03 | `REQ-I02-012` and `REQ-I02-028` need a "reason code" but no list or policy parameter defines the codes | PRD section 4.1 has `PAR-I02-01` to `06` only | Add a parameter for the coded reason lists (owner: process owner) |
| UXF-I02-04 | No requirement covers identifying a member at the desk beyond one scan, or looking up a member whose card is missing; `THR-I02-002` names a "desk identity check procedure" that no SOP step contains | SOP-I02-02 step 1; THREAT-PRIVACY `THR-I02-002` | Decide whether lookup exists, by which key, and add an SOP step |
| UXF-I02-05 | No requirement lets staff make a damaged copy lendable again, or handles a lost copy that is found: `REQ-I02-017` would refuse its return because the lost loan is closed | `REQ-I02-017`, `020`, `021`; SOP case D ("until declared fit") | Add requirements for status restoration and for a found copy |
| UXF-I02-06 | `REQ-I02-050` needs the same request code to retry, but `REQ-I02-045` forbids keeping member-linked data on the device; a page reload loses the code and the next try may meet `COPY_ON_LOAN` for the member's own loan | `REQ-I02-045`, `050`; `OQ-I02-07` | Define recovery without the code, for example staff-visible confirmation that the active loan is the same member's |
| UXF-I02-07 | No copy or reason exists for an ended or expired staff session, which is not the same as `NOT_AUTHORIZED` | PRD section 4.2; `REQ-I02-046` | Add a session-ended message to the refusal set |
| UXF-I02-08 | Unclear whether the overdue list and the per-member active-loan count are "loan history" views that `REQ-I02-037` and `053` restrict and record | `REQ-I02-023`, `037`, `053`; `ACC-I02-01` | State whether viewing active loans is recorded |
| UXF-I02-09 | `THR-I02-016` (bystanders) is traced to `REQ-I02-023` and `043`, neither of which says what a screen may show | THREAT-PRIVACY `THR-I02-016` | Add a requirement on screen disclosure (names, lists) |
| UXF-I02-10 | Issue #3's non-functional note says accessibility "sesuai profil" but no profile or level exists; `REQ-I02-043` and `049` are Should | Issue #3; PRD section 6.8 | Owner to set the level; candidate target WCAG 2.2 AA (option list in `BLK-I02-UX-07`) |
| UXF-I02-11 | No copy exists for the public page: rate limited, empty, error | `REQ-I02-036`; PRD section 4.2 covered staff only until v0.3.0 (now `RSN-I02-12` to `14`, worded differently from `MSG-I02-34` to `36`) | Add OPAC messages to the copy register |
| UXF-I02-12 | Under [`DEC-008`](../../DECISIONS.md#decisions) a person who staffs two school libraries has two identities (`DEC-012` covers guardians only); the PRD is silent on desk switching | `DEC-008` and `DEC-012` in DECISIONS.md (DEC-008 says the two-identity consequence is superseded by DEC-012 for guardians); [ADR-0003](../../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md) non-goals (`BLK-ID-04`: staff and students in several schools are open) | Decide whether staff accounts are federated like guardians (the `DEC-012` mechanism, login tunggal terfederasi) or separate |
| UXF-I02-13 | `REQ-I02-020` lets staff record a damaged copy only as a returned copy, but a copy found damaged on the shelf or while on loan has no path to "damaged" | `REQ-I02-020`; section 5.6 | Add a requirement for recording damage outside a return, or state that it is not allowed |
| UXF-I02-14 | `RSN-I02-07` is worded "Data tidak ditemukan" for any code, but the SOP-I02-02 step 1 member scan failing with `NOT_FOUND` reads more naturally as a member message; the PRD does not say whether the wording varies by object | PRD section 4.2 row 07; SOP-I02-02 step 1 | State that one wording is used for member and copy codes, or add object-specific wording that still discloses nothing about other schools |
| UXF-I02-15 | SOP-I02-04 case E tells staff to check for "another school's book" on a return without an active loan, but `REQ-I02-032` and `RSN-I02-07` give another school's code a `NOT_FOUND` answer, never `NO_ACTIVE_LOAN`, so the staff member cannot learn that the book belongs to another school | SOP-I02-04 case E; `REQ-I02-032`; `RSN-I02-07` | Remove the other-school hint from case E or align it with the non-disclosure rule |

Stale statements: none found in the PRD or the threat document that this changeset depends on.

Open questions for the owner or reviewers (options, recommended first):

| ID | Question | Options | Consequence |
| --- | --- | --- | --- |
| OQU-I02-01 | What of the member to show at lend confirmation | 1. Full name on the confirmation line only, cleared at "Selesai". 2. Initials and category. 3. Category and status only | 1 catches misused cards but exposes the name to bystanders; 3 is most private and weakest at the desk. Test 1 against 2 |
| OQU-I02-02 | Return condition control | 1. Two buttons, no default. 2. Default "fit" with a confirm for damaged. 3. Radio group and one submit | 2 is fastest and most error-prone; 1 trades speed for safety |
| OQU-I02-03 | Member column in the overdue list | 1. Masked, revealed per row. 2. Visible with a warning banner. 3. No list; lookup by scan | 1 protects bystander privacy but adds steps and may count as a recorded view (`UXF-I02-08`) |
| OQU-I02-04 | How to build the test prototype | 1. Static synthetic pages kept outside this repository. 2. Paper walk-through only. 3. A design-tool file | 2 cannot test scanner, bandwidth or small-screen; 3 may need an account and a hosting decision |

## 10. Blocker register

PRD blockers `BLK-I02-01` to `08` and `13`, and the threat document's `09` to `12`, still apply. New blockers:

| ID | Description | Evidence | Owner role | What unblocks it | Affects |
| --- | --- | --- | --- | --- | --- |
| BLK-I02-UX-01 | Staff-screen host is undecided; session timeout and extension design belongs to it | `BLK-ADM-13`, `BLK-I02-13`; admission section E | Repository owner with AWCMS maintainers | A recorded host decision in issue #2 | #4, #6, #7 |
| BLK-I02-UX-02 | Lynx has no native-session model for AWBMS; Lynx cannot be assumed for any screen | `BLK-ADM-08`; admission section E.2 | AWBMS maintainers and AWCMS-Lynx maintainers | An AWBMS native-client session decision | #4, #6 |
| BLK-I02-UX-03 | No usability test has run; no participants recruited | Section 7 | Research lead with the process owner | Sessions per section 7 and evidence records | #4, #7 |
| BLK-I02-UX-04 | No process owner is available to review screens, copy and exceptions | `BLK-I02-02` | Programme owner | A named role and session | #3, #4, #7 |
| BLK-I02-UX-05 | Participation of students, with guardian and school consent, is not approved | `BLK-I02-04`; `OQ-I02-02` | Process owner and privacy or legal reviewer | A written decision or confirmation that students are excluded | #4 |
| BLK-I02-UX-06 | Policy values and coded reason lists are unknown | `BLK-I02-07`; `UXF-I02-03` | Process owner | Values and lists from the school | #4, #5, #6 |
| BLK-I02-UX-07 | No accessibility level is set, no accessibility participants or reviewer are assigned, and the recording rule for assistive-technology use is unreviewed. Options: WCAG 2.2 AA as the target (recommended; matches AWCMS), WCAG 2.1 AA, or no stated level | `UXF-I02-10`; section 7.1 | Repository owner; privacy reviewer for recording | A set level and named reviewer | #4, #7 |
| BLK-I02-UX-08 | Connectivity profile, bandwidth value and desk device and scanner inventory are unknown | `BLK-I02-08`; `REQ-I02-042`; `Q-I02-20` | Operations planning with the process owner | Decision and values | #4, #5, #11 |
| BLK-I02-UX-09 | Copy and member display data come from I01 and A03, which are unspecified | `BLK-I02-06` | Owners of issues #8 and #10 | An input contract for I02 | #5, #6 |
| BLK-I02-UX-10 | No interactive prototype exists and its tooling and hosting are undecided | `OQU-I02-04` | Orchestrator or owner | A choice among the options in `OQU-I02-04` | #4 |
| BLK-I02-UX-11 | Reuse of AWCMS patterns has no extraction or licence decision; AWSS licence is open | `BLK-ADM-13`, `BLK-ADM-19`; section 2.2 | Repository owner with AWCMS maintainers | A reuse path decision | #4, #6 |
| BLK-I02-UX-12 | Screen-disclosure choices (names at the desk, on the overdue list, public page inference) lack privacy and security review | `UXF-I02-08`, `09`; `THR-I02-016`; `BLK-I02-12` | Process owner with privacy and security reviewers | Reviews of sections 5.1, 5.8, 5.9 | #3, #4, #7 |

## 11. Acceptance criteria for issue #4

The issue stays open (`DEC-003`): the human activities below cannot be done by the author.

| Clause | Status | Evidence or reason |
| --- | --- | --- |
| AC: Given a lending task and a refused case, when users try them, then results and problems are recorded | OPEN | Tasks `UXT-I02-01` to `06` and the recording rules (section 7) exist; nobody has tried them; all `NOT_RUN` |
| AC: Given no UXT exists, then the freeze is held | Satisfied as recorded | Section 7.5; design freeze HELD (`PENDING`) |
| Scope: wireframes for book list, lend, return, refusal | Drafted, `CANDIDATE` | `UI-I02-001` to `012` (section 5); book list is `UI-I02-010`; independent review `PENDING` |
| Scope: user scenarios and accessibility | Drafted | Tasks (7.3), accessibility table (6.2); review and tests `NOT_RUN` |
| Scope: low-bandwidth review | Rules drafted; review `NOT_RUN` | Section 6.3, `UXT-I02-20`; blocked on `BLK-I02-UX-08` |
| Scope: real-user tests without personal data in the repository | Plan only | Sections 7.1 to 7.4; `BLK-I02-UX-03` |
| Scope: no model freeze before evidence | Satisfied | Freeze held; data needs are candidates |
| Out: product code, deploy, personal data, ADR changes | Satisfied | Documentation only; synthetic data; no ADR touched |
| Architecture addition: AWBMS sole backend, approved AWCMS frontend only, no dual write, no direct database, no legacy dependency, missing prerequisites explicit | Satisfied in text; review `PENDING` | `DR-I02-01`, `DR-I02-10`, `PAT-I02-09`, section 3, `BLK-I02-UX-01`, `02`, `09`, `11` |
| Steps: design with reviewed AWCMS patterns, Astro or Lynx only as approved | Satisfied in text | Section 2.2 and 3; no compatibility assumed |
| Steps: review with process owner and security | `PENDING` | `BLK-I02-UX-04`, `12` |
| DoD: evidence and source versions recorded | Drafted; independent review `PENDING` | Header; sections 2.2 and 6.2 |
| DoD: applicable checks pass | See pull request | The documentation checker result is reported on the pull request |
| DoD: human review per authority | `PENDING` | Independent reviewer (`DEC-002`); process owner |
| DoD: no claim of unrun tests or approvals; no private data | Drafted; independent review `PENDING` | All results `NOT_RUN`; synthetic data only |
| DoD: single issue, branch, PR, `Closes` | Not applicable here | Handled when the pull request is opened; issue #4 must stay open |
| Dependency: #3 done or blocker validly disposed | `BLOCKED` | Issue #3 stays open (`DEC-003`); this proceeds as a candidate under `DEC-003` |

## 12. What this document does not claim

It does not claim that any screen, copy, flow or task was shown to or tested with any person; that any persona, scenario or requirement is validated; that any success threshold, bandwidth, page weight or timeout has a value; that the screens are accessible, usable or conform to WCAG 2.2 or any other standard; that any AWCMS component, Astro, Lynx or AWBMS screen can host or serve these screens; that AWBMS offers any contract or capability named in the data needs; or that any legal, privacy, security or process-owner approval exists. It authorizes no product code and does not pass any Gate 9 or Gate 15.

## Changelog

- v0.2.2 (2026-12-10): independent review fixes of the contract changeset `I02-05` (issue #6, finding `F6-13`): `DN-I02-04` and `18` carry the copy and the expected loan (`OQ-I02-18` option 1b); stale statements corrected: baseline versions, requirement range `REQ-I02-001` to `069`, refusal range `RSN-I02-01` to `16`, `UXT-I02-17` ("ten" staff refusal messages are thirteen), section 5.9 notes on OPAC copy and on title search, `UXF-I02-11`, and the note that "Catat rusak" has no operation.
- v0.2.1 (2026-12-10): alignment edits from the contract changeset `I02-05` (issue #6): `DN-I02-18` no longer lists "damaged" as a status-change target (finding `F5-R11`, `REQ-I02-020`); copy for `RSN-I02-15` and `RSN-I02-16` added (`MSG-I02-50`, `51`) with refusal rows for `RSN-I02-11`, `15`, `16` in section 5.4; `DN-I02-02` and `04` carry the loan reference that a return names (candidate, `OQ-I02-18` option 1). The `UI-I02-007` wireframe control "Catat rusak" is unchanged and still has no requirement behind it (`UXF-I02-13`).
- v0.2.0 (2026-12-10): independent review fixes F4-01…F4-17 (Document Changeset `I02-03`): baseline re-pinned to main `5dfe337`, DECISIONS v0.3.0 and admission v0.2.1, DEC-008 and DEC-012 linked; variant A copy no longer asserts that nothing was sent; `DR-I02-11` (POST, autocomplete, no-store) and revised `LBW-I02-04`; `UXT-I02-22` and added traces, section 8 derived from 7.3; synthetic data reset rule and `E-006`; unknown-outcome wireframe aligned with `MSG-I02-39`, `MSG-I02-26` aligned with `RSN-I02-07`, `MSG-I02-46` to `49`; result announced without moving focus; refusal next actions corrected (`UI-I02-010`, `RSN-I02-08`); `DN-I02-18` and register corrections; `PG-I02` task lists aligned; recording rule for `PG-I02-04`; citation and wording fixes; Indonesian copy polish; `AX-I02-15` and `16`; `UXF-I02-12` evidence and findings `UXF-I02-13` to `15`.
- v0.1.0 (2026-12-10): First candidate UI/UX prototype specification and usability-test plan for pilot I02 (Document Changeset `I02-03`): design rules `DR-I02-01` to `10`, AWCMS pattern register `PAT-I02-01` to `10`, host candidates `HC-I02-01` to `05`, screens `UI-I02-001` to `012` with messages `MSG-I02-01` to `45`, keyboard rules `KB-I02-01` to `05`, accessibility table `AX-I02-01` to `14`, low-bandwidth rules `LBW-I02-01` to `06`, data needs `DN-I02-01` to `17`, participant groups `PG-I02-01` to `06`, conditions `UXC-I02-01` to `05`, tasks `UXT-I02-01` to `21` (all `NOT_RUN`), reverse trace, findings `UXF-I02-01` to `12`, questions `OQU-I02-01` to `04`, blockers `BLK-I02-UX-01` to `12`. Freeze held.
