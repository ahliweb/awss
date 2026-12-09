# Moodle XML sample file: expected mapping

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #18 | Lifecycle step(s): 7, 8
Document Changeset: QB-04
Evidence baseline: AWSS `main` at `c4ae896`; the mappings of [AWQS-FORMAT-ADAPTERS.md](../../AWQS-FORMAT-ADAPTERS.md) v0.2.0 and the merged item-version schema candidate of issue #17; read 2026-12-10.

## Purpose and scope

One small synthetic file for the Moodle XML subset `FMT-MXML-S1` (section 7.5), phase P1. It is well-formed XML (checked with `xmllint --noout`, which checks nothing else), has no DOCTYPE, entity or external reference, and shows the mapping the specification defines. Nothing has been run against an importer (`NOT_RUN`). Lines are 1-based physical lines.

## Expected mapping

| Lines | Element | Outcome |
|---|---|---|
| 3 to 5 | `<question type="category">` | Dropped (`LOSS-QB-007`) |
| 6 to 17 | `multichoice`, `single` true, `format="html"` with one paragraph, `defaultgrade` 1.0000000 | `single_choice`, key 7, 1 point (1.0000000 equals 1 once trailing zeros are dropped, section 7.5); the paragraph wrapper is reduced to plain text (`LOSS-QB-006`, `DIAG-QB-111@8:warning`); `shuffleanswers` maps to `shuffle_options` true; `answernumbering` dropped (`LOSS-QB-009`) |
| 18 to 27 | `multichoice`, `single` false, fractions 50, 50, 0, 0 | `multiple_choice` `exact`, keys 2 and 4, 2 points |
| 28 to 33 | `truefalse` | `true_false`, `correct_value` true |
| 34 to 40 | `shortanswer`, `usecase` 0 | `short_answer`, two accepted answers, `case_sensitive` false |
| 41 to 44 | `essay` | Refused: `DIAG-QB-094@41:error`, `RFS-QB-001` |
| 45 to 51 | `multichoice` with an `@@PLUGINFILE@@` image in the question text | Refused: `DIAG-QB-094@45:error`, `RFS-QB-003` |

Preview: six question elements read besides the category, four valid, two refused. Drafts are staged as `draft`, source `imported`, rights `review_pending`.

## File digest

| File | SHA-256 |
|---|---|
| `sample-subset.xml` | `dce494e1bb21342ae07b5f9d3a35a638d8b38634c71637bc192345b7926c38e6` |

## What this file does not claim

It does not claim that Moodle exports or imports this file, or that the XML parser of any product is safe: the parser rules are those of section 9 of the adapter specification and are `NOT_RUN`.

## Changelog

- v0.2.0 (2026-12-10): initial Moodle XML sample file and expected mapping (Changeset QB-04).
