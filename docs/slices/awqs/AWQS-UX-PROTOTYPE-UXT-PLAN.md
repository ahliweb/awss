# AWQS UX Prototype (Non-Production) and Usability-Test Plan

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, independent-review findings applied, re-review pending | Issue #16 | Lifecycle step(s): 4
Document Changeset: QB-02a
Evidence baseline: AWSS `main` at `e1d05d4` (foundation v0.3.0 merged in PR #13; AWQS v0.2.0 merged in PR #15; AWQS v0.2.1 corrections travel in the same pull request); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` read from the object database on 2026-12-09; W3C WCAG 2.2 Recommendation of 12 December 2024 fetched on 2026-12-09 and re-checked by independent review on 2026-12-10.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document holds the non-production, low-fidelity screen designs for B06 (computer-based test, CBT) and C03 (question bank and practice), and the usability-test plan that will check them with real people. It is the step 4 evidence for issue #16. The screens are wireframes, not a design system, not a visual identity and not code. The usability test is a plan: **every result in this document is `NOT_RUN`**, and the freeze of the specification is held (`PENDING`) until real sessions have been held and reviewed.

**Scope.** Ten screens `UI-QB-001`…`010` with data needs and accessibility notes; critical message copy; the usability-test plan `UXT-QB-001`…`018` with participants by role, accessibility participants, a low-bandwidth condition, consent and anonymised evidence rules; and the reverse trace from screens and tasks to requirements.

**Non-goals.** Product code, a clickable build, final visual design, API contracts (issue #19 traces each data need below to an operation), the participant login screen (identity belongs to AWBMS and its consumer), and any claim that a screen is validated.

**Relationships.**

| Document | Relationship |
|---|---|
| [AWQS discovery PRD, SOP and process models](AWQS-DISCOVERY-PRD.md) (Changeset QB-02) | Upstream. Requirements `REQ-QB-DSC-…`, personas `PER-QB-…`, SOPs, process models, metrics and blockers `BLK-QB-001`…`013` are defined there. |
| [AWQS question bank standard](../../AWQS-QUESTION-BANK-STANDARD.md) | Upstream candidate standard; section numbers cited are those of v0.2.x and may move. |
| Issues #17, #19 | Downstream: data model and API contracts trace to the data needs `UI-QB-nnn.Dn` below. |

**Who hosts these screens is `BLOCKED`.** AWBMS ADR-0013 (decision `PD-03`) makes every AWBMS v1 slice contract-only with no AWBMS-owned screen, and the Master Blueprint records that AWSS has no admitted home for school screens. Usability tests of consumer screens belong to the consumer's repository (`docs/product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md` at `63c018a`). Which consumer (the public-site frontend, the mobile and web persona frontend, or reviewed admin patterns) hosts the author, reviewer, proctor and participant screens is `BLK-QB-011`, owner: repository owner and AWBMS maintainers via issue #2. These wireframes are therefore host-neutral design input.

## 2. Screen inventory

| ID | Screen (Indonesian / English) | Primary role | Persona (PRD) | Main REQ-QB-DSC numbers |
|---|---|---|---|---|
| `UI-QB-001` | Penyunting soal / Author item editor | Author | 01 | 004, 013, 037, 041 |
| `UI-QB-002` | Impor soal dengan diagnostik per baris / Import with line diagnostics | Author | 01 | 014–017, 047, 048 |
| `UI-QB-003` | Antrean telaah / Reviewer queue | Reviewer | 02 | 008, 039 |
| `UI-QB-004` | Keputusan telaah / Reviewer decision | Reviewer | 02 | 007–011, 040, 045 |
| `UI-QB-005` | Penyusun kisi-kisi dan bentuk ujian / Blueprint builder and exam form | Exam planner, approver | 03, 07 | 001, 005, 006, 012, 018, 026, 046 |
| `UI-QB-006` | Layar ujian peserta / Participant test screen | Participant | 05 | 019–023, 034–037, 049, 050, 053 |
| `UI-QB-007` | Pemantauan ujian / Proctor dashboard | Proctor | 04 | 024, 025, 034, 051 |
| `UI-QB-008` | Hasil dan banding / Result and appeal (participant, guardian) | Participant, guardian | 05, 06 | 027, 028, 030, 031 |
| `UI-QB-009` | Rilis, penilaian ulang dan banding / Release, regrade and appeal workbench | Approver, administrator, reviewer | 03, 07 | 027, 029–032 |
| `UI-QB-010` | Akomodasi peserta / Accommodation setup | Exam administrator | 07 | 033, 034, 052 |

```mermaid
flowchart LR
  subgraph Staff["Staff screens"]
    U1["UI-QB-001 Editor"] --> U2["UI-QB-002 Import"]
    U2 --> U1
    U1 --> U3["UI-QB-003 Queue"]
    U3 --> U4["UI-QB-004 Decision"]
    U4 -->|"revise or reject"| U1
    U4 -->|"accepted"| U5["UI-QB-005 Blueprint and form"]
    U10["UI-QB-010 Accommodation"] --> U5
    U9["UI-QB-009 Release and regrade"]
  end
  subgraph Exam["During the exam"]
    U6["UI-QB-006 Participant"]
    U7["UI-QB-007 Proctor"]
  end
  subgraph After["After the exam"]
    U8["UI-QB-008 Result and appeal"]
  end
  U5 --> U6
  U6 --> U7
  U6 --> U9
  U9 --> U8
  U8 -->|"appeal"| U9
```

The diagram shows how the ten screens connect across the authoring, exam and after-exam phases; it is a navigation hypothesis for the usability test, not a site map.

**Gaps (`DEFERRED`).** No screen yet exists for practice mode for learners (C03), the participant notice and start page, essay scoring by a scorer (`REQ-QB-DSC-044`), or withdrawal of a published item (`REQ-QB-DSC-043`). Reason: this round covers the screens the issue names and the main exam path; trigger: a UX owner is named (`BLK-QB-014`) and the next UX round is planned. These requirements are checked by `TST-QB-DSC` only until then.

## 3. Design conventions

**Fidelity and language.** Low-fidelity ASCII wireframes inside fenced code blocks; the real prototype tool is chosen by the UX owner (`BLK-QB-014`). Visible text is Indonesian; each wireframe is followed by an English gloss. All names, schools and items are synthetic ("Siswa Contoh A", "SD Contoh Satu").

**Shared rules (CANDIDATE).** Every icon has a visible text label. Status never relies on colour alone. The page language is Indonesian, and items in another language carry their own language marking. The "Bantuan" (Help) control sits in the same place on every screen. Layouts collapse to one column without horizontal scrolling at a width equivalent to 320 CSS pixels. Interactive targets are at least 24 by 24 CSS pixels. Anything that can be done by dragging can also be done with buttons.

**Success criteria of the Web Content Accessibility Guidelines (WCAG) 2.2 cited in this document.** A success criterion is abbreviated "SC" in the notes. The levels and titles below were read in the W3C Recommendation of 12 December 2024 on 2026-12-09 (`VERIFIED`, SRC-QB-06). Only these criteria are cited. "(new)" marks criteria introduced in version 2.2. Citing a criterion is a design note, not a conformance claim.

| Level | Criteria cited |
|---|---|
| A | 1.1.1 Non-text Content; 1.3.1 Info and Relationships; 1.4.1 Use of Color; 2.1.1 Keyboard; 2.1.2 No Keyboard Trap; 2.2.1 Timing Adjustable; 2.2.2 Pause, Stop, Hide; 2.4.1 Bypass Blocks; 2.4.3 Focus Order |
| A (cont.) | 2.5.3 Label in Name; 3.1.1 Language of Page; 3.2.2 On Input; 3.2.6 Consistent Help (new); 3.3.1 Error Identification; 3.3.2 Labels or Instructions; 3.3.7 Redundant Entry (new); 4.1.2 Name, Role, Value |
| AA | 1.4.3 Contrast (Minimum); 1.4.4 Resize Text; 1.4.10 Reflow; 1.4.11 Non-text Contrast; 1.4.12 Text Spacing; 2.4.6 Headings and Labels; 2.4.7 Focus Visible; 2.4.11 Focus Not Obscured (Minimum) (new) |
| AA (cont.) | 2.5.7 Dragging Movements (new); 2.5.8 Target Size (Minimum) (new); 3.1.2 Language of Parts; 3.3.3 Error Suggestion; 3.3.4 Error Prevention (Legal, Financial, Data); 3.3.8 Accessible Authentication (Minimum) (new); 4.1.3 Status Messages |

**Critical message copy (CANDIDATE).** Wording is a hypothesis for the usability test; the thresholds and times in braces are `(set by owner; not yet set)`.

| Situation | Indonesian text | English gloss |
|---|---|---|
| Answer saved | Tersimpan pukul {waktu}. | Saved at {time}. |
| Answer being saved | Menyimpan jawaban… | Saving your answer… |
| Answer not saved | Jawaban belum tersimpan. Kami mencoba lagi. Jangan tutup halaman ini. | Your answer is not saved yet. We are trying again. Do not close this page. |
| Connection lost | Koneksi terputus. Jawaban terakhir yang tersimpan: soal {n}. | Connection lost. Last saved answer: question {n}. |
| Time warning | Sisa waktu {menit} menit. | {minutes} minutes left. |
| Review before submit | Belum dijawab: {daftar}. Ditandai: {daftar}. | Unanswered: {list}. Flagged: {list}. |
| Final submit | Setelah dikirim, jawaban tidak dapat diubah. Kirim sekarang? | After you submit, answers cannot be changed. Submit now? |
| Receipt | Jawaban terkirim. Nomor tanda terima: {nomor}. | Answers submitted. Receipt number: {number}. |
| Publish refused | Tidak dapat diterbitkan: soal {kode} belum disetujui (status: {status}). Kirim ke telaah. | Cannot publish: item {code} is not approved (status: {status}). Send it to review. |
| Own item in review | Anda tidak dapat menelaah soal yang Anda tulis atau ubah. | You cannot review an item you wrote or edited. |
| Result not released | Hasil belum tersedia. Anda akan diberi tahu saat hasil dirilis. | The result is not available yet. You will be told when it is released. |

## 4. Screens

### UI-QB-001 Penyunting soal (Author item editor)

```text
+--------------------------------------------------------------------------+
| Bank Soal > Soal baru                          [Simpan draf]  [Ajukan]   |
+--------------------------------------------------------------------------+
| Status: Draf    Versi: 1    Tujuan: [Sumatif v]    Bahasa: [id-ID v]     |
| Alasan penolakan terakhir: (tampil hanya jika dikembalikan penelaah)     |
|--------------------------------------------------------------------------|
| Jenis soal        (o) Pilihan tunggal  ( ) Pilihan ganda  ( ) Benar/Salah|
| Acuan kurikulum   [Profil: DEMO v1 v] [Elemen: DEMO-CP-01 v] [+ Tambah]  |
| Atau alasan non-kurikulum  [ v ]                                         |
| Level kognitif    [C2 Memahami v]                                        |
| Pokok soal                                                               |
| +----------------------------------------------------------------------+ |
| | Berapakah hasil 12 dikalikan 5?                                      | |
| +----------------------------------------------------------------------+ |
| Pilihan jawaban                                                          |
|  A [ 50 ]  ( ) kunci   [Naik] [Turun] [Hapus]                            |
|  B [ 55 ]  ( ) kunci   [Naik] [Turun] [Hapus]                            |
|  C [ 60 ]  (o) kunci   [Naik] [Turun] [Hapus]                            |
|  D [ 65 ]  ( ) kunci   [Naik] [Turun] [Hapus]       [+ Tambah pilihan]   |
| Acak pilihan   ( ) izinkan   (o) tetap (misalnya pilihan berurutan)      |
| Penjelasan (tidak tampil ke peserta sebelum rilis)  [................]  |
| Media [+ Tambah gambar]   Teks alternatif: [.........................]  |
| Sumber [Sintetis v]   Status hak [Perlu ditinjau v]                      |
|--------------------------------------------------------------------------|
| Pemeriksaan struktur: 0 galat, 1 peringatan  [Lihat rincian]             |
+--------------------------------------------------------------------------+
```

Gloss: Bank Soal = Question bank; Simpan draf = Save draft; Ajukan = Submit for review; Tujuan = Purpose; Sumatif = Summative; Jenis soal = Item type; Pilihan tunggal = Single choice; Acuan kurikulum = Curriculum reference; Alasan non-kurikulum = Non-curricular reason; Pokok soal = Stem; Pilihan jawaban = Answer options; Acak pilihan = Shuffle options (per item); izinkan/tetap = allow/fixed; kunci = key; Naik/Turun = Move up/down; Hapus = Delete; Penjelasan = Explanation; Teks alternatif = Alternative text; Sumber = Source; Status hak = Rights status; Pemeriksaan struktur = Structural check.

Data needs (read/write):

- `UI-QB-001.D1` Item and version: identifier, version number, lifecycle state, purpose, language, type (read/write).
- `UI-QB-001.D2` Stem text and options with stable option identifiers, display order and the per-item shuffle attribute (read/write).
- `UI-QB-001.D3` Scoring rule: key option identifiers and points (read/write); never sent to participant screens.
- `UI-QB-001.D4` Curriculum profiles and elements of the tenant, cognitive level list, non-curricular reason codes (read).
- `UI-QB-001.D5` Source and rights status, media reference and alternative text (read/write).
- `UI-QB-001.D6` Structural validation result with per-field messages (read).
- `UI-QB-001.D7` Latest review decision: reason code, comment, per-criterion outcomes (read).

Accessibility notes (design intent, `NOT_RUN`):

- `UI-QB-001.A1` Every field has a programmatic label and instruction; groups have legends (SC 1.3.1, 3.3.2).
- `UI-QB-001.A2` Option ordering uses Naik/Turun buttons, never dragging (SC 2.5.7, 2.1.1).
- `UI-QB-001.A3` Alternative text is required when media is present (SC 1.1.1).
- `UI-QB-001.A4` Validation errors name the field and suggest the fix; saved and error states are announced as status messages (SC 3.3.1, 3.3.3, 4.1.3).
- `UI-QB-001.A5` Sticky header and action bar must not hide the focused field (SC 2.4.11); focus is visible (SC 2.4.7).
- `UI-QB-001.A6` An item written in another language marks that language on the text (SC 3.1.2).

### UI-QB-002 Impor soal dengan diagnostik per baris (Import with line diagnostics)

```text
+--------------------------------------------------------------------------+
| Impor soal > Langkah 2 dari 4: Pratinjau dan diagnostik                  |
| Berkas: contoh.aiken   Format: Aiken   Ukuran: 0,3 KB   5 soal terbaca   |
+--------------------------------------------------------------------------+
| Ringkasan: 2 valid | 3 bermasalah | 0 peringatan        [Unggah ulang]   |
|--------------------------------------------------------------------------|
| Soal | Baris | Tingkat | Kode            | Pesan                  |       |
|  2   | 8-12  | GALAT   | AIKEN_NO_ANSWER | Soal tidak punya       |[Buka] |
|      |       |         |                 | baris ANSWER           |       |
|  3   | 17    | GALAT   | AIKEN_DUP_LABEL | Label B muncul dua     |[Buka] |
|      |       |         |                 | kali (baris 16 dan 17) |       |
|  4   | 24    | GALAT   | AIKEN_KEY_CASE  | Kunci "b" harus huruf  |[Buka] |
|      |       |         |                 | besar                  |       |
|--------------------------------------------------------------------------|
| Pratinjau soal 3 (baris 14-18)           Duplikat terdeteksi: tidak ada  |
|   Berapakah hasil 10 dikurangi 4?   A. 5   B. 6   B. 7   ANSWER: B       |
|--------------------------------------------------------------------------|
| Mode simpan: (o) Simpan hanya yang valid (2 soal)                        |
|              ( ) Simpan semua, atau tidak sama sekali                    |
| Hasil penyimpanan: hanya draf; tidak ada yang diterbitkan.               |
| [Kembali]                                       [Simpan sebagai draf]    |
+--------------------------------------------------------------------------+
```

Gloss: Impor soal = Import items; Langkah 2 dari 4 = Step 2 of 4 (choose file, preview and diagnostics, choose mode, result); Pratinjau dan diagnostik = Preview and diagnostics; Berkas = File; Ukuran = Size; 5 soal terbaca = 5 items read; Ringkasan = Summary; bermasalah = with problems; Unggah ulang = Upload again; Baris = Line; Tingkat = Severity; GALAT = Error; Kode = Code; Pesan = Message; Buka = Open; Duplikat terdeteksi = Duplicates detected; Mode simpan = Commit mode; Simpan hanya yang valid = Commit only the valid ones.

The line numbers are those of the synthetic file in section 5.4 (computed from that file, not invented). The codes are illustrative; the diagnostic code list and grammar belong to issue #18. For an XLSX file the location column reads sheet, row and column, for example "Lembar Soal, baris 4, kolom Kunci". For invalid UTF-8 the cell gives the byte offset (`REQ-QB-DSC-047`). When no line, cell or offset can be determined (for example a failure with no recoverable byte offset) the cell reads "lokasi tidak diketahui" (location unknown); the screen never shows an invented line.

Data needs:

- `UI-QB-002.D1` Import job: identifier, format, file name, size, digest, state (read/write).
- `UI-QB-002.D2` Staged records: ordinal, parsed stem and options, source location (line, or sheet-row-column) (read).
- `UI-QB-002.D3` Diagnostics: severity, code, message, location or "unknown", record ordinal (read).
- `UI-QB-002.D4` Duplicate candidates within the tenant (read).
- `UI-QB-002.D5` Commit request: mode, idempotency key, payload digest (write); result: created draft identifiers and skipped records (read).

Accessibility notes:

- `UI-QB-002.A1` The diagnostics table has header cells and a caption (SC 1.3.1); severity is text plus icon, not colour alone (SC 1.4.1).
- `UI-QB-002.A2` Each "Buka" control has a unique accessible name that includes the item number and starts with the visible label (SC 2.5.3, 2.4.6).
- `UI-QB-002.A3` Completion of parsing and the error count are announced as a status message (SC 4.1.3).
- `UI-QB-002.A4` Commit asks for an explicit confirmation and can be reversed only by the draft lifecycle (SC 3.3.4).
- `UI-QB-002.A5` Low bandwidth: summary first, diagnostics paginated, no auto-refresh, the file is not uploaded again after a retry of the commit alone.

### UI-QB-003 Antrean telaah (Reviewer queue)

```text
+--------------------------------------------------------------------------+
| Antrean telaah        Saring: Tujuan [Semua v]  Mapel [Semua v]          |
|                       Urutkan: [Terlama menunggu v]                      |
|--------------------------------------------------------------------------|
| Soal (ringkas)            Mapel   Tujuan   Versi  Menunggu    Aksi       |
| Berapakah hasil 12 ...    Mat.    Sumatif  2      3 hari      [Telaah]   |
| Manakah bilangan pr...    Mat.    Formatif 1      1 hari      [Telaah]   |
|--------------------------------------------------------------------------|
| Soal yang Anda tulis atau ubah tidak ditampilkan di sini.                |
| Menampilkan 1-2 dari 2                           [< Sebelumnya][Lanjut >]|
+--------------------------------------------------------------------------+
```

Gloss: Antrean telaah = Review queue; Saring = Filter; Mapel = Subject; Urutkan = Sort; Terlama menunggu = Longest waiting; Menunggu = Waiting; Telaah = Review.

Data needs:

- `UI-QB-003.D1` Submissions the principal may review: version identifier, stem summary, subject, purpose, version number, submitted time (read).
- `UI-QB-003.D2` Filter and sort options (read); count and page position (read).
- `UI-QB-003.D3` Eligibility result per submission: excluded when the principal authored or edited it (read, server decides).

Accessibility notes:

- `UI-QB-003.A1` Sort and filter state is exposed programmatically; filters have labels (SC 4.1.2, 3.3.2).
- `UI-QB-003.A2` Row action names include the item summary (SC 2.5.3, 2.4.6); focus order follows reading order (SC 2.4.3).
- `UI-QB-003.A3` Changing a filter does not move focus or navigate by itself (SC 3.2.2); the new result count is a status message (SC 4.1.3).

### UI-QB-004 Keputusan telaah (Reviewer decision)

```text
+--------------------------------------------------------------------------+
| Telaah soal demo-mat-002  v2   Tujuan: Sumatif          [< Antrean]      |
+------------------------------------+-------------------------------------+
| SOAL                               | DAFTAR PERIKSA                      |
| Berapakah hasil 12 dikalikan 5?    | Materi                              |
|  A. 50   B. 55   C. 60   D. 65     |  CHK-01 Sesuai unsur kurikulum      |
| Kunci: C (hanya terlihat penelaah) |    (o) Lulus ( ) Gagal ( ) T/A      |
| Perubahan dari v1:                 |  CHK-02 Satu kunci yang tepat       |
|  [UBAH] Pokok soal diubah          |    ( ) Lulus ( ) Gagal ( ) T/A      |
|  [SAMA] Pilihan dan kunci          | Konstruksi    CHK-05 ... CHK-10     |
| Acuan: DEMO-CP-01 (C2)             | Bahasa        CHK-11, CHK-12        |
| Sumber: Sintetis  Hak: ditinjau    | Penilaian, hak, aksesibilitas       |
|                                    |   CHK-13 ... CHK-15                 |
|                                    |-------------------------------------|
|                                    | Keputusan: (o) Terima ( ) Revisi    |
|                                    |            ( ) Tolak                |
|                                    | Kode alasan [ v ]                   |
|                                    | Komentar [........................]|
|                                    | [Kirim keputusan]                   |
+------------------------------------+-------------------------------------+
```

Gloss: Telaah soal = Review item; Daftar periksa = Checklist; Materi, Konstruksi, Bahasa = Material, Construction, Language; Lulus/Gagal/T/A = Pass/Fail/Not applicable; Kunci (hanya terlihat penelaah) = Key (visible to reviewer only); Perubahan dari v1 = Changes from v1; UBAH/SAMA = Changed/Same; Keputusan = Decision; Terima/Revisi/Tolak = Accept/Revise/Reject; Kode alasan = Reason code; Komentar = Comment; Kirim keputusan = Submit decision. The checklist items are `CHK-01`…`CHK-15` of the PRD, section 7.

Data needs:

- `UI-QB-004.D1` Item version content as the reviewer may see it, including key and explanation (read, restricted to reviewer role).
- `UI-QB-004.D2` Difference against the previous version: changed fields (read).
- `UI-QB-004.D3` Checklist definition and the outcome per criterion (read/write).
- `UI-QB-004.D4` Decision: outcome, reason code, comment (write); resulting lifecycle state (read).
- `UI-QB-004.D5` Eligibility result; the screen refuses the decision when the principal authored or edited the version (read).

Accessibility notes:

- `UI-QB-004.A1` Each checklist item is a radio group with a legend; instructions precede the group (SC 1.3.1, 3.3.2).
- `UI-QB-004.A2` Changed fields are marked in text ("UBAH"), not only by colour (SC 1.4.1).
- `UI-QB-004.A3` Two panes become one column at 320 CSS pixels without loss of function (SC 1.4.10); text spacing changes do not clip content (SC 1.4.12).
- `UI-QB-004.A4` A missing reason code or unanswered criterion is identified in text and focus moves to the first error (SC 3.3.1, 3.3.3).
- `UI-QB-004.A5` Submitting a decision asks for confirmation (SC 3.3.4).

### UI-QB-005 Penyusun kisi-kisi dan bentuk ujian (Blueprint builder and exam form)

```text
+--------------------------------------------------------------------------+
| Rakit ujian: Matematika Kelas 6 - Contoh        Tujuan: [Sumatif v]      |
| Durasi [60] menit    Acak urutan soal [x]    Acak pilihan* [x]           |
| *hanya untuk soal yang mengizinkan acak pilihan                          |
|--------------------------------------------------------------------------|
| Kisi-kisi                                                                |
| Sel | Acuan kurikulum   | Level | Butuh | Terpilih | Skor | Status       |
|  1  | DEMO-CP-01/TP-01  | C1    |   3   |    3     |  1   | Terpenuhi    |
|  2  | DEMO-CP-01/TP-02  | C2    |   3   |    3     |  1   | Terpenuhi    |
|  3  | DEMO-CP-02/TP-03  | C3    |   4   |    2     |  1   | KURANG 2     |
|     |                   |       |       |          |      | [Pilih soal] |
| Total soal 10   Total skor 10                                            |
|--------------------------------------------------------------------------|
| Pengaturan   Jadwal [..........]   Kelompok peserta [..........]         |
|              Kelas retensi [ v ]   Versi pemberitahuan peserta [ v ]     |
|--------------------------------------------------------------------------|
| Tidak dapat diterbitkan: 1 soal belum disetujui                          |
|   demo-mat-007 v1 - status: dalam telaah  [Kirim ke telaah]              |
| [Simpan]                                          [Ajukan persetujuan]   |
+--------------------------------------------------------------------------+
```

Gloss: Rakit ujian = Assemble exam; Durasi = Duration; Acak urutan soal / pilihan = Shuffle item order / options (only for items that allow it); Kisi-kisi = Blueprint; Sel = Cell; Butuh = Needed; Terpilih = Selected; Skor = Marks; Terpenuhi = Filled; KURANG 2 = Short by 2; Pilih soal = Choose items; Kelas retensi = Retention class; Versi pemberitahuan peserta = Participant notice version; Tidak dapat diterbitkan = Cannot be published; Ajukan persetujuan = Submit for approval.

Data needs:

- `UI-QB-005.D1` Form: identifier, purpose, duration, shuffle settings, schedule, participant groups, retention class, notice version (read/write).
- `UI-QB-005.D2` Blueprint cells: curriculum reference, cognitive level, count, marks (read/write).
- `UI-QB-005.D3` Candidate items per cell: approved versions are selectable; non-approved versions may be attached to a draft form as "pending" (counted as not filling the cell, and blocking publication, `REQ-QB-DSC-012`) (read).
- `UI-QB-005.D4` Selected versions per cell (read/write); the versions are pinned when the form is published.
- `UI-QB-005.D5` Validation: shortfall per cell, unapproved versions, class group profile (early childhood refused) (read).
- `UI-QB-005.D6` Approval state and decision history of the form (read/write).

Accessibility notes:

- `UI-QB-005.A1` The blueprint is a table with row and column headers; "KURANG 2" is text (SC 1.3.1, 1.4.1).
- `UI-QB-005.A2` A new shortfall or a refusal is announced as a status message (SC 4.1.3).
- `UI-QB-005.A3` The item picker dialog returns focus to its trigger and has no keyboard trap (SC 2.4.3, 2.1.2); items are selected with buttons, not dragging (SC 2.5.7).
- `UI-QB-005.A4` Submitting for approval asks for confirmation (SC 3.3.4).

### UI-QB-006 Layar ujian peserta (Participant test screen)

Normal state:

```text
+--------------------------------------------------------------------------+
| Ujian Matematika Contoh         Sisa waktu: 42:10      [Tersimpan]  [?]  |
| Peserta: Siswa Contoh A                              [Sembunyikan waktu] |
+--------------------------------------------------------------------------+
| Soal 3 dari 6                               [ ] Tandai untuk ditinjau    |
|                                                                          |
| Berapakah hasil 12 dikalikan 5?                                          |
|    ( ) A. 50                                                             |
|    ( ) B. 55                                                             |
|    (o) C. 60                                                             |
|    ( ) D. 65                                                             |
|                                                                          |
| Tersimpan pukul 10:14:32                                                 |
| [< Sebelumnya]                                          [Berikutnya >]   |
+--------------------------------------------------------------------------+
| Navigasi soal:  1 Dijawab | 2 Dijawab | 3 Sekarang | 4 Belum |           |
|                 5 Ditandai | 6 Belum                                     |
| [Tinjau dan kirim]                                                       |
+--------------------------------------------------------------------------+
```

Problem state (replaces the save line and the badge):

```text
| [Belum tersimpan]                                                        |
| Jawaban belum tersimpan. Kami mencoba lagi (percobaan 2).                |
| Jawaban Anda tetap di layar. Jangan tutup halaman ini.                   |
```

Review and submit state:

```text
+--------------------------------------------------------------------------+
| Tinjau sebelum kirim                              Sisa waktu: 05:00      |
| Belum dijawab: soal 4, 6        Ditandai: soal 5                         |
|   [Ke soal 4] [Ke soal 6] [Ke soal 5]                                    |
| Setelah dikirim, jawaban tidak dapat diubah.                             |
| [Kembali ke soal]                              [Kirim jawaban akhir]     |
+--------------------------------------------------------------------------+
| (setelah dikirim)  Jawaban terkirim. Nomor tanda terima: RCPT-DEMO-0001  |
+--------------------------------------------------------------------------+
```

Gloss: Sisa waktu = Time left; [?] = Bantuan (Help); Tersimpan = Saved; Sembunyikan waktu = Hide time; Soal 3 dari 6 = Question 3 of 6; Tandai untuk ditinjau = Flag for review; Sebelumnya/Berikutnya = Previous/Next; Navigasi soal = Question navigation; Dijawab/Belum/Sekarang/Ditandai = Answered/Not yet/Current/Flagged; Tinjau dan kirim = Review and submit; Kirim jawaban akhir = Submit final answers. The receipt number is a synthetic placeholder.

Data needs:

- `UI-QB-006.D1` Attempt: identifier, state, server-held deadline and server time, adjusted deadline from accommodations (read).
- `UI-QB-006.D2` Participant-safe question content: stem, options with identifiers and stable per-attempt order, media references; no key, explanation or rubric (read).
- `UI-QB-006.D3` Answer submission: question identifier, selected option identifiers, client sequence number (write); acknowledgement with saved time (read).
- `UI-QB-006.D4` Flags per question and navigation status per question (read/write).
- `UI-QB-006.D5` Time-warning thresholds and display preferences (read).
- `UI-QB-006.D6` Final submission request and receipt identifier and time; repeated requests return the same receipt (write/read).
- `UI-QB-006.D7` Connectivity state as seen by the client, and last acknowledged answer (read).

Accessibility notes:

- `UI-QB-006.A1` Each question is a group whose legend is the question text; options are a radio group operable with arrow keys (SC 1.3.1, 2.1.1, 4.1.2).
- `UI-QB-006.A2` Selecting an option does not change focus or the page (SC 3.2.2).
- `UI-QB-006.A3` The save state and time warnings are status messages; the timer is not announced every second, and remaining time can be read on request (SC 4.1.3).
- `UI-QB-006.A4` The running timer is auto-updating information; the "hide time" control is the proposed handling and is subject to accessibility review of SC 2.2.2. Whether the exam time limit falls under an exception of SC 2.2.1 is not decided here; the design adjusts time per participant before the start (SC 2.2.1).
- `UI-QB-006.A5` Question navigation states are text, not only colour or icon (SC 1.4.1); the focused control is never covered by the sticky bar (SC 2.4.11, 2.4.7).
- `UI-QB-006.A6` The page reflows at 320 CSS pixels, scales to 200 percent text and survives text-spacing changes (SC 1.4.10, 1.4.4, 1.4.12); contrast of text and radio borders (SC 1.4.3, 1.4.11); targets of at least 24 by 24 CSS pixels (SC 2.5.8).
- `UI-QB-006.A7` "Bantuan" keeps its position on every screen (SC 3.2.6); page language is set (SC 3.1.1); a "skip to question" link is present (SC 2.4.1).
- `UI-QB-006.A8` Participant sign-in is outside this document; it must avoid cognitive function tests without an alternative (SC 3.3.8) and must not ask again for information already given (SC 3.3.7).
- `UI-QB-006.A9` Low bandwidth: question text is shown before media; answering works while media loads; a failed save keeps the answer on screen and shows the not-saved state (PRD `REQ-QB-DSC-036`).

### UI-QB-007 Pemantauan ujian (Proctor dashboard)

```text
+--------------------------------------------------------------------------+
| Pemantauan: Matematika Kelas 6 - Contoh   Ruang Contoh 1                 |
| Diperbarui 10:15:02  [Segarkan]  [Jeda pembaruan otomatis]               |
|--------------------------------------------------------------------------|
| Belum mulai 2 | Mengerjakan 24 | Terputus 3 | Terkirim 1    (total 30)    |
| Saring: [Semua v]   Cari: [nama atau kode]                               |
|--------------------------------------------------------------------------|
| Peserta         Status        Sisa     Terjawab  Tersimpan   Catatan     |
| Siswa Contoh A  Mengerjakan   42:10    3/6       10:14:32    -           |
| Siswa Contoh B  TERPUTUS 2 mnt 38:00   2/6       10:13:01    Waktu +50%  |
|                 [Catat insiden] [Tambah waktu]                           |
|--------------------------------------------------------------------------|
| Catatan insiden (masuk jejak audit): [..................................]|
| Tidak ada kamera, layar atau data biometrik yang direkam secara bawaan.  |
+--------------------------------------------------------------------------+
```

Gloss: Pemantauan = Monitoring; Ruang = Room; Diperbarui = Updated; Jeda pembaruan otomatis = Pause automatic updates; Belum mulai/Mengerjakan/Terputus/Terkirim = Not started/In progress/Disconnected/Submitted; Sisa = Time left; Terjawab = Answered count; Tersimpan = Last saved; Catat insiden = Record incident; Tambah waktu = Add time; Catatan insiden (masuk jejak audit) = Incident notes (go to the audit trail).

Data needs:

- `UI-QB-007.D1` Roster of the room or group with per-participant status, remaining time and adjusted deadline (read).
- `UI-QB-007.D2` Counts only: questions answered and last-saved time; never answer content or keys (read).
- `UI-QB-007.D3` Accommodation indicator, minimal label (read; visibility is `BLK-QB-018`).
- `UI-QB-007.D4` Incident note and time extension: participant, reason, minutes (write); resulting audit record (read).
- `UI-QB-007.D5` Update mechanism and last-refresh time (read); mechanism is for issue #19.

Accessibility notes:

- `UI-QB-007.A1` Automatic updates can be paused, and changes are announced politely and in summary, not per cell (SC 2.2.2, 4.1.3).
- `UI-QB-007.A2` Status is text; row actions have names that include the participant (SC 1.4.1, 2.5.3, 2.4.6).
- `UI-QB-007.A3` The table has header cells and works at 320 CSS pixels, for example by stacking cells (SC 1.3.1, 1.4.10).
- `UI-QB-007.A4` Privacy design: no camera, screen or biometric capture by default (PRD `REQ-QB-DSC-051`); any later capture needs a privacy assessment and a separate decision.

### UI-QB-008 Hasil dan banding (Result and appeal, participant and guardian)

```text
+--------------------------------------------------------------------------+
| Hasil: Matematika Kelas 6 - Contoh            Peserta: Siswa Contoh A    |
|--------------------------------------------------------------------------|
| Status hasil: DIRILIS     Revisi nilai: 2                                |
| Skor: 8 dari 10                                                          |
| Catatan revisi: Nilai direvisi karena koreksi kunci soal 4.              |
|   Revisi 1: 7 dari 10   ->   Revisi 2: 8 dari 10 (naik)                  |
| Rincian per soal: hanya jika kebijakan ujian mengizinkan                 |
|--------------------------------------------------------------------------|
| Keberatan atas hasil?  Ajukan banding sampai {batas waktu}               |
| Soal yang dipersoalkan [ v ]   Alasan [..............................]   |
| [Ajukan banding]                         Status banding: belum diajukan  |
|--------------------------------------------------------------------------|
| Bantuan: hubungi panitia ujian {kontak}                                  |
+--------------------------------------------------------------------------+
```

Not-released state: "Hasil belum tersedia. Anda akan diberi tahu saat hasil dirilis." and no appeal form.

Gloss: Status hasil = Result status; DIRILIS = Released; Revisi nilai = Score revision; Skor = Score; Catatan revisi = Revision note; naik = increased; Rincian per soal = Per-question detail; Keberatan = Objection; Ajukan banding = Submit appeal; Soal yang dipersoalkan = Item in question; Alasan = Reason; batas waktu = deadline `(set by owner; not yet set)`; Hubungi panitia = Contact the committee.

Data needs:

- `UI-QB-008.D1` Release state of the result for the authenticated participant, or for a linked child of a guardian (read; released results only).
- `UI-QB-008.D2` Current score revision and a summary of earlier revisions with reason (read).
- `UI-QB-008.D3` Per-question detail, only when the release policy allows (read).
- `UI-QB-008.D4` Appeal window, appeal form fields, appeal status (read/write).
- `UI-QB-008.D5` Guardian-to-participant relationship for the authenticated principal (read, server decides).

Accessibility notes:

- `UI-QB-008.A1` Plain language; headings structure the page; the change between revisions is stated in words, not only by an arrow or colour (SC 2.4.6, 1.4.1).
- `UI-QB-008.A2` Appeal form fields have labels, errors are identified with suggestions, and nothing already known is asked again (SC 3.3.2, 3.3.1, 3.3.3, 3.3.7).
- `UI-QB-008.A3` Submitting an appeal asks for confirmation (SC 3.3.4); help is in the same place as on other pages (SC 3.2.6).
- `UI-QB-008.A4` Works on a phone at 320 CSS pixels (SC 1.4.10).

### UI-QB-009 Rilis, penilaian ulang dan banding (Release, regrade and appeal workbench)

```text
+--------------------------------------------------------------------------+
| Kasus DEMO-C-001: Banding soal 4          Status: Dipilah                |
| Pemohon: wali Siswa Contoh A     Dibuka: {tanggal}                       |
|--------------------------------------------------------------------------|
| Temuan penelaah (bukan penilai asli):                                    |
|  ( ) Tidak ada kesalahan  ( ) Kesalahan penilaian  (o) Kesalahan soal    |
|  Alasan [.........................................................]      |
|--------------------------------------------------------------------------|
| Dampak (simulasi, belum disimpan): 12 peserta, 3 nilai berubah           |
|  Peserta         Nilai lama   Nilai baru   Perubahan                     |
|  Siswa Contoh A  7            8            naik                          |
|  Siswa Contoh C  6            6            tetap                         |
|--------------------------------------------------------------------------|
| Persetujuan (harus orang selain pemohon):                                |
|  [Setujui penilaian ulang]   [Tolak dengan alasan]                       |
| Rilis revisi: [Setujui rilis]   Pemberitahuan ke 12 peserta atau wali    |
| Kirim ke B03: menunggu antarmuka B03 (kontrak belum ada)                 |
+--------------------------------------------------------------------------+
```

The same screen has a first-release panel: "Rilis hasil ujian" with provisional counts and one "Setujui rilis" action for an authorised role.

Gloss: Kasus = Case; Dipilah = Triaged; Pemohon = Requester; Temuan penelaah = Reviewer finding; Tidak ada kesalahan = No error; Kesalahan penilaian = Scoring error; Kesalahan soal = Item error; Dampak = Impact; simulasi = dry run; Nilai lama/baru = Old/new score; Perubahan = Change; naik/tetap = increased/unchanged; Setujui penilaian ulang = Approve regrade; Tolak dengan alasan = Reject with reason; Setujui rilis = Approve release; Kirim ke B03 = Send to B03.

Data needs:

- `UI-QB-009.D1` Case: identifier, requester, source (appeal or staff report), status, reviewer finding and reason (read/write).
- `UI-QB-009.D2` Impact preview: affected attempts, old and new scores, direction of change (read; computed without saving).
- `UI-QB-009.D3` Regrade request and approval records, including who requested and who approved (read/write; server refuses equal principals).
- `UI-QB-009.D4` Score revisions: new revision created, earlier revisions retained, reason (read).
- `UI-QB-009.D5` Release state, notification list and notification status (read/write).
- `UI-QB-009.D6` B03 submission state (read); the B03 interface is `BLK-QB-008`.

Accessibility notes:

- `UI-QB-009.A1` The comparison table states the change in words (SC 1.3.1, 1.4.1).
- `UI-QB-009.A2` Approve, reject and release ask for confirmation with a summary of the effect (SC 3.3.4).
- `UI-QB-009.A3` Errors such as "the requester cannot approve" are identified in text with the next step (SC 3.3.1, 3.3.3).
- `UI-QB-009.A4` Radio groups have legends; focus order follows the process order (SC 1.3.1, 2.4.3).

### UI-QB-010 Akomodasi peserta (Accommodation setup)

```text
+--------------------------------------------------------------------------+
| Akomodasi: Siswa Contoh A      Ujian: Matematika Kelas 6 - Contoh        |
| Berlaku sebelum ujian dimulai. Jangan menulis diagnosis atau data medis. |
|--------------------------------------------------------------------------|
| [x] Waktu tambahan   (o) Persen [50] %    ( ) Menit tetap [   ]          |
|     Batas waktu yang akan dilihat peserta: 90 menit                      |
| [x] Mode papan ketik dan pembaca layar (tanpa tindakan menyeret)         |
| [ ] Tampilan: ukuran teks [ v ]  kontras [ v ]  kurangi gerak [ ]        |
|--------------------------------------------------------------------------|
| Kategori alasan [ v ]   Disetujui oleh [ v ]   Catatan administrasi [  ] |
| [Simpan]                                       [Lihat riwayat perubahan] |
+--------------------------------------------------------------------------+
```

Gloss: Akomodasi = Accommodation; Waktu tambahan = Additional time; Persen = Percent; Menit tetap = Fixed minutes; Mode papan ketik dan pembaca layar = Keyboard and screen-reader mode; Tampilan = Display; kurangi gerak = Reduce motion; Kategori alasan = Reason category; Disetujui oleh = Approved by; Catatan administrasi = Administrative note; Riwayat perubahan = Change history. The category list, approvers and eligibility are `(set by owner; not yet set)`.

Data needs:

- `UI-QB-010.D1` Accommodation record: participant, exam, type, parameters (percent or minutes), display settings (read/write).
- `UI-QB-010.D2` Reason category and approver (read/write); no diagnosis field exists.
- `UI-QB-010.D3` Computed adjusted deadline preview (read).
- `UI-QB-010.D4` Change history from the audit trail (read).

Accessibility notes:

- `UI-QB-010.A1` Labels, grouped controls and the preview are programmatic; the preview updates as a status message (SC 1.3.1, 3.3.2, 4.1.3).
- `UI-QB-010.A2` The screen is fully keyboard operable (SC 2.1.1) and states what the participant will see, so staff can explain it.

## 5. Usability-test plan (UXT)

### 5.1 Status

All tasks below are **`NOT_RUN`**. No participant has been recruited, no session has been scheduled, and no prototype build exists. Nothing in this section is a result. The specification freeze for B06/C03 is held (`PENDING`) until sessions have been held, results reviewed and blockers disposed by the named owners.

### 5.2 Objectives

The sessions look for answers in seven areas: authoring (create an item, import a file, find and fix problems), review (find work, use the checklist, give a reason the author understands), assembly (build a form from a blueprint, understand why it cannot be published), taking an exam (time left, save state, flags, submission), proctoring (see who needs help without invasive monitoring), after the exam (find a result, understand a revision, file an appeal; staff process a regrade) and inclusion (keyboard-only, screen-reader, extra-time and slow-connection users complete the same tasks). Each area is covered by the tasks in 5.7 for the matching role.

### 5.3 Method (CANDIDATE)

Moderated, task-based sessions on a clickable prototype or paper screens built from section 4; the tool is chosen by the UX owner. Think-aloud for adults; for learners a retrospective interview, if learners are involved at all (section 5.6). A facilitator reads the task wording; an observer records. Three rounds: Round A staff roles (`UXT-QB-001`…`009`, `015`, `017`); Round B participants, proctors and guardians (`UXT-QB-010`, `011`, `013`, `014`, `016`, `018`); Round C accessibility sessions (`UXT-QB-012` and accessibility variants of the others). A round is repeated after fixes. Detailed accessibility, recovery and load oracles belong to issue #19; this plan only fixes the task wording. Session counts are `(set by owner; not yet set)`; a starting hypothesis of about five participants per primary role per round is a common practice, not a validated sample size.

### 5.4 Synthetic test materials

No real learner, teacher or exam content is used. All accounts, schools and items are fictional.

**Aiken file for `UXT-QB-002`** (five items; three seeded problems). Line numbers are those of this file as printed.

```text
 1  Berapakah hasil 3 ditambah 4?
 2  A. 6
 3  B. 7
 4  C. 8
 5  D. 9
 6  ANSWER: B
 7
 8  Manakah warna bendera fiktif Negeri Contoh?
 9  A. Merah
10  B. Biru
11  C. Hijau
12  D. Kuning
13
14  Berapakah hasil 10 dikurangi 4?
15  A. 5
16  B. 6
17  B. 7
18  ANSWER: B
19
20  Manakah bilangan genap?
21  A) 3
22  B) 8
23  C) 9
24  ANSWER: b
25
26  Hewan manakah yang bertelur?
27  A. Ayam
28  B. Kucing
29  ANSWER: A
```

Seeded problems: the item at lines 8–12 has no ANSWER line; line 17 repeats the label B; line 24 has a lowercase key. Items at lines 1–6 and 26–29 are valid. Expected diagnostics are candidates; the grammar is specified by issue #18.

**XLSX sample for `UXT-QB-003`.** A sheet named "Soal" with a header row and columns No, Pokok soal, A, B, C, D, Kunci, Acuan, Level, and five item rows. Seeded problems: row 4 has an empty Kunci cell; row 5 has Kunci "E" although only options A to D exist; row 6 has a stem cell that begins with an equals sign, which must be treated as text and reported as information. The template itself is specified by issue #18.

**Exam for `UXT-QB-010`…`013`.** Six synthetic single-choice items on addition, even numbers, a fictional flag and similar neutral topics, one deliberately long (to exercise scrolling), one with an image that has alternative text, and a prototype clock that starts at 45 minutes. A second form with one unapproved item serves `UXT-QB-009`. `REQ-QB-DSC-037` (non-drag alternative) is not exercised in rounds A to C because the sample exam has no ordering or drag item (P1/P2 types).

### 5.5 Conditions

| Condition | Description | Status of its parameters |
|---|---|---|
| Normal | Typical school laptop or phone on a good connection | Devices `(set by owner; not yet set)` |
| Low bandwidth | A network profile with high latency and low throughput, plus one forced disconnect and reconnect during the exam tasks | Profile `(set by owner; not yet set)`; real school connectivity data is needed (`BLK-QB-019`) |
| Keyboard only | No pointer device | Applies to every task for accessibility participants |
| Screen reader | At least one desktop and one mobile reader and browser pair | Pairs `(set by owner; not yet set)` (`BLK-QB-016`) |
| Zoom and text size | 200 percent text, narrow viewport, increased text spacing | Applies to Round C |

### 5.6 Participants by role

| Role | Candidate recruitment criteria | Round | Notes |
|---|---|---|---|
| Guru penulis soal (author) | Teachers from different subjects and digital confidence levels, including some who use only a phone | A | Include at least one who has never imported a file |
| Reviewer | Teachers who review colleagues' work, including from a small school | A | Test the own-item refusal with a real teacher |
| Approver (kepala sekolah or wakasek kurikulum) | School leaders accountable for exams | A | Short sessions |
| Exam administrator | Staff who set up exams and accommodations | A | Two-person pair for `UXT-QB-017` |
| Proctor | Staff or teachers who supervise rooms | B | Test with a room of 10 synthetic attempts |
| Participant | Adult stand-ins for the first rounds; learners only with school authorisation and guardian consent, age bands `(set by owner; not yet set)` | B | No real grades or results |
| Guardian | Parents or guardians who read results on a phone | B | Plain-language check |

**Accessibility participants.** People who use a screen reader, people who navigate by keyboard only, people with low vision who zoom, people who need additional time, and people with reading or learning differences; recruited through the school's inclusion coordinator or an organisation that works with such users, with fair compensation of their time. Each performs the tasks that fit their role with their own assistive technology, plus `UXT-QB-012` or `013` when they act as participants. Whether early rounds include minors with disabilities is a decision of the owner and guardians, not of this document (`BLK-QB-017`).

### 5.7 Tasks

Task wording is Indonesian with an English gloss. "Success" means the task is completed with the correct outcome and without facilitator help; "partial" means completed after a mistake or a hint; "fail" means not completed. All statuses are `NOT_RUN`.

| ID | Role | Screen | Task (Indonesian) | Gloss | Success criterion | REQ-QB-DSC |
|---|---|---|---|---|---|---|
| `UXT-QB-001` | Author | 001 | Buat satu soal pilihan ganda tentang penjumlahan, pilih kuncinya, isi acuan kurikulum dan status hak, lalu simpan sebagai draf. | Create one single-choice addition item, choose its key, fill in curriculum reference and rights status, save as draft. | Draft saved with correct key, reference and rights status | 004, 013, 037 |
| `UXT-QB-002` | Author | 002 | Unggah berkas Aiken contoh. Temukan semua masalah, perbaiki berkas, lalu simpan soal yang valid sebagai draf. | Upload the sample Aiken file. Find every problem, fix the file, then save the valid items as drafts. | States all three problems by location; chooses a commit mode knowingly; drafts only | 014–017, 047, 048 |
| `UXT-QB-003` | Author | 002 | Unggah lembar XLSX contoh dan temukan sel yang bermasalah. | Upload the sample XLSX sheet and find the problem cells. | Names the two error cells and understands the text-treated cell | 014–016 |
| `UXT-QB-004` | Author | 002 | Ulangi `UXT-QB-002` pada koneksi lambat. Jika tampilan membeku, muat ulang dan lanjutkan. | Repeat `UXT-QB-002` on a slow connection. If the screen stalls, reload and continue. | Same outcome; no duplicate drafts after a retry | 016, 048 |
| `UXT-QB-005` | Reviewer | 003, 004 | Buka antrean, telaah soal contoh nomor 2 dengan daftar periksa, lalu tolak karena pengecohnya menyesatkan. | Open the queue, review sample item 2 with the checklist, and reject it because a distractor is misleading. | Item found; checklist completed; reason code and comment given; reviewer states the item went back to draft | 007, 010, 039, 045 |
| `UXT-QB-006` | Reviewer | 003, 004 | Terima versi revisi soal tadi. Lalu coba menelaah soal yang Anda tulis sendiri. | Accept the revised version. Then try to review an item you wrote yourself. | Accepts v2; understands why own item is not listed or is refused | 008, 009, 040 |
| `UXT-QB-007` | Author | 001 | Baca alasan penolakan, perbaiki soal, dan ajukan kembali. | Read the rejection reason, fix the item and submit it again. | New version submitted; says approval does not carry over | 010, 011, 045 |
| `UXT-QB-008` | Planner | 005 | Susun ujian dari kisi-kisi tiga sel, temukan sel yang kurang, pilih soal tambahan, dan atur kelas retensi. | Build an exam from the three-cell blueprint, find the short cell, add items and set the retention class. | Shortfall found and fixed; retention class and notice version set | 001, 005, 006, 018, 026 |
| `UXT-QB-009` | Approver | 005 | Coba terbitkan ujian yang memuat satu soal belum disetujui. Jelaskan mengapa gagal dan apa langkah berikutnya. | Try to publish an exam containing one unapproved item. Explain why it failed and what to do next. | States the cause and the next step without help | 012, 046 |
| `UXT-QB-010` | Participant | 006 | Kerjakan enam soal, tandai satu soal, cari soal yang belum dijawab, lalu kirim jawaban akhir. Di tengah ujian, sebutkan sisa waktu dan apakah jawaban Anda tersimpan. | Answer six items, flag one, find the unanswered one, and submit. Midway, say the time left and whether your answer is saved. | Completes; states time and save state correctly; sees the receipt | 019–023, 036, 049, 050 |
| `UXT-QB-011` | Participant | 006 | Koneksi akan diputus sebentar saat Anda menjawab. Ceritakan apa yang Anda lihat, lalu lanjutkan ujian. | The connection will drop briefly while you answer. Say what you see, then continue. | Notices the not-saved state; continues; answer is present after reconnection | 020, 022, 036 |
| `UXT-QB-012` | Participant, screen reader and keyboard | 006 | Kerjakan `UXT-QB-010` hanya dengan papan ketik dan pembaca layar. | Do `UXT-QB-010` with keyboard and screen reader only. | Completes unaided; hears question number, option state, save state; can ask for remaining time | 035, 036, 053 |
| `UXT-QB-013` | Participant with additional time | 006, 010 | Mulai ujian dan sebutkan batas waktu Anda. | Start the exam and state your time limit. | States the adjusted limit, not the default | 034 |
| `UXT-QB-014` | Proctor | 007 | Dari 10 peserta contoh, temukan yang terputus, catat insiden, dan tambahkan waktu 10 menit dengan alasan. | Among 10 sample participants, find the disconnected one, record an incident and add 10 minutes with a reason. | Correct participant; incident and reason recorded; extension appears for participant | 024, 025, 034, 051 |
| `UXT-QB-015` | Exam administrator | 010 | Catat waktu tambahan 50 persen untuk Siswa Contoh A dan pastikan batas waktunya benar. | Record 50 percent additional time for Siswa Contoh A and check the resulting limit. | Saved with category and approver; sees no diagnosis field; limit is right | 033, 034, 052 |
| `UXT-QB-016` | Participant | 008 | Lihat hasil Anda dan ajukan banding untuk soal 4. | See your result and file an appeal for item 4. | Finds result state; files the appeal with a reason | 027, 028, 031 |
| `UXT-QB-017` | Administrator and approver (pair) | 009 | Proses banding soal 4: periksa, putuskan, minta penilaian ulang, setujui oleh orang lain, dan rilis. | Process the item 4 appeal: examine, decide, request regrade, approve by someone else, and release. | Both see old and new scores; requester cannot approve; notification understood | 027, 029–032 |
| `UXT-QB-018` | Guardian | 008 | Cari tahu hasil anak Anda dan cara mengajukan keberatan. | Find your child's result and how to object. | Finds only the linked child's released result and the appeal path | 028, 031 |

### 5.8 Severity and decision rule (CANDIDATE)

Problems are graded S0 (task cannot be completed), S1 (completed only with help or with serious errors), S2 (slows or confuses but is recovered), S3 (cosmetic). A candidate freeze rule is: no open S0 or S1 finding on a task traced to a "Must" requirement, and every accessibility finding has a recorded disposition. Numeric thresholds, such as the share of participants who must succeed, are `(set by owner; not yet set)`.

### 5.9 Consent and ethics

Participation is voluntary, and a participant may stop at any time without consequence. Before any session each participant, and for minors also the guardian and the school, receives and agrees to the following text (CANDIDATE wording; approval path is `BLK-QB-017`).

| Indonesian | English gloss |
|---|---|
| Saya ikut sesi ini dengan sukarela dan boleh berhenti kapan saja. | I take part voluntarily and may stop at any time. |
| Yang diuji adalah rancangan layar, bukan kemampuan saya. | The design is being tested, not me. |
| Pengamat mencatat apa yang saya lakukan dan katakan tanpa nama saya. | The observer notes what I do and say, without my name. |
| Rekaman layar atau suara hanya dibuat jika saya setuju secara terpisah, dan tidak memuat data pribadi. | Screen or audio recording is made only if I agree separately, and contains no personal data. |
| Catatan mentah disimpan oleh penyelenggara; yang dibagikan hanya ringkasan anonim. | Raw notes are kept by the organiser; only anonymised summaries are shared. |
| Jangan memasukkan data pribadi atau data asli sekolah; semua data di sesi ini fiktif. | Do not enter personal data or real school data; all data in the session is fictional. |

Retention of raw notes and consent forms is `(set by owner; not yet set)`. No session may use real learner records, real exam content or real accounts. Using any personal data in a session is a protocol breach to be reported and removed.

### 5.10 Evidence recording and anonymisation

Each participant receives a code of the form `UXP-A01` (round letter and sequence); the key linking codes to people is held by the organiser, outside the repository, and is not shared. For each task and participant the observer records the fields below. Only anonymised, aggregated results are placed in the repository through a reviewed pull request, together with the prototype version and the commit of this document that was tested.

| Field | Content |
|---|---|
| Task and participant code | `UXT-QB-nnn`, `UXP-A01` |
| Role and condition | Role category, normal or low bandwidth, keyboard only, screen reader category |
| Device and assistive technology | Category and version, only if the participant volunteers it |
| Expected outcome | From the success criterion |
| Actual outcome | Success, partial or fail, with time and number of errors |
| Problem observed | Anonymised description, severity S0 to S3, screen and element |
| Paraphrased remark | A paraphrase without names or identifying detail |
| Evidence reference | Digest and storage location of the raw note, not the note itself |
| Facilitator and observer | Role codes |
| Disposition | Fixed in design, deferred with reason, or rejected with reason |

### 5.11 Results register

The first acceptance criterion of issue #16 asks that task, actual result, problems and anonymous evidence be recorded, and that work not yet done be `NOT_RUN`. The register below is that record. Every row is `NOT_RUN`: no actual result exists.

| Task | Actual result | Problems | Anonymous evidence | Status |
|---|---|---|---|---|
| `UXT-QB-001`…`UXT-QB-018` | none recorded | none recorded | none | `NOT_RUN` |

## 6. Reverse trace (screen and task to requirement)

| UI-QB | REQ-QB-DSC | UXT-QB | Process |
|---|---|---|---|
| 001 | 004, 013, 037, 041 | 001, 007 | SOP-QB-001, BPM-QB-001 |
| 002 | 014, 015, 016, 017, 047, 048 | 002, 003, 004 | SOP-QB-002, BPM-QB-002 |
| 003 | 008, 039 | 005, 006 | SOP-QB-001, BPM-QB-001 |
| 004 | 007, 008, 009, 010, 011, 012, 040, 045 | 005, 006, 007 | SOP-QB-001, BPM-QB-001 |
| 005 | 001, 005, 006, 012, 018, 026, 046 | 008, 009 | SOP-QB-003, BPM-QB-003 |
| 006 | 019, 020, 021, 022, 023, 034, 035, 036, 037, 049, 050, 053 | 010, 011, 012, 013 | SOP-QB-003, BPM-QB-003 |
| 007 | 024, 025, 034, 051 | 014 | SOP-QB-003, BPM-QB-003 |
| 008 | 027, 028, 030, 031 | 016, 018 | SOP-QB-004, BPM-QB-004 |
| 009 | 027, 029, 030, 031, 032 | 017 | SOP-QB-003, 004; BPM-QB-003, 004 |
| 010 | 033, 034, 052 | 013, 015 | SOP-QB-003, BPM-QB-003 |

This is the only screen and task trace; the PRD holds the requirement-to-process trace. Requirements 002, 003, 038, 042, 043 and 044 are enforced by the system and checked by `TST-QB-DSC` only; no screen or task covers them yet (see the gaps in section 2). Requirement 003 (early childhood is non-CBT) appears on `UI-QB-005` only as a refusal message. Requirement 037 is not exercised in rounds A to C (section 5.4).

## 7. Blocker register

The sequence continues from the PRD, whose register holds `BLK-QB-001`…`013` (including `BLK-QB-011`, UI host and ownership).

| ID | Description | Evidence | Owner role | What unblocks it | Affected issues |
|---|---|---|---|---|---|
| `BLK-QB-014` | No UX owner or prototype tool chosen; no clickable build exists | This document is wireframes only | UX owner named by the repository owner | Owner named, tool chosen, build made from section 4 | #16, #19 |
| `BLK-QB-015` | No partner school or participants recruited | Section 5.1 | UX owner with a head of unit | Agreement with at least one school; recruitment per section 5.6 | #16, #21 |
| `BLK-QB-016` | Accessibility reviewer and assistive-technology pairs not set | Section 5.5 | Accessibility reviewer | Reviewer named; pairs chosen | #16, #19 |
| `BLK-QB-017` | Consent and ethics path for sessions with minors undefined | Section 5.9 | Head of unit with privacy officer | Written consent procedure and school authorisation | #16 |
| `BLK-QB-018` | Whether proctors may see accommodation labels is undecided | `UI-QB-007.D3` | Privacy officer and head of unit | Decision on label visibility | #16, #19 |
| `BLK-QB-019` | No measured school connectivity data for the low-bandwidth profile | Section 5.5 | UX owner with exam committee | Measurement of real school networks | #16, #19 |

Blockers `BLK-QB-001` (AWBMS admission), `002` (process owners), `003` (no user evidence), `004` (legal review) and `011` (UI host) in the PRD also hold the freeze.

## 8. Acceptance criteria of issue #16

The clause-by-clause table for issue #16 is kept once, in section 18 of the [PRD](AWQS-DISCOVERY-PRD.md). The clauses that rest on this document are the usability-test clause (open, `NOT_RUN`: tasks `UXT-QB-001`…`018`, evidence fields in 5.10 and the register in 5.11 exist, no session was held, `BLK-QB-003`, `015`), the unapproved-item publication clause (design only: `UI-QB-004`, `UI-QB-005`, "Publish refused" copy, `UXT-QB-009`; not tested) and the Aiken/XLSX, low-bandwidth and reviewer-screen clause (design only: `UI-QB-002`…`004`, `UXT-QB-004`, condition "Low bandwidth"; not validated with people).

## 9. What this document does not claim

It does not claim that any screen has been tested with or approved by a user, that the wireframes are a finished or accessible design, or that any WCAG criterion is met; the criteria are cited as design intent and were verified only as to their titles and levels in the W3C text. It does not claim that a prototype exists, that any session has been scheduled or held, that sample sizes are adequate, or that consent procedures are approved. It does not decide who hosts the screens, the proctor visibility of accommodations, the time-limit treatment under WCAG 2.2.1, the low-bandwidth profile or the participant age bands. It does not authorise implementation, and it does not claim admission of B06 or C03 to AWBMS.

## 10. References

| ID | Source | What was verified |
|---|---|---|
| SRC-QB-06 | W3C WCAG 2.2 Recommendation of 12 December 2024: `https://www.w3.org/TR/WCAG22/` | Title and level of every success criterion cited in section 3; wording of 2.2.1 (including its exceptions), 2.2.2, 1.4.10 and 2.5.7 |
| SRC-QB-07 | AWBMS `63c018a`, `docs/product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md` | AWBMS has no screen; `PD-03` decides per slice; usability tests of consumer screens belong to the consumer's repository |
| PRD | [AWQS discovery PRD](AWQS-DISCOVERY-PRD.md) | Requirement, persona, checklist and process identifiers used here; `SRC-QB-01`…`05` are listed there |

## Changelog

- v0.2.1 (2026-12-10): errata from the review of issue #19 (finding F19-21): `UI-QB-007.A4` cited `REQ-QB-DSC-024` (proctor status) for the no-capture rule; the requirement is `REQ-QB-DSC-051`. No other change.
- v0.2.0 (2026-12-10): applied independent-review findings F16-01…F16-19: baseline moved to `main` `e1d05d4`; local source prefix renamed to `SRC-QB`; host blocker text aligned with ADR-0013; `UI-QB-005.D3` allows pending versions on a draft form; byte-offset rule for diagnostics; `UI-QB-nnn` and `UXT-QB-nnn` mappings extended for `REQ-QB-DSC-041`…`053`; WCAG table compressed and unused criterion 1.3.5 removed; objectives and results register condensed; reverse trace made the single screen and task trace; acceptance table moved to the PRD; deferred screen gaps recorded.
- v0.1.0 (2026-12-09): initial candidate UX prototype and usability-test plan for B06/C03 (Changeset QB-02a), written from desk research with every usability result `NOT_RUN`; introduced `UI-QB-001`…`010` (with data needs `UI-QB-nnn.Dn` and accessibility notes `UI-QB-nnn.An`), `UXT-QB-001`…`018`, the participant code form `UXP-A01`, and `BLK-QB-014`…`019`.
