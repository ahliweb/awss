# Reference validation and conflict register
Version v0.2.0 | 2026-12-08 | DRAFT | #1

## Method
Reopened Smart School Master Blueprint v4.1.0, capability catalogue, nine-volume engineering package README/QA and selected CSV/XML artifacts. 21 groups, 94 capability rows, 186 candidate HTTP operations, 75 candidate events, 490 test scenarios, 1,394 dictionary rows per package/static inspection. Every test status NOT_RUN; trace approval pending. Prior audit flagged empty BPMN lanes, missing conditional paths and field-level privacy/ownership, API consumer and trace gaps. These are candidate documents, not code. Do not publish original proposal or private governance records. The public scope catalogue is a fresh synthesis. Revalidation covers material references available in this session, not every citation in historical appendices or paid ISO clauses.

Source tiers: A = official source/accepted ADR or source code read; B = official summary/metadata inspected via search (not entire normative text); C = historical/candidate, must recheck before reliance. No product comparison implies license permission or production integration.

## Register: material references checked 2026-12-08

| ID | Source | Evidence and engineering consequence |
| --- | --- | --- |
| R01 | [AWCMS pinned source](https://github.com/ahliweb/awcms/tree/0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd) | A: AGENTS, README, PROJECT_STATE, ARCHITECTURE, registry, package, CI, canonical flow, descriptor and selected ADR/event contract. 40 modules/79 checks; use current registry not old 21 module prose. |
| R02 | [ADR-0012](https://github.com/ahliweb/awcms/blob/main/docs/adr/0012-module-admission-and-trusted-registry-boundary.md), [ADR-0156](https://github.com/ahliweb/awcms/blob/main/docs/adr/0156-adopt-development-flow-v2-validated-ux-before-data-model-frontend-backend-integration-per-slice.md), [ADR-0083](https://github.com/ahliweb/awcms/blob/main/docs/adr/0083-this-template-deploys-to-one-environment.md) | A: accepted; admission, UX before freeze, mock → FE/BE/E2E, no AWCMS staging. |
| R03 | [AWBMS pinned source](https://github.com/ahliweb/awbms/tree/bf610fa6e4cb2495d633c243c70826f2780e0e6d) | A: README, AGENTS, Blueprint, PRD, ADR-0004/0009, gates.json: selected Rust target, stage 3 draft, spikes only. PD-22 internal admission; v1 scope limited to 16 capabilities. VG-05/09/12 open; VG-15 independence. |
| R04 | [CAC AWSES](https://github.com/ahliweb/cac/blob/main/docs/programs/awses.md) | A: v0.2.1 educational draft, merged; not product policy. |
| R05 | [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html); [29148:2018](https://www.iso.org/standard/72089.html); [DIS revision](https://www.iso.org/standard/94091.html) | B: lifecycle and requirements; 29148 revision is draft; 18 steps are AWSES design, not ISO mandate. |
| R06 | [ISO 9241-210:2019](https://www.iso.org/standard/77520.html) | B: human-centred iterative design; actual user evaluation before freeze. |
| R07 | [ISO 21001:2025](https://www.iso.org/standard/21001), [ISO/PAS 25171:2026](https://www.iso.org/standard/89230.html) | B: education management and audit guidance, not software certification. |
| R08 | [ISO/IEC 27001:2022, 27701:2025 management standards list](https://www.iso.org/management-system-standards-list.html), [42001:2023](https://www.iso.org/standard/42001) | B: ISMS, PIMS and AI management; verify amendments and controls with lawful access. |
| R09 | [NIST SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final), [218A](https://csrc.nist.gov/pubs/sp/800/218/a/final) | B: secure SDLC; 218A concerns generative/dual-use model development, not universal coding assistant mandates. |
| R10 | [NIST AI RMF](https://airc.nist.gov/airmf-resources/airmf/), [GenAI profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence), [OWASP Agentic Top 10 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) | B: eval, human governance, tool scope, injection, data protection; check revisions before implementation. |
| R11 | [DORA 2025 AI research](https://dora.dev/research/2025/dora-report/), [five metrics](https://dora.dev/guides/dora-metrics/), [METR 2025 study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) | B: AI amplifies existing practices; METR context-specific RCT, February 2026 update noted by author; no universal productivity claim. Measure local outcome, review and rework. |
| R12 | [SLSA v1.2](https://slsa.dev/spec/v1.2/) | B: provenance and artifact verification, choose level per risk. |
| R13 | [UNESCO GEM 2023](https://gem-report-2023.unesco.org/technology-in-education/), [EEF digital guidance](https://educationendowmentfoundation.org.uk/education-evidence/guidance-reports/digital), [World Bank ETRI](https://www.worldbank.org/en/brief/2023/12/12/edtech-readiness-index) | B: fit pedagogy, inclusion, readiness and capacity; avoid technology-only success measures. |
| R14 | [WHO/UNESCO school health](https://www.who.int/publications/i/item/9789240025059/), [2026 implementation guidance](https://www.who.int/publications/i/item/9789240118966) | B: school health services; no clinical diagnosis or facility entitlement. |
| R15 | [IFLA-UNESCO school library 2025](https://www.ifla.org/g/school-libraries/ifla-unesco-school-library-manifesto-2025/) | B: inclusive school library and literacy; independent implementation. |
| R16 | [JIBAS 38.0, Nov 18 2026](https://jibas.id/content/whatnew/whatnew.php), [academic](https://www.jibas.net/content/akademik/akademik.php) | B: benchmark academic/finance/report/parent portal; not source code reuse. |
| R17 | [INLISLite V33](https://github.com/INLISLite-Perpusnas/INLISLIteV33), [Koha manuals](https://koha-community.org/documentation/) | B: catalogue/circulation benchmark; license, exact revision, MARC21/MARCXML and OAI-PMH need detailed review before any reuse or integration. |
| R18 | [Frappe Education](https://docs.frappe.io/education/introduction), [admission](https://docs.frappe.io/education/student_admission) | B: admission, academic and administration patterns; no stack migration. |
| R19 | [1EdTech standards](https://standards.1edtech.org/) | B: OneRoster, QTI, LTI candidates; pin supported version/conformance at contract review. |
| R20 | [DOKU notifications](https://developers.doku.com/get-started-with-doku-api/notification), [best practices](https://developers.doku.com/get-started-with-doku-api/notification/best-practice), [sandbox test](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/simulate-payment-and-notification) | B: validate signature per selected SNAP/non-SNAP contract; retry, inquiry, dedupe and reconciliation; no agreement, fees or wallet capability assumed. |
| R21 | [UU 27/2022 PDP](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022), [PP 71/2019 PSTE](https://peraturan.bpk.go.id/Details/122030/pp-no-71-tahun-2019) | B: legal register, role and lawful basis, data subject rights, security; PDP official metadata notes constitutional interpretation of article 53(1)(b); legal review current text and rulings. |
| R22 | [PP 17/2025 child protection](https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025), [Permenkomdigi 9/2026](https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026) | B: child protection risk profile and age-appropriate design; applicability review before service. |
| R23 | [Permendikdasmen 1/2026 standards process](https://peraturan.bpk.go.id/Details/344196/permendikdasmen-no-1-tahun-2026), [8/2026 BOSP](https://peraturan.bpk.go.id/Details/345734/permendikdasmen-no-8-tahun-2026) | B: educational process and public-fund accountability; do not assume all schools receive BOSP. |
| R24 | [AWCMS-Astro pinned](https://github.com/ahliweb/awcms-astro/tree/a197165dc0b8bfe65092d5da2e48c67559859b1c) | A: README/package and ADR-0038/0057 currently bind backend ownership to AWCMS. Adapt contract/ownership for AWBMS via review; no direct DB. |
| R25 | [AWCMS-Lynx pinned](https://github.com/ahliweb/awcms-lynx/tree/c2932ecd1675ff5587e6f38ab251cf3e0d07a228) | A: README/package/status.md, AWCMS/One profiles only; no live backend compatibility proof; Android build not device validation. |
| R26 | [AWCMS-One pinned](https://github.com/ahliweb/awcms-one/tree/cf1bfad6e36bae406931b09ad9dd03720819c710) | A: README/package/ADR-0024, own backend template, UI reference only for AWSS. |

Additional mappings C, require edition/clause verification: ISO/IEC 15408 evaluation scope, 20000-1 service, 27002 controls, 27005 risk, 27017 cloud, 27018 cloud PII, 27034 application security, ISO 22301 continuity, 25010 quality, 29119 tests, ISO 31000 risk. BPMN OMG, OpenAPI, AsyncAPI versions and accessibility WCAG 2.2 should be pinned by slice. Indonesian legal domains not yet fully revalidated: education/Satu Data/Dapodik/EMIS access, health/RME/SATUSEHAT, payment/PJP/tax/PKP, electronic signatures, pesantren, zakat/wakaf, burial and library rights, regional requirements. Provider contracts, license and terms, MaxIO/local S3 and offline sync compatibility, tax rates and payment fees remain unverified. No copyrighted clauses or third-party code copied.

## Conflict dispositions

| ID | Finding | Decision or required action |
| --- | --- | --- |
| C01 | Older local-first proposal vs AWSS operating profile | online-first proposed; validate AWBMS offline capability, ADR/BIA, no dual writer |
| C02 | AWSS new repo vs AWBMS v1 internal admission (PD-22) | coordination/spec until #2; maintainer scope review; no derived backend |
| C03 | Owner selects AWBMS Rust-first vs not-ready runtime | target selected; implementation/release blocked until applicable AWBMS and AWSS gates, no fallback |
| C04 | Legacy AWCMS: 74 old checks vs 79 current, stale README 21 modules vs registry 40 | use pinned AWCMS evidence for comparison only; recheck AWBMS own gates at HEAD |
| C05 | UX prototype and BPMN candidate vs validated UX | #3–5: process owner, real UXT, modeler/XSD, meaningful gateways |
| C06 | feature-level trace and TC test IDs vs atomic REQ/TST | #5–6: map aliases, trace, privacy/owner, consumer, contract mocks |
| C07 | AWSES pilot I02 not accepted; validator adoption deferred | #7 and #12; no gate claim or new CI enforcement |
| C08 | staging assumption | AWCMS ADR-0083 is legacy reference only; AWBMS/consumer actual ADR/profile determines applicability; real UAT/recovery |
| C09 | AWCMS frontend contracts currently assume AWCMS/One | review Astro/Lynx/admin ownership and AWBMS-specific consumer contracts; no direct DB or assumed compatibility |
| C10 | DOKU checkout vs wallet/custody/advanced PJP | online-only candidate, legal contract; ledger and reconciliation, no unauthorized custody |
| C11 | 10k CBT and backup targets vs no benchmark | candidate workload/BIA, no SLA; #11 |
| C12 | medical, child, finance, religious and disciplinary risk | no automated consequential decisions; lawful process owner, separate access and retention |
| C13 | copied benchmarks or public commercial source | independent design; verify license; no private project artifacts in public repo |
| C14 | Gate 9 vs Gate 15 | at 9 design/test plan and approval, at 15 executed recovery/rollback/release evidence |
| C15 | ISO references vs compliance | design mapping only; no certification/claim; legal and clause review required |
| C16 | AWBMS v1 16 capabilities vs AWSS 94 | classify port/redesign/reuse/defer; no unilateral v1 expansion, missing foundation blocks slice |
| C17 | frozen 13 + 2 content paths vs school APIs | review new contracts/consumer mocks and actual integration; no broad parity claim |
| C18 | AWCMS-One backend bundled with template | UI reference only; Rust remains sole business backend |

Review evidence at each slice; references verified at metadata/summary level unless A. Do not treat this register as exhaustive revalidation of all historical bibliography or statutory obligations.
