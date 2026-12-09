# AWQS Format Adapters: Aiken, XLSX/CSV, JSON and Versioned Interoperability Profiles (B06 CBT / C03 Question Bank)

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #18 | Lifecycle step(s): 7, 8 (algorithms and interface contracts)
Document Changeset: QB-04
Evidence baseline: AWSS `main` at `c4ae896` (issue #17 merged); AWQS standard v0.2.1, discovery PRD v0.2.1 and UX plan v0.2.0 as on that commit; the canonical data design of issue #17 v0.2.0 and its item-version schema (`urn:awss:awqs:item-version:candidate-0.1.0`, `schema_version` `0.1.0`), merged but still a non-frozen candidate and cited as "the #17 candidate"; Moodle `MOODLE_501_STABLE` source (branch head `02de104948d8`, committed 2026-12-04; `aiken/format.php` last changed in `f747c15cbf1c`, 2025-07-12), fetched 2026-12-10; QTI 3, RFC, ECMA and OWASP pages fetched 2026-12-10 (section 2); AWBMS `63c018a` read for one fact only, the idempotency key of data dictionary section 3.6 (`REQ-038`, `REQ-039`), on 2026-12-10; nothing else of AWBMS was read for this document.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document specifies how question items enter and leave the AWSS question bank (capabilities B06 CBT and C03 question bank and practice) through files: which formats and profiles, the exact grammar and limits of each, how a file is staged, previewed and committed, how a retried commit behaves, how problems are reported, what is lost or refused when a format cannot carry an item, and which tests define a correct adapter. It is the specification for issue #18 and refines requirements `REQ-QB-DSC-014`…`016`, `047` and `048` of the [discovery PRD](AWQS-DISCOVERY-PRD.md), which names issue #18 as the owner of grammar, diagnostics and idempotency (PRD section 10.2).

**Scope.** (1) A target version and profile for each format, with phase P0 (Aiken, XLSX/CSV, JSON) clearly separated from P1/P2 (GIFT, Moodle XML, QTI 3) for hand-off. (2) The strict Aiken grammar, its compatibility mode, text-encoding rules and the Moodle comparison. (3) The shared pipeline (staging, preview, commit), atomic and explicit partial import, and idempotency. (4) The diagnostic catalogue `DIAG-QB-nnn`. (5) Mapping of every format to the types and fields of the #17 candidate, the loss report `LOSS-QB-nnn` and refusal rules `RFS-QB-nnn`, and export rules. (6) Hostile-input rules `HOS-QB-nnn`. (7) The XLSX/CSV template version 1. (8) The golden fixtures under [fixtures/aiken](fixtures/aiken/EXPECTED.md), small sample files for every other format (section 3.2), the test plan `TST-QB-FMT-nnn` and two executed agreement checks.

**Non-goals.** Product code, migrations, deployment, API paths (issue #19), the canonical schema itself (issue #17), psychometrics and AI governance (issue #20), real exam content and personal data. Nothing here admits B06/C03 into AWBMS or authorises implementation (DEC-006 in [DECISIONS.md](../../DECISIONS.md): candidate internal modules, admission pending). No claim of tested interoperability, round trip, QTI conformance or certification is made.

**Relationships.** Upstream: the [AWQS standard](../../AWQS-QUESTION-BANK-STANDARD.md) (section 1 formats and phases, section 2 Aiken rules, R1 to R23), the PRD, and the [UX plan](AWQS-UX-PROTOTYPE-UXT-PLAN.md) (`UI-QB-002` import screen, the Aiken file of `UXT-QB-002`, the XLSX sample of `UXT-QB-003`). Sideways: the merged #17 design and schema candidate supply the target types, `SEM-nn` rules, `ALG-QB-002` normalisation, `ALG-QB-010` idempotent commit, tables `TBL-QB-023`…`026` and permissions `PERM-QB-021`…`027`; where this document needs a change there it says so (section 11, `BLK-QB-FMT-07`, eight deltas). Downstream: issue #19 uses only the import interface of section 4; Gate 9 reviews this document as an input.

## 2. Evidence, pins and sources

Sources were fetched and read on 2026-12-10 unless stated. `VERIFIED` means read at the stated pin; `UNVERIFIED` means not machine-reachable or not read in this session.

| ID | Source and pin | Used for | Status |
|---|---|---|---|
| `SRC-FMT-01` | Moodle `question/format/aiken/format.php` (`github.com/moodle/moodle`, path `public/question/format/aiken/format.php`), branch `MOODLE_501_STABLE` at `02de104948d8` (GPL v3 or later; read, not copied) | Aiken import and export behaviour, section 5.6 | `VERIFIED` |
| `SRC-FMT-02` | Moodle `question/format.php`, same pin | Base class: BOM trim, `file()` line split, UTF-8 check, export concatenation | `VERIFIED` |
| `SRC-FMT-03` | Moodle `question/format/gift/format.php`, same pin | GIFT types, escapes, weights | `VERIFIED` |
| `SRC-FMT-04` | Moodle `question/format/xml/format.php`, same pin | Moodle XML import and export elements; parser configuration of `core\xml_parser` not examined | `VERIFIED` (file) |
| `SRC-FMT-05` | Moodle documentation pages for Aiken, GIFT, XML (R1 to R3 of the standard) | Documented rules | `UNVERIFIED` here (host blocks automated clients); the standard's earlier manual check stands. The standard cites GIFT docs for 5.2 and the source pin is 5.1 (`BLK-QB-FMT-04`) |
| `SRC-FMT-06` | 1EdTech QTI 3.0 Best Practices and Implementation Guide, spec version 3.0.1, issued 1 Oct 2024 (`https://www.imsglobal.org/spec/qti/v3p0/impl`) | Item XML shape, interactions, packaging rules | `VERIFIED` |
| `SRC-FMT-07` | 1EdTech QTI 3.0 Conformance and Certification, spec version 3.0, document version 2.0, 15 Mar 2022 (`https://www.imsglobal.org/spec/qti/v3p0/conf`) | Basic and Advanced certification levels and their feature tables (Q-2, Q-5, Q-20, I-9b and others) | `VERIFIED` |
| `SRC-FMT-08` | 1EdTech QTI index page (`https://www.1edtech.org/standards/qti/index`; lists the v3.0 Final Release of 11 May 2022 and the 3.0.1 information model and XSD binding) and the QTI 3.0 Overview document (`https://www.imsglobal.org/spec/qti/v3p0/oview`, document version 1.0, 1 May 2022) | Version vocabulary | `VERIFIED` |
| `SRC-FMT-09` | RFC 4180 (Informational; `https://www.rfc-editor.org/rfc/rfc4180`) | CSV rules: CRLF, optional header, doubled quotes, last record without line break | `VERIFIED` |
| `SRC-FMT-10` | RFC 8259 (`https://www.rfc-editor.org/rfc/rfc8259`) | JSON: UTF-8 mandatory between systems, must not add a BOM and may ignore one, names within an object should be unique | `VERIFIED` |
| `SRC-FMT-11` | ECMA-376 catalogue page (`https://ecma-international.org/publications-and-standards/standards/ecma-376/`): 5th edition (Part 1 Dec 2016, Part 2 Open Packaging Conventions Dec 2021); ISO/IEC 29500 is the corresponding standard (ISO page not reachable) | XLSX is an Office Open XML package; SpreadsheetML element names used in section 7.2 are from general knowledge and not read in Part 1 | catalogue `VERIFIED`; element names `UNVERIFIED` (`BLK-QB-FMT-10`) |
| `SRC-FMT-12` | OWASP "CSV Injection" (`https://owasp.org/www-community/attacks/CSV_Injection`) | Trigger characters (equals, plus, minus, at, tab, carriage return, line feed and full-width variants); quote prefixing unreliable after Excel re-save; tab prefix more resistant but alters data; no universal strategy | `VERIFIED` |
| `SRC-FMT-13` | OWASP XML External Entity Prevention Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/XML_External_Entity_Prevention_Cheat_Sheet.html`) | Disable DTDs, reject DOCTYPE, keep XInclude off, treat an unsupported hardening setting as a configuration failure | `VERIFIED` |
| `SRC-FMT-14` | OWASP File Upload Cheat Sheet (`https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html`) | Allow-listed types, do not trust Content-Type, generated file names, size limits, zip size checked after decompression; the page also says ZIP files are not recommended because their attack vectors are numerous, which matters for XLSX (section 9) | `VERIFIED` |
| `SRC-FMT-15` | Moodle `aiken/tests/fixtures` (`aiken_errors.txt`, `questions.aiken.txt`), `gift/tests`, listing read through the repository API | Independently authored fixtures for differential tests, fetched at test time only | `VERIFIED` (names) |

## 3. Profiles, versions and phases

A profile is a named, versioned subset of a format with its own grammar, mapping and tests. Candidate profile identifiers are `FMT-nnn-vN`; a change that alters accepted input or diagnostics creates a new version and does not edit an old one.

| Profile | Format and target | Direction | Phase | Types carried (P0 types of the #17 candidate) |
|---|---|---|---|---|
| `FMT-AIKEN-S1` | AWSS strict Aiken, grammar of section 5; Moodle 5.1 Aiken as the external reference (`SRC-FMT-01`) | import and export | P0 | `single_choice` only (two to 26 options) |
| `FMT-AIKEN-C1` | `FMT-AIKEN-S1` plus the three relaxations of section 5.4 | import only | P0 | as above |
| `FMT-TAB-T1` | XLSX and CSV template version 1 (section 7.2); CSV per RFC 4180 with the restrictions there; XLSX per ECMA-376 5th edition | import; blank-template download; item export is `OQ-QB-FMT-03` | P0 | `single_choice`, `multiple_choice` (exact mode), `true_false`, `short_answer`; no `essay` |
| `FMT-JSON-A1` | AWQS JSON package version 1 carrying item-version documents of schema `0.1.0` (#17 candidate), JSON Schema Draft 2020-12 | import and export | P0 | all five P0 types, including `essay` with rubric |
| `FMT-GIFT-S1` | GIFT subset (section 7.4) | import; export is later | P1 | `single_choice`, `multiple_choice` (restricted), `true_false`, `short_answer` |
| `FMT-MXML-S1` | Moodle XML subset (section 7.5) | import; export is later | P1 | as GIFT |
| `FMT-QTI3-B1` | QTI 3.0.1 basic item profile: item-only content, Choice, Text Entry and Extended Text interactions, response processing by template (section 7.6) | P1 import of item-only packages as drafts; P2 export, tests, sections, richer interactions | P1, P2 | `single_choice`, `multiple_choice` (exact), `true_false`, `short_answer` (one answer); `essay` refused without rubric |

The target QTI version is a candidate: 3.0.1 is the version of the implementation guide and of the information model and XSD binding listed on the 1EdTech index (`SRC-FMT-06`, `SRC-FMT-08`); 3.0.0 is the alternative (`OQ-QB-FMT-08`). Nothing here claims 1EdTech certification: certification is a member programme with its own validator (`SRC-FMT-07`).

### 3.1 Hand-off: P0 package and P1/P2 package

| Hand-off | Contents | Identifier ranges | Depends on |
|---|---|---|---|
| P0 (Aiken, XLSX/CSV, JSON) | Sections 4, 5, 7.1 to 7.3, 8, 9 (rules for text, CSV, XLSX, JSON, export, and the ZIP and XML rules that apply inside an XLSX file), fixtures, golden, pipeline, hostile and property tests | `DIAG-QB-001`…`008`, `020`…`036`, `050`…`087`, `090`…`093`, `095`, `100`…`102`, `120`…`135`; `HOS-QB-001`…`027`, `030`…`034`, `037`…`039`; `TST-QB-FMT-001`…`039`, `101`…`127`, `130`…`134`, `137`…`139`, `200`…`204`, `209`, `300`…`310` | #17 deltas answered (`BLK-QB-FMT-07`, `BLK-QB-FMT-01`); limits (`BLK-QB-FMT-02`) |
| P1/P2 (GIFT, Moodle XML, QTI) | Sections 7.4 to 7.6, `HOS-QB-028`, `029`, `035`, `036`, mapping tests | `DIAG-QB-094`, `103`…`111`; `TST-QB-FMT-128`, `129`, `135`, `136`, `205`…`208`, `400`…`412` | P0 pipeline; rich-text and media decisions (`BLK-QB-FMT-06`); QTI profile and validator (`BLK-QB-FMT-05`) |

The P0 diagnostic ranges `090`…`093`, `095` and `100`…`102` are the XML and ZIP diagnostics that apply to the parts and the container inside an XLSX file (rules `HOS-QB-025`…`027` and `030`…`033`); the same codes serve P1 for Moodle XML and QTI packages.

### 3.2 Sample files per phase

Every format has small synthetic sample files with an expected-result note, so each phase has samples for review. They fix the expected mapping; none has been run against an importer or against Moodle (`NOT_RUN`).

| Phase | Format | Files and expected results | Check performed |
|---|---|---|---|
| P0 | Aiken | 26 files in [fixtures/aiken](fixtures/aiken/EXPECTED.md) | Two agreement checks, section 10.1 |
| P0 | CSV template v1 | 4 files in [fixtures/csv](fixtures/csv/EXPECTED.md): valid, BOM with CRLF, quoting, semicolon | None beyond reading; the XLSX counterpart is generated at test time (`TST-QB-FMT-020`) |
| P1 | GIFT subset | [fixtures/gift](fixtures/gift/EXPECTED.md): seven questions, four mapped, three refused | None |
| P1 | Moodle XML subset | [fixtures/moodle-xml](fixtures/moodle-xml/EXPECTED.md): six questions and a category, four mapped, two refused | Well-formedness only (`xmllint --noout`) |
| P1/P2 | QTI 3 item | [fixtures/qti3](fixtures/qti3/EXPECTED.md): one single-choice item | Validated against the QTI 3.0.1 XSD with `xmllint` (W3C XML Schema only; not the 1EdTech validator; no conformance claim) |

A binary XLSX sample is not stored: it would need a generator and cannot be reviewed as text (`TST-QB-FMT-020`, `TST-QB-FMT-021` generate it from the tables of section 7.2). Packages (ZIP with manifest) and the hostile-file corpus are likewise built at test time.

## 4. Shared rules: text, locations, pipeline, idempotency

### 4.1 Text handling shared by the text formats (Aiken, CSV, JSON)

- **Encoding.** A file is a sequence of bytes. It SHALL be valid UTF-8 (no overlong forms, no surrogates, nothing above U+10FFFF); otherwise `DIAG-QB-001` at the zero-based byte offset of the first byte of the first ill-formed sequence (its lead byte; for the truncated sequence `E2 82 20` the offset of `E2`, not of `20`), counted from the first byte of the uploaded file including any byte order mark, and nothing is parsed. This is the start of the error as a UTF-8 decoder such as Python's reports it. Only the first ill-formed sequence is reported.
- **Byte order mark.** A leading `EF BB BF` is removed with `DIAG-QB-002` (info) at byte 0. A U+FEFF anywhere else is a disallowed character. RFC 8259 says a producer must not add a BOM and a parser may ignore one (`SRC-FMT-10`); Moodle also strips it (`SRC-FMT-02`).
- **Line ends.** Strict: LF and CRLF. CRLF is normalised with one `DIAG-QB-003` (info, line of the first CRLF, with the count). A lone CR is `DIAG-QB-004` (error, stops parsing). Compatibility mode treats a lone CR as a line end with a warning. An absent final line end is accepted silently (RFC 4180 likewise allows it for CSV, `SRC-FMT-09`).
- **Disallowed characters.** Controls other than tab, LF and CR (U+0000…U+0008, U+000B, U+000C, U+000E…U+001F, U+007F, U+0080…U+009F), U+2028 and U+2029 (so that no editor counts a different number of lines), bidirectional overrides and isolates (U+202A…U+202E, U+2066…U+2069), U+FEFF after the start, and noncharacters (U+FDD0…U+FDEF, U+FFFE, U+FFFF) give `DIAG-QB-005` at the line, and invalidate the record or row that contains it. The scan is applied to decoded values, after every escape is resolved: the characters of a text file, each JSON string after its `\u` escapes (so `\u0000` and an unpaired surrogate escape are caught), each XML text node after character references, and each spreadsheet cell string after any `_xHHHH_` escape of the package format. The list is a candidate for security review.
- **Normalisation.** Text is stored exactly as read after BOM and line-end handling. Unicode NFC is applied only inside the comparison function `N` of the #17 candidate (`ALG-QB-002`: NFC, white-space runs to one space, trim, optional case folding), used for duplicate options and short answers. A key or content is never corrected silently.
- **Trimming.** Spaces and tabs at both ends of a line (Aiken) or cell (template) are lexical white space and are removed; other Unicode spaces such as the no-break space are content. A stem or option that is empty once all Unicode white space is ignored cannot be stored (the #17 schema pattern is `\S`): an option gives `DIAG-QB-029`, a stem `DIAG-QB-036`.
- **Content is data.** Text is stored as plain text and is never interpreted as markup, template or formula, in any phase (`HOS-QB-006`).

### 4.2 Location rule

Every diagnostic carries a location kind and value. A location is never invented, never guessed from a nearby position and never taken from a parser that does not report one.

| Order | Kind | Value | Used when |
|---|---|---|---|
| 1 | `line` | `N` or `N-M` (1-based lines of the decoded text; for a record, first and last line) | The text decoded and the line is known. For CSV, the physical line on which the record starts; the column header is a parameter. For JSON, the line where the offending value starts; the JSON Pointer is a parameter |
| 2 | `cell` | `Sheet!A1` or `Sheet!A1:B2` | XLSX. Rendered as "Lembar Soal, baris 4, kolom Kunci" in the screen |
| 3 | `byte_offset` | zero-based offset in the original file | Decoding failed, so no line exists; a line is defined only on decoded text |
| 4 | `file` | none | The finding concerns the whole file, a package part or an item of an export selection, and no finer place applies (proposed kind, `BLK-QB-FMT-07`; until accepted it is stored as `unknown`) |
| 5 | `unknown` | none | A failure with no recoverable position, for example an internal parser error. The screen says "lokasi tidak diketahui" (location unknown) |

Diagnostic messages use fixed templates with whitelisted parameters only: record ordinal, line numbers, option letters (never the key letter), counts, column positions, the headers of the template itself (never a header read from the file), limit names, code points, `SEM-nn` identifiers, and JSON Pointers restricted to schema-defined property names and array indices (a property name that the schema does not define is never shown; the diagnostic names the parent pointer). A stem, option, key, cell value, file name or ZIP entry name is never copied into a message, a log or an event (`HOS-QB-007`; consistent with `RLS-QB-008` and `INV-QB-021` of the #17 candidate). Container problems name the central-directory entry index, not the hostile entry name.

Severities are `error` (the record or row cannot be committed), `warning` (reported, does not block), `info` (reported, no action). Records are numbered from 1 in file order, counting every started record and every unparseable block. An `error` attributed to a record, or located inside its line range, makes the record `invalid`.

### 4.3 Pipeline: staging, preview, commit

1. **Upload and pre-checks.** An authorised author uploads (`PERM-QB-021`); the tenant comes from the session, never from the file. Size, declared format against the file signature (magic bytes), and the other limits of section 4.4 are checked while streaming. A refused upload is recorded as a job in state `failed` with its diagnostics.
2. **Parse into staging.** The adapter decodes and parses into `import_jobs`, `import_rows` and `import_diagnostics` (`TBL-QB-023`…`025`). No item table is touched. The staged payload holds stems and keys and has the item-content class of the #17 candidate; it is purged at `purge_after` (`(set by owner; not yet set)`).
3. **Preview.** The author sees a summary (valid, invalid, warnings), a paginated diagnostics table and duplicate candidates (`UI-QB-002`). Nothing is created.
4. **Commit.** A request names the job, the mode, an idempotency key and the payload digest it previewed. Only the job's creator may commit (`PERM-QB-022`).
5. **Result.** Draft versions only (`REQ-QB-DSC-016`, `INV-QB-023`): per record, a new item and version 1 in `draft`; skipped records stay staged. An audit row and an outbox event are written. Publishing is never automatic.

```mermaid
stateDiagram-v2
  [*] --> staged: upload parsed
  [*] --> failed: pre-check refused
  staged --> committed: commit all or valid_only
  staged --> cancelled: author cancels
  staged --> expired: purge_after reached
  staged --> failed: internal error before commit
  committed --> committed: retry returns the stored result
```

The diagram shows the import job states of the #17 candidate and that a repeated commit leaves a committed job unchanged.

**Atomic versus explicit partial import.** The author must choose a mode; a commit without one is refused (`DIAG-QB-124`, `TST-QB-DSC-017`). Mode `all` is atomic: if any record is `invalid`, nothing is created and the refusal names the invalid ordinals (`DIAG-QB-125`). Mode `valid_only` is the explicit partial import: the valid records are created and the invalid ones stay staged with their diagnostics. Both modes apply the selected records in one database transaction: "partial" means a partial selection, never a partially applied selection. Warnings and infos never block. Duplicate candidates (`DIAG-QB-120`: the tenant-scoped fingerprint equals an existing item version or another row) are warnings; a commit creates new independent items and never overwrites an existing one. Per-row exclusion is not offered in P0 (`OQ-QB-FMT-06`).

### 4.4 Limits

Every limit below is `(set by owner; not yet set)` and a candidate hypothesis to measure, not a decision (`BLK-QB-FMT-02`). Exceeding one gives `DIAG-QB-007` of kind `file` that names the limit and never a line.

| Limit | Applies to |
|---|---|
| Maximum file size, maximum records per file, maximum lines, maximum line length | Aiken, CSV, JSON |
| Maximum rows, columns, cells, shared-string count and cell text length | XLSX, CSV |
| Maximum JSON nesting depth and maximum items per package | JSON |
| Maximum ZIP entries, per-entry and total uncompressed bytes, compression ratio, nesting depth (zero) | XLSX, QTI packages |
| Maximum XML depth, attributes per element, text-node size and element count | XLSX parts, Moodle XML, QTI |
| Parse time budget, diagnostics listed per job before truncation, upload rate per user, staged jobs per tenant | all |

### 4.5 Idempotency

The commit key is the natural key of the platform idempotency record: tenant, scope, actor and idempotency key, with a 24-hour expiry (AWBMS data dictionary section 3.6 at `63c018a`, `REQ-038`, `REQ-039`; the #17 design repeats it in its section 3). The #17 table `import_jobs` instead makes the key unique per tenant alone (delta 2 of `BLK-QB-FMT-07`). The payload digest is `sha256:` followed by the lowercase hexadecimal SHA-256 of the exact uploaded bytes, before any BOM or line-end handling (`OQ-QB-FMT-04`). Domain constraints keep the outcome stable after the key expires: a job commits at most once, and its result (ordinal to item and version identifiers) is stored with the job.

| Case | Request and state | Outcome |
|---|---|---|
| 1 | First commit, valid mode, key K, digest D | Drafts created in one transaction; result stored under K |
| 2 | Same K, D and mode again | The stored result is returned and nothing is written (`DIAG-QB-122`, info) |
| 3 | Same K with a different digest or mode | Conflict, nothing written (`DIAG-QB-121`) |
| 4 | Job already committed, a different key | Same mode: the stored result is returned (`DIAG-QB-122`). Another mode: refused, nothing written (`DIAG-QB-128`). The one-commit-per-job rule is an addition to `ALG-QB-010` (`OQ-QB-FMT-11`) |
| 5 | No mode chosen | Refused (`DIAG-QB-124`) |
| 6 | Mode `all` with invalid records | Refused, ordinals named, nothing written (`DIAG-QB-125`) |
| 7 | Digest in the request differs from the staged digest | Refused: the author previewed another file (`DIAG-QB-126`) |
| 8 | Job `cancelled`, `expired` or `failed` | Refused (`DIAG-QB-127`) |
| 9 | A second upload with the same digest in the same tenant | The earlier `staged` or `committed` job is returned instead of a second job (`DIAG-QB-123`); after `cancelled`, `expired` or `failed` a new job is created (ALG-QB-010 step 4 names only the staged job: delta 3 of `BLK-QB-FMT-07`) |
| 10 | Two simultaneous commits with one key | One transaction wins on the unique key; the other returns the stored result |
| 11 | Commit by a principal other than the creator | Denied by authorisation, not by a diagnostic |

A re-saved file with different bytes but the same content gets a new digest; it is caught as duplicate candidates by the per-record fingerprint, which is the SHA-256 of the record's normalised stem, ordered normalised options and key position, salted with the tenant identifier so that equal content in two tenants is not revealed. The fingerprint is a detector, not an identity (`ALG-QB-010`: "source import hash is not identity").

## 5. Aiken: strict profile, compatibility mode, export

### 5.1 Documented rules and local rules

Moodle's documented Aiken rules (R1 of the standard, `SRC-FMT-05`, not re-read here) are: a single-line question, options each an uppercase letter followed by `.` or `)` and a space, an `ANSWER: ` line with an uppercase letter immediately after the options, UTF-8 text. The Moodle source (`SRC-FMT-01`) is looser than that text: its option test is `^[A-Z][).][ \t]?` so the space is optional, and it ignores the letters and uses position. AWSS adds local rules that Moodle does not have: exactly one key, two to 26 options, sequential labels A to Z, unique labels, unique options after normalisation, a single-line stem, uppercase key within range, one `ANSWER` per item, and a blank-line separator. These are AWSS policy, not Aiken specification (standard section 2).

### 5.2 Strict grammar (`FMT-AIKEN-S1`)

The grammar has two layers: bytes to lines (section 4.1), then lines to records. It is written in ISO-style EBNF; `?...?` marks a rule given in prose.

```ebnf
file        = [ BOM ] , { line } ;
BOM         = %xEF.BB.BF ;
line        = { text-char } , ( line-end | EOF ) ;
line-end    = LF | CR , LF ;                  (* compatibility mode adds a lone CR *)
text-char   = ? any Unicode scalar value except the disallowed set of 4.1, CR and LF ? ;

document    = { blank } , [ record , { separator , record } ] , { blank } ;
separator   = blank , { blank } ;             (* compatibility mode: may be empty *)
record      = stem , option , option , { option } , answer ;
stem        = ws , stem-start , { text-char } ;
option      = ws , label , delimiter , spaces , option-text , ws ;
answer      = ws , "ANSWER:" , spaces , label , ws ;   (* compatibility mode: spaces may be empty *)
blank       = ws ;                            (* a whole line *)
label       = "A" | "B" | "C" | "D" | "E" | "F" | "G" | "H" | "I" | "J" | "K" | "L" | "M"
            | "N" | "O" | "P" | "Q" | "R" | "S" | "T" | "U" | "V" | "W" | "X" | "Y" | "Z" ;
delimiter   = "." | ")" ;
spaces      = ( SP | HT ) , { SP | HT } ;
ws          = { SP | HT } ;
option-text = ? one or more characters, the first not SP or HT ? ;
stem-start  = ? a character that does not make the line option-like or answer-like (5.3) ? ;
```

Constraints that the grammar cannot express and the adapter SHALL check (rules `AIKR-nn`):

| Rule | Statement | Diagnostic |
|---|---|---|
| `AIKR-01` | The stem is exactly one line | `DIAG-QB-030` |
| `AIKR-02` | An item has two to 26 options | `DIAG-QB-027` (fewer), `DIAG-QB-028` (a 27th option line), `DIAG-QB-031` (none) |
| `AIKR-03` | Option labels run A, B, C and so on with no gap, from A | `DIAG-QB-026` |
| `AIKR-04` | A label is not used twice in one item; the second use is reported with the line of the first | `DIAG-QB-025` |
| `AIKR-05` | An option has a space after its delimiter and text that is not empty after Unicode white space is ignored | `DIAG-QB-029` |
| `AIKR-13` | The stem is not empty after Unicode white space is ignored | `DIAG-QB-036` |
| `AIKR-06` | No two options are equal after `N` (case folded) | `DIAG-QB-035` |
| `AIKR-07` | An item has exactly one `ANSWER` line, after its options | `DIAG-QB-020` (none), `DIAG-QB-021` (another follows) |
| `AIKR-08` | The key is one uppercase letter | `DIAG-QB-022` (lowercase), `DIAG-QB-024` (any other form) |
| `AIKR-09` | The key letter is within the option count | `DIAG-QB-023` |
| `AIKR-10` | A blank line separates records | `DIAG-QB-034` |
| `AIKR-11` | A line that cannot belong to a record is reported once and skipped to the next blank line, without cascading | `DIAG-QB-032`, `DIAG-QB-033` |
| `AIKR-12` | A record ending at end of file without its `ANSWER` is reported, never dropped silently | `DIAG-QB-020`, `DIAG-QB-031` |

### 5.3 Line classification and the record state machine

Each line is trimmed of spaces and tabs and classified in this order. The classification is deliberately wider than the grammar, so a malformed option or answer is reported as such and is not silently read as a stem.

| Order | Class | Test on the trimmed line |
|---|---|---|
| 1 | blank | empty |
| 2 | answer-like | begins with the word `ANSWER` in any letter case, optional white space, then a colon |
| 3 | option-like | begins with an uppercase letter A to Z followed by `.` or `)` |
| 4 | stem | anything else |

A stem such as "U.S. adalah ..." is option-like and therefore cannot be a stem; the author rewords it. Moodle has the same limitation (`SRC-FMT-01`).

| State | blank | stem | option-like | answer-like | End of file |
|---|---|---|---|---|---|
| `S0` between records | stay | start record, go to `S1` | `DIAG-QB-032`, go to `SKIP` | `DIAG-QB-033`, go to `SKIP` | accept |
| `SKIP` after an orphan line | go to `S0` | ignore | ignore | ignore | accept |
| `S1` stem read | `DIAG-QB-031`, go to `S0` | `DIAG-QB-030`, stay | add option, go to `S2` | evaluate `ANSWER`, go to `S3` | `DIAG-QB-031` |
| `S2` options read | `DIAG-QB-020`, go to `S0` | `DIAG-QB-020`, start a new record, go to `S1` | add option | evaluate `ANSWER`, go to `S3` | `DIAG-QB-020` |
| `S3` item complete | go to `S0` | `DIAG-QB-034`, start a new record, go to `S1`; the new record is invalid in strict mode | `DIAG-QB-032` on the closed record, go to `SKIP` | `DIAG-QB-021` on the closed record, stay | accept |

Adding an option checks, in order: already 26 options (`DIAG-QB-028`, line not added), malformed (`DIAG-QB-029`; the option is still added, with its letter and an empty text), label already used (`DIAG-QB-025`), label not the letter after the highest used (`DIAG-QB-026`); the malformed, repeated and out-of-sequence options are still added so that the count and later labels do not cascade (an option such as `A.5` gives one diagnostic, not a label-sequence diagnostic for `B.`). An option whose text is empty is not compared in the duplicate-text check. Evaluating the stem of a new record first checks that it is not blank after Unicode white space is ignored (`DIAG-QB-036`). Evaluating `ANSWER` checks, in order: the key form (`DIAG-QB-022` or `DIAG-QB-024`), the option count (zero is `DIAG-QB-031`, one is `DIAG-QB-027`), the key range (`DIAG-QB-023`, only when the key is a valid letter and there are at least two options), and duplicate option text (`DIAG-QB-035`, at the later option). A missing `ANSWER` reports the range from the stem to the last option, as `TST-QB-DSC-015` requires for the UX file (lines 8 to 12).

**Known limitation: continuation lines.** The format has no continuation syntax, so a line that continues an option over two lines is read as the stem of a new record. In state `S2` this gives `DIAG-QB-020` on the first record (although its `ANSWER` line exists further down), and the new record then gives further diagnostics (for the file `Soal? / A. satu / lanjutan / B. dua / ANSWER: B`: `020` on lines 1 to 2, `027` on lines 3 to 5 and `026` on line 4). The rule `AIKR-11` prevents cascades after an orphan line, not after this case, and no fixture covers it. A lookahead rule or a dedicated diagnostic ("possible multi-line option") is an open improvement and is not specified here; until then the author rewrites the file and the first diagnostic of the pair is the one to read.

### 5.4 Compatibility mode (`FMT-AIKEN-C1`)

Compatibility mode exists because real files, including Moodle's own Aiken export (section 5.6), break the blank-line rule. It is selected by the author for one upload; the default is strict (`OQ-QB-FMT-01`). It relaxes exactly three things, each with a warning, and nothing else:

| Relaxation | Strict | Compatibility |
|---|---|---|
| `C1` no blank line between records | `DIAG-QB-034` error | `DIAG-QB-034` warning; the next stem starts a record |
| `C2` lone CR as line end | `DIAG-QB-004` error, parsing stops | `DIAG-QB-004` warning; a CR ends a line |
| `C3` no space after `ANSWER:` | `DIAG-QB-024` error | `DIAG-QB-024` warning; the letter is used |

It never relaxes: encoding, key case, key range, duplicate labels or options, option count, multiline stems, multiple `ANSWER` lines, or the disallowed characters. Compatibility mode never changes a key or a text. Whatever compatibility accepts, strict accepts or reports only with `DIAG-QB-034`, `004` or `024` (property `TST-QB-FMT-304`).

### 5.5 Export grammar (AWSS Aiken writer)

Export is a proposed feature of the standard and is `FMT-AIKEN-S1` output: UTF-8 without a BOM, LF line ends, items separated by exactly one blank line, no trailing blank line, one final LF. Each item is the single-line stem, then each option as `A) text` in order, then `ANSWER: X`. The `A) ` label style matches Moodle's export so that outputs can be compared (`OQ-QB-FMT-05`). Only `single_choice` and `true_false` items can be written. A `true_false` item has no options in the #17 schema (it has `labels` and `correct_value`), so it is written as two options: `A) ` followed by `labels.true_text` and `B) ` followed by `labels.false_text`, with the defaults `Benar` and `Salah` when `labels` is absent, and `ANSWER: A` when `correct_value` is true, else `ANSWER: B`. Such an export is `LOSS-QB-016` and is not read back as `true_false` (section 7.1). Other items, items whose stem would be read as an option or answer line, and lossy cases are handled by section 8. Because the file contains the key, an Aiken export is always the key-bearing class `items_with_key` (`PERM-QB-025`, approver only in the #17 candidate).

### 5.6 Comparison with Moodle 5.1 and intentional divergences

Read from the Moodle source at the pin (`SRC-FMT-01`, `SRC-FMT-02`); none of this was executed (`NOT_RUN`, section 10.6). Each "AWSS stricter" row is an intentional divergence recorded as `DIV-QB-nn` (`DIV-QB-01`…`23`) that the differential tests must not report as a failure.

| ID | Input | Moodle 5.1 import (source) | AWSS strict | Compatibility |
|---|---|---|---|---|
| `DIV-QB-01` | Lowercase key `ANSWER: b` | Index is `ord('b') - ord('A')` (33); the reader marks a position beyond the real options and raises no error; no listed option is correct. The later multichoice save step (`maxfraction` check) was read but its effect on an import was not executed | `DIAG-QB-022` | same |
| `DIV-QB-02` | Key beyond the options | Same mechanism as `DIV-QB-01`: a position beyond the answer list is marked; the reader raises no error | `DIAG-QB-023` | same |
| `DIV-QB-03` | No blank line between items | Accepted: blank lines are ignored and `ANSWER` ends an item | `DIAG-QB-034` error | warning |
| `DIV-QB-04` | Item without `ANSWER`, followed by another stem | Error "Question not completed before next question start", the first item discarded | `DIAG-QB-020` | same |
| `DIV-QB-05` | Last item without `ANSWER` at end of file | Silently dropped: there is no check after the loop | `DIAG-QB-020` or `031` | same |
| `DIV-QB-06` | Two `ANSWER` lines | Second one: "Question not started"; first item kept with the first key | `DIAG-QB-021`, item invalid | same |
| `DIV-QB-07` | Repeated label | Labels ignored, position decides, accepted | `DIAG-QB-025` | same |
| `DIV-QB-08` | `A.5` without a space | Accepted (space optional) | `DIAG-QB-029` | same |
| `DIV-QB-09` | Second stem line | Each extra line starts a new question and discards the open one | `DIAG-QB-030` | same |
| `DIV-QB-10` | More than 26 options | Accepted on import; export refuses more than 26 | `DIAG-QB-028` | same |
| `DIV-QB-11` | `ANSWER: AB`, `ANSWER: 2` | Takes the first character | `DIAG-QB-024` | same |
| `DIV-QB-12` | `ANSWER:B` | Accepted | `DIAG-QB-024` error | warning |
| `DIV-QB-13` | Trimmed line shorter than two characters | Skipped silently, so a one-character stem or option is lost | Parsed as a line | same |
| `DIV-QB-14` | Invalid UTF-8 | The upload is refused by `mb_check_encoding`; no offset | `DIAG-QB-001` with byte offset | same |
| `DIV-QB-15` | Lone CR (old Mac files) | Read as line ends | `DIAG-QB-004` error | warning |
| `DIV-QB-16` | Moodle export of an item | `A) ` labels, `ANSWER: X`, plain text; each item followed by one LF, so no blank line between items | Strict import: `DIAG-QB-034` from the second item | accepted with warnings |
| `DIV-QB-17` | `Answer: B`, `answer: B` (another letter case of the word) | The test is `^ANSWER:`, case-sensitive: the line is a stem, which discards an open question with an error | `DIAG-QB-024` (the line is answer-like) | same |
| `DIV-QB-18` | Option with no text, `A.` or `A)` | Accepted by the reader (the line has two characters); the multichoice save step skips answers whose text is empty | `DIAG-QB-029` | same |
| `DIV-QB-19` | Blank line inside an item (between stem and options, or before `ANSWER`) | Blank lines are skipped, so the item is accepted | `DIAG-QB-031` or `DIAG-QB-020` plus an orphan diagnostic | same |
| `DIV-QB-20` | Option line after a complete item, before the next blank line | Error "question not started"; the earlier item is kept | `DIAG-QB-032`; the earlier item becomes invalid | same |
| `DIV-QB-21` | Labels out of sequence or with a gap (A, C or B, A) | Labels ignored, position decides, accepted | `DIAG-QB-026` | same |
| `DIV-QB-22` | Two options equal after normalisation (fixture `duplicate-option-text`) | Accepted; Moodle never compares option text | `DIAG-QB-035` | same |
| `DIV-QB-23` | Controls, bidirectional controls or noncharacters in text (fixture `bidi-control`) | Accepted; the only check is that the file is valid UTF-8 | `DIAG-QB-005` | same |

Behaviour in common: a leading BOM is stripped on the first line, CRLF is tolerated, `ANSWER:` is case-sensitive, a stem that looks like an option is read as an option.

## 6. Diagnostic catalogue `DIAG-QB-nnn`

A diagnostic has a code, a name (a stable mnemonic; the names `AIKEN_NO_ANSWER`, `AIKEN_DUP_LABEL` and `AIKEN_KEY_CASE` are those sketched in the UX plan's `UI-QB-002`), a severity, a location (section 4.2) and a message template in Indonesian with an English gloss. Where severity is "strict / compat" the first value is the default and the second applies in compatibility mode. Message templates are candidates for review by a teacher and a language reviewer (`BLK-QB-FMT-03`). The UX sketch's example message for a lowercase key quotes the key; this catalogue does not, because keys are never copied into diagnostics (section 4.2).

### 6.1 File level (all text formats and containers), P0

| Code | Name | Severity | Location | Pesan (Indonesian) / English gloss |
|---|---|---|---|---|
| `DIAG-QB-001` | `FILE_INVALID_UTF8` | error | byte offset | Berkas bukan UTF-8 yang sah pada byte {n} / The file is not valid UTF-8 at byte {n} |
| `DIAG-QB-002` | `FILE_BOM_REMOVED` | info | byte offset 0 | Penanda urutan byte (BOM) dihapus / Byte order mark removed |
| `DIAG-QB-003` | `FILE_CRLF_NORMALISED` | info | line of first CRLF | Akhir baris CRLF dinormalkan ({count} baris) / CRLF line ends normalised ({count} lines) |
| `DIAG-QB-004` | `FILE_LONE_CR` | error / warning | line of first lone CR | CR tunggal bukan akhir baris yang sah / A lone CR is not a valid line end (compat: treated as one) |
| `DIAG-QB-005` | `FILE_DISALLOWED_CHAR` | error | line | Karakter terlarang U+{hex} pada baris {n} / Disallowed character U+{hex} on line {n} |
| `DIAG-QB-006` | `FILE_NO_ITEMS` | error | file | Berkas tidak berisi soal / The file contains no items |
| `DIAG-QB-007` | `FILE_LIMIT_EXCEEDED` | error | file | Berkas melebihi batas {limit} / The file exceeds the limit {limit} |
| `DIAG-QB-008` | `FILE_TYPE_MISMATCH` | error | file | Isi berkas tidak sesuai format {format} / The content does not match the format {format} |

### 6.2 Aiken, P0

| Code | Name | Severity | Location | Pesan (Indonesian) / English gloss |
|---|---|---|---|---|
| `DIAG-QB-020` | `AIKEN_NO_ANSWER` | error | line range | Soal tidak punya baris ANSWER / The item has no ANSWER line |
| `DIAG-QB-021` | `AIKEN_MULTI_ANSWER` | error | line | Lebih dari satu baris ANSWER untuk satu soal / More than one ANSWER line for one item |
| `DIAG-QB-022` | `AIKEN_KEY_CASE` | error | line | Huruf kunci harus huruf besar / The key letter must be uppercase |
| `DIAG-QB-023` | `AIKEN_KEY_RANGE` | error | line | Huruf kunci di luar jumlah pilihan ({count} pilihan) / The key letter is beyond the number of options ({count}) |
| `DIAG-QB-024` | `AIKEN_KEY_MALFORMED` | error / warning for `ANSWER:X` | line | Baris ANSWER harus berbentuk "ANSWER: " diikuti satu huruf / The ANSWER line must be "ANSWER: " followed by one letter |
| `DIAG-QB-025` | `AIKEN_DUP_LABEL` | error | line | Label {L} muncul dua kali (baris {first} dan {n}) / Label {L} appears twice (lines {first} and {n}) |
| `DIAG-QB-026` | `AIKEN_LABEL_SEQUENCE` | error | line | Label pilihan harus berurutan A, B, C, dan seterusnya / Option labels must run A, B, C and so on |
| `DIAG-QB-027` | `AIKEN_TOO_FEW_OPTIONS` | error | line range | Soal harus punya paling sedikit 2 pilihan / An item needs at least 2 options |
| `DIAG-QB-028` | `AIKEN_TOO_MANY_OPTIONS` | error | line | Soal punya lebih dari 26 pilihan / The item has more than 26 options |
| `DIAG-QB-029` | `AIKEN_OPTION_MALFORMED` | error | line | Pilihan harus berbentuk huruf, titik atau kurung tutup, spasi, lalu teks / An option is letter, dot or closing parenthesis, space, then text (also an option whose text is empty) |
| `DIAG-QB-030` | `AIKEN_MULTILINE_STEM` | error | line | Pokok soal harus satu baris / The stem must be one line |
| `DIAG-QB-031` | `AIKEN_NO_OPTIONS` | error | line or range | Pokok soal tidak diikuti pilihan / The stem is not followed by options |
| `DIAG-QB-032` | `AIKEN_ORPHAN_OPTION` | error | line | Baris pilihan di luar soal; mungkin pokok soal diawali seperti pilihan / An option line outside an item; the stem may begin like an option |
| `DIAG-QB-033` | `AIKEN_ORPHAN_ANSWER` | error | line | Baris ANSWER di luar soal / An ANSWER line outside an item |
| `DIAG-QB-034` | `AIKEN_NO_SEPARATOR` | error / warning | line | Soal harus dipisah dari soal sebelumnya oleh baris kosong / Items must be separated by a blank line |
| `DIAG-QB-035` | `AIKEN_DUP_OPTION_TEXT` | error | line | Pilihan sama dengan pilihan di baris {first} setelah normalisasi / The option equals the option on line {first} after normalisation |
| `DIAG-QB-036` | `AIKEN_STEM_BLANK` | error | line | Pokok soal kosong / The stem is empty |

### 6.3 XLSX and CSV template v1, P0

Location is `cell` for XLSX and `line` for CSV (the line on which the record starts); the column header is a parameter.

| Code | Name | Severity | Pesan (Indonesian) / English gloss |
|---|---|---|---|
| `DIAG-QB-050` | `TAB_HEADER_MISSING` | error | Kolom wajib {header} tidak ada / The required column {header} is missing |
| `DIAG-QB-051` | `TAB_HEADER_UNKNOWN` | warning | Kolom nomor {index} tidak dikenal dan diabaikan / Column number {index} is unknown and ignored (the header text of the file is never shown) |
| `DIAG-QB-052` | `TAB_HEADER_DUPLICATE` | error | Kolom {header} muncul lebih dari sekali / The column {header} appears more than once |
| `DIAG-QB-053` | `TAB_VERSION_UNSUPPORTED` | error | Versi templat tidak didukung / The template version is not supported |
| `DIAG-QB-054` | `TAB_CELL_REQUIRED` | error | Sel {header} wajib diisi / The cell {header} is required |
| `DIAG-QB-055` | `TAB_VALUE_INVALID` | error | Nilai kolom {header} tidak sah / The value of column {header} is not valid |
| `DIAG-QB-056` | `TAB_OPTION_GAP` | error | Kolom pilihan harus berurutan dari A dan minimal dua / Option columns must run from A without gaps, at least two |
| `DIAG-QB-057` | `TAB_KEY_RANGE` | error | Kunci menunjuk pilihan yang tidak ada / The key names an option that does not exist |
| `DIAG-QB-058` | `TAB_KEY_MALFORMED` | error | Bentuk kunci tidak sesuai jenis soal / The key form does not fit the item type |
| `DIAG-QB-059` | `TAB_FORMULA_CELL` | error | Sel berisi rumus; rumus tidak dijalankan / The cell holds a formula; formulas are never executed |
| `DIAG-QB-060` | `TAB_FORMULA_LIKE_TEXT` | info | Teks diawali tanda rumus dan diperlakukan sebagai teks / The text starts like a formula and is treated as text |
| `DIAG-QB-061` | `TAB_NUMERIC_CELL` | warning | Sel angka diimpor sebagai teks dari nilai tersimpan / A numeric cell is imported as text from its stored value |
| `DIAG-QB-062` | `TAB_DUP_OPTION_TEXT` | error | Dua pilihan atau dua jawaban diterima sama setelah normalisasi / Two options, or two accepted answers, are equal after normalisation |
| `DIAG-QB-063` | `TAB_TYPE_FIELDS_MISMATCH` | error | Kolom terisi tidak sesuai jenis soal / A filled column does not fit the item type |
| `DIAG-QB-064` | `TAB_ANSWER_UNREPRESENTABLE` | error | Jawaban tidak dapat dinyatakan di templat; gunakan JSON / The answer cannot be expressed in the template; use JSON |
| `DIAG-QB-065` | `TAB_ROW_WIDTH` | error | Jumlah kolom baris berbeda dari judul / The record has a different number of fields than the header |
| `DIAG-QB-066` | `CSV_QUOTE_ERROR` | error | Tanda kutip tidak seimbang atau salah tempat / Unbalanced or misplaced quotation mark |
| `DIAG-QB-067` | `CSV_DELIMITER_SUSPECTED` | error | Berkas tampak memakai titik koma; simpan sebagai CSV UTF-8 dengan koma / The file seems to use semicolons; save as comma-separated CSV UTF-8 |
| `DIAG-QB-068` | `XLSX_SHEET_MISSING` | error | Lembar "Soal" tidak ada / The sheet "Soal" is missing |
| `DIAG-QB-069` | `XLSX_ACTIVE_CONTENT` | error | Berkas memuat makro atau objek aktif / The file holds macros or active objects |
| `DIAG-QB-070` | `XLSX_EXTERNAL_LINK` | error | Berkas memuat tautan ke berkas luar / The file holds links to external workbooks |
| `DIAG-QB-071` | `XLSX_HIDDEN_CONTENT` | error | Baris, kolom atau lembar tersembunyi berisi data / A hidden row, column or sheet holds data |
| `DIAG-QB-072` | `XLSX_MERGED_CELLS` | error | Sel gabungan di area data tidak didukung / Merged cells in the data area are not supported |
| `DIAG-QB-073` | `XLSX_NOT_OOXML` | error | Berkas bukan paket XLSX yang dapat dibaca (terenkripsi atau format lama) / Not a readable XLSX package (encrypted or legacy) |
| `DIAG-QB-074` | `XLSX_CONTENT_IGNORED` | warning | Tautan, gambar, komentar, lembar lain atau gaya diabaikan / Links, images, comments, other sheets or styling were ignored |
| `DIAG-QB-075` | `TAB_CURRICULUM_REF_UNKNOWN` | warning | Acuan kurikulum tidak ditemukan pada profil terpilih / The curriculum reference is not found in the chosen profile |

### 6.4 AWQS JSON, P0

| Code | Name | Severity | Location | Pesan (Indonesian) / English gloss |
|---|---|---|---|---|
| `DIAG-QB-080` | `JSON_SYNTAX` | error | line | JSON tidak sah pada baris {n} / The JSON is not valid at line {n} |
| `DIAG-QB-081` | `JSON_DUPLICATE_KEY` | error | line | Nama properti ganda dalam satu objek / A duplicate property name in one object |
| `DIAG-QB-082` | `JSON_SCHEMA_VIOLATION` | error | line | Dokumen tidak sesuai skema pada {pointer} / The document does not fit the schema at {pointer} (the pointer names only schema-defined properties and array indices; an unknown property is reported at its parent) |
| `DIAG-QB-083` | `JSON_SEMANTIC_VIOLATION` | error | line | Aturan semantik {SEM} dilanggar / The semantic rule {SEM} is broken |
| `DIAG-QB-084` | `JSON_PROJECTION_NOT_IMPORTABLE` | error | file | Dokumen tanpa kunci tidak dapat diimpor / A document without keys cannot be imported |
| `DIAG-QB-085` | `JSON_STATUS_OVERRIDDEN` | warning | line | Status dalam berkas diabaikan; soal masuk sebagai draf / The status in the file is ignored; the item enters as a draft |
| `DIAG-QB-086` | `JSON_ID_REMAPPED` | info | line | Pengenal diganti pengenal baru; asal dicatat sebagai asal-usul / Identifiers are replaced by new ones; the original is kept as provenance |
| `DIAG-QB-087` | `JSON_SCHEMA_VERSION_UNSUPPORTED` | error | file | Versi skema tidak didukung / The schema version is not supported |

### 6.5 Moodle XML, GIFT, QTI and packages, P1/P2 (provisional)

| Code | Name | Severity | Location | Pesan (Indonesian) / English gloss |
|---|---|---|---|---|
| `DIAG-QB-090` | `XML_DTD_FORBIDDEN` | error | line | Deklarasi DOCTYPE dilarang / A DOCTYPE declaration is forbidden |
| `DIAG-QB-091` | `XML_MALFORMED` | error | line | XML tidak well-formed / The XML is not well-formed |
| `DIAG-QB-092` | `XML_EXTERNAL_REFERENCE` | error | line | Entitas, XInclude atau rujukan luar dilarang / Entities, XInclude or external references are forbidden |
| `DIAG-QB-093` | `XML_LIMIT_EXCEEDED` | error | file | XML melebihi batas {limit} / The XML exceeds the limit {limit} |
| `DIAG-QB-094` | `XML_UNSUPPORTED_ELEMENT` | error / warning | line | Elemen di luar profil; lihat laporan kehilangan / An element outside the profile; see the loss report |
| `DIAG-QB-095` | `XML_ENCODING_UNSUPPORTED` | error | file | Hanya UTF-8 yang didukung / Only UTF-8 is supported |
| `DIAG-QB-100` | `ZIP_PATH_FORBIDDEN` | error | file (entry index) | Jalur entri paket tidak aman / An unsafe package entry path |
| `DIAG-QB-101` | `ZIP_BUDGET_EXCEEDED` | error | file | Paket melebihi anggaran ekstraksi / The package exceeds the extraction budget |
| `DIAG-QB-102` | `ZIP_ENTRY_FORBIDDEN` | error | file (entry index) | Jenis entri atau struktur ZIP tidak diizinkan / A forbidden entry kind or ZIP structure |
| `DIAG-QB-103` | `PKG_REMOTE_REFERENCE` | error | line or file | Rujukan ke sumber luar dilarang / A reference to a remote resource is forbidden |
| `DIAG-QB-104` | `PKG_MANIFEST_INVALID` | error | file | Manifes paket tidak sah / The package manifest is not valid |
| `DIAG-QB-105` | `GIFT_SYNTAX` | error | line | Sintaks GIFT salah, misalnya kurung kurawal tidak berpasangan / GIFT syntax error, such as unbalanced braces |
| `DIAG-QB-106` | `GIFT_UNSUPPORTED_TYPE` | error | line | Jenis soal GIFT belum didukung / The GIFT question type is not supported |
| `DIAG-QB-107` | `GIFT_ESCAPE_ERROR` | error | line | Karakter lolos GIFT tidak sah / An invalid GIFT escape |
| `DIAG-QB-108` | `QTI_UNSUPPORTED_INTERACTION` | error | line | Interaksi QTI di luar profil dasar / A QTI interaction outside the basic profile |
| `DIAG-QB-109` | `QTI_RESPONSE_PROCESSING_UNSUPPORTED` | error | line | Pemrosesan respons kustom tidak didukung / Custom response processing is not supported |
| `DIAG-QB-110` | `QTI_PROFILE_MISMATCH` | error | file | Versi atau profil QTI tidak sesuai / The QTI version or profile does not match |
| `DIAG-QB-111` | `FMT_RICH_TEXT_REDUCED` | warning | line | Pemformatan teks disederhanakan menjadi teks polos / Text formatting was reduced to plain text |

### 6.6 Job level and export, P0

Job-level and export diagnostics use location kind `file` (they concern the job, the artefact or an item of the selection; the item ordinal is a parameter).

| Code | Name | Severity | Pesan (Indonesian) / English gloss |
|---|---|---|---|
| `DIAG-QB-120` | `DUPLICATE_CANDIDATE` | warning | Soal mirip dengan soal yang sudah ada atau baris lain / The item resembles an existing item or another row |
| `DIAG-QB-121` | `JOB_IDEMPOTENCY_CONFLICT` | error | Kunci idempotensi sama dipakai untuk permintaan berbeda / The same idempotency key was used for a different request |
| `DIAG-QB-122` | `JOB_REPLAYED` | info | Penyimpanan ini sudah selesai; hasil sebelumnya ditampilkan / This commit already completed; the earlier result is shown |
| `DIAG-QB-123` | `JOB_SAME_PAYLOAD_EXISTS` | info | Berkas yang sama sudah pernah diunggah; pekerjaan sebelumnya ditampilkan / The same file was uploaded before; the earlier job is shown |
| `DIAG-QB-124` | `JOB_MODE_REQUIRED` | error | Pilih mode simpan sebelum menyimpan / Choose a commit mode before committing |
| `DIAG-QB-125` | `JOB_ALL_MODE_REFUSED` | error | Mode "semua" ditolak karena ada soal bermasalah ({ordinals}) / Mode "all" refused because of invalid items ({ordinals}) |
| `DIAG-QB-126` | `JOB_DIGEST_MISMATCH` | error | Berkas berbeda dari yang dipratinjau / The file differs from the one previewed |
| `DIAG-QB-127` | `JOB_NOT_COMMITTABLE` | error | Pekerjaan sudah dibatalkan, kedaluwarsa atau gagal / The job was cancelled, expired or failed |
| `DIAG-QB-128` | `JOB_ALREADY_COMMITTED_OTHER_MODE` | error | Pekerjaan ini sudah disimpan dengan mode lain / The job was already committed in another mode |
| `DIAG-QB-130` | `EXPORT_NOT_REPRESENTABLE` | error | Soal {ordinal} tidak dapat dinyatakan di format tujuan / Item {ordinal} cannot be expressed in the target format |
| `DIAG-QB-131` | `EXPORT_LOSS_ACK_REQUIRED` | error | Ekspor kehilangan informasi; setujui laporan kehilangan dahulu / The export loses information; acknowledge the loss report first |
| `DIAG-QB-132` | `EXPORT_STATE_NOT_ALLOWED` | error | Hanya soal berstatus disetujui atau terbit yang dapat diekspor / Only approved or published items can be exported |
| `DIAG-QB-133` | `EXPORT_KEY_PERMISSION_REQUIRED` | error | Format ini memuat kunci; izin ekspor dengan kunci diperlukan / This format carries keys; the export-with-keys permission is required |
| `DIAG-QB-134` | `EXPORT_NEUTRALISED` | info | {count} sel dinetralkan agar tidak dibaca sebagai rumus / {count} cells were neutralised so they are not read as formulas |
| `DIAG-QB-135` | `EXPORT_NOTHING_TO_EXPORT` | error | Tidak ada soal yang dapat diekspor / No item can be exported |

## 7. Mapping to the canonical item version

Target: the item-version document of the #17 candidate (types `single_choice`, `multiple_choice`, `true_false`, `short_answer`, `essay`; stem `format` `plain` only; options with opaque `id` and `text`; correctness only in `scoring`; `source` required; `status` `draft` on import). The #17 design is merged but its schema is a candidate and not frozen; this section was re-verified against #17 v0.2.0 on 2026-12-10 (the mismatches found are the deltas of `BLK-QB-FMT-07`), and it is re-verified again if #17 changes (`BLK-QB-FMT-01`). Every import creates, per valid record, a new `item_id`, `version` 1, `status` `draft`, `source.kind` `imported` and `source.rights_status` `review_pending` (so the rights rule `SEM-06` blocks approval until a person sets a rights status). Identifiers, status and source claims inside a file are never trusted.

### 7.1 Aiken to canonical (P0)

| Aiken element | Canonical field | Rule |
|---|---|---|
| Record | one item, version 1 | New identifiers; `schema_version` `0.1.0`; `status` `draft` |
| (absent) | `type` = `single_choice` | Never `true_false` or `multiple_choice`, even for two options "Benar/Salah"; an AWSS Aiken export of a `true_false` item (section 5.5) therefore does not come back as `true_false` |
| (absent) | `language` | Import dialog parameter (a candidate default is the tenant language); required by the schema, so it is set at preview and not in the file |
| Stem line | `stem` `{format: plain, text}` | Trimmed; original code points kept |
| Option text | `options[i].text`, `options[i].id` | Array order is label order; a new opaque identifier per option; the label letter is not stored canonically and is kept in the staged row as provenance |
| `ANSWER` letter | `scoring.correct_option_ids` = [identifier of the option at that letter] | Exactly one key |
| (absent) | `scoring.max_points`, `incorrect_points`, `unanswered_points` | Import dialog parameters; the golden tests use 1, 0 and 0 as illustrative placeholders; the policy is the owner's (`BLK-QB-DM-06` of the #17 candidate, `BLK-QB-FMT-08`) |
| (absent) | `shuffle_options`, `curriculum`, `cognitive_level`, `difficulty_estimate`, `eligible_purposes`, `explanation`, `media` | Absent; the author completes the draft in the editor |
| (absent) | `source` | `{kind: imported, rights_status: review_pending}` |
| Line numbers | staged row `source_location` and `parsed_payload` | Record range, each option line, key line (the expected form is in [EXPECTED.md](fixtures/aiken/EXPECTED.md)) |

Import dialog parameters (not in the file): `language`, `curriculum_profile_id` (optional), `max_points`, `incorrect_points`, `unanswered_points`, and for short answers `case_sensitive` and `unmatched_policy`. Defaults are placeholders pending `BLK-QB-FMT-08`. Staged records are also checked against the #17 schema and `SEM-01`…`SEM-09`, so defects show at preview, but only the author's later request moves a draft to `structurally_validated` (edge E1).

### 7.2 XLSX and CSV template version 1 (P0)

**Container rules.** XLSX: one workbook, data on the sheet named `Soal`, header in row 1, items from row 2. An optional sheet `Meta` carries the template identity in cells A1 `templat` / B1 `awqs-qb`, A2 `versi` / B2 `1`; absent `Meta` is accepted when the headers match version 1 exactly; any other version is `DIAG-QB-053`. CSV: UTF-8 (a BOM is tolerated), comma delimiter only, RFC 4180 quoting (`SRC-FMT-09`: fields with commas, quotes or line breaks in double quotes, quotes doubled), first line is the header. A semicolon-delimited file, which regional settings of common spreadsheet programs can produce, is detected from the header and refused with `DIAG-QB-067` instead of being guessed. Columns are matched by header text after NFC and case folding and may appear in any order. Rows with no value except in `No` are skipped silently. Line breaks inside a stem, option or explanation cell are preserved as LF. A multi-sheet or macro-enabled workbook follows the XLSX rules of section 9.

**Columns.**

| Header | Required | Canonical field | Rule |
|---|---|---|---|
| `No` | no | provenance only | Free text; never an identity |
| `Jenis` (type) | no | `type` | If the column is absent every row is `pilihan_tunggal`; if present, the cell is required. Values: `pilihan_tunggal` = `single_choice`, `pilihan_ganda` = `multiple_choice` in mode `exact`, `benar_salah` = `true_false`, `isian_singkat` = `short_answer`; else `DIAG-QB-055` |
| `Pokok soal` (stem) | yes | `stem.text` | Not empty after trim (`DIAG-QB-054`) |
| `A` … `Z` (options) | at least `A` and `B` for the two choice types | `options[].text`, new identifiers | Consecutive from `A`, none missing (`DIAG-QB-056`); unique after `N` (`DIAG-QB-062`); must be empty for `benar_salah` and `isian_singkat` (`DIAG-QB-063`) |
| `Kunci` (key) | yes | `scoring` | `pilihan_tunggal`: one uppercase letter naming an existing option; `pilihan_ganda`: two or more distinct uppercase letters separated by `\|`; `benar_salah`: `Benar` or `Salah`; `isian_singkat`: one or more accepted answers separated by `\|`. Empty is `DIAG-QB-054`; a missing option `DIAG-QB-057`; any other form `DIAG-QB-058`; an answer that needs a literal `\|` is refused (`DIAG-QB-064`, `RFS-QB-004`) |
| `Poin` (points) | no | `scoring.max_points` | Decimal greater than zero with at most two decimals; empty uses the dialog value |
| `Mapel`, `Kelas` | no | `curriculum.subject`, `curriculum.grade` | Text; integer 1 to 12 |
| `Acuan` (reference) | no | `curriculum.refs[].element_id` | Element identifiers in the chosen profile, separated by `\|`; unknown gives `DIAG-QB-075` (warning) |
| `Level` | no | `cognitive_level` | `C1` to `C6` |
| `Estimasi` | no | `difficulty_estimate` | `mudah`, `sedang`, `sulit` = easy, medium, hard |
| `Bahasa` | no | `language` | Language tag; empty uses the dialog value |
| `Penjelasan` | no | `explanation` | Key-bearing content |
| `Acak` | no | `shuffle_options` | `ya` or `tidak`; empty leaves the field absent |

Template version 1 cannot express: partial credit (a `pilihan_ganda` row is always `exact`), per-option feedback, anchored options, media, rubrics and essays, short-answer normalisation beyond the dialog's case setting, and several scoring variants. A request for any of these means JSON or the editor.

**Cell and value rules (XLSX).** A cell with a formula is `DIAG-QB-059` (error); the formula is never evaluated and its cached value is ignored. A text cell that begins with `=`, `+`, `-`, `@`, a tab, a carriage return, a line feed, or a full-width `＝`, `＋`, `－`, `＠` is imported as text with `DIAG-QB-060` (info) (the trigger set is from `SRC-FMT-12`). A numeric cell in a text column is imported from its stored lexical value, not its display format (leading zeros and trailing zeros may already be lost), with `DIAG-QB-061`; a date-formatted cell is refused. Rich-text runs are joined to plain text and the styling is listed in `DIAG-QB-074`. Hidden rows, columns or sheets with data and merged cells in the data area are errors (`OQ-QB-FMT-07`).

**Synthetic example, valid (a text rendering; the binary XLSX is generated at test time, `TST-QB-FMT-020`; the CSV rendering is stored as [template-valid.csv](fixtures/csv/template-valid.csv)).** Accepted short answers must differ after `N` (`SEM-08`; with the default case setting `Kota Satu` and `kota satu` would be one answer and give `DIAG-QB-062`).

| No | Jenis | Pokok soal | A | B | C | D | Kunci | Poin | Level |
|---|---|---|---|---|---|---|---|---|---|
| 1 | pilihan_tunggal | Berapakah hasil 3 ditambah 4? | 6 | 7 | 8 | 9 | B | 1 | C1 |
| 2 | pilihan_ganda | Manakah bilangan genap? | 2 | 3 | 4 | 5 | A\|C | 2 | C1 |
| 3 | benar_salah | Pernyataan: 2 adalah bilangan genap. | | | | | Benar | 1 | C1 |
| 4 | isian_singkat | Ibu kota fiktif Negeri Contoh adalah ... | | | | | Kota Satu\|Kota Contoh Satu | 1 | C2 |

In CSV the second row is written with quoting where needed, for example `2,pilihan_ganda,Manakah bilangan genap?,2,3,4,5,A|C,2,C1`, and a stem with a comma is `1,pilihan_tunggal,"Berapakah hasil 3 ditambah 4, lalu dikurangi 1?",6,7,8,9,B,1,C1`.

**Synthetic example with seeded problems (the sample of `UXT-QB-003`; sheet `Soal`, columns A to I are `No`, `Pokok soal`, `A`, `B`, `C`, `D`, `Kunci`, `Acuan`, `Level`; no `Jenis` column, so every row is `pilihan_tunggal`).**

| Row | Pokok soal | A to D | Kunci | Expected diagnostics |
|---|---|---|---|---|
| 2 | Berapakah hasil 3 ditambah 4? | 6, 7, 8, 9 | B | none |
| 3 | Manakah bilangan genap? | 3, 8, 9, 11 | B | none |
| 4 | Hewan manakah yang bertelur? | Ayam, Kucing, Sapi, Kuda | (empty) | `DIAG-QB-054` at `Soal!G4` |
| 5 | Berapakah hasil 10 dikurangi 4? | 5, 6, 7, 8 | E | `DIAG-QB-057` at `Soal!G5` |
| 6 | `=Berapakah hasil 2 ditambah 2?` | 3, 4, 5, 6 | B | `DIAG-QB-060` at `Soal!B6` (info; the row stays valid) |

The preview reads "5 read, 3 valid, 2 with problems, 0 warnings, 1 info". The cell addresses follow from the stated column order and are computed, not observed.

### 7.3 AWQS JSON (P0)

A file is one package envelope: `{"format": "awqs-json-package", "format_version": "1", "schema_version": "0.1.0", "items": [ ...item-version documents... ]}`. Unknown top-level properties are errors. The text rules of section 4.1 apply, a BOM is tolerated with `DIAG-QB-002`, and RFC 8259 grammar is enforced (`SRC-FMT-10`). The #17 candidate's `ALG-QB-001` step 1 already requires rejecting duplicate property names (`DIAG-QB-081`).

| Concern | Rule |
|---|---|
| Validation | Each item against the item-version schema (`DIAG-QB-082`) and the semantic rules `SEM-01`…`SEM-10` (`DIAG-QB-083`, parameter the rule); numbers are read as exact decimals, never as binary floating point |
| Identity | `item_id`, `version` and option `id` values in the file are provenance. The import assigns new item identifiers, version 1 and new opaque option identifiers and remaps `correct_option_ids` and every other reference; `DIAG-QB-086` (info) |
| Status | A `status` other than `draft` is overridden with `DIAG-QB-085` (warning) |
| Source | `source` in the file is kept as a note; kind is set by the import path (`imported`, or `licensed_clone` through the clone path of `ALG-QB-011`); a self-declared `ai_provenance` is kept as restricted metadata marked unverified (`THR-QB-009`) |
| No-key projection | A document from which key-bearing paths were removed (the export class `items_no_key`) lacks required `scoring` and is refused (`DIAG-QB-084`): a participant-safe view is never an import source |
| Unknown properties, types | Rejected by the schema (`additionalProperties` false; later types such as `numeric` are rejected by this candidate) |
| Versioning | A `schema_version` other than `0.1.0` is `DIAG-QB-087` until a later profile `FMT-JSON-A2` exists |

### 7.4 GIFT subset (P1, `FMT-GIFT-S1`)

Read from `SRC-FMT-03`; the sample file is [fixtures/gift/sample-subset.gift](fixtures/gift/EXPECTED.md). A GIFT file is questions separated by blank lines; `//` lines are comments; `::name::` is an optional name; answers are in braces. Escapes `\: \# \= \{ \} \~ \n \\` are decoded as Moodle does; an unbalanced brace is `DIAG-QB-105`.

| GIFT construct | Canonical or outcome | Rule |
|---|---|---|
| `Q {=right ~wrong ~wrong}` | `single_choice` | Exactly one `=`; two to 26 options |
| `Q {~%50%a ~%50%b ~c}`: weights on every correct option | `multiple_choice` `exact` only if the positive weights are equal and sum to 100 and every other option has no weight or 0; any other weighting is refused | `RFS-QB-004`: partial and negative weights need the owner's scoring policy |
| `Q {~=a ~=b ~c}`: an `=` among `~` options | Refused. In the Moodle source any `=` among `~` options makes the item single-answer (`single = 1`), so two `=` marks give no single key | `RFS-QB-002` |
| `Q {TRUE}` / `{T}` / `{FALSE}` / `{F}` | `true_false` | Feedback maps as below |
| `Q {=a =b}` | `short_answer`, accepted answers a and b, `case_sensitive` false | Weights other than full credit are refused |
| `Q {#...}` numeric, `{=a->b}` matching, `{}` essay, missing-word `Q {...} text` | not mapped | `DIAG-QB-106`, `RFS-QB-001`; an essay needs a rubric, which GIFT cannot carry |
| `#feedback`, `####general` | option `feedback`, `explanation` | Key-bearing content |
| `::name::`, `// comments`, `$CATEGORY:` lines, `[html]`, `[markdown]` and `[moodle]` format tags | name, comment and category dropped (`LOSS-QB-007`); formatting reduced to plain text (`LOSS-QB-006`) when it is inline emphasis, refused when it carries meaning (`RFS-QB-005`) | Images and links in HTML text: `RFS-QB-003`, `LOSS-QB-008` |

### 7.5 Moodle XML subset (P1, `FMT-MXML-S1`)

Read from `SRC-FMT-04`; the sample file is [fixtures/moodle-xml/sample-subset.xml](fixtures/moodle-xml/EXPECTED.md). Root `<quiz>`, `<question type="...">`, `<questiontext format="html|markdown|moodle_auto_format|plain_text"><text>`, `<answer fraction="...">`, `<single>`, `<shuffleanswers>`, `<answernumbering>`, `<usecase>`. The XML is parsed under the rules of section 9 (`HOS-QB-025`…`029`); Moodle's own parser configuration was not examined and is not relied on.

| Moodle XML | Canonical or outcome | Rule |
|---|---|---|
| `multichoice`, `single` true | `single_choice` | Exactly one answer with `fraction` 100; other fractions 0; else `RFS-QB-004` |
| `multichoice`, `single` false | `multiple_choice` `exact` | Positive fractions equal and summing to 100 and wrong ones 0; any other split or a negative fraction is refused |
| `truefalse` | `true_false` | The answers `true` and `false` |
| `shortanswer`, `usecase` | `short_answer`, `case_sensitive` from `usecase` | Only fraction 100 answers; else refused |
| `shuffleanswers` | `shuffle_options` | Maps |
| `generalfeedback`, answer `feedback` | `explanation`, option `feedback` | Key-bearing |
| `defaultgrade` | `scoring.max_points` | At most two decimals once trailing zeros are dropped (Moodle writes seven, as in `1.0000000`), else `RFS-QB-004` |
| `penalty`, `answernumbering`, `hint`, combined feedback, `idnumber`, `tags`, `name`, `hidden`, `<question type="category">` | dropped | `LOSS-QB-007`, `LOSS-QB-009` |
| `essay`, `numerical`, `match`, `multianswer`, `calculated*`, `description` and any other type | not mapped | `DIAG-QB-094`, `RFS-QB-001` |
| `image_base64`, `<file encoding="base64">`, any `@@PLUGINFILE@@` reference | refused | `RFS-QB-003`: the media pipeline is not admitted (`BLK-QB-FMT-06`) |
| `format` `html`, `markdown` | plain text | Inline emphasis and line breaks reduced (`LOSS-QB-006`); tables, lists with meaning, sub- and superscripts, MathML and links refused or recorded (`RFS-QB-005`, `LOSS-QB-008`) |

### 7.6 QTI 3 basic item profile (P1 import, P2 export and more, `FMT-QTI3-B1`)

Read from `SRC-FMT-06` and `SRC-FMT-07`; the sample item is [fixtures/qti3/sample-item.xml](fixtures/qti3/EXPECTED.md), validated against the 3.0.1 XSD only. The 1EdTech Basic certification level requires the Choice (Q-2), Extended Text (Q-5) and Text Entry (Q-20) interactions, the item root, response and outcome declarations, the item body, a subset of HTML5 and response processing by template (I-9b); full response processing, rubric blocks, shared stimulus and composite items belong to the Advanced level (`SRC-FMT-07`, section 3.1). `FMT-QTI3-B1` is AWSS's own subset aligned to those Basic features; it is not a 1EdTech profile and no certification is claimed. A package is a ZIP with `imsmanifest.xml` at its root, child manifests not allowed and every resource file referenced from the manifest (`SRC-FMT-06`, content packaging section); packages are read under the ZIP and XML rules of section 9. Item namespace and schema location in the guide: `http://www.imsglobal.org/xsd/imsqtiasi_v3p0`, schema `imsqti_asiv3p0p1_v1p0.xsd`. Identifier lexical constraints of QTI against the AWQS option identifier pattern were not checked and must be validated against the XSD (`UNVERIFIED`, `BLK-QB-FMT-05`).

| QTI 3 element | Canonical | Import rule | Export rule |
|---|---|---|---|
| `qti-assessment-item` (one per resource) | one item | Items only; tests and sections refused (`DIAG-QB-108`) | One item per resource; no test |
| `qti-choice-interaction` with `max-choices="1"`, one `qti-correct-response` value | `single_choice` | `qti-simple-choice` identifier becomes provenance; new option identifiers | `max-choices="1"`; the template `match_correct` |
| `qti-choice-interaction` with cardinality `multiple` | `multiple_choice` `exact` | Template `match_correct` only | `max-choices` equal to the number of options; `match_correct` |
| two `qti-simple-choice` for true and false | `true_false` only if the item declares it (no inference) | Otherwise `single_choice` | Two choices with the AWQS labels |
| `qti-text-entry-interaction` with `qti-correct-response` and, optionally, `qti-mapping` entries of full value | `short_answer` | Entries with partial values refused (`RFS-QB-004`); `case-sensitive` on an entry maps to the case setting | One accepted answer; more than one needs a mapping (P2) or is a loss (`LOSS-QB-011`) |
| `qti-extended-text-interaction` | `essay` | Refused without a rubric (`RFS-QB-001`); a rubric block is Advanced and unstructured | Interaction written; the AWQS rubric is not carried (`LOSS-QB-012`) |
| `shuffle` on the interaction, `fixed` on a choice | `shuffle_options`, `anchored` | Map | Map |
| `qti-response-processing` with the template `match_correct` | exact scoring | Accepted | Written |
| Template `map_response` or any inline response processing | scoring semantics | `DIAG-QB-109`, `RFS-QB-004` | Not written (P2) |
| `qti-prompt`, item body prose | `stem.text` | Plain text of the prompt, else of the body before the interaction; images, MathML, audio, video and `object` refused | Plain `qti-prompt` |
| `title`, `xml:lang`, metadata, `qti-catalog-info`, stylesheets, accessibility data (PNP, glossary) | `language` from `xml:lang`; the rest dropped | `LOSS-QB-007`, `LOSS-QB-010` | Language written; the rest absent (`LOSS-QB-005`, `LOSS-QB-018`) |

Nothing in this table has been validated with the 1EdTech validator, which is a member-only tool, and no round trip has been run (`NOT_RUN`). The only check is the XSD validation of the one sample item, which is a schema check and not a conformance result.

## 8. Loss report, refusal rules and export rules

### 8.1 Principle: three classes of content

No adapter silently degrades an item (standard section 1). Content is classed by what its loss does, and each class has a rule.

| Class | Content | Import | Export |
|---|---|---|---|
| M, meaning | Stem, option set, key, item type, media needed to answer | Never dropped: the record is refused (`RFS-QB-nnn`) | Never dropped: the item is refused (`DIAG-QB-130`) |
| S, scoring | Points, penalties, partial credit, accepted-answer variants, normalisation policy, rubric | Refused when the source expresses scoring that the canonical model or the profile cannot carry | Dropped only with an explicit loss acknowledgement and a loss report entry |
| A, auxiliary | Feedback, names, tags, categories, curriculum references, level, difficulty, shuffle, provenance, formatting | Dropped with a visible loss entry in the preview | Dropped only with an explicit loss acknowledgement and a loss report entry |

### 8.2 Loss catalogue `LOSS-QB-nnn`

A loss report lists, per record or item, each loss entry with its identifier, class and the field affected, never the dropped text itself. For import it is part of the preview; for export it is shown before the job runs and stored with the artefact.

| ID | Class | What is not carried | Where it arises |
|---|---|---|---|
| `LOSS-QB-001` | A | `shuffle_options` and `anchored` | Aiken export; GIFT and QTI export of anchoring |
| `LOSS-QB-002` | A | `explanation` and option `feedback` | Aiken export; template export of option feedback |
| `LOSS-QB-003` | S | Points, incorrect and unanswered points | Aiken export; any import that carries a different scale |
| `LOSS-QB-004` | S | Partial credit and negative marking | Template and Aiken export of such items |
| `LOSS-QB-005` | A | Curriculum references, level, difficulty, purposes | Aiken, GIFT, Moodle XML and QTI export |
| `LOSS-QB-006` | A | Inline emphasis and line breaks of rich text reduced to plain text | GIFT, Moodle XML, QTI and XLSX rich-text import |
| `LOSS-QB-007` | A | Names, titles, identifiers, tags, categories, comments | GIFT, Moodle XML, QTI import |
| `LOSS-QB-008` | A | Hyperlinks (the link text is kept, the target is never fetched) | Rich-text and XLSX import |
| `LOSS-QB-009` | A | Hints, combined feedback, penalty, numbering style | Moodle XML import |
| `LOSS-QB-010` | A | Accessibility data, catalogue resources, stylesheets, metadata | QTI import |
| `LOSS-QB-011` | S | Accepted-answer variants beyond one | QTI basic export of `short_answer` |
| `LOSS-QB-012` | S | Rubric | QTI export of `essay` |
| `LOSS-QB-013` | S | Case and normalisation policy of short answers | Aiken n/a; GIFT and QTI export |
| `LOSS-QB-014` | A | Option identifiers and original labels (identities change on a round trip) | Aiken, GIFT, Moodle XML export and every import |
| `LOSS-QB-015` | A | Language tag and other fields | Aiken export |
| `LOSS-QB-016` | A | `true_false` becomes a two-option single-choice item | Aiken export |
| `LOSS-QB-017` | A | Line breaks inside a stem or option joined with one space | Aiken export |
| `LOSS-QB-018` | A | Source, rights status, licence and provenance | Every export except the JSON package |

### 8.3 Refusal rules `RFS-QB-nnn`

A refusal makes a record invalid (import) or an item excluded from the job (export). It is reported with the diagnostic named.

| ID | Refused | Diagnostic |
|---|---|---|
| `RFS-QB-001` | An item type the profile does not carry: numeric, matching, ordering, cloze, calculated, drag and drop, hotspot, missing-word, and an essay without a rubric | `DIAG-QB-094`, `106`, `108`, `130` |
| `RFS-QB-002` | More than one correct answer, or no determinable key, where the type or format takes exactly one | `DIAG-QB-021`, `058`, `130` |
| `RFS-QB-003` | An image, audio, video, attached or embedded file, or remote resource that the item needs | `DIAG-QB-103`, `094`, `130` |
| `RFS-QB-004` | Scoring semantics the profile cannot carry: partial or negative weights, custom response processing, more than two decimals, a separator inside an answer | `DIAG-QB-064`, `109`, `130` |
| `RFS-QB-005` | Rich-text constructs that carry meaning (tables, MathML, sub- and superscripts, structural lists) while stems are plain text only | `DIAG-QB-094`, `130` |
| `RFS-QB-006` | An option count or label set the target cannot write (for example more than 26 options for Aiken) | `DIAG-QB-028`, `130` |
| `RFS-QB-007` | A key that refers to nothing | `DIAG-QB-023`, `057`, `083` |
| `RFS-QB-008` | Text with disallowed characters, in either direction | `DIAG-QB-005` |
| `RFS-QB-009` | Export of a stem that the Aiken reader would take for an option or answer line | `DIAG-QB-130` |
| `RFS-QB-010` | Export of an item not approved or published, or a request without the permission for the class | `DIAG-QB-132`, `133` |

### 8.4 Export rules

| Rule | Statement |
|---|---|
| `EXR-01` | Only versions in the state `approved` or `published` are exported (candidate; the selectable states are `OQ-QB-DM-04` of the #17 candidate). |
| `EXR-02` | An export is an authorised job: the requester's permission is checked at request, when the job runs and when the artefact is fetched; the artefact is stored through the storage port, never behind a public URL, and expires; it is bound to the tenant. |
| `EXR-03` | An export that carries a key (Aiken, GIFT, Moodle XML, QTI, a template with `Kunci`, the full JSON package) is the class `items_with_key` (`PERM-QB-025`). A key-free export (`items_no_key`, `PERM-QB-024`) is only the JSON no-key projection or a keyless template, and is never importable. |
| `EXR-04` | A job whose loss report has any entry needs an explicit acknowledgement that names the digest of the report shown; without it the job is refused (`DIAG-QB-131`). The report is delivered with the artefact. |
| `EXR-05` | An item with a refusal rule is listed (`DIAG-QB-130`). By default the whole export is refused; the requester may choose to skip refused items, and then the report lists them; if none remains, `DIAG-QB-135`. |
| `EXR-06` | CSV and XLSX exports neutralise formula-like text (section 9, `HOS-QB-012`, `HOS-QB-020`) and report the count (`DIAG-QB-134`). |
| `EXR-07` | An export carries no tenant identifier, person identifier, audit or approval data. A clone package carries only the opaque origin reference of `ALG-QB-011`. |
| `EXR-08` | Text artefacts are UTF-8. Aiken and JSON: no BOM, LF. CSV: CRLF per RFC 4180 and, as a candidate for spreadsheet programs, a BOM; the header is the first line and the delimiter a comma. |
| `EXR-09` | An export is deterministic for a given selection (stable order, no timestamp inside Aiken or CSV); the artefact digest is stored on the job. |
| `EXR-10` | No round-trip property is claimed until `TST-QB-FMT-300` has been run; the property is AWSS-defined and not a Moodle or QTI claim. |
| `EXR-11` | No export permission exists for participants or guardians in the #17 candidate; participant-facing views are API projections of issue #19, not files. |

What the export targets carry:

| Target | Writes | Loses | Refuses |
|---|---|---|---|
| Aiken (P0) | `single_choice`; two-option `true_false` | `LOSS-QB-001`, `002`, `003`, `005`, `014`, `015`, `016`, `017`, `018` | `RFS-QB-001`…`003`, `006`, `008`…`010` |
| Template v1 (P0 candidate, `OQ-QB-FMT-03`) | The four template types | `LOSS-QB-002` (option feedback), `004`, `013`, `018` | `RFS-QB-001`, `003`, `004`, `008`…`010` |
| JSON package (P0) | All five P0 types | none by design | `RFS-QB-008`, `010` |
| GIFT, Moodle XML (P1) | As their import subsets | `LOSS-QB-005`, `013`, `014`, `018` | per section 7.4, 7.5 |
| QTI basic (P2) | `single_choice`, `multiple_choice` exact, `true_false`, `short_answer` with one answer, `essay` without rubric | `LOSS-QB-005`, `011`, `012`, `014`, `018` | `RFS-QB-001`, `003`, `004`, `010` |

## 9. Hostile-input rules `HOS-QB-nnn` and their oracles

Each rule `HOS-QB-n` is verified by `TST-QB-FMT-(100 + n)`. All are `NOT_RUN`. The oracle is "given the hostile input, when it is uploaded or exported, then the expected outcome and nothing else": no item created, no network connection, no file written outside the job's storage, no process spawned, no stem, key or file name in any log or diagnostic. Phase P0 rules also cover the XML parts and the ZIP container inside an XLSX file.

| Rule | Statement | Oracle: expected outcome | Phase |
|---|---|---|---|
| `HOS-QB-001` | The tenant is taken from the session. | A file that names another tenant in its content changes nothing; no cross-tenant read or write | P0 |
| `HOS-QB-002` | The format is decided by the declared format and the file signature (magic bytes), never by Content-Type or extension alone (`SRC-FMT-14`). XLSX starts `PK 03 04`; a text format whose first 4 KiB hold a NUL byte or `PK 03 04` is refused; a later NUL is `HOS-QB-005`. | A text file renamed `.xlsx`, or a ZIP uploaded as Aiken: `DIAG-QB-008` | P0 |
| `HOS-QB-003` | Storage names are generated; the original file name is data, redacted from logs, never a path. | A name with `../`, a NUL or control characters: stored as data, never used as a path | P0 |
| `HOS-QB-004` | Limits of section 4.4 are enforced while streaming, not after reading everything. | An oversized upload stops early: `DIAG-QB-007` | P0 |
| `HOS-QB-005` | NUL bytes (after the first 4 KiB, see `HOS-QB-002`) and the disallowed characters are rejected, on decoded values. | A NUL, a bidirectional override, an unpaired surrogate byte sequence: `DIAG-QB-005` or `DIAG-QB-001`; a JSON string with `\u0000`: `DIAG-QB-005` | P0 |
| `HOS-QB-006` | Text is stored and rendered as text; markup, template and formula syntax are inert. | A stem `<script>`, `{{7*7}}` or `=1+1`: stored verbatim, rendered escaped, no execution | P0 |
| `HOS-QB-007` | Diagnostics, logs and events carry only whitelisted parameters. | A canary string in a stem, key and file name never appears in any diagnostic or log | P0 |
| `HOS-QB-008` | Parsing runs without network access and never fetches a URL found in a file. | A file referencing an HTTP address, an external schema or a hostname: no outbound connection | P0 |
| `HOS-QB-009` | A CSV or XLSX text field that looks like a formula is data. | A stem `=HYPERLINK("...")`: `DIAG-QB-060` info, stored verbatim | P0 |
| `HOS-QB-010` | A malformed CSV is reported, never repaired by guessing. | An unterminated quote: `DIAG-QB-066` at the line; no partial record | P0 |
| `HOS-QB-011` | The delimiter is a comma; a likely semicolon file is refused. | A semicolon-separated file: `DIAG-QB-067` at line 1 | P0 |
| `HOS-QB-012` | CSV export neutralises cells that begin with `=`, `+`, `-`, `@`, tab, CR, LF or the full-width equivalents by placing a tab first inside the quoted field; the importer trims leading white space, so this reverses on import (method `OQ-QB-FMT-02`, `SRC-FMT-12`). | An exported stem `=1+1`: the field begins with a tab; re-import yields `=1+1` | P0 |
| `HOS-QB-013` | A macro-enabled workbook is refused: the macro content type, a VBA project part, OLE or ActiveX parts. | `.xlsm` content: `DIAG-QB-069`; nothing executed | P0 |
| `HOS-QB-014` | Formulas are never executed, evaluated or trusted for their cached value. | A formula cell: `DIAG-QB-059`; no calculation engine is invoked | P0 |
| `HOS-QB-015` | External workbook links and data connections are refused. | `DIAG-QB-070` | P0 |
| `HOS-QB-016` | An encrypted or legacy binary workbook is refused. | A file with the compound-file signature: `DIAG-QB-073` | P0 |
| `HOS-QB-017` | Hidden rows, columns and sheets with data, and merged cells in the data area, are refused. | `DIAG-QB-071`, `DIAG-QB-072` | P0 |
| `HOS-QB-018` | Cell counts, string counts and string lengths are bounded, so a small file cannot expand into a large table. | A sheet declaring a huge dimension or a tiny file with millions of repeated cells: `DIAG-QB-007` | P0 |
| `HOS-QB-019` | Hyperlinks, images, comments and other sheets are ignored, never fetched. | A cell hyperlink to an address: no connection; `DIAG-QB-074` | P0 |
| `HOS-QB-020` | XLSX export writes every text value as a string cell: no formula, hyperlink or external relationship. | The exported package has no formula element and no external relationship | P0 |
| `HOS-QB-021` | Duplicate JSON property names are rejected. | `DIAG-QB-081` | P0 |
| `HOS-QB-022` | JSON nesting depth and size are bounded; numbers are exact decimals. | Deeply nested input: `DIAG-QB-007`; a points value with three decimals: `DIAG-QB-083` | P0 |
| `HOS-QB-023` | Unknown properties and unknown types are rejected, not ignored; the property name is never shown. | `DIAG-QB-082` at the parent pointer | P0 |
| `HOS-QB-024` | A no-key projection is not importable; incoming status, identifiers and source claims are overridden. | `DIAG-QB-084`; `DIAG-QB-085`, `086` | P0 |
| `HOS-QB-025` | Any DOCTYPE is rejected (OWASP: reject DOCTYPE, `SRC-FMT-13`). | An XML with a DTD or an internal entity: `DIAG-QB-090` | P0 (XLSX parts), P1 |
| `HOS-QB-026` | External entities, parameter entities, XInclude, XSLT and schema fetching are off; an unsupported hardening setting is a configuration failure and the parser does not run. | An external-entity payload reading a local file: no read, no connection, `DIAG-QB-092` | P0, P1 |
| `HOS-QB-027` | Depth, attribute count, text-node size and element count are bounded; the encoding is UTF-8. | A deeply nested or huge text node: `DIAG-QB-093`; a UTF-16 declaration: `DIAG-QB-095` | P0, P1 |
| `HOS-QB-028` | Only elements of the profile's namespaces are read; others follow the mapping tables. | An unknown namespace element: `DIAG-QB-094` | P1 |
| `HOS-QB-029` | Base64 payloads and embedded files are budgeted and, in P1, refused. | An embedded file: `RFS-QB-003`; a base64 blob over budget: `DIAG-QB-093` | P1 |
| `HOS-QB-030` | ZIP entry paths: absolute paths, `..` segments, backslashes, drive letters, NUL, control characters, over-long names, and names that collide after NFC and case folding are refused. | A traversal entry such as `../x`: `DIAG-QB-100`, nothing written | P0 |
| `HOS-QB-031` | Symbolic links, devices, encrypted entries and nested archives are refused. | `DIAG-QB-102` | P0 |
| `HOS-QB-032` | Entry count, per-entry and total uncompressed bytes and the compression ratio are enforced on the bytes actually inflated while streaming, never on declared sizes. | A small archive that inflates beyond the budget: stopped, `DIAG-QB-101` | P0 |
| `HOS-QB-033` | Structure: a central directory that disagrees with local headers, overlapping entries, and bytes before the first local header are refused. | An overlapped-entry archive: `DIAG-QB-102` | P0 |
| `HOS-QB-034` | Extraction is into memory or a virtual file system with generated names; no real path is built from an entry name. | No file appears outside the job storage | P0 |
| `HOS-QB-035` | In a package, references that are not relative to the package (`http:`, `https:`, `file:`, `ftp:`, scheme-relative, `data:` outside an allow-list) are refused; no remote asset is fetched. | A reference to a remote image: `DIAG-QB-103` | P1 |
| `HOS-QB-036` | The package has one `imsmanifest.xml` at its root, no child manifests, every referenced file exists; unreferenced files are ignored with a warning. | A missing or second manifest: `DIAG-QB-104` | P1 |
| `HOS-QB-037` | An artefact is fetched only by its authorised requester, once authorised again, before it expires, and never by a public URL. | A second user, or the requester after revocation or expiry: denied | P0 |
| `HOS-QB-038` | A key-bearing export needs the `items_with_key` permission. | A request without it: `DIAG-QB-133` | P0 |
| `HOS-QB-039` | Only approved or published versions are exported. | A draft in the selection: `DIAG-QB-132` | P0 |

An XLSX file is a ZIP, which OWASP advises against accepting in general (`SRC-FMT-14`); it is accepted only under the rules `HOS-QB-030` to `034` and the XML rules `HOS-QB-025` to `027`.

## 10. Test plan

All tests below are `NOT_RUN` except the two agreement checks of section 10.1. A test names its parent: a rule, a diagnostic or a requirement. Phases follow section 3.1. No performance, interoperability or conformance claim follows from this plan until a test has been run and its result recorded.

### 10.1 Executed agreement checks (not an implementation, not a conformance test)

Two checks were run on 2026-12-10. Both were written from the same specification text, so they show that the text is precise enough to implement for these fixtures and that the fixtures and the expectations do not contradict the rules. Neither is an independent oracle for the rules (that is the Moodle differential, section 10.6), and neither says anything about XLSX, CSV, JSON, idempotency or any product.

1. **First author's script.** A throwaway Python parser written by the author of the rules and the expectations (kept outside the repository; SHA-256 `6f2199dd2ea86ce9fdd45b133b54c1da41141c0cec0a0ca78436cd980f725f0b`) parsed the 22 fixtures that then existed in both modes and compared the results with the tables and the JSON drafts of [EXPECTED.md](fixtures/aiken/EXPECTED.md): 51 checks (44 diagnostic-and-valid-record comparisons, 7 normalized-draft comparisons), 0 mismatches. A negative control (one expected line number changed in a scratch copy) gave 2 mismatches. The first run reported 2 mismatches, because the file-scan diagnostic `DIAG-QB-005` on line 7 of `bidi-control.aiken` had not invalidated the record that contains it; that exposed an unwritten rule, now in section 4.2. The script is not in the repository, so this result cannot be reproduced from the repository.
2. **Second author's independent re-implementation.** In the independent review a different author wrote a separate minimal strict-Aiken reader from the grammar, the line classification, the state machine and the rules of sections 4.1 to 5.4 (without reading the first script), and ran it as `python3 -I <script> docs/slices/awqs/fixtures/aiken`. It parses every fixture in both modes, compares codes, locations, severities and valid-record sets with the table of EXPECTED.md, compares the SHA-256 of every fixture with the digest table, and compares the normalized drafts. Result on the 22 original fixtures: 22 digests and 44 comparisons, 66 checks, 0 mismatches, and 7 draft comparisons, 0 mismatches. That reader exposed gaps that this version fixes: the cascade after a malformed option (`DIAG-QB-029`), the cascade after a continuation line (now a documented limitation, section 5.3), and the ambiguous byte offset of a truncated sequence (section 4.1). After those fixes and the four added fixtures it was run again over the 26 fixtures: 26 digests and 52 comparisons, 78 checks, 0 mismatches, and the 7 draft comparisons, 0 mismatches. The second reader is also outside the repository (no parser is committed: this is a specification repository).

The sample files of other formats were checked only as stated in section 3.2 (the QTI item against the XSD, the Moodle XML for well-formedness).

### 10.2 Golden tests, P0 (fixtures stored)

| ID | Given / When / Then | Parent | Status |
|---|---|---|---|
| `TST-QB-FMT-001` | Given `valid-dot` and `valid-paren`, when imported in either mode, then no diagnostic and the normalized drafts of EXPECTED.md, with line mapping | `AIKR-01`…`12`, `REQ-QB-DSC-015` | `NOT_RUN` |
| `TST-QB-FMT-002` | Given `crlf-bom`, then `DIAG-QB-002` at byte 0, `DIAG-QB-003` at line 1, the draft equals that of the same text with LF and no BOM, and the payload digest (over the original bytes) differs | `DIAG-QB-002`, `003`, section 4.1 | `NOT_RUN` |
| `TST-QB-FMT-003` | Given `no-final-newline` and `two-options`, then no diagnostic; two options are accepted and the type stays `single_choice` | `AIKR-02`, section 7.1 | `NOT_RUN` |
| `TST-QB-FMT-004` | Given `missing-blank-separator`, then strict gives `DIAG-QB-034` error at line 5 with record 1 valid, compatibility gives a warning with both records valid | `AIKR-10`, section 5.4 | `NOT_RUN` |
| `TST-QB-FMT-005` | Given `uxt-qb-002`, then `DIAG-QB-020` at lines 8 to 12, `DIAG-QB-025` at line 17, `DIAG-QB-022` at line 24, and the preview "2 valid, 3 with problems" | `TST-QB-DSC-015`, `REQ-QB-DSC-015` | `NOT_RUN` |
| `TST-QB-FMT-006` | Given `lowercase-key`, `key-beyond-options`, `missing-answer`, `multiple-answer` and `answer-missing-space`, then the codes and locations of EXPECTED.md; unknown or multiple keys never import | `AIKR-07`…`09`, `DIAG-QB-020`…`024` | `NOT_RUN` |
| `TST-QB-FMT-007` | Given `duplicate-label`, `twenty-seven-options`, `one-option` and `duplicate-option-text`, then the codes and locations of EXPECTED.md; the NFC and NFD options are equal after `N` and the original text is kept in staging | `AIKR-02`…`06`, `DIAG-QB-025`…`028`, `035` | `NOT_RUN` |
| `TST-QB-FMT-008` | Given `multiline-stem`, `stem-looks-like-option` and `trailing-stem-only`, then one diagnostic each, no cascade, the neighbouring record valid | `AIKR-01`, `11`, `12` | `NOT_RUN` |
| `TST-QB-FMT-009` | Given `invalid-utf8`, then `DIAG-QB-001` at byte 118, no line number, no record parsed | `REQ-QB-DSC-047`, `TST-QB-DSC-047` | `NOT_RUN` |
| `TST-QB-FMT-010` | Given `lone-cr` and `bidi-control`, then `DIAG-QB-004` error at line 1 (strict) or warning (compatibility), and `DIAG-QB-005` at line 7 invalidating its record | `DIAG-QB-004`, `005` | `NOT_RUN` |
| `TST-QB-FMT-017` | Given a parser failure that reports no position, then the location kind is `unknown`, the screen says "lokasi tidak diketahui" and no line is shown | `REQ-QB-DSC-047`, section 4.2 | `NOT_RUN` |
| `TST-QB-FMT-035` | Given `option-no-space`, then only `DIAG-QB-029` at line 7 (no label-sequence diagnostic for the next option) and the neighbouring record valid | `AIKR-05`, section 5.3 | `NOT_RUN` |
| `TST-QB-FMT-036` | Given `label-gap`, then only `DIAG-QB-026` at line 9 | `AIKR-03` | `NOT_RUN` |
| `TST-QB-FMT-037` | Given `orphan-answer`, then `DIAG-QB-033` at line 6, the orphan block counted as record 2, and records 1 and 3 valid | `AIKR-11` | `NOT_RUN` |
| `TST-QB-FMT-038` | Given `truncated-utf8`, then `DIAG-QB-001` at byte 93 (the lead byte of the cut-off sequence, not byte 95) and no line number | section 4.1 | `NOT_RUN` |

### 10.3 Pipeline and idempotency tests, P0

| ID | Given / When / Then | Parent | Status |
|---|---|---|---|
| `TST-QB-FMT-011` | Given `valid-dot` staged, when committed, then only draft versions exist, source `imported`, rights `review_pending`, nothing published | `REQ-QB-DSC-016`, `TST-QB-DSC-016` | `NOT_RUN` |
| `TST-QB-FMT-012` | Given `uxt-qb-002`, when commit has no mode then `DIAG-QB-124`; mode `all` gives `DIAG-QB-125` naming records 2, 3 and 4 and creates nothing; mode `valid_only` creates 2 drafts and leaves 3 staged | `TST-QB-DSC-017`, section 4.3 | `NOT_RUN` |
| `TST-QB-FMT-013` | Given a staged file, when committed twice with the same key, digest and mode, then one set of drafts and the second answer is the stored result (`DIAG-QB-122`) | `REQ-QB-DSC-048`, `TST-QB-DSC-048`, section 4.5 | `NOT_RUN` |
| `TST-QB-FMT-014` | Given a committed job, when the same key arrives with another mode or digest then `DIAG-QB-121` and no write; when another key arrives for the same job and mode, the stored result | section 4.5 cases 3 and 4 | `NOT_RUN` |
| `TST-QB-FMT-015` | Given the same bytes uploaded twice in one tenant, then the earlier job is returned (`DIAG-QB-123`); after cancel or expiry a new job | section 4.5 case 9 | `NOT_RUN` |
| `TST-QB-FMT-016` | Given two simultaneous commits with one key, then one set of drafts and one stored result | section 4.5 case 10 | `NOT_RUN` |
| `TST-QB-FMT-018` | Given a re-saved file with other bytes and the same content, then duplicate candidates (`DIAG-QB-120`), new independent items, nothing overwritten | section 4.3, fingerprint | `NOT_RUN` |
| `TST-QB-FMT-019` | Given a canary string in a stem, a key and a file name, when diagnostics, logs and events are searched, then it appears in none | `HOS-QB-007`, section 4.2 | `NOT_RUN` |

### 10.4 Template and JSON golden tests, P0 (files generated at test time from the tables of section 7)

| ID | Given / When / Then | Parent | Status |
|---|---|---|---|
| `TST-QB-FMT-020` | Given the valid example of section 7.2 written as XLSX and as CSV, then both import to the same four drafts (types, options, keys, points) | section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-021` | Given the seeded sample of `UXT-QB-003`, then `DIAG-QB-054` at `Soal!G4`, `DIAG-QB-057` at `Soal!G5`, `DIAG-QB-060` at `Soal!B6` | `UXT-QB-003`, section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-022` | Given CSV with commas, quotes and line breaks inside quoted fields and no final line break, then fields are read exactly; a semicolon-delimited file gives `DIAG-QB-067` | `SRC-FMT-09`, `HOS-QB-011` | `NOT_RUN` |
| `TST-QB-FMT-023` | Given a CSV with a BOM and CRLF, an unknown column, a missing required column and a repeated header, then `DIAG-QB-002`, `051`, `050`, `052` | section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-024` | Given `benar_salah` with options, `pilihan_ganda` with key `A\|A`, `isian_singkat` with a pipe inside an answer, and `isian_singkat` with answers `A\|a`, then `DIAG-QB-063`, `058`, `064`, `062` | section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-025` | Given XLSX numeric, date-formatted, rich-text, hidden and merged cells, then `DIAG-QB-061` (stored value used), refusal of the date cell, joined text with `DIAG-QB-074`, `DIAG-QB-071`, `DIAG-QB-072` | section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-026` | Given a `Meta` sheet with version 2, then `DIAG-QB-053`; given no `Meta` sheet and exact version 1 headers, accepted | section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-027` | Given points `1.005` and `0`, then `DIAG-QB-055` for each | `SEM-04`, `SEM-07` of the #17 candidate | `NOT_RUN` |
| `TST-QB-FMT-028` | Given two rows equal after normalisation, then `DIAG-QB-120` on the second | section 4.3 | `NOT_RUN` |
| `TST-QB-FMT-029` | Given a blank-template download, then the header equals version 1 exactly and no item data is present | section 7.2 | `NOT_RUN` |
| `TST-QB-FMT-030` | Given the eight valid fixtures of the #17 schema directory in a package, then eight drafts with new identifiers and remapped `correct_option_ids` | section 7.3, `ALG-QB-001` | `NOT_RUN` |
| `TST-QB-FMT-031` | Given the 23 invalid fixtures of the #17 schema directory (14 `schema-*`, 9 `semantic-*`) in a package, then `DIAG-QB-082` or `DIAG-QB-083`, with the line of the offending value when the parser reports one and the location kind `unknown` when it does not (section 4.2) | section 7.3 | `NOT_RUN` |
| `TST-QB-FMT-032` | Given duplicate property names, a BOM and a syntax error, then `DIAG-QB-081`, `002` and `080` at the line | `HOS-QB-021` | `NOT_RUN` |
| `TST-QB-FMT-033` | Given `status` approved in the file and a no-key document, then `DIAG-QB-085` with a draft created, and `DIAG-QB-084` | `HOS-QB-024` | `NOT_RUN` |
| `TST-QB-FMT-034` | Given more items than the limit, then `DIAG-QB-007` and nothing staged beyond the limit | section 4.4 | `NOT_RUN` |
| `TST-QB-FMT-039` | Given the four files of [fixtures/csv](fixtures/csv/EXPECTED.md), then the results and drafts of its EXPECTED.md | section 7.2, `HOS-QB-011` | `NOT_RUN` |

### 10.5 Hostile-file oracles

`TST-QB-FMT-101`…`139` are the oracles of `HOS-QB-001`…`039` in section 9 (`TST-QB-FMT-(100 + n)` verifies `HOS-QB-n`). The P0 set is 101 to 127, 130 to 134 and 137 to 139. Corpus files are synthetic, built at test time, and never contain real content. All `NOT_RUN`.

### 10.6 Differential tests against a pinned Moodle, both directions

The comparison target is Moodle `MOODLE_501_STABLE`, recorded as a commit SHA at every run because the branch moves (head `02de104948d8` on 2026-12-04, observed 2026-12-10). Moodle's own Aiken fixtures and tests (`SRC-FMT-15`) are independently authored and are fetched at test time, never copied into this repository (GPL v3 or later). All `NOT_RUN`; they need a Moodle instance (`BLK-QB-FMT-04`).

| ID | Given / When / Then | Parent | Phase | Status |
|---|---|---|---|---|
| `TST-QB-FMT-200` | Direction A: every AWSS-valid Aiken fixture imported into Moodle gives the same stem, the same option texts in order and the same key position | section 5.6 | P0 | `NOT_RUN` |
| `TST-QB-FMT-201` | Direction A: every malformed fixture is imported into Moodle and the outcome recorded; a difference from AWSS must be an entry of `DIV-QB-01`…`23`, else the test fails as a new divergence | `DIV-QB-nn` | P0 | `NOT_RUN` |
| `TST-QB-FMT-202` | Direction B: Moodle's Aiken export of single-choice questions imports into AWSS in compatibility mode with the same stem, options and key (after plain-text conversion) | `DIV-QB-16` | P0 | `NOT_RUN` |
| `TST-QB-FMT-203` | Direction B: the same files in strict mode give `DIAG-QB-034` from the second item and nothing else | `DIV-QB-16`, `AIKR-10` | P0 | `NOT_RUN` |
| `TST-QB-FMT-204` | Moodle's own `aiken_errors.txt` and `questions.aiken.txt` run through AWSS: each item valid in AWSS equals Moodle's import, and each difference maps to a `DIV-QB` entry | `DIV-QB-nn` | P0 | `NOT_RUN` |
| `TST-QB-FMT-205` | GIFT, both directions, for the supported subset of section 7.4 | section 7.4 | P1 | `NOT_RUN` |
| `TST-QB-FMT-206` | Moodle XML, both directions, for the supported subset of section 7.5 | section 7.5 | P1 | `NOT_RUN` |
| `TST-QB-FMT-207` | Types that Moodle imports but AWSS refuses are listed with `RFS-QB-001` and are not reported as failures | `RFS-QB-001` | P1 | `NOT_RUN` |
| `TST-QB-FMT-208` | QTI: validation with the 1EdTech online validator (member tool) and the guide's examples; Moodle is not a QTI comparison target | section 7.6 | P2 | `BLOCKED` (`BLK-QB-FMT-05`) |
| `TST-QB-FMT-209` | Every run records the Moodle commit SHA and the PHP version; a moved branch invalidates the comparison until it is rerun | section 10.6 | P0 | `NOT_RUN` |

### 10.7 Property and fuzz plan, P0

Tools are not chosen. The corpus is the synthetic fixtures; seeds and failing inputs are recorded; the duration of a fuzz run is `(set by owner; not yet set)`.

| ID | Property | Status |
|---|---|---|
| `TST-QB-FMT-300` | AWSS round trip: for generated canonical `single_choice` items with 2 to 26 single-line options that do not look like option or answer lines, the strict import of the AWSS export equals the item apart from identifiers. No claim before it runs | `NOT_RUN` |
| `TST-QB-FMT-301` | BOM and CRLF variants of a valid file give identical drafts and identical diagnostics except `DIAG-QB-002` and `003` | `NOT_RUN` |
| `TST-QB-FMT-302` | Every reported line is within the file's line count, every byte offset is below the file length, ranges are ordered, and an encoding failure never carries a line | `NOT_RUN` |
| `TST-QB-FMT-303` | Random Unicode content never appears in any diagnostic parameter, log or event | `NOT_RUN` |
| `TST-QB-FMT-304` | Whatever strict accepts, compatibility accepts with the same drafts; compatibility differs only in `DIAG-QB-004`, `024` and `034` severities | `NOT_RUN` |
| `TST-QB-FMT-305` | A defect in one record does not change the validity or draft of another, except through the separator rule; appending a record changes nothing before it | `NOT_RUN` |
| `TST-QB-FMT-306` | Totality: arbitrary bytes end within the time budget with diagnostics only and no crash | `NOT_RUN` |
| `TST-QB-FMT-307` | Byte-level mutation of fixtures: the reported offset equals the start of the first ill-formed sequence as a reference UTF-8 decoder reports it (the lead byte of a truncated sequence) | `NOT_RUN` |
| `TST-QB-FMT-308` | A grammar-based generator produces files accepted by strict import and, in direction A, by Moodle with the same content | `NOT_RUN` |
| `TST-QB-FMT-309` | Mutated ZIP and XLSX corpus (truncation, overlap, huge declared sizes, odd names, deep XML): no crash, budgets hold, nothing written outside job storage | `NOT_RUN` |
| `TST-QB-FMT-310` | Mutated CSV (quotes, separators, line breaks): `DIAG-QB-065`, `066` or `067`, never a silently wrong record | `NOT_RUN` |

### 10.8 Mapping tests for P1 and P2 (fixtures `DEFERRED`)

| ID | Given / When / Then | Phase | Status |
|---|---|---|---|
| `TST-QB-FMT-400` | Each supported GIFT construct of section 7.4 maps as stated | P1 | `NOT_RUN` |
| `TST-QB-FMT-401` | GIFT numeric, matching, essay and missing-word give `DIAG-QB-106` with the line | P1 | `NOT_RUN` |
| `TST-QB-FMT-402` | GIFT escapes decode as in the Moodle source, and an invalid escape gives `DIAG-QB-107` | P1 | `NOT_RUN` |
| `TST-QB-FMT-403` | Each supported Moodle XML element of section 7.5 maps as stated | P1 | `NOT_RUN` |
| `TST-QB-FMT-404` | Moodle XML with an embedded file, an essay or a numerical question is refused with `RFS-QB-003` or `RFS-QB-001` | P1 | `NOT_RUN` |
| `TST-QB-FMT-405` | QTI single choice, multiple choice, text entry and extended text map as in section 7.6 | P1 | `NOT_RUN` |
| `TST-QB-FMT-406` | QTI custom response processing gives `DIAG-QB-109`; a test or section gives `DIAG-QB-108` | P1 | `NOT_RUN` |
| `TST-QB-FMT-407` | Each export target's loss report equals the table of section 8.4 | P2 | `NOT_RUN` |
| `TST-QB-FMT-408` | Rich text: inline emphasis is reduced with `DIAG-QB-111`; a table or MathML is refused | P1 | `NOT_RUN` |
| `TST-QB-FMT-409` | A QTI package round trip is run only after `BLK-QB-FMT-05` is resolved, and its result is recorded as measured, never as certification | P2 | `NOT_RUN` |
| `TST-QB-FMT-410` | Given [fixtures/gift/sample-subset.gift](fixtures/gift/EXPECTED.md), then the mapping and refusals of its EXPECTED.md | P1 | `NOT_RUN` |
| `TST-QB-FMT-411` | Given [fixtures/moodle-xml/sample-subset.xml](fixtures/moodle-xml/EXPECTED.md), then the mapping and refusals of its EXPECTED.md | P1 | `NOT_RUN` |
| `TST-QB-FMT-412` | Given [fixtures/qti3/sample-item.xml](fixtures/qti3/EXPECTED.md), then the mapping of its EXPECTED.md; the XSD validation already done is recorded there and is not a conformance result | P1 | `NOT_RUN` (XSD check done once) |

## 11. Open questions and blockers

### 11.1 Open questions (options, recommended first)

Decisions belong to the named role. None is decided by this document.

| ID | Decision | Options | Owner role |
|---|---|---|---|
| `OQ-QB-FMT-01` | Default Aiken mode | (a) strict by default, compatibility selectable per upload; (b) compatibility by default; (c) strict only, so Moodle's own export is not importable | Curriculum deputy with the UX owner |
| `OQ-QB-FMT-02` | CSV formula neutralisation on export | (a) a tab inside the quoted field, trimmed on import; (b) refuse CSV export of such cells and offer XLSX; (c) a leading apostrophe, which `SRC-FMT-12` reports as unreliable after an Excel re-save | Security reviewer |
| `OQ-QB-FMT-03` | XLSX/CSV export in P0 | (a) P0 import and a blank-template download, item export in P1 (item export is key-bearing and approver-only in the #17 candidate); (b) item export in P0; (c) XLSX only | Curriculum deputy |
| `OQ-QB-FMT-04` | Payload digest basis | (a) SHA-256 of the original bytes; (b) SHA-256 of the normalised content; (c) both, the bytes for idempotency and the content for duplicates | Data-model author with AWBMS maintainers |
| `OQ-QB-FMT-05` | Aiken export label style | (a) `A) ` as Moodle's export; (b) `A. ` | Curriculum deputy |
| `OQ-QB-FMT-06` | Duplicate candidates at commit | (a) warn and include, per-row exclusion deferred; (b) per-row exclusion in P0 (needs a change to the #17 commit request); (c) block | UX owner |
| `OQ-QB-FMT-07` | Hidden XLSX rows with data | (a) refuse; (b) import with a warning; (c) ignore silently (rejected: unseen content) | Security reviewer |
| `OQ-QB-FMT-08` | QTI target version | (a) 3.0.1; (b) 3.0.0; (c) both behind a profile flag | Interoperability reviewer |
| `OQ-QB-FMT-09` | Essay import without a rubric | (a) refuse; (b) create a draft with an empty rubric (violates the #17 schema) | Curriculum deputy |
| `OQ-QB-FMT-10` | Rich text in P1 | (a) plain text only, refuse constructs with meaning; (b) a sanitised rich format (needs a #17 change and a media decision) | Curriculum deputy with AWBMS maintainers |
| `OQ-QB-FMT-11` | One commit per job | (a) add the rule to `ALG-QB-010`; (b) keep keyed lookup only, then a second key could re-create drafts from one job | Data-model author |

### 11.2 Blocker register

| ID | Blocker | Evidence | Owner role | What unblocks it | Affects |
|---|---|---|---|---|---|
| `BLK-QB-FMT-01` | The #17 design is merged (v0.2.0) but its schema is a candidate and may change; section 7 maps to it | Header of this document; section 7 re-verified against #17 v0.2.0 on 2026-12-10 | Orchestrator with the data-model author | Answers to the deltas of `BLK-QB-FMT-07`; re-verification if #17 changes | #18, #19 |
| `BLK-QB-FMT-02` | No limit is set (size, rows, items, time, ZIP budgets, staging purge) | Section 4.4 | AWBMS maintainers with the security reviewer | Owner values, measured on a baseline | #18, #19 |
| `BLK-QB-FMT-03` | The import screen and the Indonesian diagnostic wording have not been tested with a teacher or a language reviewer; `UXT-QB-002` and `UXT-QB-003` are `NOT_RUN` | PRD `BLK-QB-003`; section 6 | UX owner | Sessions held and evidence recorded | #16, #18 |
| `BLK-QB-FMT-04` | Moodle differential tests need a pinned Moodle instance; the Moodle documentation host is not machine-reachable (R1 to R3 unverified here), and the GIFT documentation pin (5.2) differs from the source pin (5.1) | `SRC-FMT-05` | Orchestrator, test lead | An instance at a recorded SHA; docs read manually | #18 |
| `BLK-QB-FMT-05` | QTI profile (3.0.0 or 3.0.1), identifier constraints and a validator are not settled; the 1EdTech validator is member-only | `SRC-FMT-07`, section 7.6 | Repository owner with the interoperability reviewer | Decision `OQ-QB-FMT-08`; validator access | #18 P1/P2 |
| `BLK-QB-FMT-06` | Sanitised rich text and a media pipeline are undecided, so P1 refuses images and constructs with meaning | #17 candidate: stem is `plain` only | Curriculum deputy with AWBMS maintainers | Decision `OQ-QB-FMT-10`; the storage port admitted | #18 P1 |
| `BLK-QB-FMT-07` | Eight deltas are asked of the merged #17 design: columns, a location kind, commit rules, formats and a projection schema | Sections 4.2, 4.5, 6, 8.4 and the list in section 11.3 | Data-model author | #17 revised or the deltas answered | #17, #18 |
| `BLK-QB-FMT-08` | Default points, penalties, partial credit and short-answer case policy for imports are not set | `BLK-QB-DM-06` of the #17 candidate; section 7.1 | Curriculum deputy with a psychometric reviewer | Owner policy | #17, #18, #20 |
| `BLK-QB-FMT-09` | RESOLVED. The fixtures contain CRLF, a BOM, a lone CR and invalid bytes that a text-normalising checkout would alter | `.gitattributes` marks the `*.aiken` and `*.csv` files `-text`; digests in the EXPECTED files are the second guard | Orchestrator | Done in this change; keep the attribute | #18 |
| `BLK-QB-FMT-10` | SpreadsheetML element names and content types are from general knowledge and were not read in ECMA-376 Part 1; the ISO page was not reachable | `SRC-FMT-11` | Interoperability reviewer | Part 1 read, section 7.2 and 9 checked | #18 |
| `BLK-QB-FMT-11` | No independent security review of the hostile-input rules and the disallowed-character list has taken place | Section 9 | Security reviewer | Review recorded, `OQ-QB-FMT-02` and `07` decided | #18 |
| `BLK-QB-FMT-12` | AWBMS has not admitted B06/C03 (DEC-006: candidate, pending); the import worker, storage port and job runner are not defined | [DECISIONS.md](../../DECISIONS.md), PRD `BLK-QB-001` | AWBMS maintainers via issue #2 | Admission and workload profile | #2, #18, #19 |

### 11.3 Deltas asked of the #17 design (`BLK-QB-FMT-07`)

Each item names what #17 v0.2.0 says and what this document needs. None is applied here; the data-model author decides.

1. `import_jobs` has no column for the parse mode (strict or compatibility) or for the import dialog parameters (language, curriculum profile, default points, case setting, template version), so a preview or a retry cannot be reproduced from the job.
2. `import_jobs.idempotency_key` is "unique per tenant when set", while the platform key is (tenant, scope, actor, key) (section 4.5). Align the constraint, or say that the job key is tenant-wide.
3. `ALG-QB-010` step 4 returns "the earlier staged job" for a repeated digest. Section 4.5 case 9 also returns a committed job and allows a new job after a cancelled, expired or failed one, and adds one commit per job (cases 4 and `DIAG-QB-128`).
4. `import_rows.row_state` has `duplicate_candidate` as an alternative to `valid`, while section 4.3 treats a duplicate as a warning on a row that stays committable. State whether a duplicate candidate is committed by `valid_only`.
5. `import_rows.source_location` is "line N", "byte N", a cell address or "unknown". Record ranges (`N-M`) and cell ranges are needed (section 4.2).
6. `export_jobs.format` is free text and nothing holds the loss-report digest and its acknowledgement, the skip-refused choice or the neutralised-cell count (section 8.4), and `DIAG-QB-130`…`135` have no table.
7. The five deltas first listed: a `params` column on `import_diagnostics` (message parameters), a location kind `file`, one commit per job, import format values for P1 (`gift`, `moodle_xml`, `qti`), and a schema for the no-key JSON projection.
8. #17 defers the maximum length of stems, options and answers to this issue; section 4.4 gives only line and cell limits, so a per-field limit row is `(set by owner; not yet set)` and still to be added.

## 12. Acceptance criteria of issue #18

| Clause | Status | Evidence |
|---|---|---|
| Given a valid fixture, expected normalized draft and line mapping are documented; malformed encoding reports a determinable location (byte or line) and never invents a line number | Satisfied as a candidate specification; runtime `NOT_RUN` | [EXPECTED.md](fixtures/aiken/EXPECTED.md): drafts with line mapping; `DIAG-QB-001` at byte 118 and byte 93; rules 4.1 and 4.2; `TST-QB-FMT-001`, `002`, `009`, `017`, `038`, `302`; agreement checks of section 10.1 (agreement of files and expectations only) |
| Given an unknown or multiple key, a duplicate label or option, or a retry, the expected reject, diagnostic or idempotent outcome is defined | Satisfied as a candidate specification; runtime `NOT_RUN` | `DIAG-QB-020`…`026`, `035` with fixtures; commit cases 1 to 11 in section 4.5; `TST-QB-FMT-006`, `007`, `011`…`016`, `035`, `036` |
| Given a target format that cannot represent the content, then an expected refusal or an explicit loss report; hostile XML, ZIP, CSV and XLSX oracles are defined | Satisfied as a candidate specification; runtime `NOT_RUN` | Section 8 (`LOSS-QB-001`…`018`, `RFS-QB-001`…`010`, `EXR-01`…`11`); section 9 (`HOS-QB-001`…`039`, `TST-QB-FMT-101`…`139`); no oracle has been executed; refusals shown on the GIFT and Moodle XML samples |
| A matrix of target version and profile, sample files and mapping for each phase is available; no round-trip or QTI certification is claimed without test evidence | Satisfied as candidate samples; QTI item validated against the XSD only | Matrix section 3; samples for every phase in section 3.2 (the XLSX file is generated at test time); mappings section 7; QTI item checked with `xmllint` against the 3.0.1 XSD, not the 1EdTech validator; no round-trip, conformance or certification claim |
| Definition of done: format profile, mapping, template, fixtures and test plan; P0 separated from P1/P2 at hand-off | Satisfied as a candidate specification | Sections 3.1, 3.2, 7, 10; fixtures directories |
| Definition of done: traceable PR, independent review, no self-approval, no claim without evidence, synthetic data only | Independent agent review recorded in PR #37; merged | Independent review of v0.1.0 done and its findings F18-01…F18-20 applied in v0.2.0; independent agent review recorded in PR #37; merged (issue #18 closed); all test statuses `NOT_RUN` except the checks of section 10.1 and the two file checks of section 3.2; all content synthetic |

## 13. What this document does not claim

It does not claim that any adapter, parser, job, screen or API exists, or that any test other than the agreement checks of section 10.1 and the two file checks of section 3.2 has been run. The agreement checks compare two throwaway parsers, each written from this text, with expectations written by the first author; they are neither an implementation nor an independent oracle, and neither parser is in the repository. It does not claim that Moodle behaves as read from the source: the Moodle comparison is from reading code, not from running it, and the Moodle documentation pages were not re-read. It does not claim lossless or tested round trip, interoperability with any product, QTI conformance, 1EdTech certification, or compliance with RFC 4180, RFC 8259, ECMA-376 or any other standard beyond what the sections state; the XSD validation of one QTI sample item is a schema check only. It does not claim that the limits, the disallowed-character list, the neutralisation method or the Indonesian message wording are right: limits are unset, the rest await a security review and teacher and language review. It does not decide any scoring policy, retention, licence or placement; those are open questions and blockers with owner roles. It does not freeze the #17 design or any identifier, schema or contract, and it does not authorise implementation: the AWBMS Gate 9 for the platform and for the question-bank slice are not passed, and AWBMS admission is pending. No real learner, guardian, staff, exam or licence data, and no real exam content, appears in this document or its fixtures.

## Changelog

- v0.2.1 (2026-12-10): consistency sweep 2026-12-10: the definition-of-done row of the acceptance table records the independent agent review in PR #37 and the merge instead of `PENDING`; no other change.

- v0.2.0 (2026-12-10): independent review fixes F18-01…F18-20 and phase samples. Baseline moved to `c4ae896` with #17 merged and section 7 re-verified (eight deltas in section 11.3); GIFT multiple-answer row corrected against the Moodle source; `DIV-QB-17`…`23` added; P0 and P1/P2 identifier ranges corrected; Aiken `true_false` export defined; template example and `DIAG-QB-062` aligned with `SEM-08`; messages no longer echo file headers or unknown property names; `DIAG-QB-029` adds the option, `DIAG-QB-036` and `DIAG-QB-128` added, continuation-line limitation documented; byte-offset definition and decoded-value scan added; four Aiken fixtures added (26); sample files for CSV, GIFT, Moodle XML and QTI 3 with expected notes (section 3.2); section 10.1 rewritten as two agreement checks; `TST-QB-FMT-035`…`039`, `410`…`412` added; acceptance table updated; opinion paragraph on closing removed (Changeset QB-04).
- v0.1.0 (2026-12-10): initial candidate for issue #18 (Changeset QB-04): profile and phase matrix `FMT-*`; strict Aiken grammar, compatibility mode and Moodle comparison `AIKR-01`…`12`, `DIV-QB-01`…`16`; shared pipeline, atomic and partial commit and idempotency; diagnostic catalogue `DIAG-QB-001`…`135`; mappings for Aiken, XLSX/CSV template v1, JSON, GIFT, Moodle XML and QTI 3; `LOSS-QB-001`…`018`, `RFS-QB-001`…`010`, `EXR-01`…`11`; hostile-input rules `HOS-QB-001`…`039`; test plan `TST-QB-FMT-001`…`019`, `020`…`034`, `101`…`139`, `200`…`209`, `300`…`310`, `400`…`409`; open questions `OQ-QB-FMT-01`…`11`; blockers `BLK-QB-FMT-01`…`12`; sources `SRC-FMT-01`…`15`; 22 Aiken fixtures with expected results; executed self-check recorded in section 10.1.
