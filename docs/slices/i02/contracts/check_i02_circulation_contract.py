#!/usr/bin/env python3
"""Specification check for the I02 circulation OpenAPI candidate (issue #6, changeset I02-05).

This is a specification check, not product code, and not a conformance test of any API or of any
OpenAPI tool. It uses only the Python standard library, PyYAML and jsonschema (Draft 2020-12). No
OpenAPI validator was available without installing packages, so it performs a structural check of
its own: parse (duplicate keys), references, operations, error taxonomy and envelope, reason codes,
examples, closed schemas, idempotency, permissions against the data design, public safety,
privacy, events, and the tables of the companion document against the contract.

Usage:
  python3 -I check_i02_circulation_contract.py [<openapi-file> [<docs-dir>]]
  python3 -I check_i02_circulation_contract.py --self-test [<openapi-file> [<docs-dir>]]
<openapi-file> defaults to i02-circulation.openapi.yaml in the directory of this script.
<docs-dir> defaults to the parent directory of this script (docs/slices/i02) and holds the PRD, the
threat analysis, the UX document, the data design and the companion document, which are read to
cross-check identifiers. Exit code 0 when every check passes, 1 on any failure, 2 on bad usage.
With --self-test the script also applies a set of mutations to an in-memory copy of the contract
and requires that the intended check fails for each; it exits 0 only when all of them do.
"""
import copy
import datetime
import json
import os
import re
import sys
import uuid as uuidlib
from collections import Counter

import yaml
from jsonschema import Draft202012Validator, FormatChecker

HERE = os.path.dirname(os.path.abspath(__file__))
DUPLICATE_KEYS = []

TAXONOMY = {  # AWBMS step 8 section 4.1 at 63c018a: code -> (http, category)
    "VALIDATION_FAILED": (400, "validation"), "IDEMPOTENCY_KEY_REQUIRED": (400, "validation"),
    "UNSUPPORTED_MEDIA_TYPE": (415, "validation"), "PAYLOAD_TOO_LARGE": (413, "validation"),
    "AUTHENTICATION_REQUIRED": (401, "security"), "FORBIDDEN": (403, "security"),
    "STEP_UP_REQUIRED": (403, "security"), "NOT_FOUND": (404, "security"),
    "RESOURCE_CONFLICT": (409, "domain"), "IDEMPOTENCY_IN_FLIGHT": (409, "domain"),
    "IDEMPOTENCY_KEY_REUSED": (422, "domain"), "UNPROCESSABLE": (422, "domain"),
    "RATE_LIMITED": (429, "infrastructure"), "OVERLOADED": (503, "infrastructure"),
    "SERVICE_UNAVAILABLE": (503, "infrastructure"), "INTERNAL_ERROR": (500, "internal"),
}
METHODS = ("get", "post", "put", "patch", "delete")
PUBLIC_FORBIDDEN = re.compile(r"member|borrower|student|siswa|guru|staff|principal|actor|dueOn|due_on|loanId|copyCode|"
                              r"copy_code|holder|email|phone|nisn", re.I)
PROFILING = re.compile(r"amount|fee|fine|price|payment|penalt|score|rank|recommend|profile|grade|discipline|behaviou?r", re.I)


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


def make_format_checker():
    fc = FormatChecker()

    @fc.checks("date-time")
    def _dt(v):
        if isinstance(v, str):
            datetime.datetime.fromisoformat(v.replace("Z", "+00:00"))
        return True

    @fc.checks("uuid")
    def _uuid(v):
        if isinstance(v, str):
            uuidlib.UUID(v)
        return True

    @fc.checks("date")
    def _date(v):
        if isinstance(v, str):
            datetime.date.fromisoformat(v)
        return True
    return fc


FC = make_format_checker()


def resolve(doc, ref):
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


def deref(doc, node):
    return resolve(doc, node["$ref"]) if isinstance(node, dict) and "$ref" in node else node


def validator(doc, schema):
    root = dict(schema)
    root["components"] = doc["components"]
    return Draft202012Validator(root, format_checker=FC)


def reach(doc, schema):
    """Yield (path, subschema) of every schema reachable from `schema` through $ref."""
    seen = set()

    def go(n, p):
        if not isinstance(n, dict):
            return
        if isinstance(n.get("$ref"), str) and n["$ref"].startswith("#/"):
            if n["$ref"] in seen:
                return
            seen.add(n["$ref"])
            yield from go(resolve(doc, n["$ref"]), n["$ref"])
            return
        yield p, n
        for k, v in n.items():
            if k == "properties":
                for kk, vv in v.items():
                    yield from go(vv, p + "/" + kk)
            elif k in ("items", "additionalProperties", "if", "then", "else", "not") and isinstance(v, dict):
                yield from go(v, p + "/" + k)
            elif k in ("allOf", "anyOf", "oneOf", "prefixItems"):
                for i, vv in enumerate(v):
                    yield from go(vv, f"{p}/{k}{i}")
    yield from go(schema, "")


def expand(s, prefix, width=3):
    """'001 to 003, 007' -> {'PREFIX-001', ...}"""
    out = set()
    s = (s or "").strip()
    if s in ("", "none"):
        return out
    for part in [x.strip() for x in s.split(",")]:
        m = re.fullmatch(r"(\d+) to (\d+)", part)
        if m:
            out.update(f"{prefix}{i:0{width}d}" for i in range(int(m[1]), int(m[2]) + 1))
        elif re.fullmatch(r"\d+", part):
            out.add(f"{prefix}{int(part):0{width}d}")
        else:
            raise ValueError(f"cannot read trace part {part!r}")
    return out


def expand_tst(s):
    out = set()
    for group in (s or "").split(";"):
        group = group.strip()
        if not group:
            continue
        if group.startswith("DM-"):
            out |= expand(group[3:], "TST-I02-DM-")
        elif group.startswith("API-"):
            out |= expand(group[4:], "TST-I02-API-")
        else:
            out |= expand(group, "TST-I02-")
    return out


def operations(doc):
    for pth, item in doc["paths"].items():
        for m, o in item.items():
            if m in METHODS:
                yield pth, m, o


def responses_of(doc, o):
    for st, r in o["responses"].items():
        yield st, deref(doc, r)


class Ctx:
    def __init__(self, doc, src):
        self.doc = doc
        self.src = src  # name -> text of the sibling documents
        self.ops = {o["x-api-id"]: (pth, m, o) for pth, m, o in operations(doc)}


# ------------------------------------------------------------------ checks (each returns a list of error strings)
def c_header(c):
    d, e = c.doc, []
    if d.get("openapi") != "3.1.0":
        e.append("openapi is not 3.1.0")
    if not str(d["info"].get("version", "")).endswith("-candidate"):
        e.append("info.version does not end in -candidate")
    desc = d["info"].get("description", "")
    for need in ("NOT registered", "NOT frozen", "NOT an AWBMS contract"):
        if need not in desc:
            e.append(f"description lacks '{need}'")
    for p, n in walk(d):
        if isinstance(n, dict) and "url" in n and isinstance(n["url"], str):
            host = re.sub(r"^https?://", "", n["url"]).split("/")[0]
            if not host.endswith("example.test"):
                e.append(f"host outside example.test at {p}: {host}")
    for pth, _, _ in operations(d):
        if not pth.startswith("/api/v1/"):
            e.append(f"path {pth} is not under /api/v1/")
    return e


def c_refs(c):
    d, e = c.doc, []
    used = Counter()
    for p, n in walk(d):
        if isinstance(n, dict) and "$ref" in n:
            r = n["$ref"]
            try:
                if not r.startswith("#/"):
                    raise KeyError(r)
                resolve(d, r)
                used[r] += 1
            except (KeyError, TypeError):
                e.append(f"unresolved {r} at {p}")
    for sec in ("schemas", "parameters", "headers", "responses"):
        for k in d["components"][sec]:
            if f"#/components/{sec}/{k}" not in used:
                e.append(f"component {sec}/{k} is not referenced")
    return e


def c_operations(c):
    d, e = c.doc, []
    ops = list(operations(d))
    ids = [o["operationId"] for _, _, o in ops]
    if len(ids) != len(set(ids)):
        e.append("operationId not unique")
    apis = sorted(o["x-api-id"] for _, _, o in ops)
    if apis != [f"API-I02-{i:03d}" for i in range(1, len(apis) + 1)] or len(set(apis)) != len(apis):
        e.append(f"x-api-id not unique and contiguous: {apis}")
    need = ("x-permission", "x-idempotency", "x-admission-class", "x-trace", "x-rsn", "x-emits", "x-consumer-obligations",
            "x-actor", "x-status", "tags", "summary", "description", "operationId")
    for pth, m, o in ops:
        for k in need:
            if k not in o:
                e.append(f"{o.get('operationId')} lacks {k}")
        if o.get("x-status") not in ("complete", "outline"):
            e.append(f"{o['operationId']} x-status")
        if o.get("x-actor") == "H":
            if o.get("security") != [{"humanSession": []}]:
                e.append(f"{o['operationId']} staff operation without humanSession")
            if "servers" in o:
                e.append(f"{o['operationId']} staff operation overrides servers")
        elif o.get("x-actor") == "A":
            if o.get("security") != []:
                e.append(f"{o['operationId']} public operation has security")
            if not o.get("servers"):
                e.append(f"{o['operationId']} public operation without a servers override")
        else:
            e.append(f"{o['operationId']} unknown actor")
        params = [deref(d, p) for p in o.get("parameters", [])]
        names = {(p["name"], p["in"]) for p in params}
        for pn in re.findall(r"\{(\w+)\}", pth):
            if (pn, "path") not in names:
                e.append(f"{o['operationId']} lacks path parameter {pn}")
        if m == "get" and "requestBody" in o:
            e.append(f"{o['operationId']} GET with a body")
        if ("requestBody" in o) != ("413" in o["responses"] and "415" in o["responses"]) and o["x-status"] == "complete":
            e.append(f"{o['operationId']} 413/415 do not match the presence of a body")
        if o["x-status"] == "complete" and not any(k.startswith("2") for k in o["responses"]):
            e.append(f"{o['operationId']} has no success response")
    return e


def c_errors(c):
    d, e = c.doc, []
    for pth, m, o in operations(d):
        oid = o["operationId"]
        for st, r in responses_of(d, o):
            mt = r.get("content", {}).get("application/json")
            if not mt:
                e.append(f"{oid} {st} has no JSON content")
                continue
            hn = {h.lower() for h in r.get("headers", {})}
            if st == "default" or int(st) >= 400:
                if mt["schema"].get("$ref") != "#/components/schemas/ApiError":
                    e.append(f"{oid} {st} refusal is not the ApiError envelope")
                for need in ("cache-control", "x-correlation-id"):
                    if need not in hn:
                        e.append(f"{oid} {st} lacks {need}")
                if st != "default" and int(st) in (429, 503) and "retry-after" not in hn:
                    e.append(f"{oid} {st} lacks Retry-After")
                if st != "default" and not mt.get("examples"):
                    e.append(f"{oid} {st} has no example")
                for en, ex in mt.get("examples", {}).items():
                    v = ex["value"]
                    err = v.get("error", {})
                    code = err.get("code")
                    if v.get("success") is not False or code not in TAXONOMY:
                        e.append(f"{oid} {st} {en}: code {code} is not an AWBMS code")
                        continue
                    if TAXONOMY[code][0] != int(st):
                        e.append(f"{oid} {st} {en}: {code} is HTTP {TAXONOMY[code][0]}")
                    if err.get("category") != TAXONOMY[code][1]:
                        e.append(f"{oid} {st} {en}: category {err.get('category')}")
                    if code == "IDEMPOTENCY_IN_FLIGHT" and "retry-after" not in hn:
                        e.append(f"{oid} {st} {en}: in-flight without Retry-After")
            else:
                if o["x-status"] == "complete" and not (mt.get("examples") or "example" in mt):
                    e.append(f"{oid} {st} has no example")
    for k, r in d["components"]["responses"].items():
        mt = r.get("content", {}).get("application/json")
        if k != "OutlineError" and mt and not mt.get("examples"):
            e.append(f"shared response {k} has no example")
    return e


def c_reasons(c):
    d, e = c.doc, []
    prd = c.src["prd"]
    prd_rsn = dict(re.findall(r"^\| (RSN-I02-\d\d) \| ([A-Z_]+) \|", prd, re.M))
    rmap = {x["rsn"]: x for x in d["x-i02-rsn-map"]}
    if {k: v["code"] for k, v in rmap.items()} != prd_rsn:
        e.append("x-i02-rsn-map differs from PRD section 4.2 in ids or names")
    by_code = {x["code"]: x for x in rmap.values()}
    carried = {x["code"] for x in rmap.values() if x["carrier"] == "details.reason"}
    reasons = set(d["components"]["schemas"]["RefusalReason"]["enum"])
    if reasons != carried:
        e.append(f"RefusalReason enum differs from details.reason carriers: {sorted(reasons ^ carried)}")
    for x in rmap.values():
        codes = x["errorCode"] if isinstance(x["errorCode"], list) else [x["errorCode"]]
        for cd in codes:
            if cd is not None and (cd not in TAXONOMY or TAXONOMY[cd][0] != x["http"]):
                e.append(f"{x['rsn']} maps to {cd} / {x['http']} which is not in the AWBMS taxonomy")
        if x["carrier"] == "details.reason" and x["http"] not in (409, 422):
            e.append(f"{x['rsn']} carries a reason with HTTP {x['http']}")
    for pth, m, o in operations(d):
        seen = set()
        for st, r in responses_of(d, o):
            for en, ex in r.get("content", {}).get("application/json", {}).get("examples", {}).items():
                v = ex["value"]
                if v.get("success") is False and "reason" in v["error"].get("details", {}):
                    rs = v["error"]["details"]["reason"]
                    seen.add(rs)
                    x = by_code.get(rs)
                    if not x:
                        e.append(f"{o['operationId']} reason {rs} not in the map")
                    elif x["http"] != int(st) or x["errorCode"] != v["error"]["code"]:
                        e.append(f"{o['operationId']} {st} {rs}: map says {x['http']} {x['errorCode']}")
                    ov = v["error"]["details"].get("overridable")
                    if ov is not None and ov != (rs in ("LIMIT_REACHED", "OVERDUE_BLOCK")):
                        e.append(f"{o['operationId']} {rs} overridable {ov}")
        declared = {rmap[k]["code"] for k in o["x-rsn"] if k in rmap}
        for k in o["x-rsn"]:
            if k not in rmap:
                e.append(f"{o['operationId']} x-rsn {k} unknown")
        if seen - declared:
            e.append(f"{o['operationId']} examples with {sorted(seen - declared)} not in x-rsn")
        if o["x-status"] == "complete" and ({n for n in declared if n in carried} - seen):
            e.append(f"{o['operationId']} x-rsn {sorted({n for n in declared if n in carried} - seen)} without an example")
    return e


def c_examples(c):
    d, e = c.doc, []
    n = 0

    def check(schema, value, where):
        nonlocal n
        n += 1
        try:
            err = next(iter(validator(d, schema).iter_errors(value)), None)
        except Exception as ex:  # a format checker or reference failure is a failure
            e.append(f"{where}: {type(ex).__name__}: {str(ex)[:100]}")
            return
        if err is not None:
            e.append(f"{where}: {err.message[:140]}")
    for pth, m, o in operations(d):
        rb = o.get("requestBody")
        if rb:
            mt = rb["content"]["application/json"]
            for en, ex in mt.get("examples", {}).items():
                check(mt["schema"], ex["value"], f"{o['operationId']} request {en}")
        for st, r in o["responses"].items():
            rr = deref(d, r)
            for en, ex in rr.get("content", {}).get("application/json", {}).get("examples", {}).items():
                check(rr["content"]["application/json"]["schema"], ex["value"], f"{o['operationId']} {st} {en}")
        for pr in o.get("parameters", []):
            p = deref(d, pr)
            if "example" in p:
                check(p["schema"], p["example"], f"{o['operationId']} parameter {p['name']}")
    for k, r in d["components"]["responses"].items():
        for en, ex in r.get("content", {}).get("application/json", {}).get("examples", {}).items():
            check(r["content"]["application/json"]["schema"], ex["value"], f"response {k} {en}")
    for k, h in d["components"]["headers"].items():
        if "example" in h:
            check(h["schema"], h["example"], f"header {k}")
    env = {"$ref": "#/components/schemas/EventEnvelope"}
    for ev in d["x-i02-events"]:
        check(env, ev["example"], f"event {ev['id']}")
    c.n_examples = n
    return e


def c_linkage(c):
    d, e = c.doc, []
    for pth, m, o in operations(d):
        rb = o.get("requestBody")
        req = set(rb["content"]["application/json"].get("examples", {})) if rb else set()
        used = set()
        for st, r in responses_of(d, o):
            for en, ex in r.get("content", {}).get("application/json", {}).get("examples", {}).items():
                xr = ex.get("x-request")
                if xr is not None:
                    used.add(xr)
                    if rb and xr not in req:
                        e.append(f"{o['operationId']} {st} {en}: x-request {xr} is not a request example")
                if "x-parameters" in ex:
                    pn = {deref(d, p)["name"] for p in o.get("parameters", [])}
                    if set(ex["x-parameters"]) - pn:
                        e.append(f"{o['operationId']} {st} {en}: x-parameters names unknown parameters")
        if o["x-status"] == "complete" and req - used:
            e.append(f"{o['operationId']} request examples without a response: {sorted(req - used)}")
    return e


def c_closed(c):
    d, e = c.doc, []
    open_objs = set()
    for pth, m, o in operations(d):
        roots = []
        if "requestBody" in o:
            roots.append(o["requestBody"]["content"]["application/json"]["schema"])
        for st, r in responses_of(d, o):
            for mt in r.get("content", {}).values():
                roots.append(mt["schema"])
        for rt in roots:
            if rt.get("$ref") is None and rt.get("properties", {}).get("data") is not None:
                if rt.get("additionalProperties") is not False or set(rt.get("required", [])) != {"success", "data", "meta"}:
                    e.append(f"{o['operationId']} success envelope is not closed with success, data, meta required")
            for p, s in reach(d, rt):
                if (s.get("type") == "object" or "properties" in s) and s.get("additionalProperties") is not False:
                    open_objs.add(p or "(inline)")
    for k in ("ApiError", "ApiMeta", "ErrorDetails", "EventEnvelope"):
        s = d["components"]["schemas"][k]
        if s.get("additionalProperties") is not False:
            e.append(f"{k} is open")
    if open_objs:
        e.append(f"open object schemas: {sorted(open_objs)[:8]}")
    return e


def c_idempotency(c):
    d, e = c.doc, []
    prof = d.get("x-i02-idempotency-profile") or {}
    if prof.get("header") != "Idempotency-Key" or prof.get("retentionHours") != 24:
        e.append("idempotency profile missing or not Idempotency-Key / 24 hours")
    required = []
    for pth, m, o in operations(d):
        idem = o["x-idempotency"]
        has = any(deref(d, p).get("name") == "Idempotency-Key" for p in o.get("parameters", []))
        if m != "get" and "required" not in idem:
            e.append(f"{o['operationId']} mutating without an idempotency declaration")
        if idem["required"]:
            required.append(o["operationId"])
            if not has:
                e.append(f"{o['operationId']} requires a key but has no header parameter")
            if m == "get":
                e.append(f"{o['operationId']} GET requires a key")
            if o["x-status"] == "complete":
                for need in ("400", "409", "422"):
                    if need not in o["responses"]:
                        e.append(f"{o['operationId']} lacks {need}")
                ok = [r for st, r in responses_of(d, o) if st.startswith("2")]
                if not all("Idempotent-Replayed" in r.get("headers", {}) for r in ok):
                    e.append(f"{o['operationId']} success lacks Idempotent-Replayed")
        else:
            if has:
                e.append(f"{o['operationId']} declares no key but has the header")
            if not idem.get("reason"):
                e.append(f"{o['operationId']} needs no key but gives no reason")
            for st, r in responses_of(d, o):
                if "Idempotent-Replayed" in r.get("headers", {}):
                    e.append(f"{o['operationId']} {st} carries Idempotent-Replayed without a key")
    if len(required) != 10:
        e.append(f"{len(required)} operations require a key; the document says 10")
    return e


def c_permissions(c):
    d, e = c.doc, []
    data = c.src["data"]
    rows = re.findall(r"^\| `(PERM-I02-\d{3})` \| (.+?) \|", data, re.M)
    design = {i for i, _ in rows}
    keys = {i: k.strip("`") for i, k in rows if re.fullmatch(r"`[a-z.\-]+`", k)}
    root_keys = d.get("x-i02-permission-keys", {})
    if root_keys != {i: "library_circulation:" + k for i, k in keys.items() if i <= "PERM-I02-015"}:
        e.append("x-i02-permission-keys differs from PERM-I02-001 to 015 of the data design")
    sets = d.get("x-i02-permission-sets", {})
    for ids in sets.values():
        for i in ids:
            if i not in root_keys:
                e.append(f"permission set holds unknown {i}")
    consumer = {}
    for pth, m, o in operations(d):
        xp = o.get("x-permission")
        if not xp:
            e.append(f"{o['operationId']} lacks x-permission")
            continue
        if xp["mode"] not in ("all", "any", "any-held", "anonymous"):
            e.append(f"{o['operationId']} unknown permission mode {xp['mode']}")
        ids = list(xp.get("ids", []))
        if xp["mode"] == "any-held":
            if xp.get("set") not in sets:
                e.append(f"{o['operationId']} any-held without a known set")
            ids = list(sets.get(xp.get("set"), []))
        if xp["mode"] == "anonymous" and (o["x-actor"] != "A" or ids != ["PERM-I02-017"]):
            e.append(f"{o['operationId']} anonymous mode misuse")
        cond = xp.get("conditional")
        if cond:
            ids += cond["ids"]
        for i in ids:
            if i not in design:
                e.append(f"{o['operationId']} permission {i} is not in PERM-I02")
            if xp["mode"] != "any-held":  # a set grants no key a consumer of its own
                consumer.setdefault(i, set()).add(o["x-api-id"])
    pmap = d["x-i02-perm-map"]
    if set(pmap) != design:
        e.append(f"x-i02-perm-map ids differ from the data design: {sorted(set(pmap) ^ design)}")
    for pid, v in pmap.items():
        if "api" in v and set(v["api"]) != consumer.get(pid, set()):
            e.append(f"{pid} map {sorted(v['api'])} but operations require it in {sorted(consumer.get(pid, set()))}")
        if "na" in v and consumer.get(pid):
            e.append(f"{pid} is N/A in the map but {sorted(consumer[pid])} require it")
        if "api" not in v and "na" not in v:
            e.append(f"{pid} neither mapped nor N/A")
    return e


def c_public(c):
    d, e = c.doc, []
    cors = ("access-control-allow-origin", "vary", "access-control-expose-headers")
    for pth, m, o in operations(d):
        public = o["x-actor"] == "A"
        for st, r in responses_of(d, o):
            hn = {h.lower() for h in r.get("headers", {})}
            if "set-cookie" in hn:
                e.append(f"{o['operationId']} {st} sets a cookie")
            if public:
                is_404 = st == "404"
                if not is_404 and not all(h in hn for h in cors) and st != "default":
                    e.append(f"{o['operationId']} {st} lacks CORS headers {sorted(set(cors) - hn)}")
                if is_404 and "access-control-allow-origin" in hn:
                    e.append(f"{o['operationId']} 404 for an unverified host carries Access-Control-Allow-Origin")
                for mt in r.get("content", {}).values():
                    for p, s in reach(d, mt["schema"]):
                        for pn in s.get("properties", {}):
                            if PUBLIC_FORBIDDEN.search(pn):
                                e.append(f"{o['operationId']} {st} schema property {pn}")
                    for en, ex in mt.get("examples", {}).items():
                        sv = json.dumps(ex["value"])
                        for tok in ("Siswa", "Guru", "membership", "dueOn", "copyCode", "actorRef", "loanId"):
                            if tok in sv:
                                e.append(f"{o['operationId']} {st} {en} holds {tok}")
            else:
                if any(h.startswith("access-control") for h in hn):
                    e.append(f"{o['operationId']} {st} staff response with CORS headers")
                if "cache-control" not in hn:
                    e.append(f"{o['operationId']} {st} staff response without Cache-Control")
    return e


def c_privacy(c):
    d, e = c.doc, []
    for k, s in d["components"]["schemas"].items():
        for p, sub in reach(d, {"$ref": f"#/components/schemas/{k}"}):
            for pn in sub.get("properties", {}):
                if PROFILING.search(pn):
                    e.append(f"schema {k} property {pn} looks like an amount or a profiling field")
    for k in ("LoanOpenedPayload", "LoanClosedPayload", "CopyStatusChangedPayload", "CopyRegisteredPayload"):
        for pn in d["components"]["schemas"][k]["properties"]:
            if re.search(r"member|membership|due|staff|actor|principal|name", pn, re.I):
                e.append(f"event payload {k} holds {pn}")
    for pth, m, o in operations(d):
        for p in o.get("parameters", []):
            p = deref(d, p)
            if p["in"] == "path" and p["schema"].get("format") != "uuid":
                e.append(f"{o['operationId']} path parameter {p['name']} is not an opaque uuid")
            if p["in"] in ("path", "query") and re.search(r"code|name|key", p["name"], re.I) and p["name"] not in ("kind", "listKind"):
                e.append(f"{o['operationId']} puts {p['name']} in the URL")
    return e


def c_events(c):
    d, e = c.doc, []
    evs = d["x-i02-events"]
    ids = [x["id"] for x in evs]
    if ids != [f"EVT-I02-{i:03d}" for i in range(1, len(ids) + 1)]:
        e.append(f"event ids {ids}")
    names = d["components"]["schemas"]["EventEnvelope"]["properties"]["eventName"]["enum"]
    if sorted(names) != sorted(x["name"] for x in evs):
        e.append("EventEnvelope.eventName enum differs from the events")
    emitted = {}
    for api, (pth, m, o) in c.ops.items():
        for ev in o["x-emits"]:
            emitted.setdefault(ev, set()).add(api)
    for x in evs:
        if not x.get("producerOperations") or not x.get("producerAlg"):
            e.append(f"event {x['id']} has no producer")
        if not x.get("consumers"):
            e.append(f"event {x['id']} has no consumer")
        if x["payloadSchema"] not in d["components"]["schemas"]:
            e.append(f"event {x['id']} payload schema missing")
        if set(x["producerOperations"]) != emitted.get(x["id"], set()):
            e.append(f"event {x['id']} producers {x['producerOperations']} differ from x-emits of the operations")
        if x["example"]["eventName"] != x["name"]:
            e.append(f"event {x['id']} example names another event")
    for ev in emitted:
        if ev not in ids:
            e.append(f"operation emits unknown {ev}")
    return e


def c_maps(c):
    d, e = c.doc, []
    ux = c.src["ux"]
    dn = set(re.findall(r"^\| (DN-I02-\d\d) \|", ux, re.M))
    ui = set(re.findall(r"^\| (UI-I02-\d{3}) \|", ux, re.M))
    for name, source in (("x-i02-dn-map", dn), ("x-i02-ui-map", ui)):
        m = d[name]
        if set(m) != source:
            e.append(f"{name} differs from the UX document: {sorted(set(m) ^ source)}")
        for k, v in m.items():
            if not v.get("api") and not v.get("na"):
                e.append(f"{name} {k} neither mapped nor N/A")
            for a in v.get("api", []):
                if a not in c.ops:
                    e.append(f"{name} {k} names unknown {a}")
    return e


def c_obligations(c):
    d, e = c.doc, []
    co = [x["id"] for x in d["x-i02-consumer-obligations"]]
    if co != [f"CO-I02-{i:02d}" for i in range(1, len(co) + 1)]:
        e.append(f"obligation ids {co}")
    used = set()
    for api, (pth, m, o) in c.ops.items():
        for x in o["x-consumer-obligations"]:
            used.add(x)
            if x not in co:
                e.append(f"{api} names unknown {x}")
    if set(co) - used:
        e.append(f"obligations without an operation: {sorted(set(co) - used)}")
    return e


def c_trace_ids(c):
    d, e = c.doc, []
    s = c.src
    REQ = set(re.findall(r"^\| (REQ-I02-\d{3}) \|", s["prd"], re.M))
    THR = set(re.findall(r"^\| (THR-I02-\d{3}) \|", s["thr"], re.M))
    UI = set(re.findall(r"^\| (UI-I02-\d{3}) \|", s["ux"], re.M))
    ALG = set(re.findall(r"^#### (ALG-I02-\d{3})", s["data"], re.M))
    TBL = set(re.findall(r"`(TBL-I02-\d{3})`", s["data"]))
    TST = set(re.findall(r"^\| (TST-I02-\d{3}) \|", s["prd"], re.M))
    TSTDM = set(re.findall(r"`(TST-I02-DM-\d{3})`", s["data"]))
    TSTAPI = set(re.findall(r"^\| (TST-I02-API-\d{3}) \|", s["con"], re.M))
    for api, (pth, m, o) in c.ops.items():
        t = o["x-trace"]
        try:
            for key, pre, src in (("req", "REQ-I02-", REQ), ("thr", "THR-I02-", THR), ("ui", "UI-I02-", UI),
                                  ("alg", "ALG-I02-", ALG), ("tbl", "TBL-I02-", TBL)):
                for i in expand(t[key], pre) - src:
                    e.append(f"{api} x-trace {key}: {i} does not exist")
            for i in expand_tst(t["tst"]) - (TST | TSTDM | TSTAPI):
                e.append(f"{api} x-trace tst: {i} does not exist")
        except ValueError as ex:
            e.append(f"{api}: {ex}")
    return e


def c_document(c):
    """The companion document against the contract."""
    d, e = c.doc, []
    s = c.src
    con = s["con"]
    prd = s["prd"]
    REQ = set(re.findall(r"^\| (REQ-I02-\d{3}) \|", prd, re.M))
    # catalogue
    cat = re.findall(r"^\| (API-I02-\d{3}) \| (GET|POST|PATCH) `(.*?)` \| `(.*?)` \| (\w) \| (.*?) \| (.*?) \| (.*?) \| (complete|outline) \|", con, re.M)
    if len(cat) != len(c.ops):
        e.append(f"catalogue has {len(cat)} rows for {len(c.ops)} operations")
    for a, m, p, oid, act, perm, idem, cls, st in cat:
        if a not in c.ops:
            e.append(f"catalogue names unknown {a}")
            continue
        pth, meth, o = c.ops[a]
        if (p, m, oid, act, st) != (pth, meth.upper(), o["operationId"], o["x-actor"], o["x-status"]):
            e.append(f"{a} catalogue row differs from the contract")
        if (idem == "required") != o["x-idempotency"]["required"]:
            e.append(f"{a} idempotency column")
        xp = o["x-permission"]
        if xp["mode"] != "any-held":
            ids = set(re.findall(r"PERM-I02-\d{3}", perm))
            if ids != set(xp["ids"]) | set(xp.get("conditional", {}).get("ids", [])):
                e.append(f"{a} permission column {sorted(ids)}")
    m = re.search(r"Counts: (\d+) operations on (\d+) paths; (\d+) `complete`, (\d+) `outline`", con)
    ops = list(c.ops.values())
    if not m or tuple(map(int, m.groups())) != (len(ops), len(d["paths"]), sum(o["x-status"] == "complete" for _, _, o in ops),
                                                   sum(o["x-status"] == "outline" for _, _, o in ops)):
        e.append("the counts sentence of section 4 differs from the contract")
    # 12.1 / 12.2 / 13
    sec = con.split("**12.1")[1].split("**12.2")[0]
    seen = set()
    traced = set()
    for a, req, thr, ui in re.findall(r"^\| (API-I02-\d{3}) \| (.*?) \| (.*?) \| (.*?) \|$", sec, re.M):
        seen.add(a)
        t = c.ops[a][2]["x-trace"] if a in c.ops else None
        if t is None:
            e.append(f"12.1 names unknown {a}")
            continue
        for key, pre, cell in (("req", "REQ-I02-", req), ("thr", "THR-I02-", thr), ("ui", "UI-I02-", ui)):
            if expand(cell, pre) != expand(t[key], pre):
                e.append(f"{a} 12.1 {key} differs from x-trace")
        traced |= expand(req, "REQ-I02-")
    if seen != set(c.ops):
        e.append("12.1 does not list every operation")
    sec2 = con.split("**12.2")[1].split("**12.3")[0]
    for a, tbl, perm, alg, evt, tst in re.findall(r"^\| (API-I02-\d{3}) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$", sec2, re.M):
        t = c.ops[a][2]["x-trace"]
        if expand(tbl, "TBL-I02-") != expand(t["tbl"], "TBL-I02-") or expand(alg, "ALG-I02-") != expand(t["alg"], "ALG-I02-"):
            e.append(f"{a} 12.2 tables or algorithms differ from x-trace")
        if expand_tst(tst) != expand_tst(t["tst"]):
            e.append(f"{a} 12.2 tests differ from x-trace")
        ev = {f"EVT-I02-{x}" for x in re.findall(r"\d{3}", evt)}
        if ev != set(c.ops[a][2]["x-emits"]):
            e.append(f"{a} 12.2 events differ from x-emits")
    na = set(re.findall(r"^\| (REQ-I02-\d{3}) \| N/A", con, re.M))
    if REQ - traced - na:
        e.append(f"requirements neither traced nor N/A: {sorted(REQ - traced - na)}")
    if traced & na:
        e.append(f"requirements both traced and N/A: {sorted(traced & na)}")
    if (traced | na) - REQ:
        e.append(f"unknown requirements: {sorted((traced | na) - REQ)}")
    tests = re.findall(r"^\| (TST-I02-API-\d{3}) \| (.*?) \| (.*?) \| ([\d, ]+) \| (\w) \| (\w+) \|$", con, re.M)
    if [t[0] for t in tests] != [f"TST-I02-API-{i:03d}" for i in range(1, len(tests) + 1)]:
        e.append("TST-I02-API ids are not contiguous")
    tmap = {}
    for tid, rq, g, apis, lv, status in tests:
        if status != "NOT_RUN":
            e.append(f"{tid} is {status}, not NOT_RUN")
        for r in re.findall(r"\d+", rq):
            if f"REQ-I02-{int(r):03d}" not in REQ:
                e.append(f"{tid} names unknown REQ {r}")
        tmap[tid] = {f"API-I02-{int(n):03d}" for n in re.findall(r"\d+", apis)}
    for a, (pth, meth, o) in c.ops.items():
        listed = {x for x in expand_tst(o["x-trace"]["tst"]) if x.startswith("TST-I02-API-")}
        named = {t for t, aps in tmap.items() if a in aps}
        if listed != named:
            e.append(f"{a} x-trace tests {sorted(listed ^ named)} differ from the table of section 13")
    cc = re.findall(r"^\| (CC-I02-\d{3}) \|.*\| (NOT_RUN|BLOCKED) \|$", con, re.M)
    if len(cc) != len(re.findall(r"^\| CC-I02-\d{3} \|", con, re.M)):
        e.append("a consumer case is neither NOT_RUN nor BLOCKED")
    # RSN table and section 5 maps
    for r in d["x-i02-rsn-map"]:
        if not re.search(rf"^\| {r['rsn']} \| `{r['code']}` \| {r['http']} \|", con, re.M):
            e.append(f"section 6 row of {r['rsn']} differs from the map")
    for name in ("x-i02-dn-map", "x-i02-ui-map", "x-i02-perm-map"):
        for k, v in d[name].items():
            row = re.search(rf"^\| {k} \| (.*?) \| (.*?) \|$", con, re.M)
            if not row:
                e.append(f"section 5 lacks {k}")
            elif ("api" in v and row[1] != ", ".join(v["api"])) or ("na" in v and not row[1].startswith("N/A")):
                e.append(f"section 5 row {k} differs from {name}")
    # defined identifiers
    for kind, pat in (("BLK-I02-API", r"^\| (BLK-I02-API-\d\d) \|"), ("OQ-I02-API", r"^\| (OQ-I02-API-\d\d) \|"),
                      ("EV-I02-API", r"^\| (EV-I02-API-\d\d) \|"), ("CD-I02-API", r"^\| (CD-I02-API-\d\d) \|"),
                      ("RLC-I02", r"^\| (RLC-I02-\d\d)")):
        defined = set(re.findall(pat, con, re.M))
        for x in set(re.findall(rf"{kind}-\d\d", con)) - defined:
            e.append(f"{x} is used but not defined")
    for x in set(re.findall(r"CO-I02-\d\d", con)) - {y["id"] for y in d["x-i02-consumer-obligations"]}:
        e.append(f"{x} is used but not defined")
    for x in set(re.findall(r"EVT-I02-\d{3}", con)) - {y["id"] for y in d["x-i02-events"]}:
        e.append(f"{x} is used but not defined")
    # table cells
    for i, line in enumerate(con.split("\n"), 1):
        if line.startswith("|") and any(len(cell) > 300 for cell in line.split("|")):
            e.append(f"line {i} has a table cell over 300 characters")
    return e


def c_return_shape(c):
    """Option 1b of OQ-I02-18 (CANDIDATE): a return or lost request names the copy and the loan the screen saw."""
    d, e = c.doc, []
    for api, op in (("API-I02-004", "returnCopy"), ("API-I02-005", "recordCopyLost")):
        pth, m, o = c.ops[api]
        if o["operationId"] != op or not re.fullmatch(r"/api/v1/library/copies/\{copyId\}/(return|lost)", pth):
            e.append(f"{api} is not {op} under /copies/{{copyId}}")
        sch = deref(d, o["requestBody"]["content"]["application/json"]["schema"])
        if "expectedLoanId" not in sch.get("required", []):
            e.append(f"{api} request does not require expectedLoanId")
        for st, r in responses_of(d, o):
            for en, ex in r.get("content", {}).get("application/json", {}).get("examples", {}).items():
                if "NO_ACTIVE_LOAN" in json.dumps(ex["value"]):
                    break
            else:
                continue
            break
        else:
            e.append(f"{api} has no NO_ACTIVE_LOAN example")
        req = o["requestBody"]["content"]["application/json"]["examples"]
        if not any(v["value"].get("expectedLoanId") is None for v in req.values()):
            e.append(f"{api} has no request example with expectedLoanId null (copy without an active loan)")
        for k in deref(d, o["requestBody"]["content"]["application/json"]["schema"]).get("properties", {}):
            if re.search(r"member", k, re.I):
                e.append(f"{api} request holds a member field")
    for pth, m, o in operations(d):
        if "/loans/{" in pth:
            e.append(f"{o['operationId']} is still addressed by a loan id in the path")
    cond = [p for p, n in walk(d["components"]["schemas"]) if isinstance(n, dict) and "damaged" in (n.get("enum") or [])
            and p.split("/")[1] in ("ReturnRequest", "LateEntryRequest")]
    wrong = [p for p, n in walk(d["components"]["schemas"]) if isinstance(n, dict) and "damaged" in (n.get("enum") or [])
             and p.split("/")[1].endswith("Request") and p.split("/")[1] not in ("ReturnRequest", "LateEntryRequest")]
    if wrong or not cond:
        e.append(f"REQ-I02-020: damaged is an input outside a return: {wrong}")
    return e


CHECKS = [
    ("SPC-I02-01", "header, not-registered statement, hosts under example.test, path prefix", c_header),
    ("SPC-I02-02", "every $ref resolves and every component is referenced", c_refs),
    ("SPC-I02-03", "operations: ids, actors, security, servers, path parameters, required extensions", c_operations),
    ("SPC-I02-04", "refusals use the ApiError envelope, an AWBMS code of the right status and category, headers and examples", c_errors),
    ("SPC-I02-05", "reason codes: PRD names, map, examples, x-rsn, overridable", c_reasons),
    ("SPC-I02-06", "examples validate against their schemas (Draft 2020-12)", c_examples),
    ("SPC-I02-07", "example linkage: x-request and x-parameters name existing request examples and parameters", c_linkage),
    ("SPC-I02-08", "participant and staff schemas and envelopes are closed", c_closed),
    ("SPC-I02-09", "idempotency: profile, header, replay header and status set, reasons for operations without a key", c_idempotency),
    ("SPC-I02-10", "permissions exist in PERM-I02 of the data design, keys match, map agrees with the operations", c_permissions),
    ("SPC-I02-11", "public safety: no member data, CORS headers on every verified-origin response, cache and cookies", c_public),
    ("SPC-I02-12", "privacy: no amount or profiling field, no member reference in events, opaque ids, no code in a URL", c_privacy),
    ("SPC-I02-13", "data-need and screen maps cover the UX document", c_maps),
    ("SPC-I02-14", "events: producers, consumers, payload schemas, envelope validation", c_events),
    ("SPC-I02-15", "consumer obligations are defined and used", c_obligations),
    ("SPC-I02-16", "x-trace identifiers exist in the source documents", c_trace_ids),
    ("SPC-I02-17", "the companion document agrees with the contract (catalogue, traces, tests, maps, ids, requirement coverage)", c_document),
    ("SPC-I02-18", "return and lost name the copy and the expected loan; damage only inside a return (OQ-I02-18 option 1b)", c_return_shape),
]


def run_checks(ctx, quiet=False):
    failed = []
    for cid, title, fn in CHECKS:
        try:
            errs = fn(ctx)
        except Exception as ex:  # a broken file must fail the check, not crash it
            errs = [f"check aborted: {type(ex).__name__}: {str(ex)[:140]}"]
        if errs:
            failed.append(cid)
            if not quiet:
                print(f"FAIL {cid}: {title}")
                for x in errs[:12]:
                    print(f"  - {x}")
                if len(errs) > 12:
                    print(f"  ... {len(errs) - 12} more")
        elif not quiet:
            extra = f" ({ctx.n_examples} examples)" if cid == "SPC-I02-06" else ""
            print(f"PASS {cid}: {title}{extra}")
    return failed


def load(path, docs):
    del DUPLICATE_KEYS[:]
    with open(path, encoding="utf-8") as fh:
        doc = yaml.load(fh, Loader=UniqueKeyLoader)
    names = {"prd": "I02-DISCOVERY-PRD.md", "thr": "I02-THREAT-PRIVACY.md", "ux": "I02-UX-PROTOTYPE-UXT.md",
             "data": "I02-DATA-ACCESS-ALGORITHMS.md", "con": "I02-CONTRACT-MOCK.md"}
    src = {}
    for k, n in names.items():
        with open(os.path.join(docs, n), encoding="utf-8") as fh:
            src[k] = fh.read()
    return doc, src


def mutations():
    def drop_perm(d):
        for pth, m, o in operations(d):
            if o["x-api-id"] == "API-I02-008":
                del o["x-permission"]

    def no_consumer(d):
        for ev in d["x-i02-events"]:
            if ev["id"] == "EVT-I02-003":
                ev["consumers"] = []

    def bad_date(d):
        for pth, m, o in operations(d):
            if o["operationId"] == "returnCopy":
                continue
            for st, r in o["responses"].items():
                rr = deref(d, r)
                for en, ex in rr.get("content", {}).get("application/json", {}).get("examples", {}).items():
                    v = ex["value"]
                    if v.get("success") and isinstance(v["data"], dict) and "dueOn" in v["data"]:
                        v["data"]["dueOn"] = "17-12-2026"
                        return

    def wrong_code(d):
        for pth, m, o in operations(d):
            for st, r in o["responses"].items():
                rr = deref(d, r)
                if st == "422":
                    for ex in rr["content"]["application/json"]["examples"].values():
                        if ex["value"]["error"]["code"] == "UNPROCESSABLE":
                            ex["value"]["error"]["code"] = "REQUEST_CONFLICT"
                            return

    def open_envelope(d):
        d["components"]["schemas"]["ApiError"]["additionalProperties"] = True

    def member_in_public(d):
        o = d["paths"]["/api/v1/public/library/availability"]["get"]
        ex = o["responses"]["200"]["content"]["application/json"]["examples"]["page"]
        ex["value"]["data"]["items"][0]["catalogue"]["creatorDisplay"] = "Siswa Contoh A"

    def drop_expected(d):
        sch = d["components"]["schemas"]["ReturnRequest"]
        sch["required"] = [x for x in sch["required"] if x != "expectedLoanId"]

    def drop_key_param(d):
        for pth, m, o in operations(d):
            if o["operationId"] == "lendCopy":
                o["parameters"] = [p for p in o["parameters"] if not p.get("$ref", "").endswith("IdempotencyKey")]

    def drop_cors(d):
        r = d["components"]["responses"]["PublicRateLimited"]
        del r["headers"]["Access-Control-Allow-Origin"]

    return [
        ("an operation without x-permission", drop_perm, "SPC-I02-10"),
        ("an event without a consumer", no_consumer, "SPC-I02-14"),
        ("an example with a malformed date", bad_date, "SPC-I02-06"),
        ("a refusal example with a code of another status", wrong_code, "SPC-I02-04"),
        ("an open error envelope", open_envelope, "SPC-I02-08"),
        ("a member name in a public example", member_in_public, "SPC-I02-11"),
        ("a return request that does not require expectedLoanId", drop_expected, "SPC-I02-18"),
        ("a required idempotency key without its header parameter", drop_key_param, "SPC-I02-09"),
        ("a public refusal without a CORS header", drop_cors, "SPC-I02-11"),
    ]


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = [a for a in argv[1:] if a.startswith("--")]
    if len(args) > 2 or any(f != "--self-test" for f in flags):
        print(__doc__)
        return 2
    path = args[0] if args else os.path.join(HERE, "i02-circulation.openapi.yaml")
    docs = args[1] if len(args) > 1 else os.path.dirname(HERE)
    try:
        doc, src = load(path, docs)
    except Exception as ex:
        print(f"FAIL SPC-I02-00: cannot read the inputs: {type(ex).__name__}: {str(ex)[:160]}")
        return 1
    print(f"file: {os.path.relpath(path)}")
    print(f"operations: {sum(1 for _ in operations(doc))}; paths: {len(doc['paths'])}; component schemas: {len(doc['components']['schemas'])}")
    ctx = Ctx(doc, src)
    failed = run_checks(ctx)
    if DUPLICATE_KEYS:
        failed.append("SPC-I02-00")
        print(f"FAIL SPC-I02-00: duplicate mapping keys {DUPLICATE_KEYS[:5]}")
    n = len(CHECKS) + 1
    print(f"SUMMARY: {n - len(failed)} passed, {len(failed)} failed ({', '.join(failed) or 'none'})")
    rc = 1 if failed else 0
    if "--self-test" in flags:
        print("SELF-TEST: each mutation is applied to an in-memory copy and must fail the named check")
        misses = 0
        for title, fn, expect in mutations():
            d2 = copy.deepcopy(doc)
            fn(d2)
            got = run_checks(Ctx(d2, src), quiet=True)
            hit = expect in got
            misses += 0 if hit else 1
            print(f"  {'FAIL as intended' if hit else 'NOT DETECTED'}: {title} -> {expect} (failed: {', '.join(got) or 'none'})")
        print(f"SELF-TEST SUMMARY: {len(mutations()) - misses} of {len(mutations())} mutations detected")
        if misses:
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
