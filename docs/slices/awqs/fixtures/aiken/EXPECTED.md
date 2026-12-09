# Aiken golden fixtures: expected results

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #18 | Lifecycle step(s): 7
Document Changeset: QB-04
Evidence baseline: AWSS `main` at `c4ae896` (issue #17 merged); the strict Aiken grammar and the diagnostic catalogue `DIAG-QB-nnn` of [AWQS-FORMAT-ADAPTERS.md](../../AWQS-FORMAT-ADAPTERS.md) v0.2.0; read 2026-12-10.

## Purpose, scope and non-goals

This file lists, for each fixture in this directory, the result that the strict Aiken profile (`FMT-AIKEN-S1`) and its compatibility mode (`FMT-AIKEN-C1`) are specified to give: which records are valid, which diagnostics are raised and where, and, for valid fixtures, the normalized draft. It is the oracle for the golden tests `TST-QB-FMT-001`…`010`, `017` and `035`…`038` of the adapter specification. All content is synthetic and fictional; no real item, learner or exam content is used.

This is a specification of expected results. It is not an implementation and not a conformance test. The only executions recorded are the agreement checks of section 10.1 of the adapter specification (the author's throwaway script and a second author's independent re-implementation), which confirm that this file and the fixtures agree with each other.

## How to read the tables

- Line numbers are 1-based and count lines of the decoded text. A UTF-8 byte order mark does not change them and a CRLF terminator counts as one line end. A byte offset is zero-based from the first byte of the original file, including a byte order mark.
- A diagnostic is written `DIAG-QB-nnn@location:severity`. A location is a line `N`, a line range `N-M` (first and last line of the record), or `byte N`.
- Diagnostics are listed in ascending location order; byte-offset locations come first.
- "Valid records" lists record ordinals. A record is every stem-started block and every unparseable block, counted from 1 in file order. A record with at least one `error` diagnostic located inside its line range, or attributed to it, is invalid. `info` and `warning` diagnostics never invalidate a record.
- The fixtures `lowercase-key`, `key-beyond-options`, `missing-answer`, `multiple-answer`, `duplicate-label`, `twenty-seven-options`, `multiline-stem`, `stem-looks-like-option`, `duplicate-option-text`, `one-option`, `trailing-stem-only`, `answer-missing-space`, `bidi-control`, `option-no-space`, `label-gap`, `orphan-answer` and `truncated-utf8` begin with the same valid record, the "prefix item" (lines 1 to 4, blank line 5), so that the isolation of one defective record from its neighbours is visible. The defective record starts on line 6.
- Line endings and invalid bytes matter: `crlf-bom.aiken` has a byte order mark and CRLF line ends, `lone-cr.aiken` ends every line with a lone CR, and `invalid-utf8.aiken` and `truncated-utf8.aiken` contain bytes that are not valid UTF-8. The repository keeps these files byte for byte: `.gitattributes` marks them `-text` (blocker `BLK-QB-FMT-09`, resolved) and the digests below are the second guard.

## Expected results

| Fixture | Mode | Valid records | Diagnostics |
|---|---|---|---|
| `valid-dot.aiken` | both | 1,2 | none |
| `valid-paren.aiken` | both | 1,2 | none |
| `crlf-bom.aiken` | both | 1,2 | `DIAG-QB-002@byte 0:info`; `DIAG-QB-003@1:info` |
| `no-final-newline.aiken` | both | 1 | none |
| `two-options.aiken` | both | 1 | none |
| `missing-blank-separator.aiken` | strict | 1 | `DIAG-QB-034@5:error` |
| `missing-blank-separator.aiken` | compat | 1,2 | `DIAG-QB-034@5:warning` |
| `uxt-qb-002.aiken` | both | 1,5 | `DIAG-QB-020@8-12:error`; `DIAG-QB-025@17:error`; `DIAG-QB-022@24:error` |
| `lowercase-key.aiken` | both | 1 | `DIAG-QB-022@9:error` |
| `key-beyond-options.aiken` | both | 1 | `DIAG-QB-023@11:error` |
| `missing-answer.aiken` | both | 1,3 | `DIAG-QB-020@6-9:error` |
| `multiple-answer.aiken` | both | 1 | `DIAG-QB-021@11:error` |
| `duplicate-label.aiken` | both | 1 | `DIAG-QB-025@9:error` |
| `twenty-seven-options.aiken` | both | 1 | `DIAG-QB-028@33:error` |
| `multiline-stem.aiken` | both | 1 | `DIAG-QB-030@7:error` |
| `invalid-utf8.aiken` | both | not parsed | `DIAG-QB-001@byte 118:error` |
| `stem-looks-like-option.aiken` | both | 1 | `DIAG-QB-032@6:error` |
| `duplicate-option-text.aiken` | both | 1 | `DIAG-QB-035@8:error` |
| `one-option.aiken` | both | 1 | `DIAG-QB-027@6-8:error` |
| `trailing-stem-only.aiken` | both | 1 | `DIAG-QB-031@6:error` |
| `answer-missing-space.aiken` | strict | 1 | `DIAG-QB-024@9:error` |
| `answer-missing-space.aiken` | compat | 1,2 | `DIAG-QB-024@9:warning` |
| `lone-cr.aiken` | strict | not parsed | `DIAG-QB-004@1:error` |
| `lone-cr.aiken` | compat | 1 | `DIAG-QB-004@1:warning` |
| `bidi-control.aiken` | both | 1 | `DIAG-QB-005@7:error` |
| `option-no-space.aiken` | both | 1 | `DIAG-QB-029@7:error` |
| `label-gap.aiken` | both | 1 | `DIAG-QB-026@9:error` |
| `orphan-answer.aiken` | both | 1,3 | `DIAG-QB-033@6:error` |
| `truncated-utf8.aiken` | both | not parsed | `DIAG-QB-001@byte 93:error` |

Notes on individual rows:

- `uxt-qb-002.aiken` is the five-item file of the UX prototype plan (section 5.4), byte for byte as printed there. Its line numbers match the plan: no ANSWER line for the item on lines 8 to 12, a repeated label B on line 17, a lowercase key on line 24. The preview summary is "5 read, 2 valid, 3 with problems, 0 warnings", as in the import screen `UI-QB-002`.
- `invalid-utf8.aiken`: the invalid byte `0xFF` is at zero-based offset 118. Decoding stops at the first invalid sequence, so no record is parsed and no line number is reported (a line is defined only on decoded text). Only the first invalid sequence is reported.
- `truncated-utf8.aiken`: line 8 holds the two bytes `E2 82`, the start of a three-byte sequence that is cut off by the following space (`20`). The first byte of the ill-formed sequence is at zero-based offset 93 and the offending following byte is at 95; the specification reports the first byte of the sequence (93), which is the position a UTF-8 decoder such as Python's reports as the start of the error.
- `bidi-control.aiken`: line 7 contains U+202E RIGHT-TO-LEFT OVERRIDE (bytes `E2 80 AE`) before the word `Satu`. The character is invisible in most editors and GitHub shows a bidirectional-text warning on this file; both are expected.
- `option-no-space.aiken`: line 7 is `A.5`. The line is option-like, so it is reported once as malformed and is still added as option A with an empty text; no label-sequence diagnostic follows for `B.` (rule of section 5.3). Moodle accepts this line (`DIV-QB-08`).
- `label-gap.aiken`: the options are A, B and D, so the option on line 9 breaks the sequence; one diagnostic, and the key B is in range.
- `orphan-answer.aiken`: line 6 is an `ANSWER:` line outside any item. It forms an unparseable block (record 2), is reported once, and the parser resumes at the blank line 7; the record on lines 8 to 11 is record 3 and is valid.
- `lone-cr.aiken` in strict mode stops at the first lone CR; in compatibility mode each lone CR ends a line, the single item parses, and the warning names line 1, the line that contains the first lone CR.
- `twenty-seven-options.aiken`: labels A to Z are the 26 allowed options; the 27th option line (line 33, label `A.` repeated) raises only `DIAG-QB-028`, not a duplicate-label diagnostic, because the option count is checked first.
- `duplicate-option-text.aiken`: options A and B differ only in Unicode composition (precomposed versus decomposed e with acute accent). They are equal after normalization (`N`, NFC, whitespace collapse, case folding), so line 8 is reported; the original text is preserved in staging.
- `stem-looks-like-option.aiken`: line 6 begins with `B.` and therefore cannot be a stem; one diagnostic is raised and the parser skips to the next blank line instead of cascading.
- `missing-answer.aiken`: the record ends at the blank line, so the diagnostic names the range 6 to 9 (stem and options) and the following record on lines 11 to 14 is unaffected and valid.

## Normalized drafts of the valid fixtures (positional form)

The positional form lists, for each valid record, its line range, the stem, each option with its label and line, and the key label and line. Canonical identifiers are assigned by the system and are not part of the golden comparison: the mapping to the canonical fields of the `#17` candidate item-version schema (opaque option identifiers, `correct_option_ids` referring to the identifier of the option whose label equals the key label, draft status, source kind `imported`, rights status `review_pending`) is specified in section 7.1 of the adapter specification.

### `valid-dot.aiken` normalized draft

```json
{"records": [
 {"ordinal": 1, "lines": "1-6", "stem": "Berapakah hasil 12 dikalikan 5?",
  "options": [{"label": "A", "text": "50", "line": 2}, {"label": "B", "text": "55", "line": 3}, {"label": "C", "text": "60", "line": 4}, {"label": "D", "text": "65", "line": 5}],
  "key": {"label": "C", "line": 6}},
 {"ordinal": 2, "lines": "8-11", "stem": "Manakah ibu kota fiktif Negeri Contoh?",
  "options": [{"label": "A", "text": "Kota Satu", "line": 9}, {"label": "B", "text": "Kota Dua", "line": 10}],
  "key": {"label": "A", "line": 11}}
]}
```

### `valid-paren.aiken` normalized draft

```json
{"records": [
 {"ordinal": 1, "lines": "1-6", "stem": "Manakah bilangan prima?",
  "options": [{"label": "A", "text": "9", "line": 2}, {"label": "B", "text": "11", "line": 3}, {"label": "C", "text": "15", "line": 4}, {"label": "D", "text": "21", "line": 5}],
  "key": {"label": "B", "line": 6}},
 {"ordinal": 2, "lines": "8-12", "stem": "Berapakah hasil 9 dikurangi 4?",
  "options": [{"label": "A", "text": "3", "line": 9}, {"label": "B", "text": "4", "line": 10}, {"label": "C", "text": "5", "line": 11}],
  "key": {"label": "C", "line": 12}}
]}
```

### `crlf-bom.aiken` normalized draft

The byte order mark is removed and the CRLF terminators are normalized; the text, including the degree sign, is otherwise unchanged. The draft is identical to the draft of the same text with LF terminators and no byte order mark.

```json
{"records": [
 {"ordinal": 1, "lines": "1-5", "stem": "Berapa suhu air mendidih pada tekanan 1 atm dalam °C?",
  "options": [{"label": "A", "text": "50", "line": 2}, {"label": "B", "text": "100", "line": 3}, {"label": "C", "text": "150", "line": 4}],
  "key": {"label": "B", "line": 5}},
 {"ordinal": 2, "lines": "7-10", "stem": "Siswa Contoh A membeli 3 pensil. Berapa banyak pensil itu?",
  "options": [{"label": "A", "text": "2", "line": 8}, {"label": "B", "text": "3", "line": 9}],
  "key": {"label": "B", "line": 10}}
]}
```

### `no-final-newline.aiken` normalized draft

The absent final line terminator is accepted without a diagnostic.

```json
{"records": [
 {"ordinal": 1, "lines": "1-5", "stem": "Berapakah hasil 10 dibagi 2?",
  "options": [{"label": "A", "text": "4", "line": 2}, {"label": "B", "text": "5", "line": 3}, {"label": "C", "text": "6", "line": 4}],
  "key": {"label": "B", "line": 5}}
]}
```

### `two-options.aiken` normalized draft

Two options are the minimum. The item stays a single-choice item with two options: an Aiken import never infers the type `true_false`.

```json
{"records": [
 {"ordinal": 1, "lines": "1-4", "stem": "Pernyataan: 2 adalah bilangan genap.",
  "options": [{"label": "A", "text": "Benar", "line": 2}, {"label": "B", "text": "Salah", "line": 3}],
  "key": {"label": "A", "line": 4}}
]}
```

### `uxt-qb-002.aiken` normalized draft

Only the two valid records appear; the three invalid records stay in staging with their diagnostics (`valid_only` commit mode would create these two drafts).

```json
{"records": [
 {"ordinal": 1, "lines": "1-6", "stem": "Berapakah hasil 3 ditambah 4?",
  "options": [{"label": "A", "text": "6", "line": 2}, {"label": "B", "text": "7", "line": 3}, {"label": "C", "text": "8", "line": 4}, {"label": "D", "text": "9", "line": 5}],
  "key": {"label": "B", "line": 6}},
 {"ordinal": 5, "lines": "26-29", "stem": "Hewan manakah yang bertelur?",
  "options": [{"label": "A", "text": "Ayam", "line": 27}, {"label": "B", "text": "Kucing", "line": 28}],
  "key": {"label": "A", "line": 29}}
]}
```

### `missing-answer.aiken` normalized draft

Records 1 and 3 are valid; record 2 stays staged.

```json
{"records": [
 {"ordinal": 1, "lines": "1-4", "stem": "Berapakah hasil 2 ditambah 3?",
  "options": [{"label": "A", "text": "4", "line": 2}, {"label": "B", "text": "5", "line": 3}],
  "key": {"label": "B", "line": 4}},
 {"ordinal": 3, "lines": "11-14", "stem": "Berapakah hasil 6 dibagi 2?",
  "options": [{"label": "A", "text": "2", "line": 12}, {"label": "B", "text": "3", "line": 13}],
  "key": {"label": "B", "line": 14}}
]}
```

## Fixtures that are generated at test time, not stored

| Case | Why not stored | Expected result |
|---|---|---|
| Oversized file, too many items, over-long line | A file at a limit would bloat the repository, and the limits are `(set by owner; not yet set)` | `DIAG-QB-007` with `kind` `file`, naming the limit and never a line |
| Hostile markup in a stem or option (`<script>`, HTML entities) | Plain text only: the text is stored as text and never interpreted | The characters are kept as text, no diagnostic; rendering escapes them (`TST-QB-FMT-106`) |
| Repeated upload of the same bytes | Needs a job store | The earlier staged job is returned (`DIAG-QB-123`) |

## Fixture digests

SHA-256 of each fixture as committed, so that an accidental change of line ends, byte order mark or bytes (for example by a text-normalising checkout) can be detected. Any change to a fixture requires new digests and a re-run of the self-check.

| Fixture | SHA-256 |
|---|---|
| `answer-missing-space.aiken` | `45b60b288f44ab26e1033d19c037d28532928cc88e057385601d5707d979c4dd` |
| `bidi-control.aiken` | `cb7aa173aa56ac6566b7d0661e30c8d8953a98be27f325d8ed3c328a361171d5` |
| `crlf-bom.aiken` | `ebdaf248fca7b70b54c518e996c9815f3cda99632b57b3efee3a137ecb931051` |
| `duplicate-label.aiken` | `431a4e93c91d6c3f6383d730b4c52a688649ef5d297c467ca038a9a51794fd7e` |
| `duplicate-option-text.aiken` | `414a67a9476c01c42c1ee3c6367e29ca27702ad8f63c35c6bb6421058600e655` |
| `invalid-utf8.aiken` | `dd7dafb0b0d04e730b72e759c5eb3400bf91f49f1d3593ae8c3b405dd9e83380` |
| `key-beyond-options.aiken` | `101c69aafaf37cead4b431cede876e5aa43919169d44b1d6d54148a37a4bf5cc` |
| `label-gap.aiken` | `edf451a9bf16404ec6fcdfc91e505025015a1c26f4f961b24af85885f7eee48b` |
| `lone-cr.aiken` | `a943c939bae6b5fc293e4d54e740836c8475d12225890aac6dd9139d4c19ed07` |
| `lowercase-key.aiken` | `5e946767c2286cde1756b465513fb8d60cd161fa62d93c439e12866344a3a938` |
| `missing-answer.aiken` | `de60cbf3140c1cc8b8b6446b8128a7333938a2ec7403d7758da638bf50b29549` |
| `missing-blank-separator.aiken` | `c1a4fbf592784f024d48efd73a6d571f4b40f2dc140a37c7cab961496d2e11ae` |
| `multiline-stem.aiken` | `455a422db893405ad5bac17a3ef0dadc79ee47aee2bb5729909803dc83e75d6d` |
| `multiple-answer.aiken` | `232c4416bf54a2d75b4a5385169edb913f0663ccb49a64751ca339a3328a31ad` |
| `no-final-newline.aiken` | `743023753bc8e390d2b55903976564da7d23907a09d8a8493efe190179fbaa93` |
| `one-option.aiken` | `7588d0bf4ad946a20c7275c74405c10d4748b4091525c3c019881b304c908992` |
| `option-no-space.aiken` | `1024d7c0b672778f458657593a8fcf248c74745cc63f38960e554a9a13792465` |
| `orphan-answer.aiken` | `58955124a2c5af341ca5e3d156bdb419127a5044da95427cdc748f99c2e16b65` |
| `stem-looks-like-option.aiken` | `53676de22cd31ccc57c3db42149179f2e7da6dc223da5f6ef9fee27055916743` |
| `trailing-stem-only.aiken` | `a82fb4ccb25e390551dccae79fb678f92efae4b47c1b17b652b1dc02c7044f88` |
| `truncated-utf8.aiken` | `d5d40d79f1817ed8c7fc581a7ed22cfbfd761e98379173cb8f4ae6e179a62ebc` |
| `twenty-seven-options.aiken` | `46a6f689bfa44d194da78fb6151e3c18d92bfbcdcb5a66547ce6c23f9b23e1ea` |
| `two-options.aiken` | `5789cf13d18f060834f1780119bb76aef54ce1185fd5e7d5b6c9e926a3205cd9` |
| `uxt-qb-002.aiken` | `0d0f61a3c3321e7fd56c74b0c81ec7978dd640f39546ca76d64b3f355f4e0b6f` |
| `valid-dot.aiken` | `e935923d3d268942283f4efc999ed558e9d0dc39cdc2de55766d26f41c61b35e` |
| `valid-paren.aiken` | `f899fb34552fa5193303d0b5833c45016b574d8c14fd8adf8c313ab73d28c2cb` |

## What this file does not claim

It does not claim that any parser, API or screen exists, that the expected results have been reviewed by a teacher or an independent reviewer, or that Moodle behaves like this: the differential expectations against Moodle are in the adapter specification and are `NOT_RUN`. The expected results are candidates and change with the adapter specification.

## Changelog

- v0.2.0 (2026-12-10): independent review fixes (F18-01, F18-08, F18-10, F18-20): baseline `c4ae896`; four fixtures added (`option-no-space`, `label-gap`, `orphan-answer`, `truncated-utf8`, 26 in all) with rows, notes and digests; the `bidi-control` note names U+202E; `BLK-QB-FMT-09` resolved (Changeset QB-04).
- v0.1.0 (2026-12-10): initial expected results for 22 fixtures (Changeset QB-04).
