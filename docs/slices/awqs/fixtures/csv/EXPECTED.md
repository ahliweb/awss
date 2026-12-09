# CSV template v1 sample files: expected results

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #18 | Lifecycle step(s): 7, 8
Document Changeset: QB-04
Evidence baseline: AWSS `main` at `c4ae896`; the mappings of [AWQS-FORMAT-ADAPTERS.md](../../AWQS-FORMAT-ADAPTERS.md) v0.2.0 and the merged item-version schema candidate of issue #17; read 2026-12-10.

## Purpose and scope

Four small synthetic files for the CSV side of the template profile `FMT-TAB-T1` (section 7.2 of the adapter specification), phase P0. They are samples that fix the expected result; no importer exists and nothing here has been run against one (`NOT_RUN`). The files are kept byte for byte (`.gitattributes` marks `*.csv` as `-text`). Lines are the physical lines of the decoded text; a record is located at the line on which it starts. The import dialog parameters (language, default points, case setting) take the placeholder values of section 7.1.

## Expected results

| File | Expected result |
|---|---|
| `template-valid.csv` | No diagnostic; four drafts, the same four items as the valid example table of section 7.2 (records start at lines 2 to 5) |
| `template-bom-crlf.csv` | `DIAG-QB-002@byte 0:info`; `DIAG-QB-003@1:info`; the same four drafts as `template-valid.csv` |
| `template-quoting.csv` | No diagnostic; three drafts; no final line break (record 3 starts at line 4 and spans lines 4 and 5) |
| `template-semicolon.csv` | `DIAG-QB-067@1:error`; the file is refused and nothing is staged as items |

## Canonical drafts (positional form)

All drafts are `draft`, source `imported`, rights `review_pending`; identifiers are assigned by the system. Points are the `Poin` cell.

| File and line | Type | Stem | Options (A, B, C, D) | Scoring |
|---|---|---|---|---|
| `template-valid.csv` 2 | `single_choice` | Berapakah hasil 3 ditambah 4? | 6, 7, 8, 9 | key B, 1 point, level C1 |
| `template-valid.csv` 3 | `multiple_choice` `exact` | Manakah bilangan genap? | 2, 3, 4, 5 | keys A and C, 2 points, level C1 |
| `template-valid.csv` 4 | `true_false` | Pernyataan: 2 adalah bilangan genap. | none | `correct_value` true, 1 point, level C1 |
| `template-valid.csv` 5 | `short_answer` | Ibu kota fiktif Negeri Contoh adalah ... | none | accepted answers `Kota Satu` and `Kota Contoh Satu`, 1 point, level C2 |
| `template-quoting.csv` 2 | `single_choice` | Berapakah hasil 3 ditambah 4, lalu dikurangi 1? | 6, 7, 8, 9 | key B, 1 point |
| `template-quoting.csv` 3 | `single_choice` | Kata "contoh" diawali huruf apa? | C, K, S, T | key A, 1 point |
| `template-quoting.csv` 4 | `single_choice` | two lines: `Baris pertama` LF `baris kedua?` | Ya, Tidak | key A, 1 point |

The quoted comma, the doubled quotation marks and the line break inside a quoted field are read exactly (`SRC-FMT-09`); the line break is kept as LF.

## File digests

| File | SHA-256 |
|---|---|
| `template-bom-crlf.csv` | `82a6b0b82d2901259abfb099ce78d6d5d071c692c358cf8bf89f772874782bf9` |
| `template-quoting.csv` | `f863284074ee804822fe09c6c699840e1f94bd24cbe75b8c5964109a332b8557` |
| `template-semicolon.csv` | `57eace8e2352dcda0719b91e939d5e705584bd638092a6ea3862d3ddd8d6a0d8` |
| `template-valid.csv` | `14346223aee3189c4e2c85c1f84a69a86e3db7330ba4c3d69d3c668fd5a57bd8` |

## What this file does not claim

It does not claim that any importer exists or that the expected results have been reviewed. The XLSX counterpart of these files is generated at test time (`TST-QB-FMT-020`) and is not stored.

## Changelog

- v0.2.0 (2026-12-10): initial CSV sample files and expected results (Changeset QB-04).
