# AWSS — AWBMS admission reconciliation and AWCMS frontend compatibility

Version: v0.2.2 | 2026-12-10 | Status: DRAFT — owner placement decision recorded (DEC-006); AWBMS disposition recorded in ADR-0022 (candidate path accepted); actual admission PENDING AWBMS v1 Gate 9 and a post-v1 PRD delta; pending independent review | Issue #2 | Lifecycle step: 1

Document Changeset: ADM-01

Evidence-baseline pins (read on 2026-12-09, except the AWSS row, read on 2026-12-10):

| Repository | Full SHA read | Observed state |
| --- | --- | --- |
| `ahliweb/awbms` | `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` | `main`, committed 2026-12-08T14:04:19+07:00, `VERSION` 0.5.0; remote HEAD on 2026-12-09 |
| `ahliweb/awcms-astro` | `a197165dc0b8bfe65092d5da2e48c67559859b1c` | `main`, `package.json` 0.7.2; remote HEAD on 2026-12-09 |
| `ahliweb/awcms-lynx` | `c2932ecd1675ff5587e6f38ab251cf3e0d07a228` | `main`, `package.json` 0.1.1; remote HEAD on 2026-12-09 |
| `ahliweb/awcms-one` | `cf1bfad6e36bae406931b09ad9dd03720819c710` | `main`, `package.json` 0.23.0; remote HEAD on 2026-12-09 |
| `ahliweb/awcms` | `0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd` | foundation pin, `package.json` v10.12.0; remote HEAD is `e54d5e6e46b8160629e65a35d2168ef05aa0a937` (see §A.3) |
| `ahliweb/cac` | `622d3158a1cf179149f883d96d9b3c14032dbdc7` | `main`; `docs/programs/awses.md` v0.2.1 |
| `ahliweb/awss` | `e1d05d4` | `main` after the merge of PR #15: foundation v0.3.0 (AWBMS re-pinned to `63c018a`, `REF-nn` and `CON-nn` identifiers, `BLK-FND-01`, decision register) and AWQS v0.2.0. Version v0.1.0 of this document was written against the earlier foundation head `b6aa124`. |

> **This document authorises nothing.** It is lifecycle step 1 (architecture and admission reconciliation) for AWSS. It records evidence, maps dependencies, lists blockers and records the owner's placement decision of 2026-12-10 (`ADM-OPT-1`, [DEC-006](../DECISIONS.md#decisions)). That decision is AWSS's placement direction: it is not an AWBMS admission, which belongs to the AWBMS maintainers and is `PENDING`. It is not an approval, not a gate result and not an implementation ticket. Product code for any school slice needs the applicable AWBMS platform Gate 9 **and** the school-slice Gate 9; release needs Gate 15. No test, build or benchmark was run for this document.

**What changed in v0.2.0.** The owner chose `ADM-OPT-1` (internal admission into AWBMS after v1) and chose to file one upstream issue; sections B.3, D, F, G and H state this. Identifiers were reconciled with the foundation v0.3.0 (`REF-nn`, `CON-nn`, `BLK-FND-01`; see §A.5). The evidence in §A to §C and §E is unchanged.

## Contents

- [A. Evidence baseline](#a-evidence-baseline)
- [B. AWBMS v1 scope and the admission rule](#b-awbms-v1-scope-and-the-admission-rule)
- [C. Foundation mapping](#c-foundation-mapping)
- [D. School-domain admission and code ownership](#d-school-domain-admission-and-code-ownership)
- [E. Frontend compatibility assessment](#e-frontend-compatibility-assessment)
- [F. Missing-prerequisite register](#f-missing-prerequisite-register)
- [G. Acceptance criteria of issue #2](#g-acceptance-criteria-of-issue-2)
- [H. Consequences for downstream issues](#h-consequences-for-downstream-issues)
- [References](#references)
- [Changelog](#changelog)

### Terms used in this document

- **AWBMS** — the Rust backend platform `ahliweb/awbms`. By owner direction of 2026-12-08 it is the sole target system of record for AWSS.
- **AWSS** — this repository: specification and coordination for the Smart School programme. It contains no product code.
- **School domain** — the 94 capability IDs in 21 groups (A…U) of the [AWSS Master Blueprint](../MASTER-BLUEPRINT.md), minus whatever AWBMS already plans to provide.
- **Admission** — the AWBMS process by which a module is accepted into the AWBMS module registry (AWBMS Blueprint §14; validation §10, `AD-08`).
- **Placement** — the decision of which repository owns the Rust code of the school domain. Placement is the subject of §D and of [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md).
- **Legacy capability reference** — an AWCMS module name used in the AWSS catalogue to describe a needed foundation capability (for example `workflow`). It is a name, not an import, and does not imply that the capability exists in AWBMS.
- **Status vocabulary** — `VERIFIED` (checked against a named source at a pinned SHA on 2026-12-09), `CANDIDATE`, `ASSUMPTION`, `UNVERIFIED`, `NOT_RUN`, `PENDING` (awaits a human), `BLOCKED` (names blocker and owner), `DEFERRED`, `N/A (reason)`.
- **AWBMS issue numbers** are written `ahliweb/awbms#NN`. A bare `#NN` is an AWSS issue.

## A. Evidence baseline

### A.1 How the sources were read

- AWBMS was read only from the git object database of a local clone at the pinned commit (`git show`, `git ls-tree`, `git grep` against `63c018a…`). No working-tree file was used, because another session works in that clone.
- The AWBMS issue tracker was read with the GitHub CLI on 2026-12-09.
- The frontend and reference repositories were read through the GitHub contents and trees API at the pinned SHAs. AWCMS was read from local git objects at the foundation pin `0fdd00a…`, and the drift to its current HEAD was measured with the GitHub compare API.
- Every statement about another repository below is labelled. `VERIFIED` statements cite the file at the pinned SHA; permalinks are in [References](#references).

### A.2 Documents read

| Repository | Documents read at the pin |
| --- | --- |
| AWBMS | `README.md`, `AGENTS.md`, `docs/README.md`, `Cargo.toml`, `VERSION`, PRD, user research §4.9, Master Blueprint (§1, §3, §4, §7, §8, §14, §16, §17, §18), architecture validation §10 and the VG register, `gates.json`, Stage 1 gate register |
| AWBMS | ADR-0004, ADR-0009, ADR-0012 to ADR-0019: decision sections; ADR-0013 in full; ADR-0009 and ADR-0016 also context, consequences and revisit triggers |
| AWBMS | Step 4 consumer interface validation (§1–§3, §5–§6); step 8 contracts document (§1–§8); OpenAPI path list and selected operations; AsyncAPI channel list |
| AWBMS | ERD and data dictionary (section list, `TBL-023`, scope table); authorization matrix §3.2; threat model `THR-032` and `ASM-06` |
| AWBMS | AWCMS delta research §1–§3 and §9.5–§9.7; Smart School CBT research; frozen `astro-consumer.json`; CI workflow job names; `crates/verification` file list |
| AWBMS tracker | full issue list (state, labels, dates); bodies of ahliweb/awbms#11, #20, #24, #67 and #124 (all AWBMS) |
| awcms-astro | `README.md`, `package.json`, ADR-0014, ADR-0038, ADR-0057, tree listing |
| awcms-lynx | `package.json`, `docs/backend-integration.md`, `docs/status.md`, ADR-0004, tree listing |
| awcms-one | `package.json`, ADR-0024, tree listing |
| awcms (at `0fdd00a`) | `package.json`, `LICENSE`, `src/modules/` listing, ADR-0051 (context and decision), ADR-0146 (header and context), ADR index names |
| cac | `docs/programs/awses.md` (header, §3 heading, §6) |
| AWSS | `README.md`, `AGENTS.md`, `docs/ADR-0001-RUST-BACKEND.md`, `docs/MASTER-BLUEPRINT.md`, `docs/REFERENCE-VALIDATION.md`, `docs/ENGINEERING-ROADMAP.md`, `docs/DECISIONS.md` (all at `e1d05d4`); issues #1–#12, #14, #16–#21 |

### A.3 What AWBMS is, and is not, at the pin

**What it is.** All statements in this list are `VERIFIED` at `63c018a…` unless marked.

- A Rust-native backend platform at the **specification** stage. [README][awbms-readme] states: "There is no AWBMS application yet. No module, no HTTP surface, no `migrations/`."
- Stage 1 (Master Blueprint) was signed off on 2026-11-23, as recorded in the [Stage 1 gate register][awbms-gates-md] (which cites ADR-0008; ADR-0008 itself was not read). The Stage 2 PRD was accepted on 2026-11-23 with owner decisions `PD-01`…`PD-22` ([ADR-0009][awbms-adr-0009]).
- Step 3 (threat model and privacy analysis) is drafted and awaits human review (ahliweb/awbms#63, open).
- Steps 4 to 8 are drafted, and their direction decisions are accepted: step 4 consumer validation with [ADR-0013][awbms-adr-0013]; step 5 ERD (77 proposed tables) with [ADR-0014][awbms-adr-0014]; step 6 authorization matrix with [ADR-0015][awbms-adr-0015]; step 7 algorithms with [ADR-0016][awbms-adr-0016]; step 8 contracts with [ADR-0018][awbms-adr-0018]; PRD revisions with [ADR-0017][awbms-adr-0017] and [ADR-0019][awbms-adr-0019]. Every step 4–8 document is still `DRAFT / PROPOSED` and "decides nothing" by itself.
- The step 8 [OpenAPI contract][awbms-openapi] (`0.1.0-draft`) has 91 paths and 118 operations: 63 `complete` and 55 `outline` ([step 8 §3][awbms-step8]). The [AsyncAPI contract][awbms-asyncapi] describes the outbox events.
- An example-replay contract mock exists in `crates/verification` (ADR-0018 group A2; ahliweb/awbms#120 closed). It replays contract examples; it enforces no authorization, idempotency or rate limits ([step 8 §8][awbms-step8]).
- Of the sixteen verification gates of the [architecture validation][awbms-val], five pass (`VG-01`, `VG-03`, `VG-04`, `VG-15`, `VG-16`) and eleven are open. The machine-readable [`gates.json`][awbms-gates-json] carries seven of them: `VG-01`, `VG-03`, `VG-04`, `VG-15` PASS; `VG-05`, `VG-09`, `VG-12` OPEN. [docs/README.md][awbms-docidx] states: "No gate covering AWBMS behaviour has passed." AWSS foundation documents that list only the `gates.json` register are reconciled with this count in foundation v0.3.1.
- CI at the pin ([workflows][awbms-ci-verification]): documentation gate and changeset check; Rust and PostgreSQL verification (`VG-03`/`VG-04`), supply chain (`cargo-deny`, RustSec) and `VG-01` introspection; a security leg (gitleaks, OpenGrep); `VG-01` freeze and baseline-delta workflows. Tests exist only in `crates/verification/tests/` (`authorization.rs`, `contract_mock.rs`, `rls.rs`). None of them was run for this document (`NOT_RUN`).

**What it is not.**

- No application module, no HTTP application and no `migrations/` directory: the Cargo workspace has one member, `crates/verification` ([Cargo.toml][awbms-cargo]). `VERIFIED`.
- No deployment and no benchmark ([README][awbms-readme]; `VG-09` open). `VERIFIED`.
- No Gate 9 decision. The implementation issues ahliweb/awbms#11–#20 and ahliweb/awbms#22–#24 are open and labelled blocked. `VERIFIED` (tracker, 2026-12-09).
- Post-pin observation: ahliweb/awbms#124–#127 were opened on 2026-12-09 (after the pin) to prepare the v1 Gate 9 cross-spec review. ahliweb/awbms#124 states that the gate is a human decision and that ahliweb/awbms#11–#24 stay blocked until it is recorded. `VERIFIED` (tracker); the gate outcome is `PENDING`.
- No school-domain capability, persona, role, table, endpoint or event. A case-insensitive search of the contracts, the ERD and the authorization matrix at the pin finds no occurrence of `school`, `student` or `guardian`. `VERIFIED`.

### A.4 Drift and other source notes

- **AWCMS.** The foundation documents pin `0fdd00a…` (v10.12.0). The brief for this work named `5bbe4068cda7` as remote HEAD; on 2026-12-09 the remote HEAD had moved to `e54d5e6e46b8160629e65a35d2168ef05aa0a937` (committed 2026-12-09T12:52:17Z). The compare API reports it 54 commits ahead and 0 behind `0fdd00a…`, with `package.json` still at v10.12.0 and no change to `src/modules/index.ts`. Changed ADR files include ADR-0094 and new ADR-0174 to ADR-0189 (privacy, CRM and private-media topics). These were **not read**; this document uses `0fdd00a…` and treats AWCMS as a legacy and consumer-compatibility reference only, so the drift does not change any conclusion here. `VERIFIED` (compare API) for the counts; `UNVERIFIED` for the content of the new ADRs.
- **AWBMS legacy baseline.** AWBMS's frozen AWCMS corpus is pinned at AWCMS v10.1.0 and AWCMS-Astro `7b753be…` until a successor ADR refreshes it before `VG-05` ([ADR-0012][awbms-adr-0012]; ahliweb/awbms#98 open). The 15 consumer paths are defined by that older baseline. `VERIFIED`.
- **Existing upstream issues.** No AWBMS issue covers school-domain or derived-application admission. ahliweb/awbms#67 (closed 2026-11-29) produced the Smart School CBT and payment research note, which states "CBT is not admitted into AWBMS v1 by this note" ([research note][awbms-ss]). ahliweb/awbms#11 (module template), ahliweb/awbms#20 (first vertical slice) and ahliweb/awbms#24 (module ownership rules) concern AWBMS-internal module mechanics only. `VERIFIED` (tracker titles and bodies, 2026-12-09).

### A.5 Cross-references to the AWSS foundation registers

The foundation v0.3.0 renamed its registers: references `R01`…`R26` became `REF-01`…`REF-26` and conflicts `C01`…`C18` became `CON-01`…`CON-18`. Capability IDs `A01`…`U03` are unchanged. This document uses the new identifiers. The table lists the register entries that bear on issue #2 and where this document deals with them; it does not restate or change them.

| Foundation entry | Subject | Where this document deals with it |
| --- | --- | --- |
| [`REF-03`](../REFERENCE-VALIDATION.md) | AWBMS pinned source (`63c018a`) | §A, §B: same pin, read in more depth |
| `REF-24`, `REF-25`, `REF-26` | AWCMS-Astro, AWCMS-Lynx and AWCMS-One pins | §E.1, §E.2, §E.4: same pins |
| `REF-01` | AWCMS pinned source (`0fdd00a`) | §A.4, §E.3: drift to current HEAD noted |
| `CON-02` | AWSS as a new repository versus AWBMS internal admission (`PD-22`) | §B.3, §D; decided direction `ADM-OPT-1` (DEC-006) |
| `CON-03` | Owner selects AWBMS although it has no runtime | §A.3, §D.1 |
| `CON-09` | AWCMS frontend contracts assume AWCMS or AWCMS-One | §E |
| `CON-16` | AWBMS v1 has 16 capabilities, AWSS has 94 | §B, §C |
| `CON-17` | Frozen 13 + 2 content paths versus school APIs | §E.0 |
| `CON-18` | AWCMS-One bundles its own backend | §D.1, §E.4 |
| `BLK-FND-01` (Master Blueprint) | Foundations outside AWBMS v1 are blocked | §F: `BLK-ADM-04`, `-05`, `-06` and parts of `-11` and `-17` are its per-capability breakdown |

## B. AWBMS v1 scope and the admission rule

### B.1 The sixteen v1 capabilities

v1 is "the Rust-native platform kernel plus the minimum content/public-consumer compatibility wave required to prove production-grade tenancy, identity, authorization, contracts, migration and cutover against a real AWCMS-Astro consumer" ([Blueprint §8.1][awbms-bp]). The capabilities, waves and dispositions below are as the [PRD §4][awbms-prd] states them; wave 4 (shadow, parity, staged cutover, rollback) applies to every capability. Contract counts are from [step 8 §3.1][awbms-step8]. All `VERIFIED`.

| ID | AWCMS capability | AWBMS treatment | Wave | Tier | Contract at pin (complete / outline) |
| --- | --- | --- | --- | --- | --- |
| `CAP-01` | `tenant_admin` | Redesign | 1 | T1 | 3 / 0 |
| `CAP-02` | `profile_identity` | Redesign / port behaviour | 1 | T1 | 4 / 0 |
| `CAP-03` | `identity_access` | Redesign | 1 | T1 | 33 / 4 |
| `CAP-04` | `module_management` | Redesign | 0 (registry), 1 | T3 | 5 / 0 |
| `CAP-05` | `logging` (audit and operational) | Redesign | 0 (telemetry), 1 (audit) | T1 write, T3 query | 1 / 2 |
| `CAP-06` | `domain_event_runtime` (outbox, jobs, idempotency) | Redesign | 2 | T3 | 0 / 1 |
| `CAP-07` | `data_lifecycle` | Redesign | 2 | T3 | 0 / 12 |
| `CAP-08` | `email` | Port behaviour behind provider port | 2 | T3 | 0 / 6 |
| `CAP-09` | `tenant_domain` | Port behaviour, harden | 3 | T1 | 0 / 3 |
| `CAP-10` | `media_library` | Redesign / port contract | 3 | T2 | 2 / 4 |
| `CAP-11` | `blog_content` | Port behaviour, redesign implementation | 3 | T2 | 4 / 10 |
| `CAP-12` | `seo_distribution` | Port required behaviour | 3 | T2 | 0 / 5 |
| `CAP-13` | `site_search` | Port contract and behaviour | 3 | T2 | 2 / 3 |
| `CAP-14` | `newsletter` | Port with abuse controls | 3 | T2 request, T3 delivery | 7 / 2 |
| `CAP-15` | `site_profile` | Port contract and behaviour | 3 | T2 | 1 / 2 |
| `CAP-16` | `visitor_analytics` | Redesign, privacy-first | 3 | T2 | 1 / 1 |

### B.2 What v1 excludes

- **Remains in AWCMS** (not retired; each needs a later decision): `sync_storage`, `workflow`, `reporting`, `theming`, `form_drafts`, `comments`, `idn_admin_regions`, `push_delivery` ([Blueprint §8.3][awbms-bp]; [PRD §2][awbms-prd]). `VERIFIED`.
- **Won't have in v1** ([PRD §11][awbms-prd]): migration of those eight capabilities; compatibility guarantees outside the consumed surface; legacy session tokens after cutover; permanent dual write; per-tenant sharding or a dedicated deployment per tenant by default; multi-region; a broker or shared cache as a correctness dependency; microservice split; unbenchmarked performance claims; compliance claims; an AWBMS-owned admin or editor UI unless step 4 shows a need; blockchain, custody or ledger features. `VERIFIED`.
- **Not in v1 by inventory**: sixteen further AWCMS descriptors observed at v10.12.0 — `tax`, `omes-control`, `inventory`, `procurement`, `hr-workforce`, `whatsapp-delivery`, `booking`, `hr-commission`, `telegram-delivery`, `channel-accounts`, `website-engagement`, `social-publishing`, `crm-leads`, `crm-follow-up`, `omnichannel-inbox`, `telegram-engagement` — are "candidate future admission only; no approval" ([delta research §3][awbms-delta], a research document, not a decision). `VERIFIED` as the document's statement.
- **Consequence for AWSS.** Owner direction forbids an AWCMS runtime dependency for AWSS. "Remains in AWCMS" therefore means **absent** for AWSS: AWSS cannot consume `workflow` or `reporting` from AWCMS while AWBMS is its sole backend.

### B.3 `PD-22`, Blueprint §14 and persona `P-08`

- `P-08` is the "derived-application / module developer (candidate, added by the research)", who "adds a domain module that must inherit tenant, authorisation and audit guarantees" ([PRD §3][awbms-prd]; [user research §4.9][awbms-ur]). `VERIFIED`.
- `PD-22` asks whether `P-08` is a v1 user group. The accepted value is: "Not in v1: module admission stays internal (Blueprint §14); revisit when a derived product needs AWBMS" ([PRD §13][awbms-prd]; [ADR-0009][awbms-adr-0009]). ADR-0009 lists "A derived product needs to build modules on AWBMS (`PD-22`)" as a revisit trigger. `VERIFIED`.
- Blueprint §14 itself lists what every module must declare (key, version, dependencies, capabilities, permissions, routes, owned tables, events, jobs, privacy and retention behaviour, configuration, observability) and what architecture gates must reject (cycles, route collisions, undeclared writes, jobs or permissions, missing lifecycle metadata, contract drift, direct cross-domain mutations) ([Blueprint §14][awbms-bp]). It does not itself contain the word "internal"; the internal-only rule comes from `PD-22`. `VERIFIED`.
- The architecture validation makes the registry explicit and compile-time: "adding a module is a code change, by design" (`AD-08`), and each mutable table has exactly one owning module (`AD-09`) ([validation §10][awbms-val]). `VERIFIED`.
- The threat model rates `THR-032` (in-process derived-module code inherits the server's privileges; "the controls are admission review, not isolation") as the one **accepted** threat, resting on `PD-22`, and assumption `ASM-06` says it "must be re-rated and isolation designed" if `P-08` enters scope ([threat model][awbms-threat]). `VERIFIED`.

**Reading for AWSS.** Under the decisions in force, the only admission path that does not reopen an accepted decision is an **internal** one: the school domain enters AWBMS as modules owned and admitted by AWBMS maintainers. Any path where AWSS (or another repository) owns Rust modules built on AWBMS is a `P-08` case and triggers the `PD-22` revisit. Neither path is open for v1: `OD-09` fixes the v1 list, and adding school modules to v1 would be a v1 scope expansion. **Owner decision (2026-12-10, [DEC-006](../DECISIONS.md#decisions)):** AWSS selected the internal path, `ADM-OPT-1` (§D.3). That reopens neither `PD-22` nor any other AWBMS decision, because the admission itself is for the AWBMS maintainers to record.

### B.4 ADR-0013: contract-only screens, and what it implies for an AWSS consumer

- [ADR-0013][awbms-adr-0013] decides that **no v1 slice gets an AWBMS-owned screen**: content and site slices are contract-only (staff screens stay in the existing AWCMS admin surface, public pages are rendered by AWCMS-Astro); identity, profile, audit and privacy slices are contract-only with normative obligations on the consuming screens; the operator plane has no screen (operators use a command line, `REQ-083`); a slice whose consumer does not commit stays contract-only and does not pass step 4. `VERIFIED`.
- The step 8 contract encodes those obligations as `CO-01`…`CO-17` on each operation ([step 8 §7][awbms-step8]). `VERIFIED`.
- [ADR-0016][awbms-adr-0016] group A decides the session handoff: "The consumer's server holds the AWBMS session token; the browser holds only the consumer's own cookie", with a broker credential class `MC-B`; "Consumers must run the broker on their server side"; revisit when "A consumer cannot run a server-side broker". `VERIFIED`.
- `SC-6` (consumer commitment) was recorded on 2026-12-08 by the repository owner as maintainer of the AWCMS admin surface and AWCMS-Astro, for every v1 slice; `SC-1`…`SC-5` are not performed ([step 4 §5][awbms-step4]). `VERIFIED`.

**Implications for any AWSS consumer** (`CANDIDATE` reading of the above):

1. AWBMS will not build school screens. Every AWSS screen lives in a frontend repository and must honour the applicable `CO-` obligations.
2. Any authenticated AWSS web flow needs a server-side broker (a BFF) that holds the AWBMS token; a static page cannot hold a session.
3. A native client without a server side (AWCMS-Lynx) is the exact revisit case of ADR-0016; its session model is undecided (§E.2, `BLK-ADM-08`).
4. The compatibility guarantee covers only the 15 consumer paths; any school path would change "by contract version and changeset", without an additive-superset guarantee, unless a new decision extends the boundary ([step 8 §6][awbms-step8]; ADR-0018 group B).

## C. Foundation mapping

### C.1 Disposition vocabulary

| Disposition | Meaning in this document |
| --- | --- |
| `reuse` | AWBMS v1 **plans** the capability and AWSS would only consume it through the AWBMS contract. Planned is not implemented: nothing in AWBMS is implemented at the pin. |
| `port` | AWSS needs behaviour that exists as legacy AWCMS behaviour and could be carried into AWBMS largely as-is, after admission. |
| `redesign` | AWSS needs the capability, and it needs a new AWBMS design, after admission. |
| `defer` | Not needed for the first slices; revisit at a named later point. |
| `absent — needs admission` | Not in AWBMS v1, required by an AWSS group, and cannot be specified against a real AWBMS contract until AWBMS admits it. |

[ADR-0001](../ADR-0001-RUST-BACKEND.md) (from foundation v0.3.1) states the same definition: planned in AWBMS v1 and consumed through the AWBMS contract, and verified only when implemented. Since nothing is implemented at the pin, no `reuse` row is verified. Every `reuse` row is a **planned** dependency, `BLOCKED` on AWBMS implementation and gates.

### C.2 Legacy capability references in the AWSS catalogue

The list below is every legacy capability reference in the column "Legacy capability reference / proposed Rust ownership" of the [AWSS Master Blueprint](../MASTER-BLUEPRINT.md) catalogue, extracted on 2026-12-09. "AWBMS status" is `VERIFIED` at the pin; dispositions are `CANDIDATE` proposals of this document.

| Legacy reference (AWSS wording) | AWBMS v1 capability | AWBMS status at pin | AWSS disposition | AWSS groups | Missing prerequisite |
| --- | --- | --- | --- | --- | --- |
| `tenant_admin` | `CAP-01` | Specified; contract 3/0; not implemented | `reuse` (tenant lifecycle); school structure gap | A, T | Organisation hierarchy and tenant model for foundations and schools (`BLK-ADM-10`) |
| `profile_identity` | `CAP-02` | Specified; contract 4/0 | `reuse` (principal profile); school attributes `absent — needs admission` | A | Student, guardian and staff attributes; minors' data class (`BLK-ADM-09`) |
| `identity_access`, "base identity/access", "access" | `CAP-03` | Specified; contract 33/4 | `reuse` (sessions, roles, grants, SoD, machine credentials); guardian delegation `redesign` | A, D, T, U; every group | School role templates, guardian–child relation, native session model (`BLK-ADM-08`, `BLK-ADM-09`) |
| `audit` | `CAP-05` (`logging`) | Specified; contract 1/2 | `reuse` | R, U | School retention of audit records (`BLK-ADM-16`) |
| `domain_event_runtime`, "jobs" | `CAP-06` | Specified; contract 0/1 (outline) | `reuse` (planned, wave 2) | T, U (jobs) | No school events; wave 2 contract is outline (`BLK-ADM-02`) |
| `data_lifecycle` | `CAP-07` | Specified; contract 0/12 (outline) | `reuse` (planned, wave 2) | F, T | School retention classes and legal holds need legal input (`BLK-ADM-16`) |
| `media_library`, "media" | `CAP-10` | Specified; contract 2/4 | `reuse` for public media; private learning media `absent — needs admission` | C, I, N, Q, T | Rights-controlled private delivery not in the contract (`BLK-ADM-15`) |
| `blog_content` | `CAP-11` | Specified; contract 4/10 | `reuse` | S | Frontend binding only (`BLK-ADM-12`) |
| `site_profile` | `CAP-15` | Specified; contract 1/2 | `reuse` | N, S | Frontend binding only (`BLK-ADM-12`) |
| "notification channels" | `CAP-08` (`email`) only | Specified; contract 0/6 (outline) | email `reuse` (planned); push and messaging `absent — needs admission` | D; every group that notifies | `push_delivery` remains in AWCMS; messaging channels deferred (`BLK-ADM-05`) |
| `workflow` | none in v1 | Remains in AWCMS (§8.3); PRD Won't | `absent — needs admission` (`redesign`) | B, C, D, E, F, J, K, M, O, P, Q, R | `BLK-ADM-04` |
| `reporting` | none in v1 | Remains in AWCMS (§8.3) | `absent — needs admission` (`redesign` as authorised projections) | B, E, I, L, T | `BLK-ADM-04` |
| `form_drafts` | none in v1 | Remains in AWCMS (§8.3) | `defer`; `absent — needs admission` if A02 or A06 needs drafts | A | `BLK-ADM-04` |
| `sync_storage` | none in v1 | Remains in AWCMS (§8.3) | `defer` (online-first profile); `absent` | T | Offline authority needs an ADR (`BLK-ADM-11`) |
| `tax` | none in v1 | Deferred descriptor (delta §3) | `absent — needs admission` | E | Plus legal review (`BLK-ADM-06`, `BLK-ADM-17`) |
| `hr_workforce` | none in v1 | Deferred descriptor | `absent — needs admission` | F | `BLK-ADM-06` |
| `inventory` | none in v1 | Deferred descriptor | `absent — needs admission` | G, H, J, M, O | `BLK-ADM-06` |
| `procurement` | none in v1 | Deferred descriptor | `absent — needs admission` | G, H, R | `BLK-ADM-06` |
| `booking` | none in v1 | Deferred descriptor | `absent — needs admission` | G, M, N, P | `BLK-ADM-06` |
| "CRM", `crm_leads` | none in v1 | Deferred descriptor | `absent — needs admission` | Q, S | `BLK-ADM-06` |
| `social_publishing` | none in v1 | Deferred descriptor | `defer`; `absent` | S | `BLK-ADM-06` |
| `channel_accounts` | none in v1 | Deferred descriptor | `absent — needs admission` | S | `BLK-ADM-05`, `BLK-ADM-06` |
| `omnichannel_inbox` | none in v1 | Deferred descriptor | `absent — needs admission` | S | `BLK-ADM-05`, `BLK-ADM-06` |
| "AI governance" (group U) | none in v1 | Not in v1: no AI, LLM or RAG capability among `CAP-01`…`CAP-16` (PRD §4 at the pin); data-intelligence research (ahliweb/awbms#70, closed) is a different topic and was also deferred | `absent — needs admission` | U | `BLK-ADM-18` |
| "finance/payment ownership" (group E) | none in v1 | Research only ([CBT and payment note][awbms-ss]) | `absent — needs admission` | E | `BLK-ADM-17` |
| School domain items marked "new" in every group | none in v1 | No persona, role, table or path | `absent — needs admission` (`redesign`) | A–R, U | `BLK-ADM-02` (`BLK-ADM-01` resolved by DEC-006) |

**AWBMS v1 capabilities that the AWSS catalogue does not name but would use** (`CANDIDATE`): `CAP-04` `module_management` (the registry any admitted school module must enter), `CAP-09` `tenant_domain` (a school's own public domain), `CAP-12` `seo_distribution`, `CAP-13` `site_search`, `CAP-14` `newsletter` and `CAP-16` `visitor_analytics` (all for the S01 public website). All are `reuse` under the definition above.

**Relation to `BLK-FND-01`.** The [Master Blueprint](../MASTER-BLUEPRINT.md) records the blocker `BLK-FND-01` (owner: AWBMS repository owner): foundations that AWBMS v1 excludes are `BLOCKED` until a new AWBMS owner decision admits a port or redesign. This document does not open a second blocker for the same fact. `BLK-ADM-04` (workflow, reporting, form drafts), `BLK-ADM-05` (notification beyond email) and `BLK-ADM-06` (inventory, procurement, booking, HR, CRM and channel capabilities) are its breakdown by capability, and `BLK-ADM-11` (`sync_storage`) and `BLK-ADM-17` (`tax`) each cover part of it; the register in §F marks them. The AWBMS owner decision that `BLK-FND-01` waits for is still outstanding.

### C.3 Per-group readiness

"Earliest specification point" is the earliest moment at which a slice in the group could be **specified against a real AWBMS contract**. It is not an implementation date and carries no timeline promise. The levels are:

| Level | Meaning |
| --- | --- |
| `L1` | Now, as a consumer of the draft step 8 contract for the 15 consumer paths only. Implementation still needs AWBMS v1 Gate 9 and the slice's Gate 9. |
| `L2` | After an AWBMS admission record for the school module (`BLK-ADM-02`; the placement direction `BLK-ADM-01` is decided by DEC-006) and acceptance of the AWBMS v1 wave 1–2 contracts at AWBMS Gate 9 (`BLK-ADM-03`). The slice needs only v1 foundation plus its own new domain module. |
| `L3` | `L2`, plus admission and a contract for at least one non-v1 foundation capability (workflow, reporting, notification channel, inventory, booking and so on). |
| `L4` | `L2` or `L3`, plus prerequisites outside AWBMS: legal mandate, provider contract, clinical or safeguarding authority, a workload profile or a deployment ADR. |

| Group | Foundation references needed | Planned in AWBMS v1 | Absent from AWBMS v1 | Earliest specification point |
| --- | --- | --- | --- | --- |
| A Institution, admission, student/guardian, curriculum | tenant_admin, profile_identity, identity_access, form_drafts | tenant, profile, identity | form_drafts; org hierarchy; school domain | `L2` (A01, A03, A04); `L3` (A02, A05, A06) |
| B Academic and assessment | workflow, reporting | none of the two | workflow, reporting; academic domain | `L2` (B01, B02 if built without generic workflow); `L3` (B03–B05); `L4` (B06 CBT: workload profile) |
| C Learning | media_library, workflow | public media | workflow; private learning media; learning domain | `L3` |
| D Guardian and communication | identity_access, notification channels, workflow | identity, email | push and messaging; workflow; guardian delegation | `L2` (D01, if guardian relation admitted); `L3` (D02, D03) |
| E Finance and payment | tax, workflow, reporting | none | all; payment and ledger | `L4` |
| F Records and HR | workflow, data_lifecycle, hr_workforce | data lifecycle (wave 2) | workflow, hr_workforce; records domain | `L3` (F01, F03, F04); `L4` (F02 electronic signature) |
| G Assets | inventory, procurement, booking | none | all three; asset domain | `L3` |
| H Canteen | inventory, procurement | none | both; canteen domain | `L3`; `L4` (H02 POS, H04 subsidy or stored value) |
| I Library | media, reporting | public media | reporting; library domain | `L2` (I01, I02 pilot, I03 OPAC as public projection); `L3` (I04, I05) |
| J Health | workflow, inventory | none | both; restricted health domain | `L4` |
| K Student affairs | workflow | none | workflow; restricted domain | `L3` (K01, K02); `L4` (K03, K04 safeguarding) |
| L Dashboards and reports | reporting | none | reporting | `L3` |
| M Boarding | booking, inventory, workflow | none | all three; boarding domain | `L3` |
| N Mosque | site_profile, booking, media | site profile, public media | booking; mosque domain | `L2` (N02 prayer times); `L3` (N01, N03); `L4` (N04 signage hardware) |
| O Religious services | workflow, inventory | none | both; collection mandate | `L3`; `L4` (O02 collection mandate) |
| P Bereavement | workflow, booking | none | both | `L3` |
| Q Activities and credentials | media, workflow, CRM | public media | workflow, CRM | `L3`; `L4` (Q04 signed credentials) |
| R Integrity | audit, procurement, workflow | audit | procurement, workflow | `L3` |
| S Public website and outreach | blog_content, site_profile, crm_leads, social_publishing, channel_accounts, omnichannel_inbox | blog, site profile (plus search, newsletter, analytics, domain) | CRM and channel capabilities | `L1` (S01 content paths only); `L3` (S02); `L4` (S03 providers, S04 government data gateway) |
| T Platform | identity/access, sync_storage, domain_event_runtime, media_library, data_lifecycle, reporting | identity, events and jobs, media, lifecycle | sync_storage, reporting | `L2` (T01–T04 consumed from AWBMS); `L3` (T07); `L4` (T05 edge deployment, T06 recovery evidence) |
| U AI | access, audit, jobs; AI governance | access, audit, jobs | AI governance | `L4` |

Only one slice, S01, reaches `L1`, and only for the frozen content surface. The pilot I02 (library circulation) needs `L2`: it depends on no non-v1 foundation capability, but it does need an AWBMS admission record for a library module (the placement direction is decided: DEC-006).

```mermaid
flowchart LR
  L1["L1 S01 content paths: draft step 8 contract"] --> G9["AWBMS v1 Gate 9: PENDING"]
  P["Placement direction ADM-OPT-1: DECIDED, DEC-006"] --> ADM["AWBMS admission record BLK-ADM-02: PENDING"]
  G9 --> L2["L2 slices on v1 foundation: I02, A01, D01, N02, T01-T04"]
  ADM --> L2
  L2 --> L3["L3 slices needing workflow, reporting, inventory, booking"]
  FND["Admission of non-v1 foundation capabilities"] --> L3
  L3 --> L4["L4 slices needing legal, provider, clinical or capacity prerequisites"]
  EXT["External mandates, providers, workload and deployment ADRs"] --> L4
```

The diagram shows how the levels depend on the AWBMS v1 Gate 9, the AWBMS admission record, admission of non-v1 foundations and prerequisites outside AWBMS.

## D. School-domain admission and code ownership

This section presented an owner decision, and the owner has since taken it. On 2026-12-10 the repository owner selected "Admission internal AWBMS (Disarankan)", which is `ADM-OPT-1` ([DEC-006](../DECISIONS.md#decisions)). The decision record is [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), status `Accepted (owner decision 2026-12-10, DEC-006)`; AWBMS has since recorded its disposition in [AWBMS ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) (candidate path accepted; actual admission `PENDING` AWBMS v1 Gate 9 and the post-v1 PRD delta). §D.1 and §D.2 are kept unchanged as the record of the options and their assessment; §D.3 records the decision.

### D.1 The options

- **`ADM-OPT-1` — Internal admission into AWBMS after the v1 foundation.** The owner records now that school-domain modules are candidates for **internal** admission into `ahliweb/awbms`, owned by AWBMS maintainers, to be opened as a post-v1 scope decision (a PRD delta and ADR on the AWBMS side) after the AWBMS v1 platform Gate 9. AWSS stays specification and coordination: it writes requirements, process, privacy and UX evidence, and logical models that AWBMS maintainers turn into admitted modules. Nothing is added to v1.
- **`ADM-OPT-2` — AWSS as a derived application with its own Rust code on AWBMS.** AWSS (or a separate product repository) owns Rust school modules built on the AWBMS kernel. This is a `P-08` case: AWBMS must revisit `PD-22` (ADR-0009 names this trigger), re-rate `THR-032` and design isolation (`ASM-06`), and expose a stable extension surface that does not exist (there are no module crates at the pin, and `AD-08` makes the registry compile-time). The owner must also rule whether a separately deployed derived backend is compatible with "no second backend".
- **`ADM-OPT-3` — Defer the placement decision to a named AWBMS milestone.** No direction is recorded now. AWSS writes placement-neutral candidate specifications (steps 2–4, and logical data and access models with no crate, table or endpoint commitment). The decision is taken when the AWBMS v1 Gate 9 outcome is recorded in ahliweb/awbms#124.

**Options considered and excluded, with the reason:**

| Excluded option | Reason |
| --- | --- |
| Fork AWBMS, or build an independent Rust backend for AWSS | Owner direction 2026-12-08: AWBMS is the sole target system of record; no second backend. [ADR-0001](../ADR-0001-RUST-BACKEND.md) rejects an independent Rust rewrite. |
| Use the AWCMS backend for AWSS, now or as a fallback | Owner direction rejects it as AWSS target; no automatic fallback backend; no AWCMS runtime dependency. |
| Derive from the awcms-one template backend | awcms-one ADR-0024 D1 requires a derived application to own and operate its own backend instance: that is a second backend by construction. |
| Mixed AWBMS and Bun backends with dual authoritative writes | Owner direction and AWBMS PRD §11 exclude permanent dual write. |
| Add school modules to AWBMS **v1** | v1 is fixed by `OD-09` (ADR-0006) and the accepted PRD; issue #2 forbids v1 expansion without admission; it would delay the kernel every consumer needs. It could only come back through a new AWBMS decision, and is not recommended. |

### D.2 Assessment against the eleven criteria

| Criterion | `ADM-OPT-1` internal admission after v1 | `ADM-OPT-2` derived application | `ADM-OPT-3` defer to named milestone |
| --- | --- | --- | --- |
| Advantages | Fits `PD-22`, `AD-08` and the owner direction without reopening them; one registry, one chokepoint, one audit and RLS model; school modules inherit tenant, identity and audit by construction. | AWSS controls its own roadmap and release cadence; AWBMS v1 stays narrow; domain code lives beside its specifications. | No premature commitment; AWBMS keeps its v1 focus; AWSS discovery (steps 2–4) proceeds unchanged. |
| Disadvantages | School delivery depends on AWBMS maintainer capacity and on v1 completion; AWBMS takes on children's data; needs a post-v1 PRD delta and admission decision upstream. | Needs a `PD-22` revisit, an extension API that does not exist, and an owner ruling on "second backend"; the largest upstream change of the three. | Steps 5–8 cannot freeze; pilot I02 cannot reach Gate 9; upstream cannot plan; issue #2's "explicit disposition" stays open. |
| Security | `THR-032` stays accepted because module authors stay internal; one default-deny chokepoint, FORCE RLS and SoD. The AWBMS threat model and DPIA must be extended to minors, health and safeguarding data. | `THR-032` must be re-rated and isolation designed: in-process derived code inherits server privileges; an out-of-process design adds a trust boundary, credentials and a second attack surface. | No new runtime risk now. Ownership of sensitive data stays unassigned, so no slice's security review can complete. |
| Performance | In-process calls and one PostgreSQL. School peaks (CBT) would share an S1/S2-sized deployment unless a workload profile and an `OD-05` exception are approved. No benchmark exists (`VG-09` open). | A separate deployment can be sized for school load; calls into a remote AWBMS kernel add latency. No evidence either way. | N/A (no runtime is decided); the workload question is postponed, not answered. |
| Maintainability | One set of gates (module DAG, one-table-one-writer, contract conformance) covers school code; AWBMS review load grows. | Two codebases track AWBMS kernel versions; version pinning and contract drift become permanent work. | Placement-neutral specifications need a rewrite once placement is chosen. |
| Scalability | Modular monolith, vertical first; microservice split is excluded in v1 (`AD-07`). Team scaling is bounded by AWBMS maintainers. | Teams scale independently. Technically it either shares the AWBMS database (single-writer limits apply) or does not (then it is a second system of record). | N/A until decided. |
| Accessibility | Not directly affected: AWBMS is headless (ADR-0013); accessibility stays with Astro, Lynx and admin consumers. Contract obligations must carry accessible states and errors. | Not directly affected, unless the derived application also owns screens. | Not affected; UX research and accessibility testing can proceed. |
| SEO impact | Not relevant: public school pages are rendered statically by AWCMS-Astro in every option; placement changes no URL or markup. | Not relevant, same reason. | Not relevant, same reason. |
| UI/UX implications | Contract-only school screens in Astro, Lynx or an admin surface; `CO-` obligations bind them; staff-admin ownership still needs a decision (`BLK-ADM-13`). | The derived application could own its own BFF and admin surface: simpler for one team, but a second admin shell. | Prototypes can be built and tested; validated UX cannot be bound to a contract. |
| Compatibility | Consistent with `PD-22`, `AD-08`, ADR-0013, `VG-15` and the owner direction. Frontends still need AWBMS consumer decisions (§E). | Conflicts with `PD-22` as accepted and with the compile-time registry unless AWBMS publishes crates; the owner direction must be interpreted. | Compatible with everything because it decides nothing. |
| Operational complexity | One deployment, one migration ledger, one backup and restore, one on-call; school tenants share AWBMS operations (`OD-05`) unless an exception ADR is approved. | Two deployments or composition pipelines, two release trains, coordinated migrations; recovery evidence (`VG-12`) per deployment. | None added now. |
| Long-term implications | AWBMS becomes the school system of record; a later split is a module extraction, which the architecture plans for (`AD-07`). | Sets the ecosystem precedent for `P-08`; hard to reverse once school data lives in the derived deployment. | Time cost; risk of a de facto decision by whoever builds first. |

### D.3 Recommendation and owner decision

**Owner decision, 2026-12-10 (DEC-006): `ADM-OPT-1`, internal admission into AWBMS after the v1 foundation.** The recommendation below, made on 2026-12-09, is kept as the record. The decision means:

- School-domain modules are **candidate internal AWBMS modules**, owned by the AWBMS maintainers and opened only after AWBMS v1 Gate 9. AWSS stays specification and coordination. There is no v1 expansion, and `PD-22` and other decisions are not reopened.
- It is AWSS's placement direction. The actual admission record belongs to the AWBMS maintainers and follows their process; the upstream issue ([DEC-007](../DECISIONS.md#decisions); text in the [upstream issue draft](UPSTREAM-ISSUE-DRAFT.md)) ahliweb/awbms#136 was closed on 2026-12-10 with a maintainer disposition recorded in [AWBMS ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md): the candidate path is accepted, opened only after the v1 Gate 9 decision is recorded in ahliweb/awbms#124, through a post-v1 PRD delta and an ADR. Actual admission remains `PENDING`.
- It is not an implementation authorisation. The owner accepted two consequences: school delivery depends on AWBMS maintainer capacity, and children's data will enter AWBMS, which needs coverage by the AWBMS threat model and data-protection impact assessment (`BLK-ADM-16`).

**Recommended on 2026-12-09: `ADM-OPT-1`, internal admission into AWBMS after the v1 foundation.** Reasons:

1. It is the only option that satisfies every decision in force — `PD-22`, `AD-08`, `AD-09`, ADR-0013, `VG-15` and the owner direction "AWBMS sole system of record, no second backend" — without reopening any of them. `THR-032` keeps its accepted rating.
2. It does not expand v1. It asks AWBMS for a **post-v1** admission track, which Blueprint §3 (AWBMS serves "domain-specific products") anticipates and §8.3 permits ("until a later wave or a product need justifies migration").
3. It gives downstream AWSS issues a stable target: they can write specifications in AWBMS terms (module declaration per Blueprint §14, tenant fence, permission keys, `CO-` obligations) even though the modules do not exist.
4. Its main costs — dependence on AWBMS capacity, children's data entering AWBMS, shared operations — are real but explicit, and each has a named blocker (§F) and a named owner.

`ADM-OPT-3` was the fallback if the owner or the AWBMS maintainers were not ready to accept a direction. `ADM-OPT-2` was not recommended: it carries the largest upstream change and an unresolved conflict with the owner direction.

```mermaid
flowchart TD
  OWN["Repository owner: decided ADR-0002 on 2026-12-10"] -->|ADM-OPT-1| AWB["AWBMS maintainers: post-v1 school admission, PRD delta, module declarations"]
  AWSS["AWSS: requirements, SOP, BPMN, DPIA, UX evidence, logical models"] --> AWB
  AWB --> MOD["Admitted Rust school modules in ahliweb/awbms"]
  MOD --> API["AWBMS versioned API and access chokepoint"]
  ASTRO["AWCMS-Astro public site and BFF"] --> API
  LYNX["AWCMS-Lynx persona apps"] --> API
  ADMIN["Reviewed admin surface"] --> API
  API --> DB["PostgreSQL FORCE RLS, single writer"]
```

The diagram shows the chosen ownership once AWBMS maintainers admit school modules (a future state, `PENDING` AWBMS v1 Gate 9 and the post-v1 PRD delta): AWSS supplies specifications, AWBMS maintainers turn them into admitted modules, and the three frontends reach those modules only through the versioned AWBMS API.

### D.4 Sub-decisions that remain open under any option

- **Tenant model for multi-school foundations** — is a foundation one tenant with schools as business scopes, or is each school a tenant? AWBMS ADR-0014 group A decides that a principal belongs to one tenant and that a person in two tenants has two principals; a guardian with children in two schools would then hold two identities if schools are tenants (`BLK-ADM-10`). AWSS-side choice: DEC-008 (2026-12-10) selected one tenant per school; DEC-012 adds one federated guardian identity across school tenants ([ADR-0003](../ADR-0003-SINGLE-GUARDIAN-IDENTITY.md)), requested as disposition 4 (`OQ-01`) on ahliweb/awbms#136. The question to the AWBMS maintainers remains open.
- **Deployment topology** — AWBMS `OD-05` is one shared multi-tenant deployment per environment, with a dedicated deployment as an exception recorded in its own ADR. The CBT research proposes a school-edge ADR as such an exception; it is not accepted (`BLK-ADM-11`).
- **Admin-surface ownership for school staff** (`BLK-ADM-13`).

## E. Frontend compatibility assessment

### E.0 What AWBMS's step 8 contract offers a consumer today

All `VERIFIED` at the AWBMS pin unless marked.

- **The 15 consumer paths** of [`astro-consumer.json`][awbms-astro-consumer] (frozen against AWCMS v10.1.0 and AWCMS-Astro `7b753be…`): 13 consumed paths in four execution classes and 2 committed future paths.
  - Build-time machine-authenticated reads: `blog/menus`, `blog/posts`, `blog/terms`, `blog/widgets`, `media/objects`, `media/public-origin`, `site-profile/composed`.
  - Anonymous cross-origin reads: `site-search/query`, `site-search/suggest`.
  - Anonymous cross-origin security-sensitive writes: `newsletter/subscribe`, `newsletter/confirm`, `newsletter/unsubscribe`.
  - Anonymous cross-origin telemetry write: `analytics/collect`.
  - Committed future paths (`future-consumer-contract`, `REQ-051`, priority Could): `access/machine-credentials`, `auth/session`.
- **Compatibility rule**: additive superset on those 15 paths only ([step 8 §6][awbms-step8]; ADR-0018 group B). Every other path changes by contract version.
- **Envelope**: success `{success, data, meta}`; error `ApiError` `{success:false, error{code, message, category, details}, meta}`, a superset of the legacy envelope with 16 stable codes ([step 8 §2.2, §4][awbms-step8]).
- **Idempotency**: `Idempotency-Key` required on 11 operations; same key and content within 24 hours replays with `Idempotent-Replayed: true`; different content is `422 IDEMPOTENCY_KEY_REUSED`; concurrent duplicate is `409 IDEMPOTENCY_IN_FLIGHT` ([step 8 §5.1][awbms-step8]).
- **Tenant binding**: credentials name their tenant; the optional `X-AWBMS-Tenant-ID` header (and the legacy `X-AWCMS-Tenant-ID` on legacy credentials only) is a cross-check; anonymous routes take the tenant only from the verified `Origin` or `Host` ([step 8 §5.3][awbms-step8]; `REQ-045`).
- **Sessions, cookies, CSRF, CORS**: AWBMS sets no cookie; the consumer's server-side broker holds the `awbmss` session token, sets its own `HttpOnly`, `Secure`, `SameSite` cookie and requires a cross-site request proof (`CO-05`); consumers must not widen CORS or origins (`CO-17`).
- **Limits**: anonymous body 16 KiB, authenticated 128 KiB, content 1 MiB; deadlines 5, 10 and 15 seconds (ADR-0018 group D).
- **Cache and public projection**: consumers must respect cache semantics (`CO-12`); an unpublished post disappears from consumer reads within 60 seconds (`REQ-057`).
- **Pagination**: the contract defines it per operation; it was not reviewed path by path for this document (`UNVERIFIED`).
- **Mock**: an example-replay mock in `crates/verification`; it shows shapes, not behaviour. `SC-2` (consumer harness against the mock) is not performed. `VG-05` parity is open.
- **What it does not offer**: no school path, no student, guardian or teacher role, no native-client session design, no push channel, no workflow, no reporting beyond analytics and audit search.

### E.1 AWCMS-Astro

| Aspect | Finding |
| --- | --- |
| Current binding | `VERIFIED` at `a197165…`: README names `ahliweb/awcms` as "its content backend". ADR-0038: a backend need becomes a **module in `awcms`**, and the repository stays backend-free (checker `tests/tanpa-backend.test.mjs`: no backend-class dependency, no non-GET `fetch`, no persistence artefacts). |
| Order of work | `VERIFIED`: ADR-0057 gate A (design readiness) needs the contract "agreed in `awcms`"; gate B a mock generated from that contract; gate C the capability merged in `awcms` and an end-to-end check against the real backend. |
| Authenticated surface | `VERIFIED`: ADR-0014 allows declared on-demand routes and a BFF that holds the portal cookie, exchanges a session for a backend token server-side, derives the tenant from the host, enforces CSRF and Origin, and owns no data. |
| Fit with AWBMS sessions | `CANDIDATE`: the ADR-0014 BFF has the same shape as the AWBMS broker (ADR-0016 A1), but it is written for `awcms`, it is not built yet, and no file in the tree names AWBMS. AWBMS `SC-6` records an owner commitment for Astro (step 4 §5); no Astro ADR names AWBMS. |
| What AWBMS offers it | The 15 consumer paths were derived from this repository's own consumed surface (older baseline `7b753be…`), with additive-superset shapes. The AWBMS delta research records the path set as unchanged at v0.7.2 and one candidate field difference (`seoTitle`, presence unknown). |
| Gap for school use | Every school flow is outside the 15 paths. Authenticated staff, guardian and student flows need the BFF (not yet built) re-targeted at AWBMS, the `MC-B` broker credential and `CO-05`; school paths would carry no compatibility guarantee; no AWBMS contract exists for them. |
| Reviews or decisions needed | An Astro-side ADR (owner: AWCMS-Astro maintainers, with the repository owner) that names AWBMS as the backend for AWSS sites and re-reads ADR-0038 §1 and ADR-0057 gate A/C for AWBMS; `SC-2` consumer harness (AWBMS maintainers and Astro maintainers); `VG-05` parity (AWBMS). |
| Verdict | **`compatible for frozen content paths only`** — by contract design, `NOT_RUN` (no AWBMS runtime, `SC-2` not performed, `VG-05` open). **`requires decision`** for every authenticated or school-domain flow. |

### E.2 AWCMS-Lynx

| Aspect | Finding |
| --- | --- |
| Current binding | `VERIFIED` at `c2932ec…`: `docs/backend-integration.md` defines two backend profiles, `awcms` (staff) and `awcms-one` (customers); both are AWCMS stacks. `docs/status.md`: the client is verified by unit tests against the documented contract and "**not** run against a live backend". |
| Session model | `VERIFIED`: ADR-0004 stores one opaque bearer token in host secure storage (Keychain, Keystore, HUKS; an unencrypted owner-only file on desktop; browser storage on the Web). Native Lynx `fetch` has no CORS, so native apps call the backend directly (backend-integration.md §CORS). |
| What AWBMS offers it | None of the 15 consumer paths is a Lynx path. `POST /api/v1/auth/sign-in` declares `security: brokerCredential` or none and returns an `awbmss` token in the body with no cookie (`VERIFIED`, OpenAPI). |
| Open point | Whether a native app may hold that token directly is not addressed: ADR-0016 assumes a server-side broker and names "a consumer cannot run a server-side broker" as a revisit trigger. |
| Differences visible today | See the list below the table. |
| Gap for school use | Student, guardian and teacher persona apps need a native session design (PKCE-style or an approved application credential), device-bound revocation, push (absent in AWBMS v1), and school paths. Lynx's own gap list already names native staff auth and push as backend gaps. |
| Reviews or decisions needed | AWBMS maintainers: native-client session model (ADR-0016 revisit). AWCMS-Lynx maintainers: an `awbms` backend profile ADR. awcms ADR-0146 (persona apps) is still Proposed at `0fdd00a…` (`VERIFIED`). |
| Verdict | **`requires decision`** (native session model and backend profile); no compatibility is verified. |

Differences between the Lynx client contract and the AWBMS step 8 contract, `VERIFIED` by comparing the two documents at their pins:

- Tenant header: legacy `X-AWCMS-Tenant-ID` versus AWBMS `X-AWBMS-Tenant-ID` (the legacy name is accepted only with legacy credentials).
- Idempotency: key of 1–255 visible ASCII characters and `409 IDEMPOTENCY_CONFLICT` on reuse, versus 1–128 characters of `[A-Za-z0-9_:.-]` and `422 IDEMPOTENCY_KEY_REUSED`.
- Session lifetime: 120-minute staff session with no sliding, versus `PD-06` idle 30 minutes and absolute 12 hours.
- Tenant selection at sign-in (`409 MEMBERSHIP_SELECTION_REQUIRED` in AWCMS): no counterpart is visible in the AWBMS path list; whether the outcome exists inside an AWBMS response was not checked (`UNVERIFIED`). AWBMS ADR-0014 makes a principal belong to one tenant, which may make the step unnecessary.

### E.3 AWCMS admin UI (SYSTEM admin patterns)

| Aspect | Finding |
| --- | --- |
| Current binding | `VERIFIED` at `0fdd00a…`: ADR-0051 builds every SYSTEM admin screen inside `awcms` under one `/admin/*` shell, one session, one registry-driven sidebar and one CSP posture. The admin surface is part of the AWCMS application, not a standalone client. Licence: MIT. |
| AWBMS relationship | `VERIFIED`: AWBMS ADR-0013 keeps staff screens for content and site slices (`CAP-09`…`CAP-16`) in the existing AWCMS admin; other slices bind consuming screens by obligation; operators use a command line. `SC-6` commitment recorded. Admin paths carry no compatibility guarantee (ADR-0018 group B). |
| What AWBMS offers it | v1 admin-facing operations (tenant, principals, roles, grants, audit search, media, blog, SEO, lifecycle), many still `outline`; no school operations. |
| Gap for school use | Reusing admin **patterns** needs an extraction decision: which components, in which repository, bound to AWBMS through a broker. Hosting school screens in the AWCMS admin shell would make AWCMS's application the AWSS admin host, which the owner direction does not cover. |
| Reviews or decisions needed | Repository owner and AWCMS maintainers: extraction or re-use path, ownership of school staff screens (`BLK-ADM-13`); licence decision for AWSS (`BLK-ADM-19`). |
| Verdict | **`requires decision`**. |

### E.4 AWCMS-One

| Aspect | Finding |
| --- | --- |
| Current binding | `VERIFIED` at `cf1bfad…`: ADR-0024 makes the repository template-only; a derived application "MUST own and operate its own backend instance"; `package.json` describes `apps/cms` as `ahliweb/awcms` embedded by git subtree. |
| What AWBMS offers it | Nothing: commerce storefront paths are not in AWBMS v1. |
| Gap for school use | Usable only as a UI and design reference for commerce-like school services (canteen, fees); its backend may not be deployed for AWSS (§D.1 excluded options). |
| Reviews or decisions needed | Repository owner: whether any UI component is reused, after licence review. |
| Verdict | **`not verified`** as a UI reference; not a runtime consumer of AWBMS. |

## F. Missing-prerequisite register

AWBMS disposition (2026-12-10): [AWBMS ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) decision 3 makes `BLK-ADM-02`, `-04`…`-11` and `-15`…`-18` candidates for later admission, assessed one by one in the post-v1 PRD delta with no wave promised, and `BLK-ADM-03`, `-14` and `-20` tracking only (ahliweb/awbms#124, #101, #98). Candidate status is not admission, and ADR-0022 does not mention request 4 (`OQ-01`). Owners are roles. "Affects" lists AWSS issues. Every row is `BLOCKED` until its unblock condition is met, except `BLK-ADM-01`, which the owner decision of 2026-12-10 resolved. Rows that restate part of the foundation blocker `BLK-FND-01` (Master Blueprint, owner: AWBMS repository owner) say so in the evidence column and use its owner; the AWBMS owner decision that `BLK-FND-01` waits for is outstanding. The rows are the same ones that the [upstream issue draft](UPSTREAM-ISSUE-DRAFT.md) asks the AWBMS maintainers to triage.

| ID | Missing prerequisite | Evidence | Owner (role) | Unblocked by | Affects |
| --- | --- | --- | --- | --- | --- |
| `BLK-ADM-01` | School-domain placement and code ownership: **resolved**, `ADM-OPT-1` chosen on 2026-12-10 (DEC-006); no longer blocking | `PD-22`; §D; ADR-0002 `Accepted` | Repository owner (done) | Done: ADR-0002 accepted. What remains is the AWBMS-side admission, `BLK-ADM-02` | #3–#12, #14, #16–#21 |
| `BLK-ADM-02` | No AWBMS admission track for a post-v1 school domain: no PRD delta, ADR or named post-v1 milestone | PRD §2, §13; Blueprint §8.3; tracker search | AWBMS maintainers | AWBMS maintainers' recorded answer to the upstream issue (DEC-007) and, after AWBMS v1 Gate 9, an admission record (PRD delta and ADR on the AWBMS side). AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #5–#10, #12, #17, #19, #21 |
| `BLK-ADM-03` | AWBMS platform not ready: no module, HTTP app or migrations; v1 Gate 9 undecided | README; `Cargo.toml`; ahliweb/awbms#124 | AWBMS maintainers; AWBMS repository owner for the gate | Recorded AWBMS v1 Gate 9 (ahliweb/awbms#124), then implementation. AWBMS 2026-12-10: tracking only, covered by ahliweb/awbms#124 | #6, #7, #11, #12, #21 |
| `BLK-ADM-04` | Workflow, reporting and form drafts absent from AWBMS v1; part of `BLK-FND-01` | Blueprint §8.3; PRD §11 | AWBMS repository owner (as `BLK-FND-01`); AWBMS maintainers (admission) | An AWBMS owner decision, then admission and contract of each capability. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #8, #9, #10, #16, #17 |
| `BLK-ADM-05` | Notification beyond email absent (push, messaging channels); part of `BLK-FND-01` | Blueprint §8.3 `push_delivery`; delta §3 | AWBMS repository owner (as `BLK-FND-01`); AWBMS maintainers | An AWBMS owner decision, then admission of a notification capability. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #8, #9, #10 |
| `BLK-ADM-06` | Inventory, procurement, booking, HR, tax, CRM and channel capabilities absent; part of `BLK-FND-01` | Delta research §3 (deferred descriptors) | AWBMS repository owner (as `BLK-FND-01`); AWBMS maintainers | Per-capability AWBMS owner and admission decision. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #9, #10 |
| `BLK-ADM-07` | AWBMS contract is draft; no school contract; the mock replays examples and is not a consumer generator | Step 8 status; ADR-0018 A2 | AWBMS maintainers | Accepted contract at AWBMS Gate 9; contract for admitted school modules. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #6, #7, #18, #19 |
| `BLK-ADM-08` | Native-client session model undefined (broker assumes a server side) | ADR-0016 A1 and revisit; Lynx ADR-0004 | AWBMS maintainers; AWCMS-Lynx maintainers | AWBMS decision on native clients; Lynx `awbms` profile ADR. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #4, #6, #8, #11 |
| `BLK-ADM-09` | No school personas, role templates or attributes (student, guardian, teacher); no guardian–child relation; minors' data not classified | PRD §3; matrix §3.2; ADR-0015 D | AWBMS maintainers; school process owner | Identity extension admitted with AWBMS (guardian identity: DEC-012 and request 4 on awbms#136; ADR-0022 does not mention request 4); process-owner requirements. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #3, #5, #8, #16, #17 |
| `BLK-ADM-10` | Organisation hierarchy not modelled; tenant model for multi-school foundations: AWSS side chosen (DEC-008), AWBMS answer pending (assessed in the post-v1 PRD delta) | No organisation hierarchy in PRD, Blueprint, authorization matrix or ERD at 63c018a (search "hierarch": no hit); only flat `business_scope_assignments` (`TBL-023`); legacy `offices` family "not modelled; scope unconfirmed" (ERD §6); ADR-0014 A | AWBMS maintainers; repository owner | AWBMS assessment in the post-v1 PRD delta and admitted structure. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #5, #8, #9 |
| `BLK-ADM-11` | School workload and deployment topology exceed v1 assumptions (CBT, school edge, offline) | PRD §8; `OD-05`; CBT research; `sync_storage` is part of `BLK-FND-01` | Repository owner; AWBMS maintainers | Accepted workload profile and deployment ADR. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #11, #19, #21 |
| `BLK-ADM-12` | No frontend repository names AWBMS as backend | Astro ADR-0038/0057; Lynx profiles | Frontend maintainers; repository owner | Consumer ADR in each frontend used by AWSS | #4, #6, #7, #11, #12 |
| `BLK-ADM-13` | Owner of school staff and SYSTEM admin screens undecided | ADR-0013; awcms ADR-0051 | Repository owner; AWCMS maintainers | Admin-surface decision for AWSS | #4, #6, #12 |
| `BLK-ADM-14` | AWBMS consumer validation and parity not done (`SC-1`…`SC-5`, `SC-2`, `VG-05`) | Step 4 §5; gates | AWBMS maintainers; consumer maintainers | Recorded scenarios and parity evidence. AWBMS 2026-12-10: tracking only, covered by ahliweb/awbms#101 | #6, #7 |
| `BLK-ADM-15` | Private, rights-controlled media delivery for learning content not in the v1 contract | OpenAPI: `visibility: private` occurs only on blog schemas | AWBMS maintainers | Admitted private-media capability. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #9, #14, #18 |
| `BLK-ADM-16` | AWBMS threat model and DPIA not reviewed and do not cover children's, health or safeguarding data; school retention classes absent | ahliweb/awbms#63; `PD-11` | AWBMS maintainers; privacy and legal reviewers | Reviewed AWBMS step 3 plus a school delta. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #3, #5, #10 |
| `BLK-ADM-17` | Payments, ledger and tax: no AWBMS capability; legal and provider prerequisites | CBT and payment research; PRD §11; `tax` is part of `BLK-FND-01` | Repository owner; school process owner; legal counsel | Mandate, provider contract, admitted ledger capability. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #9 |
| `BLK-ADM-18` | AI capability (gateway, RAG, agents) absent from AWBMS v1 | PRD §4: no AI, LLM or RAG capability in `CAP-01`…`CAP-16` (search at 63c018a); ahliweb/awbms#70 (data-intelligence research, closed 2026-12-08) is related but not an AI decision | Repository owner; AWBMS maintainers | New AWBMS decision. AWBMS 2026-12-10: candidate for later admission, no wave promised (ADR-0022 decision 3); `CANDIDATE` | #10, #20 |
| `BLK-ADM-19` | AWSS licence undecided; reuse of AWCMS UI patterns needs it | AWSS README | Repository owner | Licence decision | #4, #12 |
| `BLK-ADM-20` | AWBMS legacy baseline refresh pending; the 15 paths may be re-compared | ADR-0012; ahliweb/awbms#98 | AWBMS maintainers | Successor ADR before `VG-05`. AWBMS 2026-12-10: tracking only, covered by ahliweb/awbms#98 | #6 |

## G. Acceptance criteria of issue #2

| Clause | How this document addresses it | Status |
| --- | --- | --- |
| Given AWBMS Blueprint and `PD-22`, when topology is reviewed, then no independent backend or v1 scope expansion without admission | §B.3 reads `PD-22` and Blueprint §14; §D.1 excludes fork, independent backend, AWCMS backend and v1 expansion; the chosen option (§D.3) is post-v1 internal admission, owned by AWBMS maintainers | Addressed; owner decision taken 2026-12-10 (DEC-006, `ADM-OPT-1`); AWBMS maintainer admission `PENDING` |
| Given Astro/Lynx current contracts, then no assumed compatibility | §E verdicts: Astro content paths only and `NOT_RUN`; Lynx `requires decision` | Addressed |
| Given AWBMS not ready, then no runtime or fallback | §A.3 records the absence of any runtime; §D.1 excludes fallback; §H forbids runtime work | Addressed |
| DoD: evidence and source versions recorded | Header pins and §A | Addressed |
| DoD: applicable checks succeed | No AWSS CI exists on the base branch. A local documentation checker was run on 2026-12-10 before review (result to be recorded in the PR body); PR checks are `PENDING` | `PENDING` |
| DoD: human review according to authority | Process-owner and security review not yet held | `PENDING` |
| DoD: one issue, branch, PR; `Closes #<nomor>` | `Refs #2`, not Closes: the issue stays open until the human reviews (the AWBMS disposition arrived on 2026-12-10, ADR-0022). Branch `docs/2-awbms-admission-frontend-compat`; PR not opened by this work | `PENDING` |
| DoD: no claimed test result or approval; no private data; scope change reviewed | No test or approval is claimed; synthetic and public sources only | Addressed |
| Rebaseline: verify Blueprint/PRD, ADR-0004/0009 `PD-22`, internal admission, 16 capabilities, frozen 13+2 paths, gate register | §A.3, §B.1–§B.3, §E.0 | Addressed (`VERIFIED` at pin) |
| Rebaseline: map all legacy foundation references to reuse/port/redesign/defer | §C.2 (every reference), §C.3 (every group) | Addressed (`CANDIDATE`) |
| Rebaseline: identify missing prerequisites and route to AWBMS maintainers | §F; [upstream issue draft](UPSTREAM-ISSUE-DRAFT.md) | Identified; routed by ahliweb/awbms#136 (DEC-007), answered 2026-12-10 in ADR-0022; admission `PENDING` |
| Rebaseline: obtain explicit disposition for school-domain admission and code ownership | [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md) `Accepted` (DEC-006); AWBMS disposition in [ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) | AWSS side satisfied; candidate path accepted by AWBMS; admission `PENDING` (`BLK-ADM-02`) |
| Rebaseline: assess Astro ADR-0038/0057, Lynx profiles, SYSTEM admin extraction, One UI-only | §E.1–§E.4 | Addressed |
| Rebaseline: no source or runtime dependency on AWCMS; no second backend; gate evidence not implied | §B.2, §D.1, header notice | Addressed |
| Addition: AWBMS sole backend; approved AWCMS components only; no dual write, direct DB or legacy runtime dependency; upstream gaps are explicit blockers | §D.1, §E, §F (mapped to `BLK-FND-01`) | Addressed |
| Addition: read ADR-0001 in PR #13; specification only | Read; differences are reported to the orchestrator, not edited here | Addressed |
| Steps: review with process owner and security | Not held | `PENDING` |

## H. Consequences for downstream issues

The owner decision of 2026-12-10 gives every row below one more assumption: the placement direction is AWBMS-internal (`ADM-OPT-1`, DEC-006). It does not make any admission, module, table or path real.

| Issue | May assume | May not assume |
| --- | --- | --- |
| #3 Pilot I02 discovery and risk | AWBMS will be the backend; tenant, identity, audit and idempotency are planned v1 foundation; synthetic data only | A library module exists or is admitted; children's data is covered by the AWBMS DPIA (`BLK-ADM-16`) |
| #4 I02 UX validation | Screens live in a frontend (Astro public OPAC, Lynx or admin); `CO-` obligations will apply | Any frontend is an AWBMS client today; a native session model exists (`BLK-ADM-08`, `BLK-ADM-12`) |
| #5 I02 ERD, access, algorithms | AWBMS conventions: tenant fence, one owning module per table, default deny, permission keys `module:resource.action`; the target is AWBMS-internal modules | Table, crate or module names; that the design will be admitted (`BLK-ADM-02`) |
| #6 I02 contract and mock | The AWBMS envelope, error codes, idempotency and tenant-carrier conventions of step 8 | A frozen AWBMS school contract; a consumer mock generator; any compatibility guarantee for school paths (`BLK-ADM-07`) |
| #7 I02 Gate 9 review | Gate 9 needs both AWBMS platform readiness and slice readiness | A Go while `BLK-ADM-02` and `-03` stand; the prior No-Go is unchanged |
| #8 A/B/D readiness map | The §C.3 levels and blockers for A, B and D | Workflow, reporting, push or guardian delegation in AWBMS v1 |
| #9 C/E/F/G/H/K/L/Q/R/S/T map | S01 can be specified against the content paths now; T01–T04 are consumed from AWBMS | Payments, inventory, procurement, booking, CRM or private media in AWBMS |
| #10 I/J/M/N/O/P/U map | I02 and N02 are `L2` candidates | Health, safeguarding, collection-mandate or AI capability in AWBMS |
| #11 Operations readiness | AWBMS `OD-05` one shared deployment per environment is the default; no staging is assumed | A school-edge deployment, offline authority or a release profile without an ADR (`BLK-ADM-11`) |
| #12 AWSES review and handoff | Handoff happens only after both Gate 9s, into AWBMS (DEC-006) and only if the AWBMS maintainers admit the school modules | A handoff before `BLK-ADM-02` is resolved |
| #14, #16–#21 (question bank, CBT) | AWBMS is the only writer; discovery proceeds in AWBMS terms (DEC-006) | CBT capacity beyond PRD §8; a frozen schema or contract before admission |

## References

AWSS: [README](../../README.md), [AGENTS](../../AGENTS.md), [ADR-0001](../ADR-0001-RUST-BACKEND.md), [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), [Decision register](../DECISIONS.md), [Master Blueprint](../MASTER-BLUEPRINT.md), [Reference validation](../REFERENCE-VALIDATION.md), [Engineering roadmap](../ENGINEERING-ROADMAP.md), [Upstream issue draft](UPSTREAM-ISSUE-DRAFT.md).

AWBMS at `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`: [README][awbms-readme], [documentation index][awbms-docidx], [PRD][awbms-prd], [user research][awbms-ur], [Master Blueprint][awbms-bp], [architecture validation][awbms-val], [gates.json][awbms-gates-json], [Stage 1 gate register][awbms-gates-md], [ADR-0004][awbms-adr-0004], [ADR-0008][awbms-adr-0008], [ADR-0009][awbms-adr-0009], [ADR-0012][awbms-adr-0012], [ADR-0013][awbms-adr-0013], [ADR-0014][awbms-adr-0014], [ADR-0015][awbms-adr-0015], [ADR-0016][awbms-adr-0016], [ADR-0017][awbms-adr-0017], [ADR-0018][awbms-adr-0018], [ADR-0019][awbms-adr-0019], [step 4][awbms-step4], [step 8][awbms-step8], [OpenAPI][awbms-openapi], [AsyncAPI][awbms-asyncapi], [consumer fixture][awbms-astro-consumer], [ERD][awbms-erd], [authorization matrix][awbms-matrix], [algorithms][awbms-alg], [threat model][awbms-threat], [CBT and payment research][awbms-ss], [AWCMS delta research][awbms-delta], [Cargo.toml][awbms-cargo], [verification workflow][awbms-ci-verification].

Frontends and references: [AWCMS-Astro ADR-0014][astro-0014], [ADR-0038][astro-0038], [ADR-0057][astro-0057]; [AWCMS-Lynx backend integration][lynx-backend], [status][lynx-status], [ADR-0004][lynx-0004]; [AWCMS-One ADR-0024][one-0024]; [AWCMS ADR-0051][awcms-0051], [ADR-0146][awcms-0146]; [AWSES public guide][awses].

[awbms-readme]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/README.md
[awbms-docidx]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/README.md
[awbms-prd]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/product/AWBMS-PRD.md
[awbms-ur]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/product/AWBMS-USER-RESEARCH.md
[awbms-bp]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-MASTER-BLUEPRINT.md
[awbms-val]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md
[awbms-gates-json]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/gates.json
[awbms-gates-md]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-STAGE-1-GATES.md
[awbms-adr-0004]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0004-adopt-product-development-flow-v2.md
[awbms-adr-0008]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0008-close-od-03-05-06-resolve-assumptions-sign-off-stage-1.md
[awbms-adr-0009]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md
[awbms-adr-0012]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0012-keep-vg-01-pin-and-refresh-to-release-tag-before-vg-05.md
[awbms-adr-0013]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0013-pd-03-v1-slices-are-contract-only.md
[awbms-adr-0014]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0014-step-5-data-model-decisions.md
[awbms-adr-0015]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0015-step-6-authorization-decisions.md
[awbms-adr-0016]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0016-step-7-algorithm-decisions.md
[awbms-adr-0017]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0017-revisions-after-steps-5-to-7.md
[awbms-adr-0018]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0018-step-8-contract-decisions.md
[awbms-adr-0019]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0019-prd-revisions-after-step-8.md
[awbms-step4]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/product/AWBMS-STEP-4-CONSUMER-INTERFACE-VALIDATION.md
[awbms-step8]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/specs/AWBMS-CONTRACTS-STEP-8.md
[awbms-openapi]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/contracts/awbms/openapi/awbms-api.openapi.yaml
[awbms-asyncapi]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/contracts/awbms/asyncapi/awbms-events.asyncapi.yaml
[awbms-astro-consumer]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/contracts/legacy/awcms/frozen/static/astro-consumer.json
[awbms-erd]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/data/AWBMS-ERD-DATA-DICTIONARY.md
[awbms-matrix]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/security/AWBMS-AUTHORIZATION-MATRIX.md
[awbms-alg]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/specs/AWBMS-ALGORITHM-SPECIFICATION.md
[awbms-threat]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/security/AWBMS-THREAT-MODEL.md
[awbms-ss]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md
[awbms-delta]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/research/awcms-rust-backend-delta-2026-12-08.md
[awbms-cargo]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/Cargo.toml
[awbms-ci-verification]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/.github/workflows/verification.yml
[astro-0014]: https://github.com/ahliweb/awcms-astro/blob/a197165dc0b8bfe65092d5da2e48c67559859b1c/docs/adr/0014-rendering-campuran-dan-bff-portal.md
[astro-0038]: https://github.com/ahliweb/awcms-astro/blob/a197165dc0b8bfe65092d5da2e48c67559859b1c/docs/adr/0038-kebutuhan-backend-menjadi-modul-di-awcms.md
[astro-0057]: https://github.com/ahliweb/awcms-astro/blob/a197165dc0b8bfe65092d5da2e48c67559859b1c/docs/adr/0057-awcms-first-orders-ownership-and-contract-not-code-and-three-gates-separate-design-mock-and-release.md
[lynx-backend]: https://github.com/ahliweb/awcms-lynx/blob/c2932ecd1675ff5587e6f38ab251cf3e0d07a228/docs/backend-integration.md
[lynx-status]: https://github.com/ahliweb/awcms-lynx/blob/c2932ecd1675ff5587e6f38ab251cf3e0d07a228/docs/status.md
[lynx-0004]: https://github.com/ahliweb/awcms-lynx/blob/c2932ecd1675ff5587e6f38ab251cf3e0d07a228/docs/adr/0004-session-tokens-live-in-host-secure-storage.md
[one-0024]: https://github.com/ahliweb/awcms-one/blob/cf1bfad6e36bae406931b09ad9dd03720819c710/docs/adr/0024-awcms-one-is-template-only-derived-apps-own-their-backend.md
[awcms-0051]: https://github.com/ahliweb/awcms/blob/0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd/docs/adr/0051-admin-screens-consolidated-in-awcms.md
[awcms-0146]: https://github.com/ahliweb/awcms/blob/0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd/docs/adr/0146-persona-apps-prefer-lynx-in-consumer-repos-astro-keeps-admin-and-public-web.md
[awses]: https://github.com/ahliweb/cac/blob/622d3158a1cf179149f883d96d9b3c14032dbdc7/docs/programs/awses.md

## Changelog

- v0.2.2 (2026-12-10): record AWBMS ADR-0022 disposition (ahliweb/awbms#136): status, §D.3 and §E text, blocker register (`BLK-ADM-02`, `-04`…`-11`, `-15`…`-18` candidates; `-03`, `-14`, `-20` tracking only) and acceptance rows updated. Request 4 (`OQ-01`) is not answered by ADR-0022.
- v0.2.1 (2026-12-10): record owner decisions DEC-008…DEC-012; `BLK-ADM-10` description aligned (FD-04).
- v0.2.0 (2026-12-10), independent review fixes F2-01…F2-11: `BLK-ADM-18` evidence corrected (ahliweb/awbms#70 is data-intelligence research, not an AI item); `BLK-ADM-10` evidence reworded; group sets in §C.2 aligned with the catalogue; ADR-0013 reading narrowed in §E.3; Lynx CORS cite; §G states `Refs #2`.
- v0.2.0 (2026-12-10): owner decision recorded (`ADM-OPT-1`, DEC-006) and upstream issue chosen (DEC-007); reconciled with foundation v0.3.0 (`REF-nn`, `CON-nn`, `BLK-FND-01` mapped in §A.5, §C.2 and §F; AWSS pin `e1d05d4`); §B.3, §D, §F, §G and §H updated; `BLK-ADM-01` resolved, owners and unblock conditions of `BLK-ADM-02`…`-06`, `-11`, `-17` revised; mermaid sentences added. Evidence in §A to §C and §E unchanged. No test, build or benchmark was run; nothing is approved and no AWBMS admission is claimed.
- v0.1.0 (2026-12-09): first draft for issue #2, changeset `ADM-01`. Evidence baseline at the pins above; v1 scope and admission rule; mapping of every legacy foundation reference and every group A…U; three placement options with the eleven-criterion assessment and a recommendation (decision pending in ADR-0002); compatibility verdicts for AWCMS-Astro, AWCMS-Lynx, the AWCMS admin UI and AWCMS-One; blockers `BLK-ADM-01`…`BLK-ADM-20`; acceptance trace for issue #2; consequences for downstream issues. No test, build or benchmark was run; nothing is approved.
