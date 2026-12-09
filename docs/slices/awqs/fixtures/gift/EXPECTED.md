# GIFT sample file: expected mapping

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #18 | Lifecycle step(s): 7, 8
Document Changeset: QB-04
Evidence baseline: AWSS `main` at `c4ae896`; the mappings of [AWQS-FORMAT-ADAPTERS.md](../../AWQS-FORMAT-ADAPTERS.md) v0.2.0 and the merged item-version schema candidate of issue #17; read 2026-12-10.

## Purpose and scope

One small synthetic file for the GIFT subset `FMT-GIFT-S1` (section 7.4), phase P1. It shows the mapping the specification defines; nothing has been run against an importer (`NOT_RUN`) and no Moodle import was executed. The digest below guards the bytes. Lines are 1-based physical lines.

## Expected mapping

| Lines | Construct | Outcome |
|---|---|---|
| 1, 2 | `//` comment and `$CATEGORY:` line | Dropped (`LOSS-QB-007`) |
| 4 to 9 | `::S1::`, one `=` and three `~` | `single_choice`, options 7 (key), 6, 8, 9 in file order; the name `S1` is dropped (`LOSS-QB-007`) |
| 11 to 16 | `~%50%2 ~%50%4 ~3 ~5` | `multiple_choice` `exact`, keys 2 and 4 (equal positive weights summing to 100) |
| 18 | `{TRUE}` | `true_false`, `correct_value` true |
| 20 | `{=Kota Satu =Kota Contoh Satu}` | `short_answer`, two accepted answers, `case_sensitive` false (the specification's default for GIFT) |
| 22 | `{#7}` numeric | Refused: `DIAG-QB-106@22:error`, `RFS-QB-001` |
| 24 | `{}` essay | Refused: `DIAG-QB-106@24:error`, `RFS-QB-001` (an essay needs a rubric that GIFT cannot carry) |
| 26 | `{~=a ~=b ~c}` | Refused: `RFS-QB-002` (an `=` among `~` options makes the item single-answer in Moodle, and two `=` give no single key) |

Preview: seven records read, four valid, three refused. Drafts are staged as `draft`, source `imported`, rights `review_pending`.

## File digest

| File | SHA-256 |
|---|---|
| `sample-subset.gift` | `45634065704bc3c5ec69f53a7a18cf4205ceeceffcaaefa92470a38942d270e6` |

## What this file does not claim

It does not claim that Moodle reads the file this way: the mapping follows the Moodle GIFT source read at the pin of the adapter specification and was not executed.

## Changelog

- v0.2.0 (2026-12-10): initial GIFT sample file and expected mapping (Changeset QB-04).
