# I02 School Library Circulation and Membership: API Contract Candidate, Consumer Cases and Mock Plan

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #6 | Lifecycle step(s): 8

Document Changeset: I02-05

Evidence baseline: AWSS main `8c6b218` (includes PRs #34 to #38; read 2026-12-10): [PRD](I02-DISCOVERY-PRD.md) v0.4.0, [threat and privacy analysis](I02-THREAT-PRIVACY.md) v0.4.0, [UX document](I02-UX-PROTOTYPE-UXT.md) v0.2.0 (v0.2.2 after the alignment of section 15), [data design](I02-DATA-ACCESS-ALGORITHMS.md) v0.2.0 (v0.2.2 after the same alignment), [DECISIONS.md](../../DECISIONS.md) v0.3.1 (`DEC-001` to `DEC-012` and its "Upstream dispositions", which record AWBMS ADR-0022 at merge `31457d0`; the upstream text itself was not re-read), [ADR-0001](../../ADR-0001-RUST-BACKEND.md), the [admission and frontend compatibility document](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (step 8 contract document v0.1.2, the OpenAPI and AsyncAPI drafts, ADR-0011, ADR-0016, ADR-0018; read through the local object database, 2026-12-10). AWBMS main after `63c018a` was not read. Nothing was run against any AWBMS service: none exists. No process owner, security reviewer or frontend maintainer has reviewed this document.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document is lifecycle step 8 for pilot slice I02 (school library circulation: lending a physical copy to a member and recording its return; OPAC means the online public catalogue). It turns the screens, data needs, permissions, refusal reasons and algorithms of steps 2 to 7 into a candidate API contract, defines the rules a consuming screen must honour, plans the generated mock, and records which specification checks were actually executed. The contract is a proposal that the AWBMS maintainers may accept, change or reject; it is not a decision of any kind.

**What it contains.** An operation catalogue `API-I02-001` to `021` (section 4) with the machine-readable candidate [`contracts/i02-circulation.openapi.yaml`](contracts/i02-circulation.openapi.yaml) (OpenAPI 3.1); mappings of every data need, screen, permission and refusal reason (sections 5 and 6); idempotency and the stale-return candidate (section 7); tenant, session, CSRF, CORS and revocation rules (section 8); cache, pagination and rate-limit rules (section 9); events `EVT-I02-001` to `004` (section 10); consumer contract cases `CC-I02-001` to `018` (section 11); traces (section 12); contract tests `TST-I02-API-001` to `041`, all `NOT_RUN` (section 13); the mock plan and the executed specification checks (section 14) with the check script [`contracts/check_i02_circulation_contract.py`](contracts/check_i02_circulation_contract.py); alignment edits to two sibling documents (section 15); open questions `OQ-I02-API-01` to `10` and blockers `BLK-I02-API-01` to `13`.

**Non-goals.** No product code, no registration of any endpoint, no change of any AWBMS document, no frozen contract, no generated mock server, no usability result, no Gate 9 decision (issue #7). The contract describes an HTTP API that does not exist. Guardian, student and teacher views are out of the first slice (PRD section 4), so no persona-app operation is defined.

**Relationships.** Upstream: the PRD (`REQ-I02-`, `RSN-I02-`, `PAR-I02-`), the threat analysis (`THR-I02-`, `OPR-I02-`, `AUD-I02-`), the UX document (`UI-I02-`, `DN-I02-`, `MSG-I02-`, `DR-I02-`), the data design (`TBL-I02-`, `PERM-I02-`, `RLS-I02-`, `ALG-I02-`, `INV-I02-`, `TST-I02-DM-`), and the AWBMS step 8 conventions. Downstream: issue #7 (Gate 9 treats a missing or unreviewed contract as No-Go) and, only after the applicable Gate 9, implementation issues at the owner repository. Placement follows `DEC-006`: the library is a candidate INTERNAL AWBMS module, so AWBMS is the sole backend (`DEC-001`); admission stays `PENDING` (`BLK-I02-API-01`).

## 2. Evidence and sources

All AWBMS statements were read at the pin through its object database on 2026-12-10; the links point to the same commit and were not fetched. No external web reference is cited in this document.

| ID | Source | What it supports | Status |
| --- | --- | --- | --- |
| EV-I02-API-01 | [AWBMS step 8 contract document v0.1.2](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/specs/AWBMS-CONTRACTS-STEP-8.md), sections 2, 4, 5, 7, 8, 10 | Envelope, `ApiError` taxonomy of 16 codes, idempotency header and outcomes, limits, tenant carriers, consumer obligations `CO-01` to `CO-17`, example-replay mock, event envelope | VERIFIED at `63c018a`; the AWBMS document is itself a draft |
| EV-I02-API-02 | [AWBMS OpenAPI draft](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/contracts/awbms/openapi/awbms-api.openapi.yaml) | Style: extension vocabulary, `components` layout, example per response | VERIFIED at `63c018a`; style only, nothing copied |
| EV-I02-API-03 | [AWBMS AsyncAPI draft](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/contracts/awbms/asyncapi/awbms-events.asyncapi.yaml) | Outbox event envelope, at-least-once delivery, dedup on `(consumer, id)` | VERIFIED at `63c018a` |
| EV-I02-API-04 | [AWBMS ADR-0016](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0016-step-7-algorithm-decisions.md) group A | Broker session handoff: consumer server holds the token, browser holds the consumer cookie, no AWBMS cookie, no CSRF surface in AWBMS | VERIFIED at `63c018a` |
| EV-I02-API-05 | [AWBMS ADR-0011](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0011-rate-limit-failure-posture-per-endpoint-class.md) | Failure posture per endpoint class (sensitive closed, public read open with a degraded limit, telemetry dropped) | VERIFIED at `63c018a`; no measured value exists |
| EV-I02-API-06 | [AWBMS ADR-0018](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0018-step-8-contract-decisions.md) group A | Mock approach: example-replay from a fixture generated from the contract, with a drift check | VERIFIED at `63c018a` |
| EV-I02-API-07 | [Admission document](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md) section E | Frontend verdicts: Astro `compatible for frozen content paths only`, `requires decision` for school flows; Lynx `requires decision`; admin surface `requires decision`; broker not built | VERIFIED (AWSS main, 2026-12-10) |

## 3. Contract conventions (CANDIDATE)

Every row is a proposal. "AWBMS" means the draft at `63c018a`.

| ID | Convention | Basis |
| --- | --- | --- |
| CD-I02-API-01 | The contract file is `contracts/i02-circulation.openapi.yaml` beside this document, `info.version` `0.2.0-candidate`; it states in its description that it is not registered, not frozen and not an AWBMS contract. Module key `library_circulation` is a candidate name only. | Issue #6 ("do not register endpoints"); `DEC-006` |
| CD-I02-API-02 | Success envelope `{success: true, data, meta}`; error envelope `{success: false, error: {code, message, category, details}, meta}`, a local copy of the AWBMS shape. `error.code` is always one of the 16 existing AWBMS codes; no code is added. The local schemas are closed (note below). | EV-I02-API-01 section 2.2, 4 |
| CD-I02-API-03 | The I02 reason code (`RSN-I02-nn` name) travels in `error.details.reason` for the refusals that need one; for the others the AWBMS status and code carry it (section 6). `details.overridable` is computed by the service. | `REQ-I02-007`; AWBMS `UNPROCESSABLE` carries a coded `details.reason` |
| CD-I02-API-04 | Paths are `/api/v1/library/...` for staff and `/api/v1/public/library/...` for the anonymous OPAC. They are proposals, not allocations. | AWBMS path style |
| CD-I02-API-05 | Member and copy codes travel in a request body, never in a URL; ids in paths are opaque UUIDs. Lookups that carry a code are therefore `POST`. | `DR-I02-11`, `THR-I02-020` |
| CD-I02-API-06 | Idempotency follows AWBMS: header `Idempotency-Key` (1 to 128 characters of `[A-Za-z0-9_:.-]`), 24 hours, only 2xx outcomes stored and replayed, `Idempotent-Replayed: true` on a replay. | `REQ-I02-005`, `006`, `067`; EV-I02-API-01 section 5.1 |
| CD-I02-API-07 | A return or lost request names the copy in the path and, in `expectedLoanId`, the active loan the screen saw (`null` when none). Another or no active loan is refused `NO_ACTIVE_LOAN` and recorded. Option 1b of `OQ-I02-18`, decided by the owner (`DEC-015`, section 7); not frozen. | `REQ-I02-017`, `030`, `068`; PRD `OQ-I02-18` |
| CD-I02-API-08 | Operations are `complete` (every status with examples) or `outline` (path, actor, permission, idempotency, trace, request schema, one request and one success example, and the generic refusal response `OutlineError`; no per-status refusals). Outline is used where step 4 has no screen. | AWBMS `x-awbms-status` practice |
| CD-I02-API-09 | Staff operations have no browser origin: only the consumer server (broker) calls them. Only the OPAC operation is called from a browser. | AWBMS ADR-0016, `CO-17` |
| CD-I02-API-10 | No operation records damage outside a return, exports member data, reads the audit or returns a borrower with a copy. | `REQ-I02-020`, `048`, `054`; `OPR-I02-03` |
| CD-I02-API-11 | The OPAC operation returns availability only. Title search belongs to I01 and is not defined here. | `BLK-I02-06`; `OPR-I02-02` |
| CD-I02-API-12 | `x-permission` `mode` is `all`, `any` (one listed key suffices), `any-held` (a named set of keys, here I02 keys 001 to 015) or `anonymous`. AWBMS defines only `all`; `any` and `any-held` are a proposed extension (`BLK-I02-API-10`). | AWBMS `x-awbms-permission-grammar`; `RLS-I02-003` |

The local `ApiError`, `ErrorDetails` and event envelope are closed (`additionalProperties: false`) so that a lint finds a stray field. The AWBMS `ErrorDetails` is open and its code list is additive, so an AWBMS client treats an unknown code as its HTTP status class; the closure is a property of this candidate file only.

The file carries these extensions: `x-api-id`, `x-actor` (`H` staff session through the broker, `A` anonymous), `x-permission` (`mode` and `ids` of `PERM-I02-`, or a named `set`; the keys are in the root `x-i02-permission-keys`), `x-idempotency` (`required`, or `required: false` with the reason; the behaviour is the root `x-i02-idempotency-profile`), `x-rsn` (refusal reasons the operation can return), `x-status`, `x-admission-class` (`EC-A` or `EC-R`), `x-trace` (`req`, `thr`, `ui`, `tbl`, `alg`, `tst` as the compact lists of section 12), `x-emits`, `x-consumer-obligations`; per example `x-request`, `x-parameters`, `x-headers`; at the root `x-i02-actor-classes` (tenant binding and cache per actor), `x-i02-idempotency-profile`, `x-i02-permission-keys`, `x-i02-permission-sets`, `x-i02-rsn-map`, `x-i02-dn-map`, `x-i02-ui-map`, `x-i02-perm-map`, `x-i02-events`, `x-i02-consumer-obligations`, `x-i02-limits`. The check script of section 14 reads them.

## 4. Operation catalogue


| API | Method and path | operationId | Actor | Permission | Idempotent | Class | Status | Screens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| API-I02-001 | POST `/api/v1/library/members/resolve` | `resolveMember` | H | PERM-I02-001 | no | EC-A | complete | UI-I02-001 |
| API-I02-002 | POST `/api/v1/library/copies/resolve` | `resolveCopy` | H | any of PERM-I02-001, PERM-I02-002, PERM-I02-004, PERM-I02-005, PERM-I02-006 | no | EC-A | complete | UI-I02-004, 007 |
| API-I02-003 | POST `/api/v1/library/loans` | `lendCopy` | H | PERM-I02-001; plus PERM-I02-003 when an override reason is sent | required | EC-A | complete | UI-I02-001, 002, 003, 005, 006, 011 |
| API-I02-004 | POST `/api/v1/library/copies/{copyId}/return` | `returnCopy` | H | PERM-I02-002 | required | EC-A | complete | UI-I02-004, 011 |
| API-I02-005 | POST `/api/v1/library/copies/{copyId}/lost` | `recordCopyLost` | H | PERM-I02-004 | required | EC-A | complete | UI-I02-007, 011 |
| API-I02-006 | POST `/api/v1/library/copies/{copyId}/found` | `recordCopyFound` | H | PERM-I02-005 | required | EC-A | complete | UI-I02-007 |
| API-I02-007 | POST `/api/v1/library/copies/{copyId}/restore` | `restoreCopy` | H | PERM-I02-006 | required | EC-A | complete | UI-I02-007 |
| API-I02-008 | POST `/api/v1/library/members/lookup` | `lookupMember` | H | PERM-I02-007 | no | EC-A | complete | UI-I02-008 |
| API-I02-009 | GET `/api/v1/library/loans/overdue` | `listOverdueLoans` | H | PERM-I02-009 | no | EC-A | complete | UI-I02-009 |
| API-I02-010 | GET `/api/v1/library/memberships/{membershipId}/active-loans` | `listMemberActiveLoans` | H | PERM-I02-008 | no | EC-A | complete | none (no screen) |
| API-I02-011 | GET `/api/v1/library/memberships/{membershipId}/loan-history` | `listMemberLoanHistory` | H | PERM-I02-010 | no | EC-A | outline | none (no screen) |
| API-I02-012 | POST `/api/v1/library/late-entries` | `recordLateEntry` | H | PERM-I02-011 | required | EC-A | complete | UI-I02-012 |
| API-I02-013 | GET `/api/v1/library/reason-codes` | `listReasonCodes` | H | any of PERM-I02-003, PERM-I02-005, PERM-I02-006, PERM-I02-011, PERM-I02-014 | no | EC-A | complete | UI-I02-006, 007, 012 |
| API-I02-014 | GET `/api/v1/library/context` | `getLibraryContext` | H | any held I02 key (PERM-I02-001 to 015) | no | EC-A | complete | UI-I02-001, 005, 006 |
| API-I02-015 | GET `/api/v1/library/exceptions` | `listExceptions` | H | PERM-I02-012 | no | EC-A | outline | none (no screen) |
| API-I02-016 | POST `/api/v1/library/memberships` | `createMembership` | H | PERM-I02-013 | required | EC-A | outline | none (no screen) |
| API-I02-017 | PATCH `/api/v1/library/memberships/{membershipId}` | `changeMembership` | H | PERM-I02-013 | required | EC-A | outline | none (no screen) |
| API-I02-018 | GET `/api/v1/library/policy` | `getLibraryPolicy` | H | any held I02 key (PERM-I02-001 to 015) | no | EC-A | outline | none (no screen) |
| API-I02-019 | PATCH `/api/v1/library/policy` | `changeLibraryPolicy` | H | PERM-I02-014 | required | EC-A | outline | none (no screen) |
| API-I02-020 | POST `/api/v1/library/copies` | `registerCopy` | H | PERM-I02-014 | required | EC-A | outline | none (no screen) |
| API-I02-021 | GET `/api/v1/public/library/availability` | `listOpacAvailability` | A | PERM-I02-017 (anonymous action AA-I02-01) | no | EC-R | complete | UI-I02-010 |

Counts: 21 operations on 20 paths; 14 `complete`, 7 `outline` (`API-I02-011` and `015` to `020`; none of them has a step 4 screen, and `API-I02-010` has none either but is complete because `REQ-I02-065` and SOP case H need it). Each complete operation has request examples, a documented success example and a documented example for every error status it declares; an outline operation has its request schema, one request example, one success example and the generic refusal response.

**Not defined as operations, each with its reason.**

| Need | Why there is no I02 operation | Where it goes |
| --- | --- | --- |
| Refusal catalogue (`DN-I02-05`) | A static list; carrying it at run time adds a read that can fail | The reason map of section 6 and the `ErrorDetails` schema |
| Title search and title metadata | I01 owns the catalogue and it is not specified | `BLK-I02-API-02`, `OQ-I02-API-07` |
| Member display name | The identity source (A03) owns it; I02 stores none (`DPI-I02-02`) | `MemberSummary.displayName`, nullable, `BLK-I02-API-02` |
| Audit read (`PERM-I02-015`) | An alias of AWBMS `audit.search` filtered to I02 operations | The AWBMS `searchAuditEvents` operation; `OQ-I02-DM-07` |
| Export (`PERM-I02-016`) | `DEFERRED` in the data design; default deny | The AWBMS data-subject request path (`REQ-I02-038`, `048`) |
| Operator read (`PERM-I02-018`) | The AWBMS operator command line, not HTTP | AWBMS `support-read` under a time-limited grant (`REQ-I02-047`) |
| Damage outside a return | No requirement (`REQ-I02-020`, `OQ-I02-13`) | Nowhere; the `UI-I02-007` control "Catat rusak" has no operation (section 15) |
| Unknown outcome screen (`UI-I02-011`) | Consumer behaviour, not data | `CO-I02-02`, `CO-I02-05` |

## 5. Mapping of data needs, screens and permissions

Each row comes from `x-i02-dn-map`, `x-i02-ui-map` and `x-i02-perm-map` in the contract; the check of section 14 fails when an entry of the source documents is missing.

**Data needs of the UX document (`DN-I02-01` to `18`).**

| DN | Operation or N/A | Note |
| --- | --- | --- |
| DN-I02-01 | API-I02-001, API-I02-008 |  |
| DN-I02-02 | API-I02-002 |  |
| DN-I02-03 | API-I02-003 |  |
| DN-I02-04 | API-I02-004 |  |
| DN-I02-05 | N/A: static catalogue: carried by x-i02-rsn-map and the ErrorDetails schema, not by an operation |  |
| DN-I02-06 | API-I02-001, API-I02-018 |  |
| DN-I02-07 | API-I02-013 |  |
| DN-I02-08 | API-I02-009 |  |
| DN-I02-09 | API-I02-008 |  |
| DN-I02-10 | API-I02-021 |  |
| DN-I02-11 | API-I02-021 |  |
| DN-I02-12 | API-I02-014 | session expiry warning is a host and AWBMS session concern (BLK-I02-API-03) |
| DN-I02-13 | API-I02-014 |  |
| DN-I02-14 | API-I02-012 |  |
| DN-I02-15 | N/A: the ApiError envelope of every operation (ApiError schema), not an operation |  |
| DN-I02-16 | N/A: behaviour of every operation with x-idempotency required: replay of the first 2xx response (Idempotent-Replayed header) |  |
| DN-I02-17 | API-I02-021 | 429 RATE_LIMITED with Retry-After |
| DN-I02-18 | API-I02-004, API-I02-005, API-I02-006, API-I02-007 | damaged is a status-change target only inside a return (REQ-I02-020); no operation records damage elsewhere |

**Screens of the UX document (`UI-I02-001` to `012`).**

| UI | Operation or N/A | Note |
| --- | --- | --- |
| UI-I02-001 | API-I02-001, API-I02-008, API-I02-014 |  |
| UI-I02-002 | API-I02-003 |  |
| UI-I02-003 | API-I02-003 |  |
| UI-I02-004 | API-I02-002, API-I02-004 |  |
| UI-I02-005 | N/A: display component for every refusal; data is the ApiError of each operation and x-i02-rsn-map |  |
| UI-I02-006 | API-I02-013, API-I02-003 |  |
| UI-I02-007 | API-I02-002, API-I02-005, API-I02-006, API-I02-007 |  |
| UI-I02-008 | API-I02-008 |  |
| UI-I02-009 | API-I02-009 |  |
| UI-I02-010 | API-I02-021 | availability part only; title search belongs to I01 (BLK-I02-API-02) |
| UI-I02-011 | N/A: consumer behaviour on timeout, 401, 409 IDEMPOTENCY_IN_FLIGHT and replay (CO-I02-02, CO-I02-05); no operation of its own |  |
| UI-I02-012 | API-I02-012, API-I02-013 |  |

**Permissions of the data design (`PERM-I02-001` to `018`).** An operation that requires a key is the consumer of it; a key with no operation is N/A with its reason, so a permission that nothing guards or consumes cannot pass unnoticed.

| PERM | Operation or N/A | Note |
| --- | --- | --- |
| PERM-I02-001 | API-I02-001, API-I02-002, API-I02-003 |  |
| PERM-I02-002 | API-I02-002, API-I02-004 |  |
| PERM-I02-003 | API-I02-003, API-I02-013 |  |
| PERM-I02-004 | API-I02-002, API-I02-005 |  |
| PERM-I02-005 | API-I02-002, API-I02-006, API-I02-013 |  |
| PERM-I02-006 | API-I02-002, API-I02-007, API-I02-013 |  |
| PERM-I02-007 | API-I02-008 |  |
| PERM-I02-008 | API-I02-010 |  |
| PERM-I02-009 | API-I02-009 |  |
| PERM-I02-010 | API-I02-011 |  |
| PERM-I02-011 | API-I02-012, API-I02-013 |  |
| PERM-I02-012 | API-I02-015 |  |
| PERM-I02-013 | API-I02-016, API-I02-017 |  |
| PERM-I02-014 | API-I02-019, API-I02-020, API-I02-013 |  |
| PERM-I02-015 | N/A: alias of AWBMS audit.search filtered to I02 operations; the consumer calls the AWBMS searchAuditEvents operation, so I02 defines no operation (OQ-I02-DM-07) |  |
| PERM-I02-016 | N/A: DEFERRED in the data design: no export operation; default deny; the only path is the AWBMS data-subject request (REQ-I02-048) |  |
| PERM-I02-017 | API-I02-021 |  |
| PERM-I02-018 | N/A: operator read of member-linked data is the AWBMS operator command line (support-read), not HTTP and not an I02 key |  |

Findings from the mapping (for issue #4): `API-I02-010` (a member's active loans, needed by SOP case H and `REQ-I02-065`), `011` (history), `015` (exceptions), `016`, `017` (memberships), `018`, `019` (policy) and `020` (copy registration) have no screen in step 4. They stay in the contract so that every permission has a consumer, and are `outline` or flagged `x-ui-gap`; whether a screen is wanted is for the process owner (`OQ-I02-API-08`).

## 6. Errors

Every response of every operation is the `ApiError` envelope or a success envelope. The 16 reason codes of PRD section 4.2 map onto AWBMS codes as follows; `carrier` says where a consumer reads the reason.

| RSN | Local code | HTTP | AWBMS `error.code` | Category | Carrier |
| --- | --- | --- | --- | --- | --- |
| RSN-I02-01 | `COPY_ON_LOAN` | 409 | `RESOURCE_CONFLICT` | domain | details.reason |
| RSN-I02-02 | `COPY_NOT_LENDABLE` | 422 | `UNPROCESSABLE` | domain | details.reason |
| RSN-I02-03 | `MEMBER_INACTIVE` | 422 | `UNPROCESSABLE` | domain | details.reason |
| RSN-I02-04 | `LIMIT_REACHED` | 422 | `UNPROCESSABLE` | domain | details.reason |
| RSN-I02-05 | `OVERDUE_BLOCK` | 422 | `UNPROCESSABLE` | domain | details.reason |
| RSN-I02-06 | `NOT_AUTHORIZED` | 403 | `FORBIDDEN` | security | status and error.code |
| RSN-I02-07 | `NOT_FOUND` | 404 | `NOT_FOUND` | security | status and error.code |
| RSN-I02-08 | `NO_ACTIVE_LOAN` | 422 | `UNPROCESSABLE` | domain | details.reason |
| RSN-I02-09 | `REQUEST_CONFLICT` | 422 | `IDEMPOTENCY_KEY_REUSED` | domain | status and error.code |
| RSN-I02-10 | `POLICY_MISSING` | 422 | `UNPROCESSABLE` | domain | details.reason |
| RSN-I02-11 | `SESSION_ENDED` | 401 | `AUTHENTICATION_REQUIRED` | security | status and error.code |
| RSN-I02-12 | `OPAC_RATE_LIMITED` | 429 | `RATE_LIMITED` | infrastructure | status and error.code |
| RSN-I02-13 | `OPAC_NO_RESULT` | 200 | none (200) | n/a | empty items in a successful response |
| RSN-I02-14 | `OPAC_UNAVAILABLE` | 503 | `OVERLOADED` or `SERVICE_UNAVAILABLE` | infrastructure | status and error.code |
| RSN-I02-15 | `ALREADY_ON_LOAN_TO_MEMBER` | 409 | `RESOURCE_CONFLICT` | domain | details.reason |
| RSN-I02-16 | `STATUS_CHANGE_NOT_ALLOWED` | 422 | `UNPROCESSABLE` | domain | details.reason |

Rules.

1. `RSN-I02-06`, `07`, `11`: AWBMS gives one body per authentication or neutral-not-found cause, so the distinction the PRD needs is the status. `403 FORBIDDEN` is not authorized (also for a revoked role, `REQ-I02-046`); `404 NOT_FOUND` is not found, for another school's record too (`REQ-I02-032`); `401 AUTHENTICATION_REQUIRED` on a staff operation is shown as session ended (`REQ-I02-060`). A tenant header that differs from the session tenant is also 401 (`CO-06`); a screen cannot tell that from an ended session, so the consumer logs the mismatch for the broker's operator and still shows the generic `RSN-I02-11` copy.
2. `RSN-I02-09` is exactly AWBMS `IDEMPOTENCY_KEY_REUSED`; the variant D screen (same request still processing) is `IDEMPOTENCY_IN_FLIGHT` with `Retry-After` (`UI-I02-011`).
3. `RSN-I02-01` and `15` use `RESOURCE_CONFLICT` (a uniqueness conflict, which AWBMS reserves for domain uniqueness and not for idempotency); `RSN-I02-15` is returned only when the request named the member who holds the copy (`REQ-I02-059`), and neither carries a loan id or holder.
4. `details.overridable` is `true` only for `LIMIT_REACHED` and `OVERDUE_BLOCK`; never taken from the request (`AT-I02-06`, `REQ-I02-013`).
5. `RSN-I02-12` to `14`: the anonymous operation answers `429 RATE_LIMITED` with `Retry-After`, `503` with `Retry-After`, or an empty successful list. An empty list is a result, not an error, and does not distinguish an unknown title from a title without copies.
6. `error.message` is short English text for logs and developers; the Indonesian copy of PRD section 4.2 and `MSG-I02-` is the consumer's. `details` never echoes a submitted value, a member name or internal text (`REQ-I02-041`).
7. Other AWBMS codes used: `VALIDATION_FAILED`, `IDEMPOTENCY_KEY_REQUIRED`, `PAYLOAD_TOO_LARGE`, `UNSUPPORTED_MEDIA_TYPE`, `STEP_UP_REQUIRED` (candidate privileged operations), `OVERLOADED`, `SERVICE_UNAVAILABLE` (`FM-I02-01`, `04`), `INTERNAL_ERROR`. A duplicate membership or copy code is `RESOURCE_CONFLICT` with no reason, because no `RSN-I02` applies (`BLK-I02-API-11`).
8. Every refusal carries `Cache-Control: no-store` and the correlation identifier; a refusal sets no cookie and holds no `Idempotent-Replayed` header (`TST-I02-API-040`).

Example (from the contract, a limit refusal that can be overridden):

```json
{"success": false,
 "error": {"code": "UNPROCESSABLE", "message": "The request was refused by a library rule.", "category": "domain",
           "details": {"reason": "LIMIT_REACHED", "overridable": true}},
 "meta": {"correlationId": "<uuid>", "requestId": "req-<8 hex>"}}
```

The example shows that the I02 reason sits in `details.reason`, that `overridable` tells the screen whether to offer an exception, and that the envelope matches the AWBMS shape.

## 7. Idempotency and the stale return (OQ-I02-18)

| Case | Contract behaviour | Source |
| --- | --- | --- |
| Same key, same content, within 24 hours, earlier request succeeded | The first status and body again, plus `Idempotent-Replayed: true`; no second effect | `REQ-I02-005`, `016`; AWBMS `ALG-12` |
| Same key, different content, earlier request succeeded | `422 IDEMPOTENCY_KEY_REUSED` (`RSN-I02-09`), no effect | `REQ-I02-006` |
| Earlier request was refused | Nothing was stored; the repeat is evaluated afresh and may succeed or be refused differently; no replay header | `REQ-I02-067`; AWBMS stores 2xx only |
| Same key arrives while the first is in flight | `409 IDEMPOTENCY_IN_FLIGHT` with `Retry-After` | AWBMS `ALG-12` |
| Missing or malformed key on an idempotent operation | `400 IDEMPOTENCY_KEY_REQUIRED` | AWBMS section 5.1 |
| Repeat after 24 hours | A new request; a return that expects a closed loan is `NO_ACTIVE_LOAN` | `REQ-I02-068` |

The key is an opaque random value and holds no member or copy code (`REQ-I02-050`); the consumer keeps it in page memory only (`REQ-I02-045`, `CO-I02-01`). AWBMS lists exactly 11 operations that require the header; the 10 I02 operations marked `required` need that list extended for the module (`OQ-I02-API-09`, `BLK-I02-API-10`).

**The stale repeat and the candidate shape.** PRD `OQ-I02-18` asks how to stop a return that repeats after the key expired, when the copy was lent again meanwhile, from closing the new loan. Without a change, `REQ-I02-068` only refuses the repeat when the copy has no active loan. A shape that names only the loan would drop a second duty: `REQ-I02-017` (Must) and `REQ-I02-030` ask the service to refuse, and to record, a return request for a copy that has no active loan, and a screen that has no loan id to send could not produce that request. Option 1b keeps both.

| Option | Shape | Assessment |
| --- | --- | --- |
| 1b (CANDIDATE, recommended) | `POST /copies/{copyId}/return` and `/lost` with `{condition, expectedLoanId}`; `expectedLoanId` is the `activeLoan.loanId` of the copy lookup (`API-I02-002`), or `null` when the lookup showed none | A copy with no active loan, or with another active loan, is `422 NO_ACTIVE_LOAN` and the refusal is recorded (`REQ-I02-017`, `030`, `068`); the new loan is untouched. Costs one nullable opaque id in the body and in the fingerprint. |
| 1 | `POST /loans/{loanId}/return` and `/lost`: the loan is in the path | Also stops the stale repeat, but a copy with no active loan has no loan id to send, so `REQ-I02-017` and `030` become client-only and `TST-I02-017` and `058` need another oracle |
| 2 | Optimistic version: the request carries the copy version from the lookup and is refused when it changed | Also safe, but an unrelated change of the copy (a status note) refuses a valid return, and the version is an internal counter exposed to the client |
| 3 | No change; the desk confirms the member | No contract cost; relies on human attention at the point where a wrong close is silent |
| 4 | Wait for AWBMS to lengthen the key period (PRD option 3) | Needs an AWBMS change and stores keys longer; does not remove the risk after any finite period |

Decided by the owner on 2026-12-10 (`DEC-015`, [issue #6 comment](https://github.com/ahliweb/awss/issues/6#issuecomment-7569632980)): option 1b. The contract remains a candidate and is not frozen. The PRD says the shape is "decided in #6 and #5". Had the owner chosen option 1, `API-I02-004`, `005` and `012`, `ALG-I02-003`, `004`, `010`, `TST-I02-API-012` to `014`, `041` and `CO-I02-08` change; the data design carries the matching 1b candidate in v0.2.2 (section 15).

```mermaid
sequenceDiagram
  participant S as Staff screen
  participant B as Consumer broker
  participant A as Library service
  S->>B: return copy C1, expecting loan L1 (key K)
  B->>A: POST /copies/C1/return, expectedLoanId L1, key K
  A-->>B: answer lost (connection drops)
  S->>B: Coba lagi (same key K)
  B->>A: same request, same key K
  A-->>B: 200 same body, Idempotent-Replayed true
  Note over A: after 24 hours and a new loan L2 of C1
  S->>B: stale repeat expecting L1
  B->>A: POST /copies/C1/return, expectedLoanId L1
  A-->>B: 422 NO_ACTIVE_LOAN, recorded, L2 untouched
```

The diagram shows a retry inside the key period replaying the first answer, and a stale repeat after the key period being refused because the active loan of the copy is no longer the expected one, so the later loan is never closed.

## 8. Tenant binding, session, CSRF, CORS and revocation

| Topic | Candidate rule for staff operations (`H`) | Candidate rule for the public operation (`A`) | Basis |
| --- | --- | --- | --- |
| Tenant | The credential names the school; no tenant in a path, query or body; `X-AWBMS-Tenant-ID` is an optional cross-check, a mismatch is 401 and audited | The verified `Host` or `Origin` of the school's public domain resolves the tenant; one school per host (`DEC-008`); no tenant parameter; unknown host is the neutral 404 | AWBMS section 5.3; `REQ-I02-032` |
| Credential | `humanSession` bearer token held by the consumer server only | None; a request that presents a credential is refused or the credential ignored | ADR-0016; `REQ-I02-034` |
| Session cookie and CSRF | AWBMS sets no cookie. The broker sets its own cookie `HttpOnly`, `Secure`, `SameSite`, rotates it at sign-in and requires a cross-site request proof on every state-changing call (`CO-I02-07`, AWBMS `CO-05`) | No session, no cookie, no CSRF surface; the response sets no cookie | ADR-0016 |
| CORS | None for staff operations: no browser origin calls them (`CD-I02-API-09`); no preflight is offered | `Access-Control-Allow-Origin` is the verified origin of the school, never a wildcard, never with credentials, on the 200 and on every refusal except the neutral 404; `Access-Control-Expose-Headers: Retry-After, X-Correlation-ID` lets a cross-origin page read the delay; no preflight is needed | AWBMS `CO-17` |
| Staff host | Undecided (`BLK-ADM-13`): the rules hold for whichever host builds the broker | Astro public site is the only candidate (`HC-I02-05`) | UX section 3 |
| Native clients | N/A: no Lynx persona is in scope (section 11) | N/A | `BLK-ADM-08` |

**Host and origin of the OPAC.** The public operation has its own `servers` entry, the school public host. Candidate: the school's public site and this operation are served on the same verified host, so no CORS header is needed; if the page runs on another verified host of the school, the headers above apply and `CC-I02-004` depends on `Access-Control-Expose-Headers`. Which of the two holds is an Astro decision (`BLK-I02-API-05`).

**Revocation.** AWBMS bounds session revocation at 5 seconds (`PRM-I02-02`). Behaviour the contract fixes: a request authorized before the revocation completes (`ALG-I02-011`); the first request after the bound answers `403 FORBIDDEN` when the library role was revoked (`REQ-I02-046`) and `401 AUTHENTICATION_REQUIRED` when the session ended or was revoked; suspending a membership applies to the next lend (`REQ-I02-014`); revoking a principal never alters loans. An I02-specific period for `REQ-I02-046` is `(set by owner; not yet set)`.

## 9. Cache, public projection, pagination, limits and rate limits

| Topic | Rule (CANDIDATE) | Basis |
| --- | --- | --- |
| Staff responses | `Cache-Control: no-store` on every response including errors; no member or copy code in a URL; no `ETag` | `DR-I02-11`, `REQ-I02-041`, `045` |
| Public projection | Only the five public columns of `TBL-I02-010` plus one `projectedAt`; never a due date, member, staff reference, copy code or per-copy timeline | `OPR-I02-02`, `03`, `04` |
| Public cache | `no-store` until the owner sets the freshness bound (`REQ-I02-035`); then `public` with a `max-age` not above that bound, `Vary: Host, Origin`, never with member data. The numeric value is `(set by owner; not yet set)` | `OQ-I02-API-04` |
| Static builds | Availability and any member-linked data MUST NOT be baked into a static build, a pre-rendered page or a public cache rule outside the one above (`CO-I02-10`) | issue #6; `THR-I02-009` |
| Pagination | Cursor lists: `limit` default 50, maximum 100 (AWBMS parameter), opaque `cursor` bound to tenant and operation; `nextCursor` is `null` on the last page; overdue list order is `due_on`, then `loanId` | AWBMS `Limit`, `Cursor` |
| Body and deadline classes | Staff bodies in class `B-STD` (128 KiB), no body on GETs; deadlines anonymous 5 s, read 10 s, write 15 s; over-limit body is `413` before parsing; headers 16 KiB | AWBMS section 5.2 (proposals there, not decisions) |
| Idempotent writes | Stored for 24 hours (`PAR-I02-13`, `PRM-I02-01`) | AWBMS `PRM-09` |

Rate limits per endpoint class follow AWBMS ADR-0011; no value is known, so every budget is `(set by owner; not yet set)`.

| Class | Operations | Failure posture | Budget |
| --- | --- | --- | --- |
| RLC-I02-01 `EC-A` authenticated | `API-I02-001` to `007`, `009` to `020` | Bounded in-process quota on counter failure; `503` when that is spent | `(set by owner; not yet set)` |
| RLC-I02-02 `EC-A`, stricter I02 sub-budget (candidate) | `API-I02-008` (member lookup) | As above; a lower budget resists browsing of members (`THR-I02-033`); AWBMS has no such sub-class, so this is a request to AWBMS (`BLK-I02-API-10`) | `(set by owner; not yet set)` |
| RLC-I02-03 `EC-R` public read | `API-I02-021` | Fail open with a degraded per-process limit and a metric; `429` on a hard budget; `503 OVERLOADED` only when the degraded limit is also spent | `(set by owner; not yet set)` |

## 10. Events (EVT-I02)

Events are needed because the OPAC projection is rebuilt by a worker from outbox events (`ALG-I02-012`); there is no consumer outside the module, so no AsyncAPI file is produced. The four event shapes, with synthetic envelopes that validate (section 14), are in `x-i02-events` of the OpenAPI file; if the owner wants an AsyncAPI file, it is a mechanical export (`OQ-I02-API-10`).

| EVT | Name | Producer (operations; algorithms) | Consumer | Privacy class | Payload |
| --- | --- | --- | --- | --- | --- |
| EVT-I02-001 | `library.loan.opened` | API-I02-003, API-I02-012; ALG-I02-002, ALG-I02-010, ALG-I02-001 | `library.opac-projection` | I | `LoanOpenedPayload` |
| EVT-I02-002 | `library.loan.closed` | API-I02-004, API-I02-005, API-I02-012; ALG-I02-003, ALG-I02-004, ALG-I02-010 | `library.opac-projection` | I | `LoanClosedPayload` |
| EVT-I02-003 | `library.copy.status.changed` | API-I02-004, API-I02-005, API-I02-006, API-I02-007; ALG-I02-003, ALG-I02-004, ALG-I02-005, ALG-I02-006 | `library.opac-projection` | I | `CopyStatusChangedPayload` |
| EVT-I02-004 | `library.copy.registered` | API-I02-020; ALG-I02-017 | `library.opac-projection` | I | `CopyRegisteredPayload` |

Semantics, inherited from AWBMS `ALG-13`: written in the same transaction as the change; delivered at least once; a consumer deduplicates on `(consumer, id)` in the same transaction as its effect (AWBMS `TBL-034`); dispatch is ordered per tenant but execution is not, so the projection recomputes from the copy rows and compares `copyVersion` rather than incrementing a count. Payloads carry opaque loan, copy and title references only: no member reference, no due date, no staff reference (`INV-I02-010`). The envelope is the AWBMS envelope with `privacyClass` `I`. Not adopted: an `edge.cache-purge` consumer for OPAC pages (option of `OQ-I02-API-04`). Every event has a producer and a consumer; the check of section 14 fails otherwise.

## 11. Consumer contract cases (CC-I02)

A consumer contract case is a check that a frontend honours the contract against the mock or the real service. All are `NOT_RUN`: no frontend binding, mock or service exists. `CO-I02-nn` are the obligations of `x-i02-consumer-obligations`; AWBMS `CO-nn` are its own.

| CC | Consumer | Case (Given / When / Then) | Obligations and traces | Status |
| --- | --- | --- | --- | --- |
| CC-I02-001 | Astro public OPAC | Given the page is built, when the build output is searched, then it holds no availability or member data; availability is fetched when the visitor asks | `CO-I02-10`; `REQ-I02-034`, `035` | NOT_RUN |
| CC-I02-002 | Astro public OPAC | Given the examples of `API-I02-021`, when rendered, then a title with `anyAvailable` shows "Tersedia: n eksemplar" and one without shows `MSG-I02-33`, in text as well as icon | `CO-I02-11`; `REQ-I02-033`, `049` | NOT_RUN |
| CC-I02-003 | Astro public OPAC | Given an empty list, when rendered, then the page shows `MSG-I02-34` (`RSN-I02-13`) and no error state | `CO-I02-12`; `REQ-I02-064` | NOT_RUN |
| CC-I02-004 | Astro public OPAC | Given 429 with `Retry-After`, when rendered, then `MSG-I02-35` shows and the page does not retry before the delay and does not loop | `CO-I02-12`, AWBMS `CO-11`; `REQ-I02-036`, `064` | NOT_RUN |
| CC-I02-005 | Astro public OPAC | Given 503 or a network failure, when rendered, then `MSG-I02-36` shows with no internal text | `CO-I02-12`; `REQ-I02-064` | NOT_RUN |
| CC-I02-006 | Astro public OPAC | Given `projectedAt`, when rendered, then the page shows the stale-data sentence `MSG-I02-37`, offers a manual reload and never polls | `CO-I02-11`; `REQ-I02-035`; `LBW-I02-05` | NOT_RUN |
| CC-I02-007 | Astro public OPAC | Given the page, when its requests are listed, then it sends no tenant parameter, no credential and calls no staff operation | `CO-I02-11`, `13`; `REQ-I02-032`, `034` | NOT_RUN |
| CC-I02-008 | Astro USER admin through a broker | Given a lend, when it succeeds, then "Tercatat" shows only after 201, the key is generated once per intent and the member data clears at "Selesai" | `CO-I02-01`, `02`, `04`; `UI-I02-001` to `003`; `REQ-I02-026`, `066` | NOT_RUN |
| CC-I02-009 | Astro USER admin through a broker | Given a timeout after the request started, when the screen is read, then it shows the unknown-outcome state, "Coba lagi" resends the same key and a replay header ends in the recorded screen | `CO-I02-02`, `05`; `UI-I02-011`; `REQ-I02-027`, `050` | NOT_RUN |
| CC-I02-010 | Astro USER admin through a broker | Given 409 `IDEMPOTENCY_IN_FLIGHT` with `Retry-After`, when handled, then variant D shows and the retry waits at least that long with the same key | `CO-I02-05`; `UI-I02-011`; `REQ-I02-005` | NOT_RUN |
| CC-I02-011 | Astro USER admin through a broker | Given each refusal of section 6, when it arrives, then the documented copy shows and the override control appears only when `details.overridable` is true and the caller holds the key | `CO-I02-03`; `UI-I02-005`, `006`; `REQ-I02-007`, `012`, `013` | NOT_RUN |
| CC-I02-012 | Astro USER admin through a broker | Given an override, when confirmed, then a new key is used for the repeated request | `CO-I02-01`; `UI-I02-006`; `REQ-I02-006` | NOT_RUN |
| CC-I02-013 | Astro USER admin through a broker | Given a copy lookup, when a return is sent, then it names the copy and sends the `expectedLoanId` of the lookup (`null` when none); a `NO_ACTIVE_LOAN` answer asks the librarian to rescan | `CO-I02-08`; `UI-I02-004`; `REQ-I02-017`, `068` | NOT_RUN |
| CC-I02-014 | Astro USER admin through a broker | Given 401 on a staff operation, 403 `FORBIDDEN` and 403 `STEP_UP_REQUIRED`, when handled, then the screens show `RSN-I02-11`, `RSN-I02-06` and a step-up prompt that repeats the same request with the same key | `CO-I02-03`, `06`; `UI-I02-011`; `REQ-I02-046`, `060` | NOT_RUN |
| CC-I02-015 | Astro USER admin through a broker | Given any staff screen, when its requests are listed, then no code is in a URL and every response is treated as no-store, nothing member-linked is kept after the session | `CO-I02-04`; `DR-I02-11`; `REQ-I02-041`, `045` | NOT_RUN |
| CC-I02-016 | Astro USER admin through a broker | Given a state-changing call from the browser, when it reaches the broker, then it needs the cross-site request proof and the browser never sees the AWBMS token | `CO-I02-07`, AWBMS `CO-05`; `REQ-I02-003` | NOT_RUN |
| CC-I02-017 | Astro USER admin through a broker | Given the overdue list, when rendered, then it carries the bystander warning `MSG-I02-27`, pages by cursor and never polls | `CO-I02-09`; `UI-I02-009`; `REQ-I02-062` | NOT_RUN |
| CC-I02-018 | Admin surface, host undecided | Given any host that builds staff screens, when the obligations `CO-I02-01` to `09` are checked, then each holds; no case can be bound to a host | `BLK-ADM-13`; `BLK-I02-API-04` | BLOCKED |

**Lynx.** N/A (a persona app has no role in this slice): the PRD defers student, guardian and teacher self-views (section 4), the librarian is not a listed Lynx persona, and no native session model exists (`BLK-ADM-08`, `BLK-I02-UX-02`). Trigger to revisit: the owner admits a self-view and AWBMS decides native sessions.

**Astro BFF.** The BFF of the Astro design is not built and no Astro decision names AWBMS (`BLK-ADM-12`); `CC-I02-008` to `017` therefore cannot run. The public OPAC is the only candidate that needs no broker.

## 12. Traceability

**12.1 Operation to requirement, threat and screen.** Numbers are the part after the prefix (`REQ-I02-`, `THR-I02-`, `UI-I02-`).

| API | REQ-I02 | THR-I02 | UI-I02 |
| --- | --- | --- | --- |
| API-I02-001 | 009, 010, 014, 051, 060, 062 | 002, 016, 020, 030 | 001 |
| API-I02-002 | 001, 008, 019 to 021 | 014, 020 | 004, 007 |
| API-I02-003 | 001 to 014, 026, 029, 030, 041, 050, 051, 059, 060, 067 | 006, 008, 012 to 014, 029, 030 | 001 to 003, 005, 006, 011 |
| API-I02-004 | 015 to 020, 026, 029, 030, 050, 058, 060, 062, 067, 068 | 006, 008, 013 | 004, 011 |
| API-I02-005 | 021, 024, 029, 030, 050 | 011, 034 | 007, 011 |
| API-I02-006 | 029, 030, 058, 069 | 034 | 007 |
| API-I02-007 | 029, 030, 057, 069 | 034 | 007 |
| API-I02-008 | 009, 037, 055, 056 | 002, 033 | 008 |
| API-I02-009 | 022, 023, 032, 061 | 014, 016, 017 | 009 |
| API-I02-010 | 065 | 017, 036 | none |
| API-I02-011 | 037, 044, 053 | 004, 017, 018 | none |
| API-I02-012 | 001, 028 to 030 | 007 | 012 |
| API-I02-013 | 012, 028, 057 | 012 | 006, 007, 012 |
| API-I02-014 | 003, 046 | 001, 003 | 001, 005, 006 |
| API-I02-015 | 012, 029 | 012, 029 | none |
| API-I02-016 | 009, 014, 029 | 031, 032 | none |
| API-I02-017 | 014, 029 | 031 | none |
| API-I02-018 | 051 | 031 | none |
| API-I02-019 | 029, 051 | 031 | none |
| API-I02-020 | 029, 033 | 031 | none |
| API-I02-021 | 033 to 036, 041, 064 | 009, 015, 019, 020, 026 | 010 |

**12.2 Operation to table, permission, algorithm, event and test.** `TBL-I02-`, `PERM-I02-`, `ALG-I02-`; tests are `TST-I02-` (PRD), `DM-` (data design) and `API-` (section 13).

| API | TBL-I02 | PERM-I02 | ALG-I02 | EVT-I02 | TST |
| --- | --- | --- | --- | --- | --- |
| API-I02-001 | 001, 002, 004 | 001 | 002, 007 | none | 009, 014, 051, 062; DM-022, 033; API-010, 011, 031, 035 |
| API-I02-002 | 005, 006 | 001, 002, 004 to 006 | 003, 004 | none | 008, 019, 032; API-010, 031 |
| API-I02-003 | 001, 002, 004 to 006 | 001, 003 | 001, 002, 007, 008 | 001 | 001, 005 to 013, 059, 067; DM-001, 007, 008, 035; API-001 to 011, 016, 031 to 035, 039, 040 |
| API-I02-004 | 005 to 007 | 002 | 003, 008 | 002, 003 | 015 to 020, 058, 068; DM-010, 045; API-005, 012 to 017, 020, 033, 039, 041 |
| API-I02-005 | 005 to 007 | 004 | 004, 008 | 002, 003 | 021, 024; DM-034; API-005, 017, 041 |
| API-I02-006 | 003, 005, 007 | 005 | 005, 009 | 003 | 058, 069; DM-012, 037; API-005, 017, 018 |
| API-I02-007 | 003, 005, 007 | 006 | 006, 009 | 003 | 057, 069; DM-012, 037; API-005, 017 to 019 |
| API-I02-008 | 001, 004, 009 | 007 | 015 | none | 055, 056; DM-029; API-021 |
| API-I02-009 | 004, 006 | 009 | 013 | none | 022, 023, 061; DM-027; API-022 |
| API-I02-010 | 004, 006 | 008 | 013 | none | 065; DM-042; API-023 |
| API-I02-011 | 006 | 010 | 013 | none | 037, 053; DM-028; API-024 |
| API-I02-012 | 003, 006 | 011 | 010 | 001, 002 | 028; DM-018; API-005, 025 |
| API-I02-013 | 003 | 003, 005, 006, 011, 014 | 002, 010, 016 | none | 012, 028, 057; API-008 |
| API-I02-014 | none | any I02 key | none | none | 003, 046; API-011, 038 |
| API-I02-015 | 006 | 012 | 002, 010 | none | 012; DM-042; API-008 |
| API-I02-016 | 002, 004 | 013 | 011 | none | 009, 014; API-019 |
| API-I02-017 | 004 | 013 | 011 | none | 014; DM-022; API-019, 039 |
| API-I02-018 | 001, 002 | any I02 key | 007, 016 | none | 051; DM-033; API-009 |
| API-I02-019 | 001 to 003 | 014 | 016 | none | 051; DM-043; API-019, 037 |
| API-I02-020 | 005, 007 | 014 | 012, 017 | 004 | 033; DM-043; API-019, 036 |
| API-I02-021 | 010 | 017 | 012 | none | 033 to 036, 064; DM-016, 031; API-026 to 030, 032, 036 |

**12.3 Requirements with no operation.** Every `REQ-I02-` of the PRD is traced in section 12.1 or appears here with its reason; the check of section 14 fails on an unlisted requirement.

| REQ | Disposition | Reason |
| --- | --- | --- |
| REQ-I02-025 | N/A (absence) | No operation or schema feeds discipline, grading, profiling or recommendations; the check of section 14 finds no amount or profiling field in any schema (`REQ-I02-024`) |
| REQ-I02-027 | N/A (client) | Telling the staff member that an outcome is unknown is screen behaviour: `CO-I02-02`, `CC-I02-009` |
| REQ-I02-031 | N/A (platform) | No operation alters or deletes an audit entry; append-only audit is AWBMS `ALG-05` |
| REQ-I02-038 | N/A (platform) | Data-subject requests are AWBMS subject-request operations (`ALG-17`) |
| REQ-I02-039 | N/A (job) | Removal of the member reference is a retention job (`ALG-I02-014`), not an HTTP operation |
| REQ-I02-040 | N/A (job) | As `REQ-I02-039`; it also happens at closing inside `API-I02-004`, `005` |
| REQ-I02-042 | N/A (client) | A bandwidth target is a screen and test concern (`UXT-I02-20`); the contract adds no large payload |
| REQ-I02-043 | N/A (client) | Scanner and keyboard operation is screen behaviour (`UI-I02` notes) |
| REQ-I02-045 | N/A (client) | Nothing member-linked kept on a device is consumer behaviour: `CO-I02-04`, `CC-I02-015` |
| REQ-I02-047 | N/A (platform) | Operator access is the AWBMS operator command line, not HTTP |
| REQ-I02-048 | N/A (deferred) | `PERM-I02-016` is `DEFERRED`; the only path is the AWBMS subject request |
| REQ-I02-049 | N/A (client) | Status in text as well as color is a screen rule |
| REQ-I02-052 | N/A (platform) | The restore gate is AWBMS `ALG-16` |
| REQ-I02-054 | N/A (platform) | Recording of audit reads is an AWBMS capability not confirmed (`BLK-I02-DM-06`) |
| REQ-I02-063 | N/A (client) | Accessibility of screens is issue #4 |
| REQ-I02-066 | N/A (client) | Clearing member data when the task ends is screen behaviour: `CO-I02-04`, `CC-I02-008` |

## 13. Contract tests (TST-I02-API)

Given / When / Then contract tests for a future mock or implementation. Level: I integration, S security or negative, P property or concurrency. Status of every row: `NOT_RUN` (no test exists and none was run; the executed checks of section 14 are specification checks, not these tests).

| TST | REQ | Given / When / Then | API | Level | Status |
| --- | --- | --- | --- | --- | --- |
| TST-I02-API-001 | 005, 026 | Given a lend succeeded with key K1, when the same request is sent again with K1 within 24 hours, then it answers 201 with the same body and the header Idempotent-Replayed: true, and exactly one loan exists. | 003 | I | NOT_RUN |
| TST-I02-API-002 | 006 | Given K1 was used by a successful lend of E-001, when K1 is reused for E-004, then it answers 422 IDEMPOTENCY_KEY_REUSED and nothing is created. | 003 | S | NOT_RUN |
| TST-I02-API-003 | 067 | Given a lend refused 422 LIMIT_REACHED under K3, when the member returns a book and the same request is sent again with K3, then it answers 201 and no earlier refusal is replayed. | 003 | I | NOT_RUN |
| TST-I02-API-004 | 005 | Given a lend with K1 is still in flight, when the same request arrives, then it answers 409 IDEMPOTENCY_IN_FLIGHT with Retry-After and no second effect follows. | 003 | P | NOT_RUN |
| TST-I02-API-005 | 050 | Given a lend, return, lost, found, restore or late-entry request with no Idempotency-Key or a malformed one, when it is sent, then it answers 400 IDEMPOTENCY_KEY_REQUIRED and has no effect. | 003, 004, 005, 006, 007, 012 | S | NOT_RUN |
| TST-I02-API-006 | 001, 013 | Given E-002 is on loan, when a lend is requested with and without an override reason and PERM-I02-003, then it answers 409 COPY_ON_LOAN with overridable false each time and no loan is created. | 003 | S | NOT_RUN |
| TST-I02-API-007 | 059 | Given E-002 is on loan to Siswa Contoh B, when a lend naming B is requested it answers 409 ALREADY_ON_LOAN_TO_MEMBER, and a lend naming Siswa Contoh A answers 409 COPY_ON_LOAN with no sign of the holder. | 003 | I | NOT_RUN |
| TST-I02-API-008 | 010, 011, 012 | Given a member at the limit, when the refusal 422 has overridable true and the lend is repeated with an override reason under a new key, then a holder of PERM-I02-003 gets 201 with overrideApplied true and a caller without it gets 403 FORBIDDEN; the override is listed without any member. | 003, 013, 015 | I | NOT_RUN |
| TST-I02-API-009 | 008, 009, 051 | Given a damaged copy, a suspended member, and a category with no loan period or limit, when a lend is requested for each, then it answers 422 with COPY_NOT_LENDABLE, MEMBER_INACTIVE and POLICY_MISSING, overridable false, and nothing is created. | 003, 018 | I | NOT_RUN |
| TST-I02-API-010 | 002, 032 | Given an identifier of another school and one that does not exist, when a staff operation names each, then both answer the same 404 NOT_FOUND body and no field reveals the other school. | 001, 002, 003 | S | NOT_RUN |
| TST-I02-API-011 | 003, 046, 060 | Given a principal without the permission, one whose role was revoked (after the bound) and one whose session ended, when each calls a staff operation, then the answers are 403, 403 and 401, and the 403 body never names a deciding layer. | 001, 003, 014 | S | NOT_RUN |
| TST-I02-API-012 | 015, 016 | Given an active loan L1 of copy E-001, when a return naming the copy and expecting L1 is sent with K2 and again with K2 within 24 hours, then the first answers 200, the second answers the same body with Idempotent-Replayed: true, and the loan was closed once. | 004 | I | NOT_RUN |
| TST-I02-API-013 | 068 | Given a return closed loan L1 of E-001 under K4 and 24 hours have passed on a fake clock, when the same return (expecting L1) is sent with K4, then it answers 422 NO_ACTIVE_LOAN and nothing changes. | 004 | I | NOT_RUN |
| TST-I02-API-014 | 068 | Given loan L1 was closed, the key has expired and E-001 was lent again as L2, when a return for E-001 expecting L1 is sent, then it answers 422 NO_ACTIVE_LOAN, the refusal is recorded and L2 stays active (candidate answer to OQ-I02-18). | 004 | I | NOT_RUN |
| TST-I02-API-015 | 018, 062 | Given the borrower's membership is suspended, when the return is sent, then it answers 200, and neither the request schema nor the response schema holds a member field. | 004 | I | NOT_RUN |
| TST-I02-API-016 | 019, 020 | Given a return with condition damaged, when it succeeds, then copyStatus is damaged and a following lend of that copy answers 422 COPY_NOT_LENDABLE. | 004, 003 | I | NOT_RUN |
| TST-I02-API-017 | 017, 021, 057, 058 | Given an active loan, when it is recorded lost, found and restored in turn, then the outcomes are lost, found (loan stays closed; a return for the copy expecting the closed loan answers 422 NO_ACTIVE_LOAN) and lendable. | 005, 006, 007, 004 | I | NOT_RUN |
| TST-I02-API-018 | 069, 030 | Given E-005 is recorded lost and not found, when restore is requested, then it answers 422 STATUS_CHANGE_NOT_ALLOWED, the status is unchanged and the refusal is recorded without a member. | 006, 007 | I | NOT_RUN |
| TST-I02-API-019 | 057, 014, 029 | Given a candidate privileged operation (restore, membership, policy, registration) is called without a recent step-up, then it answers 403 STEP_UP_REQUIRED with maxAgeSeconds and has no effect; repeating it after step-up with the same key succeeds once. | 007, 016, 017, 019, 020 | S | NOT_RUN |
| TST-I02-API-020 | 020 | Given the contract file, when its paths and bodies are inspected, then no operation records a copy as damaged outside a return and the return condition is the only damaged input. | 004 | S | NOT_RUN |
| TST-I02-API-021 | 055, 056 | Given lookup is enabled for member code only, when staff look up by name, then it answers 404 NOT_FOUND; every lookup is recorded without the key value. | 008 | S | NOT_RUN |
| TST-I02-API-022 | 022, 023 | Given overdue loans in two schools, when staff of one list them with a limit and a cursor, then only their school appears, the order is stable across pages and the response is no-store. | 009 | I | NOT_RUN |
| TST-I02-API-023 | 065 | Given a membership of another school, when staff ask for its active loans, then it answers 404 NOT_FOUND; for the own school no closed loan is returned. | 010 | S | NOT_RUN |
| TST-I02-API-024 | 037, 053 | Given a role not designated for history, when the loan history is requested, then it answers 403 FORBIDDEN; a designated role gets 200 and the view is recorded. | 011 | S | NOT_RUN |
| TST-I02-API-025 | 028, 001 | Given a copy with an active loan, when a late loan is entered for it, then it answers 409 COPY_ON_LOAN; an actual time after the server time answers 400 VALIDATION_FAILED. | 012 | I | NOT_RUN |
| TST-I02-API-026 | 034 | Given an anonymous request to the public operation, when a credential, a cookie or a tenant parameter is sent, then it is refused or ignored and the response holds none of the fields prohibited by OPR-I02-03. | 021 | S | NOT_RUN |
| TST-I02-API-027 | 032, 033 | Given an unknown or unverified host, when the public operation is called, then it answers 404 NOT_FOUND naming no school; a known school host returns only that school's rows. | 021 | S | NOT_RUN |
| TST-I02-API-028 | 036, 064 | Given requests above the limit, when the public operation is called, then it answers 429 RATE_LIMITED with Retry-After and an identical body for every bucket, and other clients are unaffected. | 021 | S | NOT_RUN |
| TST-I02-API-029 | 064 | Given a titleRef that has no projection, when it is requested, then it answers 200 with an empty list, not an error, and unknown and unavailable cannot be told apart. | 021 | I | NOT_RUN |
| TST-I02-API-030 | 034 | Given a public response, when its headers are read, then there is no Set-Cookie, Vary names Host and Origin, Access-Control-Allow-Origin equals the verified origin and is never a wildcard, and the refusals other than 404 carry the same CORS headers and expose Retry-After. | 021 | S | NOT_RUN |
| TST-I02-API-031 | 041, 045 | Given any staff operation, when it answers (including every error), then Cache-Control is no-store and no member or copy code appears in the URL. | 001, 002, 003 | S | NOT_RUN |
| TST-I02-API-032 | 034, 041 | Given canary member names and numbers pushed through every operation, when public responses, caches and logs are searched, then there are 0 matches (links TST-I02-034 and 041). | 021, 003 | S | NOT_RUN |
| TST-I02-API-033 | 007 | Given each refusal cause of section 6, when it occurs, then the response carries the documented status, error.code and details.reason, and the consumer shows the documented copy. | 003, 004 | I | NOT_RUN |
| TST-I02-API-034 | 007 | Given a body over the limit, a non-JSON body and a malformed field, when each is sent, then the answers are 413, 415 and 400 with coded details and no echoed value. | 003 | S | NOT_RUN |
| TST-I02-API-035 | 003, 032 | Given an X-AWBMS-Tenant-ID that differs from the session tenant, when a staff operation is called, then it answers 401 AUTHENTICATION_REQUIRED, and no tenant identifier is accepted from a path or a body. | 001, 003 | S | NOT_RUN |
| TST-I02-API-036 | 035, 034 | Given duplicate and out-of-order delivery of EVT-I02-001 to 004, when the projection consumes them, then public availability equals a recompute and no payload holds a member reference. | 021, 020 | P | NOT_RUN |
| TST-I02-API-037 | 029 | Given a policy change, when it commits, then one audit row names the changed fields without free text and the response lists the same names. | 019 | I | NOT_RUN |
| TST-I02-API-038 | 003 | Given a staff operation, when it is called directly from a browser origin, then no CORS headers are returned and no preflight is offered; only the consumer broker calls it. | 014 | S | NOT_RUN |
| TST-I02-API-039 | 014 | Given a membership suspended at time T, when a lend follows, then it answers 422 MEMBER_INACTIVE, and a return of that member's loan is still accepted. | 017, 003, 004 | I | NOT_RUN |
| TST-I02-API-040 | 005, 067 | Given a refusal, when the response is read, then it never carries Idempotent-Replayed; every replay of a success carries it. | 003 | S | NOT_RUN |
| TST-I02-API-041 | 017, 030, 058 | Given E-004 has no active loan and E-005 has a loan that closed lost, when a return or a lost request for each is sent with expectedLoanId null, then each answers 422 NO_ACTIVE_LOAN, nothing changes and each refusal is recorded without a member. | 004, 005 | I | NOT_RUN |

Cells of the REQ and API columns are the numbers after `REQ-I02-` and `API-I02-`. The check of section 14 fails when a test names an operation that does not list it or a requirement that the PRD does not define.

## 14. Mock plan and executed specification checks

### 14.1 Mock plan and status

A generated mock is a step 8 obligation: AWBMS ADR-0018 group A chose an example-replay mock whose fixture is generated from the contract and guarded by a drift check, and the AWSS blueprint requires frontend work against a mock before the backend. AWSS holds documentation only, so where the mock and its generator live is a decision (`OQ-I02-API-06`).

| Item | Status |
| --- | --- |
| Contract examples validate against their schemas | Executed as a specification check (`EC-I02-API-01`, check `SPC-I02-06`), PASS |
| Linkage of each response example to a request example and to its parameters (`x-request`, `x-parameters`) | Executed as a specification check (`SPC-I02-07`), PASS; this is the input a fixture generator would use, not a replay |
| Fixture JSON generated from the contract (operationId, example name) | NOT_RUN: not built; plan only |
| Generated mock server | NOT_RUN: none was built or run |
| Consumer cases `CC-I02-001` to `018` against a mock | NOT_RUN; blocked (`BLK-I02-API-05`, `07`) |
| Parity against a real service | NOT_RUN; no service exists (`BLK-I02-API-01`) |

An in-memory replay of the examples was tried in an earlier draft and is not claimed: it served each example back and compared it with itself, and the idempotency sequence it checked was written into the script, so it showed no property of the contract.

Plan, in order: choose the home and tool (`OQ-I02-API-06`); generate a fixture from the examples keyed by operationId and example name, with a script that fails when fixture and contract disagree; serve it, selecting a scenario by example name or by the `x-request` of a request example; run `CC-I02-001` to `017` against it; record every difference between the mock and the contract; later run the same cases against the real service. A replay mock shows shapes and the documented sequence; it does not enforce authorization, idempotency, limits or row-level isolation, so it cannot discharge any `TST-I02-` or `TST-I02-DM-` test.

### 14.2 Executed specification checks

No OpenAPI validator was available without installing packages (`python3 -I -c "import openapi_spec_validator"` raised `ModuleNotFoundError`) and no OpenAPI-specific linter exists in the environment, so none was run; the owner has not adopted one (`BLK-I02-API-08`). The check is therefore a script of this repository, [`contracts/check_i02_circulation_contract.py`](contracts/check_i02_circulation_contract.py): a specification check, not product code. It uses the standard library, PyYAML 6.0.1 and `jsonschema` 4.10.3 (Draft 2020-12), with local checkers for the `date-time`, `uuid` and `date` formats. It checks the structure of the candidate file and the agreement of this document with it; it is not a conformance test, not the verdict of an OpenAPI tool, and says nothing about a product. Committing the script does not adopt a validator.

Command, run from the repository root on 2026-12-10 under the maintainers' local CI limiter, on `main` `8c6b218` plus this change:

```text
python3 -I docs/slices/i02/contracts/check_i02_circulation_contract.py --self-test
```

Exit status: 0. The first part of the output is `EC-I02-API-01` (the checks on the file and on this document); the second part is `EC-I02-API-02` (the self-test: nine mutations of an in-memory copy, each of which must make the named check fail).

| ID | What it shows | Result |
| --- | --- | --- |
| EC-I02-API-01 | Checks `SPC-I02-00` to `18` on the committed file and on this document | See the summary line below |
| EC-I02-API-02 | Each of nine mutations is detected by the named check, so the checks are not vacuous | See the self-test summary below |

Output as printed:

```text
file: docs/slices/i02/contracts/i02-circulation.openapi.yaml
operations: 21; paths: 20; component schemas: 40
PASS SPC-I02-01: header, not-registered statement, hosts under example.test, path prefix
PASS SPC-I02-02: every $ref resolves and every component is referenced
PASS SPC-I02-03: operations: ids, actors, security, servers, path parameters, required extensions
PASS SPC-I02-04: refusals use the ApiError envelope, an AWBMS code of the right status and category, headers and examples
PASS SPC-I02-05: reason codes: PRD names, map, examples, x-rsn, overridable
PASS SPC-I02-06: examples validate against their schemas (Draft 2020-12) (301 examples)
PASS SPC-I02-07: example linkage: x-request and x-parameters name existing request examples and parameters
PASS SPC-I02-08: participant and staff schemas and envelopes are closed
PASS SPC-I02-09: idempotency: profile, header, replay header and status set, reasons for operations without a key
PASS SPC-I02-10: permissions exist in PERM-I02 of the data design, keys match, map agrees with the operations
PASS SPC-I02-11: public safety: no member data, CORS headers on every verified-origin response, cache and cookies
PASS SPC-I02-12: privacy: no amount or profiling field, no member reference in events, opaque ids, no code in a URL
PASS SPC-I02-13: data-need and screen maps cover the UX document
PASS SPC-I02-14: events: producers, consumers, payload schemas, envelope validation
PASS SPC-I02-15: consumer obligations are defined and used
PASS SPC-I02-16: x-trace identifiers exist in the source documents
PASS SPC-I02-17: the companion document agrees with the contract (catalogue, traces, tests, maps, ids, requirement coverage)
PASS SPC-I02-18: return and lost name the copy and the expected loan; damage only inside a return (OQ-I02-18 option 1b)
SUMMARY: 19 passed, 0 failed (none)
SELF-TEST: each mutation is applied to an in-memory copy and must fail the named check
  FAIL as intended: an operation without x-permission -> SPC-I02-10 (failed: SPC-I02-03, SPC-I02-10, SPC-I02-17)
  FAIL as intended: an event without a consumer -> SPC-I02-14 (failed: SPC-I02-14)
  FAIL as intended: an example with a malformed date -> SPC-I02-06 (failed: SPC-I02-06)
  FAIL as intended: a refusal example with a code of another status -> SPC-I02-04 (failed: SPC-I02-04, SPC-I02-05, SPC-I02-06)
  FAIL as intended: an open error envelope -> SPC-I02-08 (failed: SPC-I02-08)
  FAIL as intended: a member name in a public example -> SPC-I02-11 (failed: SPC-I02-11)
  FAIL as intended: a return request that does not require expectedLoanId -> SPC-I02-18 (failed: SPC-I02-18)
  FAIL as intended: a required idempotency key without its header parameter -> SPC-I02-09 (failed: SPC-I02-09)
  FAIL as intended: a public refusal without a CORS header -> SPC-I02-11 (failed: SPC-I02-11)
SELF-TEST SUMMARY: 9 of 9 mutations detected
```

These are specification checks: they show internal consistency, not that an OpenAPI tool accepts the file, that the contract is complete, or that it is right. The documentation checker for this repository was also run on the changed documents (result in the pull request). Nothing else was executed: no OpenAPI lint, no mock server, no consumer harness, no contract test of section 13.

## 15. Alignment edits to sibling documents

Allowed by the brief of this changeset; minimal; each also has a changelog line in its document. The findings come from PRD v0.4.0 section 17.1, `OQ-I02-18` and the independent review of this changeset (`F6-`).

| File | Edit | Reason |
| --- | --- | --- |
| `I02-DATA-ACCESS-ALGORITHMS.md` v0.2.0 to v0.2.2 | `RSN-I02-16` added to the `refusal_records.reason_code` check; `ALG-I02-009` records refused copy status changes (`record_lost`, `record_found`, `restore`) with `RSN-I02-16`; `ALG-I02-005` and `006` refuse with it | `REQ-I02-030`, `069`; PRD section 17.1 "returned to #5" |
| `I02-DATA-ACCESS-ALGORITHMS.md` | Stale statements corrected: `BLK-I02-DM-04` and `OQ-I02-DM-06` said the refusal code was missing; the baseline, the relationships and the oracle range named PRD v0.3.0, `REQ-I02-001` to `066` and `TST-I02-001` to `066` | `RSN-I02-16` exists since PRD v0.4.0, which has 69 requirements and 69 tests |
| `I02-DATA-ACCESS-ALGORITHMS.md` | Return and lost name the copy and the expected loan (`ALG-I02-003`, `004`, `010`, `FM-I02-15`, data need 02); new oracle `TST-I02-DM-045` (`NOT_RUN`) | Candidate for `OQ-I02-18` option 1b (section 7) |
| `I02-UX-PROTOTYPE-UXT.md` v0.2.0 to v0.2.2 | `DN-I02-18` no longer lists "damaged" as a status-change target; `DN-I02-02` and `04` carry the loan reference | Finding `F5-R11`, `REQ-I02-020`; `OQ-I02-18` candidate |
| `I02-UX-PROTOTYPE-UXT.md` | Copy `MSG-I02-50` (`RSN-I02-15`) and `MSG-I02-51` (`RSN-I02-16`), and refusal rows for `RSN-I02-11`, `15`, `16` in section 5.4 | `RSN-I02-11` to `16` came with PRD v0.3.0 and v0.4.0; 15 and 16 had no screen copy |
| `I02-UX-PROTOTYPE-UXT.md` | Stale statements corrected: baseline versions, `REQ-I02-001` to `054`, `RSN-I02-01` to `10`, "ten refusal messages" in `UXT-I02-17`; "Catat rusak" marked as without a requirement; section 5.9 says title search is I01's | Finding `F6-13` |

Not edited, returned to the owner of the document (`BLK-I02-API-11`): PRD `REQ-I02-068` and `OQ-I02-18` wording (a stale repeat is refused when the expected loan is not the active loan, not only when the copy has no active loan); whether the `UI-I02-007` control "Catat rusak" stays; the wording differences between PRD v0.4.0 `RSN-I02-11`, `13`, `14` and `MSG-I02-42`, `34`, `36`.

## 16. Open questions and options

Recommended option first. None is decided here.

| ID | Question | Options | Consequence |
| --- | --- | --- | --- |
| OQ-I02-API-01 | Which shape stops a stale return (`OQ-I02-18`) without losing the refusal of a return for a copy with no active loan? | DECIDED by `DEC-015` (2026-12-10): 1b. Copy in the path, `expectedLoanId` in the body (section 7). Not chosen: 1. Loan id in the path. 2. Copy version. 3. Desk confirmation only. 4. Longer AWBMS key period | 1b changes `API-I02-004`, `005`, `012` and `ALG-I02-003`, `004`, `010`; 1 makes `REQ-I02-017` and `030` client-only; 2 and 3 are weaker; 4 needs AWBMS |
| OQ-I02-API-02 | Where does the local reason code travel? | 1. `error.details.reason` with an existing AWBMS code (candidate). 2. New AWBMS codes. 3. Message text only | Option 1 needs no AWBMS change; 2 needs AWBMS to add codes; 3 breaks stable codes (`REQ-I02-007`) |
| OQ-I02-API-03 | How do lookups carry codes? | 1. `POST` with the code in the body (candidate). 2. `GET` with the code in the query | Option 2 puts member codes in logs and caches (`DR-I02-11`) |
| OQ-I02-API-04 | How is the public response cached? | 1. `no-store` until the freshness bound is set (candidate). 2. Short public cache within the bound. 3. Edge purge from events | Option 1 is safe and slower under load; 2 and 3 need the bound and an AWBMS decision |
| OQ-I02-API-05 | Where do permission flags and the school name come from? | 1. I02 `getLibraryContext` (candidate, `API-I02-014`). 2. Extend the AWBMS session introspection. 3. None: the server decides on each attempt | Option 2 avoids a new operation; 3 weakens `DR-I02-04` |
| OQ-I02-API-06 | Where does the generated mock live? | 1. AWBMS verification crate after admission (as ADR-0018). 2. The consumer repository (Astro gate B). 3. A tool run only in consumer CI. 4. AWSS | Option 4 breaks the documentation-only rule and needs an owner decision; 1 delays the mock until admission |
| OQ-I02-API-07 | How does the OPAC page get title text? | 1. Astro composes an I01 title call with `API-I02-021` at request time. 2. I01 embeds availability. 3. I02 holds a title read model | Option 3 widens I02 and `DPI-I02`; 2 couples I01 to I02 |
| OQ-I02-API-08 | Keep the outline operations without a screen? | 1. Keep as `outline`, add screens in a later pass (candidate). 2. Drop until a screen exists. 3. Specify fully now | Option 2 leaves permissions without a consumer; 3 specifies without a validated need |
| OQ-I02-API-09 | How does AWBMS list idempotent operations of a module? | 1. A per-module declaration in the module contract. 2. Extend the AWBMS list | Both need an AWBMS decision (`BLK-I02-API-10`) |
| OQ-I02-API-10 | Is an AsyncAPI file wanted? | 1. No, until AWBMS exposes module events (candidate). 2. Export the four events now | Option 2 is mechanical and adds a second file to keep in sync |

## 17. Blocker register

| ID | Description | Evidence | Owner role | What unblocks it | Affects |
| --- | --- | --- | --- | --- | --- |
| BLK-I02-API-01 | AWBMS has not admitted a library module, no AWBMS Gate 9 has passed, and the contract cannot be registered | `BLK-I02-01`; `DEC-006`; DECISIONS "Upstream dispositions" | AWBMS maintainers and repository owner | The AWBMS v1 Gate 9 decision, a post-v1 PRD delta and ADR, an admission record | #6, #7 |
| BLK-I02-API-02 | Title metadata (I01) and member display names (A03) have no source contract | `BLK-I02-06`; `MemberSummary.displayName`, `titleDisplay`, `catalogue` | Owners of issues #8 and #10 | An input contract for I02 | #6, #7 |
| BLK-I02-API-03 | No source for the caller's I02 permission flags, the school display name and the session expiry warning (`DN-I02-12`, `13`) | `API-I02-014` is invented here; AWBMS `auth/session` content for modules is unknown | AWBMS maintainers | A decision on `OQ-I02-API-05` | #4, #6 |
| BLK-I02-API-04 | The staff host is undecided, so no consumer case can be bound | `BLK-ADM-13`; `BLK-I02-UX-01`; `CC-I02-018` | Repository owner with AWCMS maintainers | A host decision in issue #2 | #4, #6, #7 |
| BLK-I02-API-05 | The Astro BFF is not built, no Astro decision names AWBMS, and whether the OPAC page and the public operation share a host (section 8) is open | `BLK-ADM-12`; admission section E.1 | Frontend maintainers and repository owner | An Astro ADR naming AWBMS and a built broker | #6, #7 |
| BLK-I02-API-06 | Lynx has no native session model; no persona-app operation is defined | `BLK-ADM-08` | AWBMS and AWCMS-Lynx maintainers | A native-client session decision and an admitted self-view | #6 |
| BLK-I02-API-07 | No mock tool or home is chosen; the AWBMS mock covers only the 15 consumer paths and the consumer harness `SC-2` is not performed | `BLK-ADM-07`, `BLK-ADM-14`; `OQ-I02-API-06` | AWBMS maintainers with the owner | A decision on `OQ-I02-API-06` and a built fixture generator | #6, #7 |
| BLK-I02-API-08 | No OpenAPI-specific validator or linter is installed or adopted; only the check script of section 14 ran | Section 14.2 | Repository owner | A chosen and installed validator (not forced by this issue) | #6, #7 |
| BLK-I02-API-09 | Rate-limit budgets, the OPAC freshness bound, retry limits and the revocation period for `REQ-I02-046` have no value | `RLC-I02-01` to `03`; `REQ-I02-035` | Owner with operations planning | Values after a baseline | #6, #7 |
| BLK-I02-API-10 | The contract needs AWBMS decisions: idempotency list for module operations, a stricter lookup sub-budget, step-up flags for the candidate privileged keys, the permission modes `any` and `any-held` (`CD-I02-API-12`), and event consumers | `OQ-I02-API-09`; `RLC-I02-02`; `PERM-I02-006`, `013`, `014` | AWBMS maintainers | The post-v1 PRD delta and ADR | #6, #7 |
| BLK-I02-API-11 | PRD and UX follow-ups are outstanding: `REQ-I02-068`/`OQ-I02-18` wording, no screen for `API-I02-010` to `020`, the "Catat rusak" control, copy wording differences, and the no-reason 409 for duplicates | Sections 5, 6, 15 | Process owner; PRD and UX owners | An update of PRD and UX documents | #3, #4 |
| BLK-I02-API-12 | Usability tests are `NOT_RUN` and the UX freeze is held, so the data needs, and therefore this contract, cannot be frozen | `BLK-I02-UX-03`; UX section 7.5 | Research lead with the process owner | Sessions and evidence records | #4, #6, #7 |
| BLK-I02-API-13 | No security reviewer has reviewed tenant binding, CORS, cache or the public projection of this contract | `BLK-I02-12` | Security reviewer | A dated review | #6, #7 |

## 18. Acceptance criteria for issue #6

The issue stays open (`DEC-003`): reviews by the process owner and security, frozen contracts, a generated mock and consumer runs need real activity or upstream decisions.

| Clause | Status | Evidence or reason |
| --- | --- | --- |
| AC1: Given a valid contract, when linted and mocked, then examples match schemas | Partly satisfied | Examples validate (`EC-I02-API-01`, check `SPC-I02-06`, PASS); no OpenAPI-specific lint ran (`BLK-I02-API-08`); no mock server ran (section 14.1) |
| AC2: Given a missing permission or event consumer, then the trace review fails | Satisfied as a specification check | `SPC-I02-10` (permissions) and `SPC-I02-14` (events) pass on the file; the self-test (`EC-I02-API-02`) shows that an operation without `x-permission` and an event without a consumer fail as intended |
| AC3: Given `NOT_RUN`, then it is not `PASS` | Satisfied as recorded | All `TST-I02-API` and `CC-I02` are `NOT_RUN` or `BLOCKED`; the executed checks are named as specification checks |
| Architecture addition: AWBMS sole backend, AWCMS frontends only, no dual write, no direct database, no legacy dependency, missing prerequisites explicit | Satisfied in text; review `PENDING` | `CD-I02-API-01`, `09`; sections 8 and 11; `BLK-I02-API-01`, `04` to `06` |
| Scope: OpenAPI fragment per owner | Drafted, `CANDIDATE` | `contracts/i02-circulation.openapi.yaml`, not registered; "per owner" means the AWBMS maintainers decide (`BLK-I02-API-01`) |
| Scope: AsyncAPI only if needed | N/A (no external consumer) | Section 10; `OQ-I02-API-10` |
| Scope: error schema, idempotency, consumer, cache and public projection | Drafted, `CANDIDATE` | Sections 6 to 9 and 11 |
| Scope: generated mock | NOT_RUN | Plan only; section 14.1 |
| Scope: mapping REQ, THR, UI, TBL, PERM, ALG, API, TST and given-when-then | Drafted, `CANDIDATE` | Sections 5, 12 and 13; checks `SPC-I02-13`, `16` and `17` |
| Steps: read AGENTS, ADRs and owner repository HEAD | Partly | AWBMS read at pin `63c018a` only; later AWBMS main was not read |
| Steps: review with process owner and security | `PENDING` | `BLK-I02-API-12`, `13` |
| DoD: evidence and source versions recorded | Drafted; independent review `PENDING` | Header; section 2 |
| DoD: applicable checks pass | See pull request | Documentation checker result is reported on the pull request; section 14.2 for the check script |
| DoD: human review per authority | `PENDING` | Independent reviewer (`DEC-002`), process owner, security reviewer |
| DoD: no claim of unexecuted tests or approvals; no private data | Drafted; independent review `PENDING` | Section 19; synthetic data only |
| DoD: single issue, branch, PR, `Closes` | Not applicable here | Handled when the pull request is opened; issue #6 must stay open |
| Dependency: issue #5 done or blocker validly disposed | `BLOCKED` | The #5 documents are on main but issue #5 stays open (`DEC-003`); this proceeds as a candidate (`BLK-I02-DM-01` to `10` apply) |

## 19. What this document does not claim

It does not claim that any operation, path, schema, error code or event is decided, registered, frozen, implemented or accepted by AWBMS; that AWBMS has admitted or can host a library module; that any consumer, mock or contract test exists or was run; that a generated mock server exists; that the contract file passes any OpenAPI validator or linter (none was run); that the check script shows more than internal consistency; that the examples are policy values (they are illustrative) or real data; that any screen, host, broker, native session or step-up flag exists; that any rate limit, cache lifetime or freshness bound has a value; that any process owner, security reviewer, privacy reviewer or maintainer reviewed anything; or that the design is compliant, certified, usable or ready for implementation. It authorizes no product code and does not pass any Gate 9 or Gate 15.

## Changelog

- v0.2.1 (2026-12-10): `OQ-I02-API-01` decided by the owner (`DEC-015`, option 1b); `CD-I02-API-07` and section 7 aligned; no change to the operations or the OpenAPI file, which stays a not-frozen candidate.
- v0.2.0 (2026-12-10): independent review fixes `F6-01` to `F6-17` (Document Changeset `I02-05`): return and lost take the copy in the path and `expectedLoanId` in the body (`OQ-I02-18` option 1b, so that `REQ-I02-017` and `030` keep a service refusal), new `TST-I02-API-041`; public refusals carry the CORS headers and expose `Retry-After`, per-operation `servers`; contract moved to `docs/slices/i02/contracts/` with the committed check script `check_i02_circulation_contract.py` (checks `SPC-I02-00` to `18` and a self-test); the in-memory replay is no longer claimed; the file shrinks by a root idempotency profile, root permission keys and sets, compact `x-trace`, one-line leaf mappings and thin outline operations; `any` and `any-held` permission modes declared as an extension (`CD-I02-API-12`); closed event envelope with per-event payloads; closed `ErrorDetails` with `retryAfterSeconds`; `maxLength` on request strings; `expectedSettingsVersion`; stale statements of the data design and the UX document fixed (data design and UX document v0.2.2); the internal tool name removed; baseline re-pinned to main `8c6b218`.
- v0.1.0 (2026-12-10): First candidate API contract, consumer cases and mock plan for pilot I02 (Document Changeset `I02-05`, issue #6): operations `API-I02-001` to `021`, events `EVT-I02-001` to `004`, consumer obligations `CO-I02-01` to `13`, consumer cases `CC-I02-001` to `018` (`NOT_RUN`), rate-limit classes `RLC-I02-01` to `03`, contract tests `TST-I02-API-001` to `040` (`NOT_RUN`), conventions `CD-I02-API-01` to `11`, evidence `EV-I02-API-01` to `07`, executed specification checks `EC-I02-API-01` to `07`, questions `OQ-I02-API-01` to `10`, blockers `BLK-I02-API-01` to `13`; the candidate OpenAPI file; alignment edits to the data design (v0.2.1) and the UX document (v0.2.1). Not merged; superseded by v0.2.0.

