#!/usr/bin/env python3
"""Specification check for the AWQS delivery OpenAPI candidate (issue #19, QB-05, v0.2.0).

This is a specification check, not product code, and not a conformance test of any API or of
any OpenAPI tool. It uses only the Python standard library, PyYAML and jsonschema (Draft 2020-12).
No OpenAPI validator was available without installing packages, so it performs a structural
check of its own: parse (duplicate keys), references, operations, error taxonomy, response
coverage, examples, closed participant schemas and envelopes, idempotency coverage,
negative probes, public safety and cross-document identifiers.

Usage: python3 -I check_awqs_delivery_contract.py [<openapi-file> [<docs-dir>]]
<openapi-file> defaults to awqs-delivery.openapi.yaml in the directory of this script.
<docs-dir> defaults to the parent directory of the contract (docs/slices/awqs) and holds the
companion documents used to cross-check identifiers. Exit code 0 when every check passes,
1 on any failure, 2 on bad usage.
"""
import copy
import datetime
import json
import os
import re
import sys
import urllib.parse
import uuid as uuidlib

import yaml
from jsonschema import Draft202012Validator, FormatChecker

FAILS = []
PASSES = []
DUPLICATE_KEYS = []


class UniqueKeyLoader(yaml.SafeLoader):
    """SafeLoader that records duplicate mapping keys instead of silently keeping the last."""


def _construct_mapping(loader, node, deep=False):
    seen = set()
    for key_node, _ in node.value:
        key = loader.construct_object(key_node, deep=True)
        if key in seen:
            DUPLICATE_KEYS.append((key, key_node.start_mark.line + 1))
        seen.add(key)
    return yaml.SafeLoader.construct_mapping(loader, node, deep)


UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _construct_mapping)


def ok(cid, msg):
    PASSES.append(cid)
    print(f"PASS {cid}: {msg}")


def bad(cid, msg):
    FAILS.append(cid)
    print(f"FAIL {cid}: {msg}")


BASE_TAXONOMY = {  # AWBMS step 8 section 4.1 at 63c018a: code -> (http, category)
    "VALIDATION_FAILED": (400, "validation"), "IDEMPOTENCY_KEY_REQUIRED": (400, "validation"),
    "UNSUPPORTED_MEDIA_TYPE": (415, "validation"), "PAYLOAD_TOO_LARGE": (413, "validation"),
    "AUTHENTICATION_REQUIRED": (401, "security"), "FORBIDDEN": (403, "security"),
    "STEP_UP_REQUIRED": (403, "security"), "NOT_FOUND": (404, "security"),
    "RESOURCE_CONFLICT": (409, "domain"), "IDEMPOTENCY_IN_FLIGHT": (409, "domain"),
    "IDEMPOTENCY_KEY_REUSED": (422, "domain"), "UNPROCESSABLE": (422, "domain"),
    "RATE_LIMITED": (429, "infrastructure"), "OVERLOADED": (503, "infrastructure"),
    "SERVICE_UNAVAILABLE": (503, "infrastructure"), "INTERNAL_ERROR": (500, "internal"),
}
FORBIDDEN_PROPS = {
    "scoring", "correct", "correctoptionids", "correct_option_ids", "correctvalue", "correct_value",
    "explanation", "feedback", "rubric", "acceptedanswers", "accepted_answers", "aiprovenance",
    "ai_provenance", "source", "rightsstatus", "rights_status", "cognitivelevel", "cognitive_level",
    "difficulty", "difficultyestimate", "difficulty_estimate", "eligiblepurposes", "eligible_purposes",
    "curriculum", "formseed", "form_seed", "pointsawarded", "maxpoints", "totalpoints", "incorrectpoints",
    "incorrect_points", "status", "wrongpenaltyfraction", "wrong_penalty_fraction",
}
METHODS = ("get", "put", "post", "delete", "patch", "head", "options")


def resolve(doc, ref):
    if not ref.startswith("#/"):
        raise KeyError(ref)
    node = doc
    for part in ref[2:].split("/"):
        node = node[part.replace("~1", "/").replace("~0", "~")]
    return node


def walk(node, path=""):
    yield path, node
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk(v, f"{path}/{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk(v, f"{path}/{i}")


def make_checker():
    fc = FormatChecker()

    @fc.checks("date-time")
    def _dt(v):
        if not isinstance(v, str):
            return True
        datetime.datetime.fromisoformat(v.replace("Z", "+00:00"))
        return True

    @fc.checks("uuid")
    def _uuid(v):
        if not isinstance(v, str):
            return True
        uuidlib.UUID(v)
        return True

    @fc.checks("uri")
    def _uri(v):
        if not isinstance(v, str):
            return True
        p = urllib.parse.urlparse(v)
        return bool(p.scheme and p.netloc)

    return fc


def validator_for(doc, schema):
    root = dict(schema)
    root["components"] = doc["components"]
    return Draft202012Validator(root, format_checker=make_checker())


def examples_of(media):
    if "example" in media:
        yield "example", media["example"]
    for name, ex in (media.get("examples") or {}).items():
        yield f"examples.{name}", ex["value"]


def main():
    try:
        return run()
    except Exception as exc:  # a broken file must fail the check, not crash it
        bad("SPC-QB-CBT-00", f"check aborted: {type(exc).__name__}: {str(exc)[:160]}")
        print(f"SUMMARY: aborted ({', '.join(FAILS)})")
        return 1


def run():
    if len(sys.argv) > 3 or (len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help")):
        print(__doc__)
        return 2
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(here, "awqs-delivery.openapi.yaml")
    docs = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(os.path.dirname(path), "..")
    text = open(path, encoding="utf-8").read()
    doc = yaml.load(text, Loader=UniqueKeyLoader)

    # C01 header facts
    cond = (doc.get("openapi") == "3.1.0" and doc["info"]["version"] == "0.2.0-candidate")
    desc = " ".join(doc["info"]["description"].lower().split())
    cond = cond and "not registered" in desc and "not frozen" in desc and "not an awbms contract" in desc
    (ok if cond else bad)("SPC-QB-CBT-01", "openapi 3.1.0, info.version 0.2.0-candidate, description states not registered / not frozen / not an AWBMS contract")

    # C02 refs
    refs = [(p, n["$ref"]) for p, n in walk(doc) if isinstance(n, dict) and "$ref" in n and isinstance(n["$ref"], str)]
    broken = []
    for p, r in refs:
        try:
            resolve(doc, r)
        except (KeyError, TypeError):
            broken.append((p, r))
    mapping_refs = []
    for p, n in walk(doc):
        if isinstance(n, dict) and "mapping" in n and isinstance(n["mapping"], dict):
            mapping_refs += list(n["mapping"].values())
    for r in mapping_refs:
        try:
            resolve(doc, r)
        except (KeyError, TypeError):
            broken.append(("discriminator.mapping", r))
    (ok if not broken else bad)("SPC-QB-CBT-02", f"{len(refs)} $ref and {len(mapping_refs)} discriminator mapping targets; unresolved: {broken[:3]}")

    # operations
    ops = []
    for pth, item in doc["paths"].items():
        for m, op in item.items():
            if m in METHODS:
                ops.append((pth, m, op))
    ids = [o["operationId"] for _, _, o in ops]
    cond = len(ids) == len(set(ids)) and all(o.get("tags") and o.get("security") for _, _, o in ops)
    (ok if cond else bad)("SPC-QB-CBT-03", f"{len(ops)} operations, operationId unique, every operation has tags and security")

    required_ext = ["x-awqs-actor", "x-awqs-required-permission", "x-awqs-admission-class", "x-awqs-body-limit-class",
                    "x-awqs-deadline-class", "x-awqs-idempotency-required", "x-awqs-step-up", "x-awqs-audit-operation",
                    "x-awqs-error-codes", "x-awqs-trace", "x-awqs-status", "x-awqs-slice"]
    missing = [(o["operationId"], k) for _, _, o in ops for k in required_ext if k not in o]
    (ok if not missing else bad)("SPC-QB-CBT-04", f"every operation carries the {len(required_ext)} required x-awqs extensions; missing: {missing[:3]}")

    # C05 idempotency header agrees with flag
    mism = []
    for _, _, o in ops:
        has = any(p.get("$ref") == "#/components/parameters/IdempotencyKey" for p in o.get("parameters", []))
        if has != bool(o["x-awqs-idempotency-required"]):
            mism.append(o["operationId"])
    req_on = set(doc["x-awqs-idempotency"]["required-on"])
    flagged = {o["operationId"] for _, _, o in ops if o["x-awqs-idempotency-required"]}
    if req_on != flagged:
        mism.append(("required-on", sorted(req_on ^ flagged)))
    key_param = doc["components"]["parameters"]["IdempotencyKey"]
    if not key_param.get("required"):
        mism.append("IdempotencyKey.required")
    (ok if not mism else bad)("SPC-QB-CBT-05", f"Idempotency-Key parameter, x-awqs-idempotency-required and the root list agree; mismatches: {mism}")

    # C06 error taxonomy
    enum = doc["components"]["schemas"]["ErrorCode"]["enum"]
    tax = doc["x-awqs-error-taxonomy"]
    tcodes = [t["code"] for t in tax]
    problems = []
    if sorted(enum) != sorted(tcodes) or len(set(tcodes)) != len(tcodes):
        problems.append("enum and x-awqs-error-taxonomy differ")
    base = {t["code"]: (t["http"], t["category"]) for t in tax if t["source"] == "base"}
    if base != BASE_TAXONOMY:
        problems.append("base codes differ from the AWBMS step 8 section 4.1 reading")
    for t in tax:
        if t["source"] == "candidate" and not t["code"].startswith("AWQS_"):
            problems.append(f"candidate without AWQS_ prefix: {t['code']}")
        if t["source"] == "candidate" and t["category"] not in ("domain", "security", "validation", "infrastructure", "internal"):
            problems.append(f"bad category {t['code']}")
    for _, _, o in ops:
        for c in o["x-awqs-error-codes"]:
            if c not in enum:
                problems.append(f"{o['operationId']}: unknown code {c}")
    (ok if not problems else bad)("SPC-QB-CBT-06", f"{len(base)} base codes equal the reading, {len(tcodes) - len(base)} AWQS candidates, enum == taxonomy, per-operation codes known; problems: {problems[:3]}")

    # C07 responses: status coverage, ApiError, Retry-After, status/code coherence
    probs = []
    resp_status = {}
    for _, _, o in ops:
        has_err = False
        for st, r in o["responses"].items():
            node = resolve(doc, r["$ref"]) if "$ref" in r else r
            if st != "200" and st != "201":
                has_err = True
                sch = node.get("content", {}).get("application/json", {}).get("schema", {})
                if sch.get("$ref") != "#/components/schemas/ApiError":
                    probs.append(f"{o['operationId']} {st} is not ApiError")
                if st in ("429", "503") and "Retry-After" not in node.get("headers", {}):
                    probs.append(f"{o['operationId']} {st} lacks Retry-After")
            if "$ref" in r:
                resp_status.setdefault(r["$ref"], set()).add(st)
        if not has_err:
            probs.append(f"{o['operationId']} has no error response")
        if o["x-awqs-status"] == "complete":
            for must in ("400", "401", "403", "404", "429", "500", "503"):
                if must not in o["responses"] and not (must == "400" and o["x-awqs-idempotency-required"] is False and "requestBody" not in o):
                    probs.append(f"{o['operationId']} lacks {must}")
    http_of = {t["code"]: t["http"] for t in tax}
    for rname, rnode in doc["components"]["responses"].items():
        statuses = resp_status.get(f"#/components/responses/{rname}", set())
        for _, ex in examples_of(rnode.get("content", {}).get("application/json", {})):
            code = ex.get("error", {}).get("code")
            if code and statuses and str(http_of[code]) not in statuses:
                probs.append(f"response {rname}: example code {code} has HTTP {http_of[code]} but is used for {sorted(statuses)}")
    (ok if not probs else bad)("SPC-QB-CBT-07", f"every operation has ApiError error responses, 429/503 declare Retry-After, example codes match the status they are used for; problems: {probs[:3]}")

    # C08 examples validate
    n_ok, n_bad = 0, []
    seen = set()
    for pth, m, o in ops:
        rb = o.get("requestBody")
        if rb:
            for mt, media in rb["content"].items():
                v = validator_for(doc, media["schema"])
                for name, val in examples_of(media):
                    errs = list(v.iter_errors(val))
                    if errs:
                        n_bad.append((o["operationId"], "request", name, errs[0].message[:80]))
                    else:
                        key = json.dumps(val, sort_keys=True)
                        if key not in seen:
                            seen.add(key)
                            n_ok += 1
        for st, r in o["responses"].items():
            node = resolve(doc, r["$ref"]) if "$ref" in r else r
            for mt, media in node.get("content", {}).items():
                v = validator_for(doc, media["schema"])
                for name, val in examples_of(media):
                    errs = list(v.iter_errors(val))
                    if errs:
                        n_bad.append((o["operationId"], st, name, errs[0].message[:80]))
                    else:
                        key = json.dumps(val, sort_keys=True)
                        if key not in seen:
                            seen.add(key)
                            n_ok += 1
    for rname, rnode in doc["components"]["responses"].items():
        for mt, media in rnode.get("content", {}).items():
            v = validator_for(doc, media["schema"])
            for name, val in examples_of(media):
                if not list(v.iter_errors(val)):
                    pass  # counted through the operations that reference it
    (ok if not n_bad else bad)("SPC-QB-CBT-08", f"{n_ok} distinct request and response example instances validate against their schemas (JSON Schema 2020-12; date-time, uuid, uri checked by local format checkers); failures: {n_bad[:3]}")

    # C09 participant allowlist
    schemas = doc["components"]["schemas"]
    pit = schemas["ParticipantItem"]
    reach = set()

    def collect(node):
        if isinstance(node, dict):
            if "$ref" in node and node["$ref"].startswith("#/components/schemas/"):
                nm = node["$ref"].split("/")[-1]
                if nm not in reach:
                    reach.add(nm)
                    collect(schemas[nm])
            for v in node.values():
                collect(v)
        elif isinstance(node, list):
            for v in node:
                collect(v)

    collect(pit)
    probs = []
    for nm in sorted(reach | {"ParticipantItem"}):
        node = schemas[nm]
        if node.get("type") == "object" and node.get("additionalProperties") is not False and "properties" in node:
            probs.append(f"{nm}: additionalProperties is not false")
        for p, n in walk(node):
            if isinstance(n, dict) and "properties" in n:
                for k in n["properties"]:
                    if k.lower() in FORBIDDEN_PROPS:
                        probs.append(f"{nm}: forbidden property {k}")
    (ok if not probs else bad)("SPC-QB-CBT-09", f"participant projection reaches {len(reach) + 1} schemas, all closed (additionalProperties false) and free of the {len(FORBIDDEN_PROPS)} key-bearing and staff-only property names; problems: {probs[:3]}")

    # C10 no key-bearing property in any non-feedback participant response schema
    exempt = {nm for nm, s in schemas.items() if s.get("x-awqs-class") == "policy-gated-feedback"}
    exempt |= {nm for nm in schemas if nm.startswith("ItemFeedback") or nm.startswith("ScoreSummary")}
    exempt |= {"ErrorDetails", "ApiError", "ErrorCode", "ApiMeta", "OutlineResource", "OutlineEnvelope"}
    probs = []
    for nm, s in schemas.items():
        if nm in exempt:
            continue
        for p, n in walk(s):
            if isinstance(n, dict) and "properties" in n:
                for k in n["properties"]:
                    if k.lower() in FORBIDDEN_PROPS:
                        probs.append(f"{nm}: {k}")
    fb = {nm for nm in exempt if nm.startswith("ItemFeedback") or nm.startswith("ScoreSummary")}
    (ok if not probs else bad)("SPC-QB-CBT-10", f"{len(schemas) - len(exempt)} non-feedback schemas hold no key-bearing property; correctness appears only in {sorted(fb)}; problems: {probs[:3]}")

    # C11 negative probes: the schemas have teeth
    item_ex = doc["paths"]["/api/v1/awqs/attempts/{attemptId}/items/{attemptItemId}"]["get"]["responses"]["200"]["content"]["application/json"]["examples"]["singleChoice"]["value"]
    env_v = validator_for(doc, schemas["ParticipantItemEnvelope"])
    probes = []

    def mutate(fn):
        d = copy.deepcopy(item_ex)
        fn(d)
        return d

    probes.append(("extra property scoring on item", mutate(lambda d: d["data"].__setitem__("scoring", {"correct_option_ids": ["opt-2c5e"]}))))
    probes.append(("extra property explanation on item", mutate(lambda d: d["data"].__setitem__("explanation", {"format": "plain", "text": "x"}))))
    probes.append(("extra property correct on option", mutate(lambda d: d["data"]["options"][0].__setitem__("correct", True))))
    probes.append(("extra property status on item", mutate(lambda d: d["data"].__setitem__("status", "published"))))
    probes.append(("extra property scoring on the envelope", mutate(lambda d: d.__setitem__("scoring", {"x": 1}))))
    probes.append(("extra property keys on meta", mutate(lambda d: d["meta"].__setitem__("keys", 1))))
    probes.append(("unknown type", mutate(lambda d: d["data"].__setitem__("type", "matching"))))
    probes.append(("missing options", mutate(lambda d: d["data"].pop("options"))))
    survivors = [name for name, d in probes if not list(env_v.iter_errors(d))]
    sub_v = validator_for(doc, schemas["ResponseSubmission"])
    sub_probes = [("clientSeq 0", {"clientSeq": 0, "answer": {"kind": "boolean", "value": True}}),
                  ("unknown answer kind", {"clientSeq": 1, "answer": {"kind": "matrix", "value": 1}}),
                  ("duplicate option ids in an answer", {"clientSeq": 1, "answer": {"kind": "choice", "optionIds": ["a", "a"]}}),
                  ("extra property score", {"clientSeq": 1, "answer": {"kind": "boolean", "value": True}, "score": 1})]
    survivors += [n for n, d in sub_probes if not list(sub_v.iter_errors(d))]
    err_v = validator_for(doc, schemas["ApiError"])
    survivors += [n for n, d in [
        ("ApiError with extra property", {"success": False, "error": {"code": "NOT_FOUND", "message": "x"}, "stack": "x"}),
        ("ApiError.error with extra property", {"success": False, "error": {"code": "NOT_FOUND", "message": "x", "stack": "x"}}),
        ("ApiError with an unknown code", {"success": False, "error": {"code": "SOMETHING_ELSE", "message": "x"}}),
    ] if not list(err_v.iter_errors(d))]
    smt_v = validator_for(doc, schemas["SubmitRequest"])
    sm_probes = [("confirm false", {"confirm": False, "ackManifest": []}), ("no manifest", {"confirm": True})]
    survivors += [n for n, d in sm_probes if not list(smt_v.iter_errors(d))]
    total = len(probes) + len(sub_probes) + len(sm_probes) + 3
    (ok if not survivors else bad)("SPC-QB-CBT-11", f"{total} negative probes (key-bearing extras on the item and on envelopes, unknown type, bad sequence, bad answer, unconfirmed submit, bad error body) are all rejected; accepted wrongly: {survivors}")

    # C12 hosts and personal-data shape
    urls = set(re.findall(r"https?://[^\s'\"<>)]+", text))
    hosts = {urllib.parse.urlparse(u).hostname for u in urls}
    allowed = {"api.example.test", "media.example.test", "github.com"}
    bad_hosts = sorted(h for h in hosts if h not in allowed)
    emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", text)
    (ok if not bad_hosts and not emails else bad)("SPC-QB-CBT-12", f"hosts in the file: {sorted(hosts)}; unexpected hosts: {bad_hosts}; e-mail shaped strings: {len(emails)}")

    # C13 complete operations have success examples; outline operations are marked deferred
    probs = []
    for _, _, o in ops:
        if o["x-awqs-status"] == "complete":
            okr = [r for st, r in o["responses"].items() if st in ("200", "201")]
            if not any(("example" in mm or "examples" in mm) for r in okr for mm in r.get("content", {}).values()):
                probs.append(f"{o['operationId']} has no success example")
            if o["x-awqs-slice"] != "P":
                probs.append(f"{o['operationId']} complete but slice {o['x-awqs-slice']}")
        else:
            if o.get("x-awqs-deferred-by") != "DEC-009" or o["x-awqs-slice"] != "S":
                probs.append(f"{o['operationId']} outline without DEC-009 deferral")
    ncomp = sum(1 for _, _, o in ops if o["x-awqs-status"] == "complete")
    (ok if not probs else bad)("SPC-QB-CBT-13", f"{ncomp} complete operations (slice P) carry success examples; {len(ops) - ncomp} outline operations are marked DEFERRED-by-DEC-009; problems: {probs[:3]}")

    # C14 cross-document identifiers
    design = os.path.join(docs, "AWQS-CANONICAL-DATA-ACCESS-DESIGN.md")
    prd = os.path.join(docs, "AWQS-DISCOVERY-PRD.md")
    comp = os.path.join(docs, "AWQS-CBT-DELIVERY-CONTRACTS.md")
    probs, newperm = [], []
    if os.path.exists(design) and os.path.exists(prd):
        dtxt = open(design, encoding="utf-8").read()
        ptxt = open(prd, encoding="utf-8").read()
        ctxt = open(comp, encoding="utf-8").read() if os.path.exists(comp) else ""
        for _, _, o in ops:
            perm = o["x-awqs-required-permission"]
            if o.get("x-awqs-permission-status") == "proposed-new":
                newperm.append(perm)
                if perm not in ctxt:
                    probs.append(f"proposed permission {perm} not described in the companion document")
            elif f"`{perm}`" not in dtxt:
                probs.append(f"{o['operationId']}: permission {perm} not in the data design")
            tr = o["x-awqs-trace"]
            for rid in tr.get("req", []):
                src = ptxt if rid.startswith("REQ-QB-DSC") else ctxt
                if f"`{rid}`" not in src and rid not in src:
                    probs.append(f"{o['operationId']}: {rid} not found")
            for key in ("alg", "thr", "tst"):
                for rid in tr.get(key, []):
                    if not ctxt:
                        probs.append("companion document missing")
                        break
                    if rid not in ctxt:
                        probs.append(f"{o['operationId']}: {rid} not defined in the companion document")
        cob = {c["id"] for c in doc["x-awqs-consumer-obligations"]}
        for _, _, o in ops:
            for c in o.get("x-awqs-consumer-obligations", []):
                if c not in cob:
                    probs.append(f"{o['operationId']}: unknown {c}")
        if ctxt:
            for c in cob:
                if c not in ctxt:
                    probs.append(f"{c} not described in the companion document")
        (ok if not probs else bad)("SPC-QB-CBT-14", f"permission keys exist in the data design (new proposals: {sorted(set(newperm))}); REQ, ALG, THR, TST and COB identifiers exist in the PRD or companion document; problems: {sorted(set(probs))[:4]}")
    else:
        bad("SPC-QB-CBT-14", f"companion documents not found under {docs}")

    # C15 closure: every schema reachable from a response is closed, envelopes included
    def reach_from(start_nodes):
        found = {}

        def go(n):
            if isinstance(n, dict):
                ref = n.get("$ref")
                if isinstance(ref, str) and ref.startswith("#/components/schemas/"):
                    nm = ref.split("/")[-1]
                    if nm not in found:
                        found[nm] = schemas[nm]
                        go(schemas[nm])
                    return
                for v in n.values():
                    go(v)
            elif isinstance(n, list):
                for v in n:
                    go(v)

        for n in start_nodes:
            go(n)
        return found

    def is_object(node):
        t = node.get("type")
        return t == "object" or (isinstance(t, list) and "object" in t) or "properties" in node

    def is_closed(node):
        return node.get("additionalProperties") is False or node.get("unevaluatedProperties") is False

    ok_nodes, err_nodes = [], []
    for _, _, o in ops:
        for st, r in o["responses"].items():
            node = resolve(doc, r["$ref"]) if "$ref" in r else r
            for media in node.get("content", {}).values():
                (ok_nodes if st.startswith("2") else err_nodes).append(media["schema"])
    reach_ok = reach_from(ok_nodes)
    reach_err = reach_from(err_nodes)
    intentionally_open = {"OutlineResource", "ErrorDetails"}
    open_found = []
    for nm, node in sorted({**reach_ok, **reach_err}.items()):
        if nm in intentionally_open:
            continue
        for pth, sub in walk(node):
            if isinstance(sub, dict) and "properties" in sub and is_object(sub) and not is_closed(sub):
                open_found.append(f"{nm}{pth}")
    envelopes = sorted(nm for nm in reach_ok if nm.endswith("Envelope"))
    (ok if not open_found else bad)("SPC-QB-CBT-15", f"{len(reach_ok)} schemas reachable from 2xx responses and {len(reach_err)} from error responses are closed (additionalProperties false), including {len(envelopes)} envelopes and ApiError; intentionally open: {sorted(intentionally_open)}; open found: {open_found[:4]}")

    # C16 error-code lists against the declared responses, both directions
    probs = []
    for _, _, o in ops:
        declared = {int(c) for c in o["responses"] if not c.startswith("2")}
        listed = [c for c in o["x-awqs-error-codes"] if c in http_of]
        for c in listed:
            if http_of[c] not in declared:
                probs.append(f"{o['operationId']}: {c} (HTTP {http_of[c]}) is listed but that response is not declared")
        for d in sorted(declared - {http_of[c] for c in listed}):
            probs.append(f"{o['operationId']}: response {d} is declared but no listed code has that status")
    (ok if not probs else bad)("SPC-QB-CBT-16", f"x-awqs-error-codes and the declared error responses agree in both directions on {len(ops)} operations; problems: {probs[:4]}")

    # C17 idempotency coverage of every mutating operation
    probs = []
    natural = doc["x-awqs-idempotency"].get("natural-keys", {})
    n_mut = 0
    for _, m, o in ops:
        if m in ("post", "put", "patch", "delete"):
            n_mut += 1
            opid = o["operationId"]
            if not o["x-awqs-idempotency-required"] and opid not in natural:
                probs.append(f"{opid}: {m.upper()} without an Idempotency-Key and without a natural-key statement")
    for opid in natural:
        if opid not in ids:
            probs.append(f"natural key names unknown operation {opid}")
    (ok if not probs else bad)("SPC-QB-CBT-17", f"{n_mut} mutating operations each require an Idempotency-Key or name a natural key; problems: {probs[:4]}")

    # C18 example semantics beyond the schema: counts and timer arithmetic
    probs = []

    def remaining_ok(t):
        if not t["deadline"]:
            return True
        d = datetime.datetime.fromisoformat(t["deadline"].replace("Z", "+00:00"))
        sv = datetime.datetime.fromisoformat(t["serverTime"].replace("Z", "+00:00"))
        return int((d - sv).total_seconds()) == t["remainingSeconds"]

    def check_attempt(a, where):
        nav = a["navigation"]
        if len(nav) != a["itemCount"]:
            probs.append(f"{where}: navigation has {len(nav)} entries but itemCount is {a['itemCount']}")
        if sum(1 for n in nav if n["answered"]) != a["answeredCount"]:
            probs.append(f"{where}: answeredCount disagrees with navigation")
        for n in nav:
            if n["answered"] != (n["ackedSeq"] > 0):
                probs.append(f"{where}: answered and ackedSeq disagree at position {n['position']}")
        if not remaining_ok(a["timer"]):
            probs.append(f"{where}: remainingSeconds is not deadline minus serverTime")
        if a["state"] == "in_progress" and a["receiptId"] is not None:
            probs.append(f"{where}: in_progress with a receipt")

    n_sem = 0
    for _, _, o in ops:
        for st, r in o["responses"].items():
            if st not in ("200", "201") or "$ref" in r:
                continue
            for media in r.get("content", {}).values():
                for name, val in examples_of(media):
                    d = val.get("data", {})
                    opid = o["operationId"]
                    if opid == "startAttempt":
                        check_attempt(d["attempt"], f"startAttempt {name}")
                    elif opid == "getAttempt":
                        check_attempt(d, f"getAttempt {name}")
                    elif opid in ("submitAttempt", "getAttemptReceipt"):
                        if d["answeredCount"] > d["itemCount"]:
                            probs.append(f"{opid} {name}: answeredCount above itemCount")
                    elif opid == "saveResponse":
                        if not remaining_ok(d["timer"]):
                            probs.append(f"saveResponse {name}: remainingSeconds is not deadline minus serverTime")
                    else:
                        continue
                    n_sem += 1
    (ok if not probs else bad)("SPC-QB-CBT-18", f"{n_sem} response examples agree with their own counts and timer arithmetic; problems: {probs[:4]}")

    # C19 structure: duplicate keys, orphans, path parameters, headers, body classes
    probs = []
    if DUPLICATE_KEYS:
        probs.append(f"duplicate keys {DUPLICATE_KEYS[:3]}")
    used = {r for _, r in refs} | set(mapping_refs)
    for sec in ("schemas", "responses", "parameters", "headers"):
        for nm in doc["components"].get(sec, {}):
            if f"#/components/{sec}/{nm}" not in used:
                probs.append(f"orphan component {sec}/{nm}")
    classes = set(doc["x-awqs-limits"]["body-classes-bytes"])
    for pth, _, o in ops:
        tmpl = set(re.findall(r"\{(\w+)\}", pth))
        declared = set()
        for prm in o.get("parameters", []):
            prm = resolve(doc, prm["$ref"]) if "$ref" in prm else prm
            if prm["in"] == "path":
                declared.add(prm["name"])
        if tmpl != declared:
            probs.append(f"{o['operationId']}: path parameters differ {sorted(tmpl ^ declared)}")
        if o["x-awqs-body-limit-class"] not in classes:
            probs.append(f"{o['operationId']}: undefined body limit class {o['x-awqs-body-limit-class']}")
        for st, r in o["responses"].items():
            node = resolve(doc, r["$ref"]) if "$ref" in r else r
            if "Cache-Control" not in node.get("headers", {}):
                probs.append(f"{o['operationId']} {st}: no Cache-Control header")
    if doc["components"]["headers"]["NoStore"]["schema"].get("const") != "no-store":
        probs.append("NoStore is not const no-store")
    (ok if not probs else bad)("SPC-QB-CBT-19", f"no duplicate keys, no orphan components, path parameters declared, every body limit class defined, Cache-Control no-store on every response; problems: {probs[:4]}")


    print(f"SUMMARY: {len(PASSES)} passed, {len(FAILS)} failed ({', '.join(FAILS) if FAILS else 'none'})")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
