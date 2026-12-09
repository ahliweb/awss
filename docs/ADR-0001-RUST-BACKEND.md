# ADR-0001 — AWSS Rust-first backend and AWCMS frontend

Version: v0.3.0 | 2026-12-09 | Status: Accepted (owner direction, 2026-12-08, recorded in issue #1 "Architecture rebaseline"); integration design Proposed pending #2 | Issue #1 | Lifecycle step: 1
Document Changeset: FND-03
Evidence baseline: AWSS main 8fce40b; AWBMS 63c018a8b89f8a4cc883194cdf7d15bf2c1e2953 (observed 2026-12-09; earlier observation bf610fa); AWCMS 0fdd00a; AWCMS-Astro a197165; AWCMS-Lynx c2932ec; AWCMS-One cf1bfad.

IDs are namespaced: capability IDs `A01`…`U03`, references `REF-nn`, conflicts `CON-nn`. The owner decisions DEC-001…DEC-005 are in [the decision register](DECISIONS.md).

No upstream ADR is amended by this record.

## Context
The AWSS repository started empty, and issue #1 asks for a public-safe specification baseline for a 94-capability multi-school ecosystem. On 2026-12-08 the repository owner directed that AWBMS (a Rust backend, still at specification stage) is the only target system of record and that the AWCMS family supplies frontends only (see [DEC-001](DECISIONS.md#decisions)). AWCMS is therefore a behavioural and security reference, not a runtime dependency. This record states the resulting boundary, the frontend candidates and the blockers that the AWBMS scope and decisions impose on AWSS.

## Decision
AWSS targets **ahliweb/awbms as the sole authoritative backend**, Rust-first. Use the AWBMS accepted Rust 2024 / Tokio / Axum + Tower / SQLx / PostgreSQL modular-monolith design, opaque revocable sessions, RBAC + ABAC + SoD + FORCE RLS, outbox/jobs, OpenAPI/AsyncAPI, tracing/OTLP, and storage ports. These are architecture decisions, not shipped AWSS features. No new AWCMS/Bun business backend, no automatic fallback backend and no permanent dual write. Bun remains frontend tooling where appropriate; Node is restricted to the Lynx toolchain per its ADR. No Rust rewrite of frontend is requested.

AWSS retains specifications and coordination until code placement/admission is reviewed. School domain ownership must be admitted into AWBMS through its maintainer process; do not invent a plugin crate path, fork, derived runtime or expand v1 without approval. AWBMS ADR-0009 PD-22 excludes external module developers from v1; internal admission only. The accepted v1 scope is 16 kernel/content/consumer-compatibility capabilities, not all 94 AWSS capabilities. #2 must obtain scope disposition and map dependencies: reuse if implemented and verified, port/redesign if admitted, defer if absent. No external source/build/runtime dependency from AWBMS to AWCMS (REQ-032, VG-15). AWCMS is behavioral/security and frozen compatibility reference, not AWSS runtime backend. Existing AWCMS products remain governed by their own ADRs; no global cutover.

## Frontend selection
| Repository | Target use | Compatibility boundary |
| --- | --- | --- |
| [awcms-astro](https://github.com/ahliweb/awcms-astro) | public school website/SSG; admitted USER admin / server-side BFF | Current backend AWCMS; ADR-0038 and 0057 require ownership/contract review. AWBMS v1 promises only 13 consumed + 2 committed frozen paths (see note 1), not arbitrary school/auth endpoints. |
| [awcms-lynx](https://github.com/ahliweb/awcms-lynx) | student, guardian, teacher persona mobile/web; desktop optional | Current client supports AWCMS/AWCMS-One, not verified AWBMS; its session-token storage on the device does not match the AWBMS broker handoff (see below). Native Android CI build is not device proof; iOS/HarmonyOS hosts reference, validate targets and accessibility/device/session support. |
| [awcms](https://github.com/ahliweb/awcms) | reusable SYSTEM-admin UX/components/patterns, subject to license and extraction/admission | Current SYSTEM admin coupled to its backend. No embedding server modules, direct DB calls or assumption that its admin is a standalone AWBMS client. No admitted home for school SYSTEM-admin screens in AWSS (see note 2). |
| [awcms-one](https://github.com/ahliweb/awcms-one) | optional UI/design/consumer contract reference for commerce-like school services | Template includes the apps/cms backend, so adopting it would create a second business backend (see note 3). Use UI/design reference only; do not duplicate a financial ledger. |
| awcms-mini/micro | none | archived; not standards. |

Notes to the table.
1. Frozen paths. The 13 consumed + 2 committed paths are frozen at AWCMS v10.1.0 / AWCMS-Astro 7b753be (AWBMS ADR-0012). Compatibility with Astro v0.7.2 or later is not established until AWBMS's successor baseline ADR.
2. Admin surface. AWBMS ADR-0013 makes every v1 slice contract-only with no AWBMS-owned screen and keeps staff screens in the existing AWCMS admin, which is bound to the AWCMS backend. AWSS therefore has **no admitted home for school SYSTEM-admin screens**. #2 must name the owning repository for a contract-only admin surface (not AWBMS v1, and not the AWCMS runtime) or record it as a blocker.
3. AWCMS-One. Root ADR-0024 (`docs/adr/0024-awcms-one-is-template-only-derived-apps-own-their-backend.md`) requires a derived app to own and operate its own backend.

All frontend access is through versioned AWBMS APIs (or narrowly scoped BFF). Backend enforces policy on every request. A BFF may orchestrate presentation/session forwarding, not own authoritative domain writes, credentials or tables. Define tenant binding, session/cookie/CSRF, CORS, revocation, error envelope, idempotency, pagination, cache invalidation, public/private projection and event ownership. Do not equate a frozen content contract with school domain compatibility. #6 generates mocks from reviewed contracts; test each consumer against mock and actual backend before release. No exposure of confidential data in static builds or public caches.

AWBMS ADR-0016 selects a broker session handoff: the consumer's server holds the AWBMS session token and the browser holds only the consumer's cookie (machine credential class MC-B). The Astro BFF fits this. Lynx native and desktop apps store tokens on the device (Lynx ADR-0004), and AWBMS has no accepted pattern for that yet. #2 must obtain an AWBMS decision before Lynx is planned as an AWBMS client.

## Readiness and consequences
AWBMS at 63c018a (v0.5.0 released 2026-12-08, plus unreleased step 4–8 work): Stage 1 signed off; Stage 2 PRD accepted (86 REQ after ADR-0017/0019); lifecycle step 3 threat model and DPIA drafted, awaiting human review; steps 4–8 (consumer-interface validation, ERD v0.4.0, authorization matrix v0.2.1, algorithm spec v0.2.0, OpenAPI 3.1/AsyncAPI 3.0 v0.1.0-draft) are DRAFT/PROPOSED with directions decided in ADR-0013…0019. There is still no application module, HTTP surface, migrations, deployment or benchmark; the contract mock is in-process verification tooling (ADR-0018). The gate register includes VG-01/03/04/15 PASS and VG-05/09/12 OPEN; these passes do not prove product behavior.

Product code requires the lifecycle Gate 9 (Definition of Ready, AWBMS ADR-0004) of every AWBMS v1 slice the school slice depends on, and of the school slice itself. This is not verification gate VG-09 (performance evidence). Gate 15 and actual integration/parity, security, recovery and performance evidence are required before release. UI research/spec/mock preparation may proceed under the applicable lifecycle, not runtime product code before Gate 9. Prior I02 desk assessment No-Go remains. No timeline/availability promise. Review backend readiness, lawful data, capacity and deployment profile separately. Rust selection is not a proof of performance or security.

The AWBMS v1 scope is a further blocker: the school foundations `workflow`, `reporting`, `sync_storage` and `form_drafts` are v1 Won't have, and several others are outside AWBMS scope. See BLK-FND-01 and the status table in the [Master Blueprint](MASTER-BLUEPRINT.md#capability-catalogue-94-ids-21-business-groups).

## Alternatives
AWCMS backend now (rejected as AWSS target by owner); mixed Rust/Bun dual authoritative backend (rejected); independent Rust rewrite (rejected, use AWBMS); contract-only frontend with AWBMS (selected). If upstream scope or schedule blocks AWSS, stop and escalate; do not silently use another backend. Existing legacy data, if any, requires separate migration/reconciliation and single-writer cutover; AWSS has no observed production dataset.

## References
[AWBMS pinned blueprint](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-MASTER-BLUEPRINT.md), [ADR-0004](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0004-adopt-product-development-flow-v2.md), [ADR-0009](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md), [ADR-0012](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md), [ADR-0013](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0013-pd-03-v1-slices-are-contract-only.md), [ADR-0016](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0016-step-7-algorithm-decisions.md), [ADR-0018](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0018-step-8-contract-decisions.md), [gate register](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/gates.json), [AWCMS-Astro](https://github.com/ahliweb/awcms-astro/tree/a197165dc0b8bfe65092d5da2e48c67559859b1c), [AWCMS-Lynx](https://github.com/ahliweb/awcms-lynx/tree/c2932ecd1675ff5587e6f38ab251cf3e0d07a228), [AWCMS-One](https://github.com/ahliweb/awcms-one/tree/cf1bfad6e36bae406931b09ad9dd03720819c710).

## Changelog
- v0.3.0 (2026-12-09): independent review fixes. Status and Context section; AWBMS baseline moved to 63c018a; admin-surface admission (ADR-0013) and session handoff (ADR-0016) stated; frozen-path baseline (ADR-0012); Gate 9 versus VG-09 clarified; AWCMS-One ADR-0024 corrected; v1 scope blocker referenced; SHA permalinks; header and changeset added.
- v0.2.0 (2026-12-08): initial record of the Rust-first AWBMS backend decision, frontend selection and readiness constraints.
