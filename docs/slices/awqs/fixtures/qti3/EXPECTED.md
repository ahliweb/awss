# QTI 3 sample item: expected mapping

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #18 | Lifecycle step(s): 7, 8
Document Changeset: QB-04
Evidence baseline: AWSS `main` at `c4ae896`; the mappings of [AWQS-FORMAT-ADAPTERS.md](../../AWQS-FORMAT-ADAPTERS.md) v0.2.0 and the merged item-version schema candidate of issue #17; read 2026-12-10.

## Purpose and scope

One synthetic QTI 3.0 assessment item for the basic item profile `FMT-QTI3-B1` (section 7.6), phase P1 import and P2 export. It is a single-choice item with plain text only, written after the example of the 1EdTech QTI 3.0 Best Practices and Implementation Guide (spec version 3.0.1, issued 1 October 2024). It is not a package: there is no `imsmanifest.xml`.

## Validation status

Checked on 2026-12-10 with `xmllint` (libxml2 2.9.14) against `imsqti_asiv3p0p1_v1p0.xsd` of the QTI 3.0.1 information model, with the schema's four imported schemas (XML namespace, XInclude, MathML 3, SSML 1.1) copied to a local directory: the file validated, and a copy with a misspelled element name failed. This is a W3C XML Schema check only. It is not the 1EdTech online validator (members only), not a Schematron or profile check, and not a conformance or certification result of any kind. In every other respect the item is `NOT_RUN`.

## Expected mapping

| Element | Outcome |
|---|---|
| `qti-assessment-item`, identifier, `title`, `xml:lang="id"` | One item; `language` `id`; identifier and title dropped (`LOSS-QB-007`) |
| `qti-choice-interaction` with `max-choices="1"`, `qti-correct-response` value `pilihan-b` | `single_choice`; options 6, 7, 8, 9 in file order; the key is the option whose choice identifier is `pilihan-b` (7); choice identifiers become provenance and new opaque option identifiers are assigned |
| `shuffle="false"` | `shuffle_options` false |
| `qti-prompt` | `stem.text` "Berapakah hasil 3 ditambah 4?" |
| `qti-response-processing` with template `match_correct` | Exact scoring; points come from the import dialog (no points are read from the item) |
| `qti-outcome-declaration` `SCORE` | Dropped (`LOSS-QB-010`) |

No diagnostic is raised. Points, `incorrect_points` and `unanswered_points` come from the dialog placeholders of section 7.1.

## File digest

| File | SHA-256 |
|---|---|
| `sample-item.xml` | `77cb04bd1258c0f4234fe7e37a3a57e785fac6671f80dae79ff9036307dc153d` |

## What this file does not claim

It does not claim QTI conformance, 1EdTech certification, interoperability with any product, or that a round trip works.

## Changelog

- v0.2.0 (2026-12-10): initial QTI 3 sample item and expected mapping (Changeset QB-04).
