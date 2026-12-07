# AWSS — AhliWeb Smart School | Master Blueprint
Version: v0.1.0 | 2026-12-08 | DRAFT FOR REVIEW | Issue #1

## Purpose and boundaries
Multi-school/multi-tenant digital backbone for school, foundation, boarding school and associated services, with mobile-first accessibility, auditable processes and human accountability. Educational outcomes, operational burden, equity, resilience and affordability matter more than feature count. The 94 capability IDs below are an original public-safe index of planned scope, not approved requirements, endpoints, tables, module names or runtime status. Each requires atomic REQ and slice evidence. Historical proposals are context only; no commercial, client, or learner records are published here.

AWSS currently coordinates requirements and evidence; AWCMS is the technical authority and system of record. No derived framework, independent backend, duplicate database or third family member is admitted. Domain code belongs directly in the approved AWCMS template's src/modules/ under current module admission. AWCMS owns authorization, APIs and SYSTEM admin; AWCMS-Astro owns public and admitted USER admin. A separate persona client requires explicit review; Lynx ADR-0146 is Proposed. Issue #2 resolves concrete repository topology before any code. Do not move system of record to AWBMS: independent Rust platform is not production-ready.

## Source baseline
AWCMS [main 0fdd00a](https://github.com/ahliweb/awcms/tree/0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd), package 10.12.0, 40 base modules, 79 checks per PROJECT_STATE; architecture reports sql/001–900 (not a claim of 900 migrations). Registry, code, accepted ADRs and executable checks outrank stale prose. Read AGENTS, README, PROJECT_STATE, ARCHITECTURE, module registry, descriptor, migrations, per-module OpenAPI and AsyncAPI, checks and recent history at execution HEAD. AWBMS [bf610fa](https://github.com/ahliweb/awbms/tree/bf610fa6e4cb2495d633c243c70826f2780e0e6d): stage 3 draft, verification spikes not product readiness. [AWSES public guide](https://github.com/ahliweb/cac/blob/main/docs/programs/awses.md) v0.2.1 is educational draft, not technical authorization.

## Architecture
```mermaid
flowchart TD
  P[Students guardians staff] --> UI[Admitted web or persona client]
  UI --> API[AWCMS API and access chokepoint]
  API --> M[Reviewed domain modules]
  M --> DB[PostgreSQL FORCE RLS]
  M --> O[Transactional outbox and jobs]
  O --> X[Approved provider adapters]
  M --> R[Authorized reports and projections]
  R --> UI
```
Bun, Astro SSR, PostgreSQL, reviewed modular monolith. Default-deny RBAC + ABAC + FORCE RLS, non-bypass service roles, explicit tenant and organizational hierarchy, cross-tenant FK protections, owner-specific writes, audit and redaction, immutable migrations, idempotency, outbox and recovery. No external I/O inside DB transactions. Provider callbacks are untrusted until signature/semantics verified. No unrestricted reporting, export, search, job or AI paths. Use current R2/media lifecycle capability; separate local object store or LAN authority requires ADR, conflict policy and restore evidence. Online is primary; offline mode is resilience, not permission for dual writers.

## Capability catalogue (94 IDs, 21 business groups)
All rows DRAFT; groups are not runtime module names. Reuse candidates are to be verified against actual descriptors and capability ports before admission.

| Group | Capabilities | Reuse candidates / new ownership | Key invariant or control |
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
W0 discovery/legal/BIA/ADR, pilot I02 as small vertical slice (synthetic), W1 foundation and A/B/D/F/G/L/R/T, W2 C/B06/K, W3 E/H/I/Q, W4 J/M/N/O/P/S, W5 U and optimization. Sequencing is proposed, not authorization. Configure PAUD/TK/RA, SD/MI, SMP/MTs, SMA/MA/SMK/MAK and boarding/foundation profiles; avoid hard-coded fees, grading, calendars or statutory authority. Test school context before shared defaults.

Pilot I02: one copy, one active loan; member eligibility and scope; reserve if applicable; transaction with constraint/lock; duplicate retry returns same result; return once, exception and audit; public OPAC no member identity. Candidate artifacts: REQ-I02-001, THR, DPIA, UI/UXT, TBL, PERM/RLS, ALG, API/EVT, TST. A02, E03, J04, U03 are later risk-separated slices. All tests planned, not executed.

## Sustainability and open decisions
Outcome baseline before targets: attendance completion, report timeliness, rework time, matched payments, guardian access equity, referral completion, restore success. Prior aspirational CBT 10k concurrent, 2k sustained/6k burst/5k submit RPS and backup hourly/RPO 1h/RTO 4h must be reconciled into workload and BIA tests; not promises. Library aspirational 100k titles/300k copies; latency/throughput require test profile and hardware. 3–5 year TCO, teacher training, support, accessibility, fallback, licensing, vendor exit, retention and decommission. No causal learning improvement claims without appropriate evaluation. Legal/PJP/health/child requirements per institution, privacy review before sensitive data. See reference register and roadmap.
