# AWQS item-version schema candidate: how to validate

Version: v0.2.0 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, independent-review findings applied, re-review pending | Issue #17 | Lifecycle step(s): 5, 6, 7
Document Changeset: QB-03
Evidence baseline: AWSS `main` at `1890815`; AWQS standard v0.2.1; the design document [AWQS canonical data and access design](../AWQS-CANONICAL-DATA-ACCESS-DESIGN.md) holds the rules, the executed check and the blockers.

## What is here

| Path | Content |
|---|---|
| `awqs-item-version.schema.json` | JSON Schema, dialect Draft 2020-12 (pinned by `$schema`), for one AWQS item version. CANDIDATE: it is not a frozen contract, not an external standard and not an API contract. |
| `validate_fixtures.py` | Specification fixture check, not product code: standard library and `jsonschema` only; exits non-zero on any unexpected result. |
| `fixtures/valid/*.json` | Eight synthetic valid items: one per P0 type (single choice, multiple choice in partial and in exact mode, true/false, short answer, essay), one AI-drafted single choice with shuffled non-ordinal options, and one licensed clone with an image. All content is fictional. |
| `fixtures/invalid/schema-*.json` | Fourteen documents that the schema itself must reject, each for one defect. |
| `fixtures/invalid/semantic-*.json` | Nine documents that pass the schema but break a semantic rule `SEM-nn` that JSON Schema cannot express. |

## Schema versus semantic rules

The schema checks shape: required fields, types, enumerations (including the seven lifecycle states and the five P0 item types), and carries the annotation `x-awqs-class` (`key-bearing`, `restricted-metadata`, `staff-only`) that the participant projection uses), one scoring object per type, and the absence of fields that must not exist for a type (for example `options` on an essay). It cannot compare values inside one document, so these rules are semantic and are specified as `SEM-01`…`SEM-10` in section 8.1 of the design document: unique option identifiers, key references that resolve to an option, no two options equal after normalisation, decimal precision, rubric totals, point bounds, lifecycle-readiness content, and others. Seven of them (`SEM-01`…`SEM-07`) are implemented in `validate_fixtures.py`; the rest are `NOT_RUN`. In a later implementation the same rules are enforced twice: by the application and by the database (composite keys and constraints, design document section 5).

## Fixture index

| Fixture | Class | Expected result |
|---|---|---|
| `valid/*.json` (8 files) | valid | accepted by the schema and by every implemented `SEM` rule |
| `invalid/schema-unknown-type.json` | schema | rejected: `type` not one of the five P0 types |
| `invalid/schema-empty-stem.json` | schema | rejected: empty stem text |
| `invalid/schema-essay-without-rubric.json` | schema | rejected: essay scoring has no rubric |
| `invalid/schema-bad-status.json` | schema | rejected: status is not a lifecycle state |
| `invalid/schema-missing-schema-version.json` | schema | rejected: `schema_version` missing |
| `invalid/schema-single-choice-multiple-keys.json` | schema | rejected: more than one key on a single-choice item |
| `invalid/schema-short-answer-empty-accepted-answers.json` | schema | rejected: no accepted answer |
| `invalid/schema-option-inline-key.json` | schema | rejected: a correctness flag on an option (keys live only in `scoring`) |
| `invalid/schema-true-false-with-options.json` | schema | rejected: options on a true/false item |
| `invalid/schema-image-without-alt-text.json` | schema | rejected: image without alternative text |
| `invalid/schema-ai-draft-without-provenance.json` | schema | rejected: AI-drafted source without provenance |
| `invalid/schema-partial-without-penalty.json` | schema | rejected: partial mode without a wrong-selection penalty |
| `invalid/schema-partial-penalty-out-of-range.json` | schema | rejected: wrong-selection penalty above 1 |
| `invalid/schema-licensed-clone-without-license-ref.json` | schema | rejected: licensed clone without a licence reference |
| `invalid/semantic-key-references-missing-option.json` | semantic | `SEM-02`: the key names an option identifier that does not exist |
| `invalid/semantic-duplicate-option-ids.json` | semantic | `SEM-01`: two options share an identifier |
| `invalid/semantic-duplicate-option-text.json` | semantic | `SEM-03`: two options are equal after normalisation |
| `invalid/semantic-points-too-many-decimals.json` | semantic | `SEM-04`: more than two decimal places |
| `invalid/semantic-rubric-total-mismatch.json` | semantic | `SEM-05`: criteria total differs from `max_points` |
| `invalid/semantic-approved-rights-pending.json` | semantic | `SEM-06`: status approved while rights are still pending |
| `invalid/semantic-incorrect-above-unanswered.json` | semantic | `SEM-07`: a wrong answer scores higher than no answer |
| `invalid/semantic-accepted-answer-above-max.json` | semantic | `SEM-07`: an accepted answer is worth more than `max_points` |
| `invalid/semantic-partial-unanswered-negative.json` | semantic | `SEM-07`: a partial item whose `unanswered_points` is not 0 |

## How to validate

Requires Python 3 and the `jsonschema` library (the recorded run used version 4.10.3). From the repository root:

```text
python3 -I docs/slices/awqs/schema/validate_fixtures.py docs/slices/awqs/schema
```

The script calls `Draft202012Validator.check_schema` on the schema; validates every file in `fixtures/valid` (each must pass the schema and raise no `SEM` code); requires every `fixtures/invalid/schema-*` file to fail the schema; and requires every `fixtures/invalid/semantic-*` file to pass the schema and raise exactly the `SEM` code listed above (numbers are parsed as exact decimals for `SEM-04`). It exits 0 only if every result is as expected; the last line shows the counts, `{'valid': 8, 'schema': 14, 'semantic': 9}` in the recorded run. The result of the run of 2026-12-10 is in section 12.1 of the design document. Passing this check says only that these synthetic documents behave as listed; it is not a test of any product, API or database.

## Status and limits

CANDIDATE, pre-UXT, not frozen. The schema must not be implemented, published as a contract or relied on by another repository before the blockers in the design document (usability evidence, admission, owner decisions) are disposed. Fixtures are synthetic and obviously fictional; no real item, learner or exam content belongs here.

## Changelog

- v0.2.0 (2026-12-10): independent review fixes F17-01…F17-21: `staff-only` annotation, five new and one extra fixture (25 to 31), non-ordinal options in shuffled fixtures, `validate_fixtures.py` added, baseline updated (Changeset QB-03).
- v0.1.0 (2026-12-10): initial candidate schema, fixtures and this README (Changeset QB-03).
