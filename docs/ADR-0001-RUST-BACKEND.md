# ADR-0001 — AWSS Rust-first backend and AWCMS frontend

Version: v0.1.0 | 2026-12-08
Status: Owner direction confirmed; repository integration design pending review (#2). No upstream ADR is amended by this record.

## Decision
AWSS targets **ahliweb/awbms as the sole authoritative backend**, Rust-first. Use the AWBMS accepted Rust 2024 / Tokio / Axum + Tower / SQLx / PostgreSQL modular-monolith design, opaque revocable sessions, RBAC + ABAC + SoD + FORCE RLS, outbox/jobs, OpenAPI/AsyncAPI, tracing/OTLP, and storage ports. These are architecture decisions, not shipped AWSS features. No new AWCMS/Bun business backend, no automatic fallback backend and no permanent dual write. Bun remains frontend tooling where appropriate; Node is restricted to the Lynx toolchain per its ADR. No Rust rewrite of frontend is requested.

AWSS retains specifications and coordination until code placement/admission is reviewed. School domain ownership must be admitted into AWBMS through its maintainer process; do not invent a plugin crate path, fork, derived runtime or expand v1 without approval. AWBMS ADR-0009 PD-22 excludes external module developers from v1; internal admission only. The accepted v1 scope is 16 kernel/content/consumer-compatibility capabilities, not all 94 AWSS capabilities. #2 must obtain scope disposition and map dependencies: reuse if implemented and verified, port/redesign if admitted, defer if absent. No external source/build/runtime dependency from AWBMS to AWCMS (REQ-032, VG-15). AWCMS is behavioral/security and frozen compatibility reference, not AWSS runtime backend. Existing AWCMS products remain governed by their own ADRs; no global cutover.

## Frontend selection
| Repository | Target use | Compatibility boundary |
| --- | --- | --- |
| [awcms-astro](https://github.com/ahliweb/awcms-astro) | public school website/SSG; admitted USER admin / server-side BFF | Current backend AWCMS; ADR-0038 and 0057 require ownership/contract review. AWBMS v1 promises only frozen 13 consumed + 2 committed paths, not arbitrary school/auth endpoints. |
| [awcms-lynx](https://github.com/ahliweb/awcms-lynx) | student, guardian, teacher persona mobile/web; desktop optional | Current client supports AWCMS/AWCMS-One, not verified AWBMS. Native Android CI build is not device proof; iOS/HarmonyOS hosts reference, validate targets and accessibility/device/session support. |
| [awcms](https://github.com/ahliweb/awcms) | reusable SYSTEM-admin UX/components/patterns, subject to license and extraction/admission | Current SYSTEM admin coupled to its backend. No embedding server modules, direct DB calls or assumption that its admin is a standalone AWBMS client. Propose dedicated contract-only admin surface and review ownership. |
| [awcms-one](https://github.com/ahliweb/awcms-one) | optional UI/design/consumer contract reference for commerce-like school services | Full template embeds its own backend (ADR-0024); do not deploy that backend or duplicate financial ledger. Reuse UI only after review. |
| awcms-mini/micro | none | archived; not standards. |

All frontend access is through versioned AWBMS APIs (or narrowly scoped BFF). Backend enforces policy on every request. A BFF may orchestrate presentation/session forwarding, not own authoritative domain writes, credentials or tables. Define tenant binding, session/cookie/CSRF, CORS, revocation, error envelope, idempotency, pagination, cache invalidation, public/private projection and event ownership. Do not equate a frozen content contract with school domain compatibility. #6 generates mocks from reviewed contracts; test each consumer against mock and actual backend before release. No exposure of confidential data in static builds or public caches.

## Readiness and consequences
AWBMS main bf610fa: stage 1/2 approved, stage 3 draft; verification spikes only, no HTTP product, modules, migrations, deployment or production benchmark. Gate register includes VG-01/03/04/15 PASS, VG-05/09/12 OPEN; these passes do not prove product behavior. AWBMS Gate 9 and applicable school-slice Gate 9 are both required before corresponding implementation; Gate 15 and actual integration/parity, security, recovery and performance evidence before release. UI research/spec/mock preparation may proceed under applicable lifecycle, not runtime product code before Gate 9. Prior I02 desk assessment No-Go remains. No timeline/availability promise. Review backend readiness, lawful data, capacity and deployment profile separately. Rust selection is not a proof of performance or security.

## Alternatives
AWCMS backend now (rejected as AWSS target by owner); mixed Rust/Bun dual authoritative backend (rejected); independent Rust rewrite (rejected, use AWBMS); contract-only frontend with AWBMS (selected). If upstream scope or schedule blocks AWSS, stop and escalate; do not silently use another backend. Existing legacy data, if any, requires separate migration/reconciliation and single-writer cutover; AWSS has no observed production dataset.

## References
[AWBMS pinned blueprint](https://github.com/ahliweb/awbms/blob/bf610fa6e4cb2495d633c243c70826f2780e0e6d/docs/architecture/AWBMS-MASTER-BLUEPRINT.md), [ADR-0004](https://github.com/ahliweb/awbms/blob/main/docs/adr/0004-adopt-product-development-flow-v2.md), [ADR-0009](https://github.com/ahliweb/awbms/blob/main/docs/adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md), [gate register](https://github.com/ahliweb/awbms/blob/main/docs/architecture/gates.json), [AWCMS-Astro](https://github.com/ahliweb/awcms-astro/tree/a197165dc0b8bfe65092d5da2e48c67559859b1c), [AWCMS-Lynx](https://github.com/ahliweb/awcms-lynx/tree/c2932ecd1675ff5587e6f38ab251cf3e0d07a228), [AWCMS-One](https://github.com/ahliweb/awcms-one/tree/cf1bfad6e36bae406931b09ad9dd03720819c710).
