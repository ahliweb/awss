# AWSS — AhliWeb Smart School | Master Blueprint
Version: v0.2.0 | 2026-12-08 | DRAFT FOR REVIEW | Issue #1

## Purpose and boundaries
Multi-school/multi-tenant digital backbone for school, foundation, boarding school and associated services, with mobile-first accessibility, auditable processes and human accountability. Educational outcomes, operational burden, equity, resilience and affordability matter more than feature count. The 94 capability IDs below are an original public-safe index of planned scope, not approved requirements, endpoints, tables, module names or runtime status. Each requires atomic REQ and slice evidence. Historical proposals are context only; no commercial, client, or learner records are published here.

AWSS coordinates requirements and evidence. Owner direction 2026-12-08: **AWBMS Rust-first sole target backend and system of record; relevant AWCMS frontend templates**. See [architecture decision](ADR-0001-RUST-BACKEND.md). AWCMS is behavioral/security/compatibility reference only, not runtime dependency or fallback. No independent business backend, dual writer or invented plugin path. School domain admission must be reviewed by AWBMS maintainers; PD-22 excludes external module developers from v1 and the 16 v1 capabilities are not the 94 AWSS features. #2 establishes code ownership and scope disposition before implementation. Astro for public and declared USER admin, Lynx for persona mobile/web, reviewed AWCMS SYSTEM-admin UI patterns; all need AWBMS contract adaptation and approval where existing ADRs bind them to AWCMS. AWCMS-One UI reference only, no embedded backend.

## Source baseline
AWBMS [main bf610fa](https://github.com/ahliweb/awbms/tree/bf610fa6e4cb2495d633c243c70826f2780e0e6d): stages 1–2 accepted, stage 3 threat/privacy draft, no product modules/HTTP/migrations/deployment; VG-01/03/04/15 PASS in register, VG-05/09/12 OPEN. Read AGENTS, blueprint, PRD, ADR-0004/0009, gate register, frozen compatibility fixtures, tests, toolchain and CI at execution HEAD. AWCMS [0fdd00a](https://github.com/ahliweb/awcms/tree/0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd) v10.12.0, 40 modules/79 checks is comparison only; not AWBMS parity proof. [Astro a197165](https://github.com/ahliweb/awcms-astro/tree/a197165dc0b8bfe65092d5da2e48c67559859b1c) v0.7.2, [Lynx c2932ec](https://github.com/ahliweb/awcms-lynx/tree/c2932ecd1675ff5587e6f38ab251cf3e0d07a228) v0.1.1, [One cf1bfad](https://github.com/ahliweb/awcms-one/tree/cf1bfad6e36bae406931b09ad9dd03720819c710) v0.23.0 are frontend/reference candidates, not verified AWBMS clients. [AWSES public guide](https://github.com/ahliweb/cac/blob/main/docs/programs/awses.md) v0.2.1 educational draft.

## Architecture
```mermaid
flowchart TD
  P[Students guardians staff] --> UI[AWCMS Astro or Lynx or reviewed admin UI]
  UI --> API[AWBMS Rust API and access chokepoint]
  API --> M[Admitted Rust domain modules]
  M --> DB[PostgreSQL FORCE RLS]
  M --> O[Transactional outbox and jobs]
  O --> X[Approved provider adapters]
  M --> R[Authorized reports and projections]
  R --> UI
```
Rust 2024, Tokio, Axum/Tower, SQLx, PostgreSQL, reviewed modular monolith; opaque revocable sessions, tracing/OTLP, R2 storage port. Bun/Astro and LynxJS are frontend tools only (Lynx Node toolchain exception). Default-deny RBAC + ABAC + FORCE RLS, non-bypass service roles, explicit tenant and organizational hierarchy, cross-tenant FK protections, owner-specific writes, audit and redaction, immutable migrations, idempotency, outbox and recovery. No external I/O inside DB transactions. Provider callbacks are untrusted until signature/semantics verified. No unrestricted reporting, export, search, job or AI paths. Use the planned AWBMS R2 storage port and verify the media/lifecycle capabilities before reuse; separate local object store or LAN authority requires ADR, conflict policy and restore evidence. Online-first is the proposed AWSS operating profile subject to AWBMS admission/BIA; offline is resilience, not permission for dual writers. No automatic reuse of legacy sync/storage or workflow: these require capability disposition.

## Capability catalogue (94 IDs, 21 business groups)
All rows DRAFT; groups are not runtime module names. The table's named foundation items are **legacy AWCMS capability references**, NOT implemented AWBMS modules or reusable imports. Each needs a verified AWBMS reuse/port/redesign/defer disposition against its v1 scope; no new Rust module without internal admission.

| Group | Capabilities | Legacy capability reference / proposed Rust ownership | Key invariant or control |
| --- | --- | --- | --- |
| A (6) | A01 institution; A02 admission; A03 student/guardian; A04 curriculum/class/calendar; A05 transfer/promotion/alumni; A06 import | tenant_admin, profile_identity, identity_access, form_drafts; school enrollment/curriculum new | school and legal entity scopes explicit; no cross-tenant enrollments |
| B (6) | B01 timetable; B02 attendance/journal; B03 grades; B04 remedial; B05 report cards/graduation; B06 CBT | workflow, reporting; academic/assessment new | immutable finalized grades via correction; durable exam answers |
| C (4) | C01 LMS materials; C02 assignments; C03 question bank/practice; C04 forums/video | media_library, workflow; learning domain new | rights, assignment version, authorized submission |
| D (3) | D01 guardian multi-child; D02 permits/requests; D03 communications/complaints | identity_access, notification channels, workflow; guardian delegation new | verify relation and revocation per child |
| E (6) | E01 fee policy; E02 billing/scholarship; E03 DOKU checkout; E04 settlement/refund; E05 budget/accounting; E06 tax/advanced payments | tax, workflow, reporting; finance/payment ownership admission | payment attempt != confirmed payment != settlement; no custody absent mandate |
| F (4) | F01 incoming letters; F02 outgoing numbering/TTE; F03 records/legal hold; F04 HR | workflow, data_lifecycle, hr_workforce; school records new | document number uniqueness, non-bypass hold |
| G (4) | G01 assets/QR; G02 reservations; G03 maintenance; G04 procurement/disposal | inventory, procurement, booking; asset lifecycle new | one active reservation if exclusive; separation of duties |
| H (4) | H01 merchants/menu/allergens; H02 POS; H03 kitchen/stock/food safety; H04 subsidy/limits | inventory, procurement; canteen new | allergy information limited; no unauthorized wallet or stored value |
| I (5) | I01 catalogue/acquisition/copies; I02 circulation/membership; I03 OPAC/digital rights; I04 stocktake/kiosk/network; I05 literacy/search | media, reporting; library ownership new | one active loan per copy; reading privacy, rights-aware OPAC |
| J (5) | J01 health/screening; J02 UKS visits/referral; J03 Poskestren/sanitation; J04 clinic/RME/FHIR; J05 pharmacy/equipment | workflow, inventory; restricted health domain | UKS not clinic; clinical authority and legal integration separately verified |
| K (4) | K01 achievements/OSIS; K02 discipline/appeal; K03 counselling; K04 safeguarding | workflow; restricted student affairs | no automated consequential decisions; sealed notes |
| L (3) | L01 dashboards; L02 export/official reports; L03 quality/evaluation | reporting; approved projections | tenant/role scoped aggregates and export controls |
| M (6) | M01 boarding identity; M02 beds/care; M03 schedules/diniyah/tahfiz; M04 leave/pickup; M05 daily needs; M06 safety | booking, inventory, workflow; boarding operations | one active bed assignment; authorized pickup |
| N (4) | N01 mosque governance; N02 prayer times; N03 Friday/study/TPQ; N04 signage/audio | site_profile, booking, media; mosque domain | verified local timetable/source and consent |
| O (5) | O01 Ramadan; O02 zakat/fidyah/infak/wakaf; O03 kurban; O04 coupon; O05 Eid/logistics | workflow, inventory; religious service domain | authorized collection mandate; opaque coupon atomic redemption |
| P (3) | P01 membership/contributions/assistance; P02 death report/verification/tasks; P03 transport/burial/docs | workflow, booking; bereavement domain | verify report through authorized parties; no insurance or medical claims |
| Q (5) | Q01 activity/event; Q02 sponsor; Q03 committee; Q04 credentials/alumni; Q05 aid/donations | media, workflow, CRM; activity/credential domain | restricted beneficiary details, signed/revocable credential |
| R (3) | R01 legal register; R02 anti-pungli/BOSP/procurement; R03 WBS/conflicts | audit, procurement, workflow; integrity domain | maker/checker, confidential reports; no retaliation |
| S (4) | S01 public website; S02 admission CRM; S03 omnichannel; S04 verified data gateway | blog_content, site_profile, crm_leads, social_publishing, channel_accounts, omnichannel_inbox | only approved publication; public projection not master DB |
| T (7) | T01 tenancy; T02 config/secrets; T03 integrations; T04 media/retention; T05 infrastructure/edge; T06 backup/restore; T07 helpdesk/SLA | base identity/access, sync_storage, domain_event_runtime, media_library, data_lifecycle, reporting | reuse not rebuild; encrypted backups, restore drills, observability |
| U (3) | U01 AI gateway; U02 authorized RAG; U03 service agents | reuse access/audit/jobs; AI governance requires admission | authorization before retrieval/tool; masking, quotas, eval, human approval |

## Requirements and delivery phases
W0 discovery/legal/BIA/ADR and AWBMS scope/readiness/consumer qualification, pilot I02 as small vertical slice (synthetic), W1 foundation and A/B/D/F/G/L/R/T, W2 C/B06/K, W3 E/H/I/Q, W4 J/M/N/O/P/S, W5 U and optimization. Sequencing is proposed, not authorization. Configure PAUD/TK/RA, SD/MI, SMP/MTs, SMA/MA/SMK/MAK and boarding/foundation profiles; avoid hard-coded fees, grading, calendars or statutory authority. Test school context before shared defaults.

Pilot I02: one copy, one active loan; member eligibility and scope; reserve if applicable; transaction with constraint/lock; duplicate retry returns same result; return once, exception and audit; public OPAC no member identity. Candidate artifacts: REQ-I02-001, THR, DPIA, UI/UXT, TBL, PERM/RLS, ALG, API/EVT, TST. A02, E03, J04, U03 are later risk-separated slices. All tests planned, not executed. I02 design readiness and AWBMS foundation readiness are distinct; both required as applicable before code. Do not freeze an API based on an AWCMS endpoint; generated mock is based on the reviewed AWBMS contract.

## Sustainability and open decisions
Outcome baseline before targets: attendance completion, report timeliness, rework time, matched payments, guardian access equity, referral completion, restore success. Prior aspirational CBT 10k concurrent, 2k sustained/6k burst/5k submit RPS and backup hourly/RPO 1h/RTO 4h must be reconciled into workload and BIA tests; not promises. Library aspirational 100k titles/300k copies; latency/throughput require test profile and hardware. 3–5 year TCO, teacher training, support, accessibility, fallback, licensing, vendor exit, retention and decommission. No causal learning improvement claims without appropriate evaluation. Legal/PJP/health/child requirements per institution, privacy review before sensitive data. See reference register and roadmap.
