#!/usr/bin/env python3
"""Specification fixture check for the AWQS item-version schema candidate.

This is a specification fixture check, not product code. It is not a test of
any product, API or database. It uses only the Python standard library and the
`jsonschema` package (Draft 2020-12 validator).

Usage: python3 -I validate_fixtures.py [SCHEMA_DIR]

SCHEMA_DIR defaults to the directory that holds this file. The script
1. checks the schema itself (`check_schema`);
2. validates every `fixtures/valid/*.json`: it must pass the schema and raise
   no semantic rule (`SEM-nn`);
3. validates every `fixtures/invalid/schema-*.json`: the schema must reject it;
4. validates every `fixtures/invalid/semantic-*.json`: it must pass the schema
   and raise exactly the `SEM` code listed in EXPECTED below.

The semantic rules implemented are SEM-01 to SEM-07 of section 8.1 of
AWQS-CANONICAL-DATA-ACCESS-DESIGN.md. SEM-08, SEM-09 and SEM-10 are NOT_RUN.
Exit code 0 only if every result is as expected; any other result exits 1.
"""
import glob
import json
import os
import sys
import unicodedata
from decimal import Decimal

from jsonschema import Draft202012Validator

# fixture name (without the "semantic-" prefix and ".json") -> the one SEM code it must raise
EXPECTED = {
    "key-references-missing-option": "SEM-02",
    "duplicate-option-ids": "SEM-01",
    "duplicate-option-text": "SEM-03",
    "points-too-many-decimals": "SEM-04",
    "rubric-total-mismatch": "SEM-05",
    "approved-rights-pending": "SEM-06",
    "incorrect-above-unanswered": "SEM-07",
    "accepted-answer-above-max": "SEM-07",
    "partial-unanswered-negative": "SEM-07",
}


def norm(s):
    """ALG-QB-002 with case folding: NFC, white-space runs to one space, trim, casefold."""
    return " ".join(unicodedata.normalize("NFC", s).split()).casefold()


def decimals(x):
    """All exact-decimal numbers inside a document loaded with parse_float=Decimal."""
    if isinstance(x, dict):
        return [v for k in x for v in decimals(x[k])]
    if isinstance(x, list):
        return [v for i in x for v in decimals(i)]
    return [x] if isinstance(x, Decimal) else []


def semantic_findings(d):
    """Return the sorted list of SEM codes the document breaks (SEM-01..SEM-07)."""
    found, options, sc = set(), d.get("options", []), d.get("scoring", {})
    ids = [o["id"] for o in options]
    if len(ids) != len(set(ids)):
        found.add("SEM-01")
    if any(k not in ids for k in sc.get("correct_option_ids", [])):
        found.add("SEM-02")
    texts = [norm(o["text"]) for o in options]
    if len(texts) != len(set(texts)):
        found.add("SEM-03")
    if any(v.normalize().as_tuple().exponent < -2 for v in decimals(sc)):
        found.add("SEM-04")
    rubric = sc.get("rubric")
    if rubric:
        criteria = rubric["criteria"]
        if sum(c["max_points"] for c in criteria) != sc["max_points"]:
            found.add("SEM-05")
        for c in criteria:
            if max(level["points"] for level in c["levels"]) != c["max_points"]:
                found.add("SEM-05")
    source, curriculum = d["source"], d.get("curriculum") or {}
    if d["status"] in ("approved", "published") and (
        source["rights_status"] not in ("school_owned", "third_party_licensed")
        or not d.get("eligible_purposes")
        or not (curriculum.get("refs") or curriculum.get("non_curricular_reason"))
    ):
        found.add("SEM-06")
    if "incorrect_points" in sc and sc["incorrect_points"] > sc["unanswered_points"]:
        found.add("SEM-07")
    if any(a.get("points", 0) > sc["max_points"] for a in sc.get("accepted_answers", [])):
        found.add("SEM-07")
    if sc.get("mode") in ("partial", "rubric") and sc.get("unanswered_points", 0) != 0:
        found.add("SEM-07")
    return sorted(found)


def load(path):
    """Return the document twice: with floats (for the schema) and with exact decimals."""
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    return json.loads(text), json.loads(text, parse_float=Decimal)


def main(argv):
    here = argv[1] if len(argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "awqs-item-version.schema.json"), encoding="utf-8") as handle:
        schema = json.load(handle)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    ok = True
    counts = {"valid": 0, "schema": 0, "semantic": 0}

    for path in sorted(glob.glob(os.path.join(here, "fixtures", "valid", "*.json"))):
        plain, exact = load(path)
        errors = [e.message[:50] for e in validator.iter_errors(plain)]
        sem = [] if errors else semantic_findings(exact)
        good = not errors and not sem
        ok &= good
        counts["valid"] += 1
        print("valid    %-8s %s %s %s" % ("PASS" if good else "FAIL", os.path.basename(path), errors[:1], sem))

    for path in sorted(glob.glob(os.path.join(here, "fixtures", "invalid", "schema-*.json"))):
        plain, _ = load(path)
        errors = [e.message[:50] for e in validator.iter_errors(plain)]
        good = bool(errors)
        ok &= good
        counts["schema"] += 1
        print("schema   %-8s %s %s" % ("REJECTED" if good else "ACCEPTED", os.path.basename(path), errors[:1]))

    for path in sorted(glob.glob(os.path.join(here, "fixtures", "invalid", "semantic-*.json"))):
        plain, exact = load(path)
        errors = [e.message[:50] for e in validator.iter_errors(plain)]
        sem = semantic_findings(exact)
        want = EXPECTED.get(os.path.basename(path)[len("semantic-"):-len(".json")])
        good = want is not None and not errors and sem == [want]
        ok &= good
        counts["semantic"] += 1
        print("semantic %-8s %s %s want=%s" % ("REJECTED" if good else "MISMATCH", os.path.basename(path), sem, want))

    if min(counts.values()) == 0:
        ok = False
    print("counts", counts, "RESULT", "OK" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
