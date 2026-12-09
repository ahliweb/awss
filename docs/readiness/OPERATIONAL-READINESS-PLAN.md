# AWSS operational readiness plan (AWBMS Rust platform and frontends)
Version: v0.2.2 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #11 | Lifecycle step(s): 1 (plans for 13–18)
Document Changeset: OPS-01
Evidence baseline: AWSS main e1d05d4; AWBMS 63c018a8b89f8a4cc883194cdf7d15bf2c1e2953 (pin; remote main later observed at 5da4f3fc5fe5c8d7f234add46a25538f135fb8d8 on 2026-12-10 and at 31457d01ec922442cafe1fe5ba07e9eb9fd20073 on 2026-12-10, see §2.3); AWCMS-Astro a197165dc0b8bfe65092d5da2e48c67559859b1c; AWCMS-Lynx c2932ecd1675ff5587e6f38ab251cf3e0d07a228; AWCMS 0fdd00ab6f04db11bdbcbb50ca8d0a2aecc2c9cd (ADR-0083, legacy reference only); SLSA v1.2 page fetched 2026-12-10; read 2026-12-10.

IDs introduced here: `VF-OPS-01…21` (verified facts), `OP-01…08`, `BK-01…09`, `BIA-01…06`, `WLD-01…06`, `DEP-01…06`, `OFF-01…07`, `RCV-01…09`, `PRV-01…07`, `OBS-01…14`, `E09-01…14`, `E15-01…15`, `NR-01…14`, `TCO-01…12`, `EXIT-01` (candidate), `BLK-OPS-01…16`. Existing namespaces are unchanged: capabilities `A01`…`U03`, `REF-nn`, `CON-nn`, `DEC-nnn`; AWBMS identifiers (`REQ-`, `PD-`, `OD-`, `AS-`, `VG-`, `MET-`) are cited, never redefined.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** Issue #11 asks AWSS to design the operational profile and the pilot release-readiness approach for the Smart School ecosystem, with traceable review evidence. This document is the lifecycle step 1 operational baseline and the plan for steps 13 to 18. It states what must be decided, rehearsed and measured, by whom, and in which gate, before any pilot release could be considered. It does not decide, execute or claim any of it.

**Scope.**
- A business impact analysis (BIA) candidate for six service classes: academic records, computer-based tests (CBT), payments, library, health records and the public website.
- Candidate recovery and capacity targets, held as hypotheses and reconciled with the accepted AWBMS assumptions.
- Online-first operation with offline resilience (no second writer, no offline payments), backup and restore with a restore-drill rehearsal plan, provider outage handling, observability requirements, release and recovery rehearsal, an exit plan candidate, deployment profiles, a split of Gate 9 evidence from Gate 15 evidence, a total cost of ownership (TCO) structure, and the planned-but-`NOT_RUN` verification list.

**Non-goals.**
- No product code, deployment, benchmark, restore, rehearsal or user test is performed or authorised by this document.
- No service level agreement (SLA) is offered. Every number here is a candidate or hypothesis.
- No change to any AWBMS, AWCMS or frontend architecture decision record (ADR). AWBMS owns its own platform decisions.
- No new environment, provider, vendor or backup product is selected. Choices that belong to the owner are listed as blockers in §15.

**Relationships.**

| Document | Relationship |
| --- | --- |
| [Master Blueprint](../MASTER-BLUEPRINT.md) | Upstream. Its "Sustainability and open decisions" section holds the aspirations reconciled in §4. Capability groups `T05` (infrastructure/edge) and `T06` (backup/restore) are the closest capabilities. |
| [ADR-0001 Rust backend](../ADR-0001-RUST-BACKEND.md) | Upstream. AWBMS is the sole system of record; no fallback backend; Gate 9 is not verification gate VG-09. |
| [Reference validation](../REFERENCE-VALIDATION.md) | Upstream. Conflicts `CON-01`, `CON-08`, `CON-10`, `CON-11`, `CON-14` and `CON-17` are addressed here as candidates; `REF-12` (SLSA) is used in §12. |
| [Engineering roadmap](../ENGINEERING-ROADMAP.md) | Upstream. Baseline-before-targets and 3–5 year TCO rules. |
| Issue #2 admission and frontend compatibility analysis | Sibling and dependency. Blocker IDs `BLK-ADM-01…20` from that analysis are cited by number. That analysis has since merged (pull requests #24 and #32); the cited IDs were re-checked on 2026-12-10 and each exists with the meaning used here (`BLK-OPS-16`). |
| AWBMS upstream admission issue (linked from #2) | Downstream consumer of the workload and deployment questions in `BLK-OPS-02` and `BLK-OPS-04`. Per [DEC-006](../DECISIONS.md), school domain modules are candidate internal AWBMS modules admitted after AWBMS v1 Gate 9. |
| Readiness maps for other domain groups (#8, #9, #10) | Siblings. Each group's service class below is a pointer, not a duplicate of their slice analysis. |

## 2. Evidence: what AWBMS says at the pin

### 2.1 Verified facts (checked 2026-12-10 at AWBMS 63c018a)

| ID | Fact | Source at 63c018a | Status |
| --- | --- | --- | --- |
| VF-OPS-01 | Gates `VG-05` (parity), `VG-09` (performance evidence) and `VG-12` (recovery and rollback) are `OPEN` with empty evidence. | `docs/architecture/gates.json` | VERIFIED |
| VF-OPS-02 | No AWBMS workload has been measured; every capacity figure in the PRD is an assumption (`[A]`). The only load datum is one historical AWCMS test, not AWBMS evidence. | PRD §8 | VERIFIED |
| VF-OPS-03 | S1: at most 10 tenants at launch (25 by end); 25 users per tenant (peak 50); 30 authenticated requests/s deployment-wide; 100 anonymous requests/s at origin (300 burst, 5 min); database 100 GB. S2: 100 tenants; 100 users (peak 200); 150 requests/s; 300 anonymous (900 burst); 500 GB. | PRD §8 | VERIFIED |
| VF-OPS-04 | Capacity service level objectives (SLOs) are claimed only after a distributed load test confirms them; "no capacity claim is made before then". | PRD §8; ADR-0008 `OD-06` | VERIFIED |
| VF-OPS-05 | Availability 99.9 percent per month per deployment; authenticated read p95 at most 500 ms; write p95 at most 900 ms; targets are not measurements until `VG-09` produces a baseline. | PRD §6; ADR-0008 | VERIFIED |
| VF-OPS-06 | PRD §7, §13; ADR-0009 | PRD §7, §13; ADR-0009 | VERIFIED |
| VF-OPS-07 | One shared multi-tenant deployment per environment; a dedicated deployment is an exception recorded in its own ADR, for regulated or critical-class tenants (health data is the example given) or contractual isolation. ADR-0008 words the environments as "staging and production". | PRD §2 `REQ-002`; ADR-0008 `OD-05` | VERIFIED |
| VF-OPS-08 | All tiers share one PostgreSQL primary with no high availability (HA) at stage S1; achievable RPO is that of the database. Search indexes are rebuilt, not restored. Object-store content is outside the database RPO. | PRD §7; ADR-0008 `AS-06` | VERIFIED |
| VF-OPS-09 | `REQ-075`: restore each tier within RTO and RPO, proven by a rehearsal on a production-like snapshot before each wave deploys. `AS-03` records that availability of such a snapshot was unconfirmed in the validation document; ADR-0008 marks `AS-03` confirmed for the read access used by `VG-01` only. | PRD §5; evidence specification §4.3 | VERIFIED |
| VF-OPS-10 | `REQ-031`: a release without a software bill of materials (SBOM) fails the release gate; a critical advisory is triaged within 24 h and remediated or risk-accepted within 72 h. | PRD §5 | VERIFIED |
| VF-OPS-11 | Blueprint §22 baseline: non-root minimal multi-stage image, runtime secrets, health/readiness split, graceful shutdown, resource limits, SBOM, image scanning, digest promotion, Coolify/Traefik, Cloudflare. Each wave needs seven rollback items (recovery point, deployable previous owner, five more). | Blueprint §22 | VERIFIED |
| VF-OPS-12 | Blueprint §16: outbound HTTP has timeouts, size limits, idempotent retry, redacted errors; provider calls run after commit via outbox and jobs. §24 Example 5 and `REQ-053`: object store down, change commits as pending, bounded repair job, no database lock held. | Blueprint §16 and §24 (Example 5); PRD §5 `REQ-053` | VERIFIED |
| VF-OPS-13 | Evidence specification §4.2–§4.7 gives record shapes for `VG-09`, `VG-12`, observability, incident response, retention and per-wave validation. `VG-12` needs backup evidence, a restore rehearsal and four rollback records. Thresholds are `<owner-set>`. | `docs/architecture/AWBMS-PRE-PRODUCTION-EVIDENCE.md` §4.2–§4.7 | VERIFIED |
| VF-OPS-14 | The owner operates Docker, Coolify, Traefik and Cloudflare across the portfolio (confirmed assumption `AS-02`). | ADR-0008 | VERIFIED |
| VF-OPS-15 | The CBT research note (non-binding; "CBT is not admitted into AWBMS v1 by this note") proposes a school-edge `OD-05` exception, 10,000 concurrent students, 2,000 sustained, 6,000 burst and 5,000 submit requests/s, a connectivity guard, and no real students or production payment provider in tests. | `docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md` | VERIFIED |
| VF-OPS-16 | There is no AWBMS application module, HTTP surface, migration, deployment or benchmark (see [ADR-0001](../ADR-0001-RUST-BACKEND.md), readiness section). | AWSS ADR-0001, re-read | VERIFIED (as stated there; not re-derived) |

### 2.2 Frontend and legacy facts

| ID | Fact | Source | Status |
| --- | --- | --- | --- |
| VF-OPS-17 | AWCMS-Astro is static HTML served by Bun behind a proxy. Its deploy guide covers Coolify deployment, a Rollback section (previous image tag) and a post-deployment command; HTML has a short shared-cache lifetime and each deploy purges the CDN (ADR-0054). The guide contains no "staging". | awcms-astro a197165: `docs/deploy-coolify.md`, ADR-0054 | VERIFIED |
| VF-OPS-18 | AWCMS-Astro ADR-0057 separates three gates (design readiness, mock-based build, integration and release readiness) and says a green mock-based build is not releasable. | awcms-astro a197165: ADR-0057 | VERIFIED |
| VF-OPS-19 | AWCMS-Lynx keeps session tokens in host secure storage (its ADR-0004) and builds the Android host as a Gradle project in continuous integration (CI) (its ADR-0006). A CI build is not device validation. | awcms-lynx c2932ec: ADR-0004, ADR-0006; [ADR-0001](../ADR-0001-RUST-BACKEND.md) | VERIFIED |
| VF-OPS-20 | AWCMS ADR-0083 (Accepted 2026-08-11) removes `staging` from the AWCMS template profile union, keeping `development`, `production` and `offline-lan`; its stated reason is that "a deployment profile that is never run is a claim, not a capability". It governs the AWCMS template only. | awcms 0fdd00a: ADR-0083 | VERIFIED; LEGACY REFERENCE ONLY |
| VF-OPS-21 | No frontend repository names AWBMS as its backend, and no frontend deployment ADR for an AWBMS-backed profile exists. | `BLK-ADM-12` (issue #2 analysis); VF-OPS-17 to VF-OPS-19 | CANDIDATE (absence; not pinned) |

### 2.3 Drift since the pin

Remote AWBMS `main` was observed on 2026-12-10 at `5da4f3fc5fe5c8d7f234add46a25538f135fb8d8` (committed 2026-12-09T20:59:26Z), 14 commits after the pin; a later read on 2026-12-10 found `main` at `31457d01ec922442cafe1fe5ba07e9eb9fd20073` (committed 2026-12-09T21:43:09Z), 18 commits after the pin (`gh api` compare, 2026-12-10). The commit comparison lists changes to ADRs (including new ADR-0020 and ADR-0021), a supply-chain document, a security re-review and the step 5–8 artefacts. Those files were NOT read as evidence for this document. Only `gates.json` was re-read at that commit: `VG-05`, `VG-09` and `VG-12` are still `OPEN`. Whether to refresh the pin before review is a decision for the AWSS maintainers (`BLK-OPS-03`).

## 3. Operating principles (candidates)

| ID | Principle | Source or reason | Status |
| --- | --- | --- | --- |
| OP-01 | AWBMS is the only authoritative store; a frontend or edge component never becomes a second writer. | [ADR-0001](../ADR-0001-RUST-BACKEND.md); `CON-01` | CANDIDATE |
| OP-02 | Online-first: authoritative operations need a live connection to AWBMS; degraded modes are read-only or clearly pending, never silently authoritative. | `CON-01`; VF-OPS-15 | CANDIDATE |
| OP-03 | No target is a promise: every number is a hypothesis until measured and accepted by the named owner. | Issue #11; VF-OPS-04 | CANDIDATE |
| OP-04 | An operational capability is claimed only with an executed record. A plan or a mock result is not evidence. | VF-OPS-13; VF-OPS-18; VF-OPS-20 | CANDIDATE |
| OP-05 | Rehearse on synthetic data only; never on real learners, guardians, staff, patients or real exam content. | Issue #11 NFR; VF-OPS-15 | CANDIDATE |
| OP-06 | Platform (AWBMS) and each consumer (Astro, Lynx, admin surface) are planned, released and rolled back separately, using each repository's own ADRs. | Issue #11 rebaseline | CANDIDATE |
| OP-07 | The accountable approver of a release is distinct from the operator. | PRD §9 cutover criteria | CANDIDATE |
| OP-08 | Provider calls run after commit through the outbox; no external call sits inside a database transaction. | VF-OPS-12 | CANDIDATE (from an accepted AWBMS rule) |

## 4. Business impact analysis candidate and target hypotheses

### 4.1 Method and limits

A BIA states, per service class, what the school loses when the service is unavailable or loses data, and when that loss is worst. The loss statements below are candidate analysis by the author for review; they have not been confirmed by any school process owner (`PENDING`, `BLK-OPS-01`). Recovery time objective (RTO) is the longest acceptable outage; recovery point objective (RPO) is the longest acceptable window of lost data. For every class the value is `(set by owner; not yet set)`. The reference columns show only what AWBMS has accepted for its own platform tiers and what the Blueprint listed as an aspiration, so the gap is visible.

### 4.2 BIA candidates

| ID | Service class (capability pointers) | Impact if unavailable (candidate) | Impact if data lost (candidate) | Time sensitivity (candidate) | Data class |
| --- | --- | --- | --- | --- | --- |
| BIA-01 | Academic records: grades, attendance, report cards (`A03`, `B02`, `B03`, `B05`, `F03`) | Teachers cannot record; guardians cannot view; a paper fallback is possible for short outages | Lost or altered grades harm learners; finalized grades must stay correctable only by audited correction | Report-card and admission periods | Personal; child data |
| BIA-02 | CBT (`B06`) | A scheduled exam cannot proceed; a mid-exam outage affects hundreds to thousands of learners at once | Lost acknowledged answers invalidate fairness; duplicate finalization is a correctness failure | Exam windows fixed in advance | Personal; child data; exam content confidential |
| BIA-03 | Payments: billing, gateway checkout, settlement, refunds (`E01`–`E04`) | Payment cannot start; guardians retry; duplicate payment risk rises | A payment attempt, a confirmed payment and a settlement must not be confused or lost; reconciliation breaks | Billing deadlines, enrolment periods | Personal; financial |
| BIA-04 | Library (`I01`–`I04`) | Loans and returns pause; low harm, manual fallback easy | Loss of the active-loan state breaks the one-active-loan-per-copy invariant | Start of term | Personal (reading privacy) |
| BIA-05 | Health records: screening, UKS visits, clinic (`J01`–`J05`) | Staff cannot read allergy or referral information when needed | Loss or exposure of health data is serious and may be irreversible | Continuous; incident-driven | Special-category: health of a child |
| BIA-06 | Public website (`S01` and related) | Public information unavailable; reputational harm; admission information hidden | Content is republished from the system of record; loss is low if content is recoverable | Admission season | Public |

### 4.3 Recovery objective hypotheses against AWBMS references

| ID | RTO hypothesis | RPO hypothesis | Nearest AWBMS reference (accepted for AWBMS tiers, not for school classes) | Recovery constraint to settle |
| --- | --- | --- | --- | --- |
| BIA-01 | (set by owner; not yet set) | (set by owner; not yet set) | T1: 60 min / 5 min | Must not be tighter than the platform can recover; one shared database (VF-OPS-08) |
| BIA-02 | (set by owner; not yet set) | (set by owner; not yet set) | none; T1 is the closest in consequence | Exam-window rules: what happens to an interrupted attempt is a process decision |
| BIA-03 | (set by owner; not yet set) | (set by owner; not yet set) | T1 or tighter in consequence; no AWBMS payment capability exists | Reconciliation with the provider after recovery; mandate and provider contract (`BLK-ADM-17`) |
| BIA-04 | (set by owner; not yet set) | (set by owner; not yet set) | T3: 240 min / 15 min | Likely looser; owner to confirm |
| BIA-05 | (set by owner; not yet set) | (set by owner; not yet set) | none; dedicated deployment may be required (VF-OPS-07) | Legal basis, retention, erasure after restore (`BLK-OPS-15`) |
| BIA-06 | (set by owner; not yet set) | (set by owner; not yet set) | T2: 120 min / 5 min; edge cache keeps serving [A] | Static content is rebuildable; origin outage is absorbed only if cache is warm |

The relative ordering suggested by consequence is health, payments, academic records and CBT (in an exam window) as the tightest group, library and website as the loosest. This is analysis for the owner, not a decision.

### 4.4 Capacity and workload hypotheses

All values are hypotheses. The CBT figures come from a non-binding research note and are quoted, not adopted.

| ID | Workload | Source of the figure | Hypothesis | Status |
| --- | --- | --- | --- | --- |
| WLD-01 | CBT concurrent authenticated sessions | Blueprint aspiration; CBT research note | 10,000 simultaneous students across grades 1–12, modelled in the note as one origin or as distributed school origins | CANDIDATE aspiration; not accepted by AWBMS |
| WLD-02 | CBT request rates | CBT research note | 2,000 requests/s sustained for 120 min; 6,000 burst for 60 s at start or reconnect; 5,000 burst for 60 s at submit | CANDIDATE; research note; no benchmark |
| WLD-03 | Academic records peak (report-card day) | none | (set by owner; not yet set) | PENDING |
| WLD-04 | Payment bursts around billing deadlines | none | (set by owner; not yet set) | PENDING |
| WLD-05 | Library (Blueprint aspiration 100k titles, 300k copies) | Blueprint | latency and throughput need a test profile and hardware; (set by owner; not yet set) | CANDIDATE aspiration |
| WLD-06 | Public website readers | none; AWBMS assumes edge-cached traffic | Origin rate after cache: (set by owner; not yet set) | PENDING |

### 4.5 Gap between Smart School aspirations and AWBMS accepted assumptions

This table compares two sets of assumptions; neither is a measurement. The AWBMS figures are PRD §8 assumptions accepted as `PD-05`, and describe back-office editors and administrators, not learners. The 200 and 50 times ratios assume all 10,000 learners sit in one tenant, that is, one school (DEC-008 makes each school a tenant); AWBMS has not yet answered (`BLK-ADM-10`); the CBT note also models distributed school origins.

| Dimension | Smart School aspiration (Blueprint, CBT note) | AWBMS accepted assumption (pin 63c018a) | Gap and consequence |
| --- | --- | --- | --- |
| Concurrent authenticated users | 10,000 learners at once | 25 per tenant (peak 50) at S1; 100 per tenant (peak 200) at S2; at most 10 then 100 tenants | About 200 times the S1 peak of one tenant, and about 50 times the S2 peak. Not a tuning gap; a different workload class (VF-OPS-15 proposes a school-edge exception). |
| Authenticated requests per second | 2,000 sustained; 6,000 burst; 5,000 submit | 30 per second (S1); 150 per second (S2), deployment-wide | About 67 times (S1) and 13 times (S2) for the sustained rate. The rate is a CBT peak, not an average. |
| Recovery point | Hourly backup, RPO 1 hour | T1 and T2 RPO 5 min (T2 analytics 60 min); T3 15 min | The aspiration is looser than the AWBMS platform RPO. A candidate rule: a school class should not require less data loss than the single database can deliver, and any value looser than the AWBMS tier needs an owner-recorded exception. |
| Recovery time | RTO 4 hours | T1 60 min; T2 120 min; T3 240 min | The aspiration equals only the loosest AWBMS tier (T3). |
| Deployment | School-edge origin plus public path considered | One shared deployment per environment; dedicated deployment only through an ADR | A school-edge origin is an `OD-05` exception that no AWBMS ADR has accepted (`BLK-ADM-11`). |
| Availability | Not stated | 99.9 percent monthly; disaster excluded | Exam windows need a window-specific availability statement; owner to define. |
| Evidence | Aspirational | `VG-09` OPEN; no workload measured | No capacity claim is possible (VF-OPS-04). |

**Reconciliation rule (candidate).** Aspirational targets become tests, not promises: they enter a workload definition (`WLD-nn`), a test (`E09-nn` for the plan, `E15-nn` for the result) and an owner decision. Until the owner records a decision, the only accepted numbers are the AWBMS ones, and they apply to AWBMS tiers only.

## 5. Deployment profiles

AWBMS and each frontend are planned separately from their own ADRs. AWCMS ADR-0083 is not used as an AWBMS or AWSS policy. This plan introduces no environment of its own.

| ID | Profile | What the sources say | Status in this plan |
| --- | --- | --- | --- |
| DEP-01 | AWBMS production | One shared multi-tenant deployment per environment (`OD-05`, `REQ-002`). Orchestration and edge named in Blueprint §22. No deployment exists (VF-OPS-16). | CANDIDATE target; not deployed |
| DEP-02 | AWBMS "staging" | ADR-0008 `OD-05` words the shared deployment as "per environment (staging and production)"; `REQ-081` has a wave "deployed in staging" rehearse rollback; PRD §6 uses "Staging" for capacity stages S1 then S2. No AWBMS source defines, sizes or deploys a staging or pre-production environment. | NOT DEFINED by AWSS; whether a school pilot needs a pre-production environment is `BLK-OPS-04` |
| DEP-03 | AWBMS dedicated deployment | Allowed only by a recorded ADR for regulated or critical tenants or contractual isolation (health data is the AWBMS example). | OPTION; not decided (`BLK-OPS-04`, `BLK-ADM-11`) |
| DEP-04 | AWCMS-Astro | Bun behind a proxy, Coolify deploy guide, rollback by previous image tag, CDN purge on deploy. Today bound to the AWCMS backend (`BLK-ADM-12`). | Consumer profile to be restated by an AWBMS-specific frontend ADR |
| DEP-05 | AWCMS-Lynx (student, guardian, teacher) | Host secure-storage session tokens; Android CI build only; no device distribution or device validation record; native session model undecided (`BLK-ADM-08`). | Consumer profile to be restated; device channel undecided |
| DEP-06 | School edge or offline LAN | The AWCMS template has an `offline-lan` profile (legacy). AWBMS has not accepted any school-edge or offline authority. | NOT ACCEPTED; needs a reviewed ADR (`BLK-OPS-06`) |

**No fictitious staging.** The only environments this plan names are those that a source names. AWBMS sources use "staging" for an environment named but not defined (`OD-05`), for migration-wave rehearsal (`REQ-081`) and for capacity stages (PRD §6). AWSS does not define or create one. Where Gate 15 evidence requires an isolated pre-production environment (the CBT research note says "isolated staging/pre-production" for full-scale tests), that need is stated as a prerequisite and a blocker, and the choice belongs to the owner and AWBMS maintainers.

## 6. Online-first operation and offline resilience

### 6.1 Connectivity states

```mermaid
stateDiagram-v2
    [*] --> Online
    Online --> ProviderDegraded: provider probe fails
    Online --> Reconnecting: network lost
    Reconnecting --> Online: API reachable and session valid
    Reconnecting --> LocalOnly: timeout exceeded
    LocalOnly --> Reconnecting: network back
    ProviderDegraded --> Online: probe recovers
    Online --> ApiDisconnected: AWBMS unreachable
    ApiDisconnected --> Reconnecting: retry
```

The diagram shows the connectivity states a persona screen should distinguish, taken from the CBT research note: online, provider-degraded, reconnecting, API-disconnected and local-only. Browser or device link flags are hints only; the backend decides which actions are allowed. State names are from the CBT research note; the transitions are a CANDIDATE by the author. In the note "local-only" refers to a school-edge origin, which this plan does not assume (`OFF-07`); here it means that the client holds unsent input only (`OFF-01`).

### 6.2 Offline behaviour rules (candidates)

| ID | Rule | Reason | Status |
| --- | --- | --- | --- |
| OFF-01 | No second writer. A client or edge component may hold a user's unsent input but never an authoritative record; only the AWBMS acknowledgement after commit makes a write true. | [ADR-0001](../ADR-0001-RUST-BACKEND.md); `CON-01` | CANDIDATE |
| OFF-02 | No offline payment. While the payment provider path or AWBMS is unreachable, or its state is unknown or stale, no new checkout, virtual account, QR code, top-up, refund or disbursement is offered or queued. | VF-OPS-15; `CON-10` | CANDIDATE |
| OFF-03 | A request refused while offline is never submitted automatically after reconnect; the user repeats it explicitly. | VF-OPS-15 | CANDIDATE |
| OFF-04 | Unknown or stale connectivity fails closed for payments and any action with an external side effect. | VF-OPS-15 | CANDIDATE |
| OFF-05 | Read-only display of previously fetched data is allowed only when it is marked as stale with its last-checked time and contains no data the user may no longer see. | Revocation and session rules of AWBMS; consumer ADR needed | CANDIDATE; needs consumer ADR |
| OFF-06 | A CBT client may buffer an answer for retry. Its truth is the server acknowledgement; late, reordered or replayed answers are rejected deterministically by the server. | VF-OPS-15 backend requirements | CANDIDATE; design at step 7 |
| OFF-07 | Offline authority of any kind (school edge, local server, sync of authoritative writes) exists only through a reviewed ADR after an AWBMS decision. This plan neither assumes nor designs it. | Issue #11 rebaseline; `BLK-ADM-11` | DEFERRED until an ADR |

### 6.3 What each screen must show (candidate acceptance for step 4)

- A visible, text-based connectivity state with last-checked time on every persona (Astro and Lynx), accessible to screen readers.
- A specific reason and a manual retry for any refused finance action.
- A statement that a stored copy is stale when shown offline.

Wording shown to school users is written in Indonesian when the screens are designed; for example "Koneksi terputus, data terakhir diperbarui pukul 09.10" (English gloss: "Connection lost, data last updated at 09:10").

## 7. Backup and restore, and the restore drill rehearsal plan

### 7.1 Requirements for the backup design (from AWBMS evidence shape, candidates for AWSS)

| ID | Requirement to be satisfied by the design (not designed here) | Source |
| --- | --- | --- |
| BK-01 | The backup schedule is derived from each class's RPO, not chosen independently. An hourly snapshot schedule alone cannot meet a 5 minute RPO. | VF-OPS-13; §4.5 |
| BK-02 | Backups are kept in a failure domain separate from the primary database and its host. | PRD §7 note; evidence specification §4.3 |
| BK-03 | Encryption and key custody are stated, including recovery when the key custodian is unavailable. | Evidence specification §4.3 |
| BK-04 | A missed or failed backup is detected by monitoring (`OBS-09`). | Evidence specification §4.3 |
| BK-05 | After a restore, erased data is not silently reintroduced: the erasure ledger is re-applied or the gap is recorded as a known limit with an owner. | Evidence specification §4.6 |
| BK-06 | Object-store content has its own durability and restore path, outside the database RPO; media metadata and objects are reconciled after recovery. | PRD §7; `REQ-053` |
| BK-07 | Derived data such as search indexes is rebuilt and the rebuild is timed. | PRD §7 |
| BK-08 | Backups contain personal and child data; they are retained, access-controlled and deleted under the same retention rules (`BLK-OPS-15`). | `PD-11` pending legal review |
| BK-09 | Whether point-in-time recovery is needed to reach a 5 minute RPO, and which mechanism provides it, is an AWBMS platform decision (`BLK-OPS-05`). | PRD §7 |

### 7.2 Restore drill rehearsal plan (all `NOT_RUN`)

A drill is a rehearsal on synthetic data in an environment that matches production closely enough to be meaningful (`BLK-OPS-04`, `BLK-OPS-05`). None of these has been executed. Pass criteria are stated in terms of the owner-set objectives of §4.3; no numeric threshold is invented here.

| ID | Drill | Precondition | Pass criterion | Evidence artefact | Gate | Owner role | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RCV-01 | Full database restore from backup to a clean host | AWBMS app and migrations exist; backup mechanism chosen | Measured restore time within the class RTO; data-loss window within RPO; integrity checks pass | Restore record per the evidence specification | 15 | Platform operator | NOT_RUN |
| RCV-02 | Point-in-time restore to a chosen timestamp | Mechanism per `BK-09` | Recovered state matches the chosen point; measured against RPO | Restore record | 15 | Platform operator | NOT_RUN |
| RCV-03 | Role, grant and row-level-security assertions after restore | `RCV-01` | Roles and grants recreated; cross-tenant read and write attempts are denied | Assertion log | 15 | Security reviewer | NOT_RUN |
| RCV-04 | Erasure re-application after restore | Erasure ledger exists | Erased synthetic subject is not present after restore, or the limit is recorded | Reconciliation query result | 15 | Privacy reviewer | NOT_RUN |
| RCV-05 | Object-store recovery and media reconciliation | Object-store adapter exists | Missing objects detected; pending state shown; repair job completes | Reconciliation result | 15 | Platform operator | NOT_RUN |
| RCV-06 | Backup key unavailable drill (tabletop) | Key custody defined | Documented recovery path or a recorded unrecoverable-data limit | Tabletop record | 15 | Security reviewer | NOT_RUN |
| RCV-07 | Routing and worker rollback with reconciliation | A deployed previous owner exists (Blueprint §22) | Traffic returns; no job consumed by two owners; no lost or duplicated write | Four rollback records | 15 | Platform operator; approver distinct | NOT_RUN |
| RCV-08 | Consumer rollback (Astro by previous image tag; Lynx by previous host build) | Consumer deployed against a real backend | Previous version serves; contract still compatible | Rollback record per consumer | 15 | Consumer maintainer | NOT_RUN |
| RCV-09 | CBT interruption recovery (service restart during a synthetic exam) | CBT slice exists | Zero lost acknowledged answers; zero duplicate finalization | Reconciliation query result | 15 | CBT process owner and operator | NOT_RUN |

Cadence after first release (how often to rehearse) is `(set by owner; not yet set)`. The rule that rehearsal precedes each wave is AWBMS `REQ-075`.

## 8. Provider outage handling

Providers are external dependencies that can fail independently of AWBMS. The common rule is OP-08: calls run after commit, bounded by timeouts and idempotent retry, with the business state kept truthful (pending or failed, never invented).

| ID | Provider or dependency | Failure effect (candidate) | Design stance (candidate) | Test (all NOT_RUN) |
| --- | --- | --- | --- | --- |
| PRV-01 | Object store (media, exam assets) | New media uploads cannot complete | Commit registration as pending; bounded repair job; no lock held (VF-OPS-12) | Fault injection on the adapter |
| PRV-02 | Email provider | Notifications delayed | Outbox retries; hand-off lag measured; user told "pending" | Provider-down test; dead-letter replay audited |
| PRV-03 | Payment gateway (DOKU is a candidate only, `REF-20`) | No new checkout; unknown payment state after timeouts | Fail closed for new actions (OFF-02); inquiry and reconciliation after recovery; attempt, confirmation and settlement stay distinct | Sandbox only; never production gateway or real students |
| PRV-04 | CDN and edge (public website, `S01`) | Origin takes full public load or site unreachable | Cache-served pages tolerated for the cache lifetime; purge-on-deploy cost understood | Cache-bypass load test |
| PRV-05 | Hosting platform or host (compute, database, backup target) | Full outage of AWBMS | Restore per §7; no automatic fallback backend (ADR-0001) | `RCV-01`, `RCV-07` |
| PRV-06 | School wide-area network or internet link | Learners and staff cannot reach the service | Show the connectivity state (§6); no offline authority; CBT policy is a process decision | Loss-of-link scenario in the CBT load test |
| PRV-07 | External health or identity integration (for example a clinic interchange, single sign-on) | Integration unavailable | Integration is deferred with the capability (`J04`); no automatic substitute | N/A until the capability is admitted |

Provider-specific retry limits, circuit-breaker settings and timeouts are `(set by owner; not yet set)` and are decided at step 7 and 8. Incident roles and escalation (needed by the AWBMS evidence specification §4.5) are `BLK-OPS-14`.

## 9. Observability requirements (designed at step 8)

Observability is designed at step 8 with the contracts; this section only states what must be instrumentable so the design is not forced to retrofit. AWBMS already specifies the telemetry model (tracing and OTLP; evidence specification §4.4); AWSS adds school-class needs.

| ID | What must be observable | Why | Class | Status |
| --- | --- | --- | --- | --- |
| OBS-01 | Synthetic user journeys per class (login, read, write, exam start, payment inquiry), not only a health endpoint | "A wave is never accepted on an HTTP 200 from the health endpoint alone" (PRD §9) | all | CANDIDATE |
| OBS-02 | Error rate by class, route and tenant; latency percentiles p50, p95, p99 | SLO evidence; VF-OPS-05 | all | CANDIDATE |
| OBS-03 | Per-tenant isolation in metrics, logs and backups; no personal data, answers or question content in logs | Privacy; VF-OPS-15 | all | CANDIDATE |
| OBS-04 | One correlation identifier across request, outbox row, job and event | Evidence specification §4.4 | all | CANDIDATE |
| OBS-05 | Outbox and job lag, retries, dead-letter depth | Async tier targets | BIA-03, others | CANDIDATE |
| OBS-06 | Database connections in use, pool wait, lock wait, replication or archive lag | Saturation of the single primary | all | CANDIDATE |
| OBS-07 | CBT: answer acknowledgement latency, rejected late or replayed answers, dropped load-generator iterations, active sessions | Fairness and capacity | BIA-02 | CANDIDATE |
| OBS-08 | Payments: counts of attempts, confirmed payments and settlements; webhook signature failures; unreconciled items | Prevent attempt confused with settlement | BIA-03 | CANDIDATE |
| OBS-09 | Backup age, last successful restore test age, missed-backup alert | `BK-04` | all | CANDIDATE |
| OBS-10 | Provider probe state per provider and the connectivity state shown to users | §6, §8 | all | CANDIDATE |
| OBS-11 | Edge cache hit ratio and origin request rate | PRD §6 rule on cache ratio | BIA-06 | CANDIDATE |
| OBS-12 | Frontend: client error rate, release identifier, device and browser class (without personal identifiers) | Consumer validation | Astro, Lynx | CANDIDATE |
| OBS-13 | Access to restricted data (health, sealed notes): audited reads, separate from operational logs | Audit versus operational logs (evidence specification §4.4) | BIA-05 | CANDIDATE |
| OBS-14 | Alerts as code, each linked to a runbook and exercised by a synthetic signal; thresholds `(set by owner; not yet set)` | Evidence specification §4.4 | all | CANDIDATE |

## 10. Release and recovery rehearsal and exit

### 10.1 Rehearsal sequence for steps 13 to 18 (plan)

```mermaid
flowchart LR
  G9["Gate 9 design and plans approved"] --> B["Build and CI"]
  B --> R["Rehearsals on synthetic data"]
  R --> U["Real UAT and device validation"]
  U --> G15["Gate 15 release readiness"]
  G15 --> D["Deploy"]
  D --> V["Production validation"]
  V --> M["Monitoring and review"]
  M --> X["Exit rehearsal and decommission planning"]
```

The diagram shows the order in which evidence accumulates; this document covers only the plans, and no step after Gate 9 is executed or authorised by it.

| Lifecycle step | Operational evidence planned | Status |
| --- | --- | --- |
| 13–14 Staging and UAT where applicable | Rehearsals of §7.2 and load tests of §11; UAT by real school users; applicability depends on `BLK-OPS-04` | NOT_RUN |
| 15 Release readiness | `E15-01…15` of §12 | NOT_RUN |
| 16 Deploy | Digest-promoted artefact with provenance and SBOM; recovery point taken first | NOT_RUN |
| 17 Production validation | Per-wave acceptance record (evidence specification §4.7), including cross-tenant malicious tests with synthetic tenants | NOT_RUN |
| 18 Monitoring and review | Observation window and review; length `(set by owner; not yet set)` | NOT_RUN |

### 10.2 Exit plan candidate: EXIT-01

Owner answer ([DEC-010](../DECISIONS.md), 2026-12-10): classify per service class. Payments, health and academic records are important or critical, so `EXIT-01` is required before their first release; other services (public website, library) are normal. The original question was whether any AWSS product, or any service class of §4.2, is to be classified critical or important under the internal cross-portfolio standard; the options were (a) whole ecosystem, (b) per service class, (c) defer, and the owner chose (b). The AWBMS "critical-class tenant" wording in `OD-05` is a different classification. The `EXIT-01` content below stays a CANDIDATE until written and reviewed.

| Element | Candidate content | Status |
| --- | --- | --- |
| Exit scenarios | (a) A school or foundation leaves; (b) a provider (payment, edge, hosting) is replaced; (c) AWBMS or the school modules are withdrawn or not admitted; (d) a consumer (Astro, Lynx) is replaced | CANDIDATE |
| Data portability | Tenant data export in open, documented formats with schema documentation; includes audit records that law requires to be kept | CANDIDATE; formats `(set by owner; not yet set)` |
| Access and keys | Handover or destruction of credentials, signing keys and backup keys, with an audit record | CANDIDATE |
| Retention and legal hold | Records under legal hold or statutory retention survive exit with a named custodian | PENDING (legal) |
| Decommission | Deletion of tenant data and backups on the retention schedule, with proof of deletion | PENDING (legal) |
| Rehearsal | One synthetic-tenant export and offboarding rehearsal before Gate 15; result recorded | NOT_RUN |
| Interaction | Exit must not require a fallback backend; if AWBMS becomes unavailable, escalate to the owner (ADR-0001) | CANDIDATE |

## 11. Planned verification, all `NOT_RUN`

Nothing in this table was executed. Each item is a plan that the owning role must carry out and record before the gate that needs it.

| ID | Verification | Why it cannot run now | Gate | Evidence record | Status |
| --- | --- | --- | --- | --- | --- |
| NR-01 | Rust toolchain: pinned toolchain build, tests and lints of AWBMS | No application module exists (VF-OPS-16) | 15 | CI record at the release commit | NOT_RUN |
| NR-02 | PostgreSQL restore (RCV-01, RCV-02) | No database or backup mechanism | 15 | Restore record | NOT_RUN |
| NR-03 | Artefact provenance: verifiable build provenance for each release artefact, level chosen per risk (`REF-12`, SLSA v1.2) | No pipeline; level undecided (`BLK-OPS-13`) | 15 | Provenance and its verification | NOT_RUN |
| NR-04 | SBOM generated and attached to each release (`REQ-031`) | No release artefact | 15 | SBOM file per release | NOT_RUN |
| NR-05 | Load tests: constant-arrival-rate tests at the workloads of §4.4, repeated, with dropped iterations reported and database state checked after each run (CBT note method) | No system; no environment; no hardware profile | 9 (plan) and 15 (result) | `VG-09` run bundle | NOT_RUN |
| NR-06 | Negative tests: cross-tenant, abuse and retry storms, provider outage injection, process restart during load, simultaneous backup | No system | 15 | Test records | NOT_RUN |
| NR-07 | Consumer validation: each consumer against the generated mock and then against a real AWBMS | No contract accepted; no AWBMS-backed consumer (`BLK-ADM-07`, `BLK-ADM-12`, `BLK-ADM-14`) | 15 | Contract-test results per consumer | NOT_RUN |
| NR-08 | Device validation: Lynx on physical devices and supported hosts; Astro in supported browsers | No device record; CI build is not validation (VF-OPS-19) | 15 | Device matrix with results | NOT_RUN |
| NR-09 | Real UAT with school users | Needs real people and a built system | 15 | Signed UAT record | NOT_RUN |
| NR-10 | Restore drills `RCV-01…06` | See `NR-02` | 15 | Restore records | NOT_RUN |
| NR-11 | Rollback rehearsals `RCV-07…08` | No deployed owner to roll back to | 15 | Rollback records | NOT_RUN |
| NR-12 | Incident-response tabletop or technical exercise | Roles and runbooks absent (`BLK-OPS-14`) | 15 | Exercise record | NOT_RUN |
| NR-13 | Accessibility checks for each persona screen | No validated prototype (`UXT` NOT_RUN under DEC-003) | 15 | Accessibility results | NOT_RUN |
| NR-14 | Exit rehearsal (`EXIT-01`) | No tenant or system | 15 | Export and offboarding record | NOT_RUN |

### 11.1 Recheck of AWBMS `VG-05`, `VG-09` and `VG-12`

| Gate | Title (gates.json) | Status at pin 63c018a | Status at 5da4f3f (only gates.json read) | What the AWBMS evidence specification requires | What AWSS adds | Recheck trigger |
| --- | --- | --- | --- | --- | --- | --- |
| VG-05 | Correctness/security parity | OPEN, no evidence | OPEN | Parity corpus of the 13 consumed paths (migration context) | School APIs are outside the frozen 13+2 paths; no parity claim extends to them (`CON-17`) | Before Gate 9 of any school slice and before Gate 15 |
| VG-09 | Establish performance evidence | OPEN, no evidence | OPEN | Environment manifest, synthetic dataset, workload, measurements, plans, comparison | School workloads `WLD-01…06` are additional; CBT exceeds PRD S2 (§4.5) | Same |
| VG-12 | Prove recovery/rollback | OPEN, no evidence | OPEN | Recovery objectives per capability (a capability without a row cannot pass), backup evidence, restore rehearsal, four rollback rehearsals | School classes need their own rows (§4.3); `RCV-01…09` | Same |

These gates are AWBMS migration and platform gates. A pass of any of them proves nothing about the school slice (by the same reasoning as ADR-0001, which says the existing gate passes "do not prove product behavior"), and AWSS does not mark them.

## 12. Gate 9 evidence and Gate 15 evidence, kept apart

Gate 9 (cross-specification review and Definition of Ready, AWBMS ADR-0004) approves design, plans and acceptance criteria. Gate 15 (release readiness) requires executed evidence. Gate 9 is not verification gate `VG-09`. Platform Gate 9 and school-slice Gate 9 are both required before product code (ADR-0001). Per DEC-003 (recorded in issue #1 as its "OD-02"), Gate 9 reviews currently record "not passed" with blockers.

| Topic | Gate 9 evidence (design and plan; documents only) | Gate 15 evidence (executed; records) |
| --- | --- | --- |
| BIA and objectives | `E09-01` BIA-01…06 reviewed by school process owners; `E09-02` RTO and RPO per class recorded by the owner | `E15-01` objectives re-confirmed against measured recovery |
| Capacity | `E09-03` workload definitions `WLD-01…06` accepted; load-test plan, environment manifest template and dataset specification reviewed | `E15-02` executed `VG-09` run bundle at the accepted workloads |
| Recovery | `E09-04` backup design and rehearsal procedures reviewed | `E15-03` restore records and `E15-04` four rollback records with measured times |
| Observability | `E09-05` instrumentation design (step 8), alert list and runbook map | `E15-05` series-presence, redaction and correlation tests passed; alerts exercised; required-monitoring-present check |
| Supply chain | `E09-06` provenance level and SBOM tool chosen | `E15-06` SBOM and verified provenance of the release artefact |
| Security | `E09-07` threat model and privacy analysis reviewed (steps 3, `BLK-ADM-16`) | `E15-07` negative and cross-tenant tests executed |
| Consumers and devices | `E09-08` consumer ADRs and device matrix defined | `E15-08` consumer contract tests against a real backend; device validation results |
| UAT | `E09-09` UAT scripts and acceptance criteria agreed with process owners | `E15-09` real UAT signed by the process owners, where applicable |
| Incident response | `E09-10` roles, severity scale, runbook list | `E15-10` exercise record |
| Exit | `E09-11` `EXIT-01` reviewed | `E15-11` exit rehearsal record |
| Cost | `E09-12` TCO structure (§13) inputs agreed | `E15-12` TCO inputs filled and owner-accepted |
| Parity and tests | `E09-14` dependency slices' Gate 9 and parity plan | `E15-15` `VG-05` parity evidence for the consumed paths where applicable, and the CI record at the release commit (`NR-01`) |
| Deployment profile | `E09-13` profiles and ADRs approved (§5) | `E15-13` environment inventory matches the approved profile; `E15-14` accountable approver distinct from operator signs |

Rule: a document counted at Gate 9 never satisfies a Gate 15 row. A plan, a mock-based test or a CI build is not an executed record.

## 13. Total cost of ownership: structure only

A three to five year view is required by the [Master Blueprint](../MASTER-BLUEPRINT.md). No figure exists. Every value is `(unknown; set by owner)`. Cost types must be named when numbers arrive (for example list-price equivalent versus invoiced).

| ID | Cost line | Y1–Y5 | Driver to be defined |
| --- | --- | --- | --- |
| TCO-01 | Compute and hosting (production) | unknown | Tenants, workload class, dedicated-deployment exceptions |
| TCO-02 | Database and storage, including growth | unknown | Data volumes, retention |
| TCO-03 | Backup storage and restore drills | unknown | RPO per class, drill cadence |
| TCO-04 | Pre-production or test environment (if the owner decides to have one) | unknown | `BLK-OPS-04` |
| TCO-05 | Load-test infrastructure and school-site devices for CBT | unknown | `WLD-01`; client device fleet |
| TCO-06 | Edge, CDN and network | unknown | Traffic, school link quality |
| TCO-07 | Provider fees (payment, email, others) | unknown | Provider contracts (not in this repository) |
| TCO-08 | Observability and alerting | unknown | Retention of telemetry |
| TCO-09 | Operator labour, on-call and support helpdesk | unknown | Incident roles, service hours |
| TCO-10 | Training for teachers and operators, accessibility work | unknown | Number of schools and staff |
| TCO-11 | Security testing, audits and legal review | unknown | Sensitivity of data classes |
| TCO-12 | Exit and decommission | unknown | `EXIT-01` |

## 14. Cross-cutting concerns for operations

| Concern | Candidate control | Where |
| --- | --- | --- |
| Children's data | Synthetic data only in rehearsals; backups and logs follow child-data retention; no data of real learners in telemetry | §7, §9, OP-05 |
| Money | Attempt, confirmation and settlement stay distinct; fail closed offline; reconciliation after any outage; no custody without a mandate | §6, §8, `BLK-ADM-17` |
| Health | Dedicated-deployment option; audited read access; erasure after restore handled explicitly | §4.3, `OBS-13`, `DEP-03` |
| Tenant model | Each school is a tenant (DEC-008); backup granularity and per-tenant restore follow, AWBMS answer pending (`BLK-ADM-10`) | §7 |
| Supply chain | SBOM at every release; provenance level chosen per risk | §11 |
| Accessibility | Connectivity states and error messages are text, announced to assistive technology | §6.3 |

## 15. Blocker register

| ID | Description | Evidence | Owner (role) | What unblocks it | Affected issues |
| --- | --- | --- | --- | --- | --- |
| BLK-OPS-01 | No process-owner BIA review and no RTO and RPO decision for any school service class | §4; no owner record | School process owners; repository owner | Reviewed `BIA-01…06` and recorded objectives per class | #3–#10, #11 |
| BLK-OPS-02 | School workload (10,000 CBT sessions) exceeds AWBMS S1 and S2 assumptions by one to two orders of magnitude; no accepted workload profile or school-edge ADR | §4.5; VF-OPS-03, VF-OPS-15; `BLK-ADM-11` | Repository owner; AWBMS maintainers | Accepted workload profile and a deployment ADR or a decision to keep CBT out of scope | #11, #19, #21 |
| BLK-OPS-03 | AWBMS has no application, deployment or benchmark; `VG-05/09/12` OPEN at the pin and at 5da4f3f; the pin is 18 commits behind remote main (`31457d0`, read 2026-12-10; 14 commits behind at `5da4f3f`) | §2.3; `BLK-ADM-03`, `BLK-ADM-20` | AWBMS maintainers; AWSS maintainers for the pin | AWBMS Gate 9 and implemented platform; decision to refresh the pin | #6, #7, #11, #12 |
| BLK-OPS-04 | No defined pre-production environment for a school pilot; AWBMS names "staging" without defining or deploying it; dedicated deployment for health or CBT is an unrecorded exception | §5; VF-OPS-07; AWBMS names "staging" (ADR-0008 `OD-05`, `REQ-081`) without defining or deploying it | Repository owner; AWBMS maintainers | ADR stating environments and any dedicated deployment | #11, #19, #21 |
| BLK-OPS-05 | Backup mechanism and point-in-time recovery capability undecided; production-like snapshot and a backup in a separate failure domain not available | §7; VF-OPS-08, VF-OPS-09 | AWBMS maintainers; platform operator | Platform decision and an available synthetic production-like snapshot | #11, #21 |
| BLK-OPS-06 | No reviewed ADR for offline authority; native-client session model undefined | §6.2; `BLK-ADM-08`, `BLK-ADM-11` | AWBMS and Lynx maintainers; repository owner | AWBMS decision on native clients and offline; consumer ADR | #4, #6, #8, #11 |
| BLK-OPS-07 | Payment mandate, provider contract and a guard design absent | §8 `PRV-03`; `BLK-ADM-17` | Finance process owner; legal counsel; repository owner | Legal mandate, contract, admitted ledger capability | #9, #11 |
| BLK-OPS-08 | Observability not designed (step 8) and AWBMS telemetry not implemented; thresholds and paging policy owner-set | §9; VF-OPS-13 | AWBMS maintainers; platform operator | Step 8 design; `OBS-14` thresholds recorded | #11, #12 |
| BLK-OPS-09 | RESOLVED by DEC-010 (2026-12-10): payments, health and academic records are important or critical and need `EXIT-01` before first release; others normal | §10.2 | Repository owner | Closed; `EXIT-01` content still to be written and reviewed | #11 |
| BLK-OPS-10 | TCO inputs are absent | §13 | Repository owner; finance lead | Provider, hosting and staffing inputs | #11 |
| BLK-OPS-11 | No AWBMS-backed frontend deployment ADR for Astro or Lynx; no device distribution or validation channel for Lynx | VF-OPS-17 to VF-OPS-21; `BLK-ADM-12` | Consumer maintainers; repository owner | Consumer ADRs naming AWBMS; device matrix | #4, #6, #7, #11 |
| BLK-OPS-12 | UAT, device validation and process-owner confirmation need real people; they cannot be produced by an agent | DEC-003; §11 | School process owners; consumer maintainers | Scheduled sessions and signed records | #11 |
| BLK-OPS-13 | Provenance level (SLSA) and SBOM tooling not chosen | §11 `NR-03`, `NR-04`; `REF-12` | AWBMS maintainers; repository owner | Per-risk decision | #11 |
| BLK-OPS-14 | Incident roles, severity scale, runbooks and legal notification obligations not set | §8; evidence specification §4.5 | Repository owner; legal counsel | Named roles and legal review | #11 |
| BLK-OPS-15 | Retention, erasure and backup interaction need legal review (`PD-11` proposed pending counsel) | §7 `BK-05`, `BK-08`; `BLK-ADM-16` | Privacy and legal reviewers | Retention classes and erasure-after-restore policy | #3, #5, #10, #11 |
| BLK-OPS-16 | Independent review of this document not yet done; the ID re-alignment part is resolved (the issue #2 analysis merged in pull requests #24 and #32; the cited `BLK-ADM` IDs were re-checked on 2026-12-10) | Issue #11 DoD | AWSS maintainers; independent reviewer | Review record | #11 |

## 16. Acceptance criteria for issue #11

| Clause | How this document addresses it | Status |
| --- | --- | --- |
| Given the actual AWBMS and frontend ADR profile, then no fictitious staging (AWCMS ADR-0083 legacy only) | §5 uses only AWBMS (`OD-05`, `REQ-002`, `REQ-081`) and frontend sources; ADR-0083 cited as `LEGACY REFERENCE ONLY`; "staging" in AWBMS identified as an undefined environment name, migration-wave rehearsal and capacity stage; no environment created; `BLK-OPS-04` | Satisfied in the document; awaiting independent review |
| Given offline, then no fake online payment and no dual writer | `OFF-01`…`OFF-04`, `PRV-03`; offline authority deferred to an ADR (`OFF-07`) | Satisfied in the document; awaiting independent review |
| Given recovery untested, then no release claim | §7.2, §11, §12 mark everything `NOT_RUN`; Gate 15 evidence separated from Gate 9 | Satisfied in the document |
| Scope: BIA | §4.2, six classes | Candidate delivered; owner review `PENDING` (`BLK-OPS-01`) |
| Scope: capacity targets | §4.4, §4.5 | Candidate delivered; not accepted |
| Scope: online-first and offline resilience | §6 | Candidate delivered |
| Scope: backup and restore | §7 | Candidate delivered; drills `NOT_RUN` |
| Scope: provider outage | §8 | Candidate delivered |
| Scope: observability | §9 | Candidate delivered; design at step 8 |
| Scope: release and recovery rehearsal and exit | §10 | Candidate delivered; rehearsals `NOT_RUN` |
| Validation of CBT 10k, RPO/RTO and TCO as candidate targets, not SLA | §4.3–§4.5, §13; no figure offered as a commitment | Satisfied as candidates |
| Separate Gate 15 evidence from Gate 9 | §12 | Satisfied |
| Rebaseline: Rust toolchain, PostgreSQL restore, provenance, load and negative tests, consumer and device validation, actual UAT | §11 `NR-01…14` | Planned; `NOT_RUN` |
| Rebaseline: recheck `VG-05/09/12` | §11.1 | Rechecked 2026-12-10: OPEN at both commits |
| Rebaseline: AWBMS sole backend; frontend uses approved AWCMS components only; no dual write, direct database or legacy runtime dependency; upstream gaps as blockers | §3 `OP-01`, `OP-06`; §15 | Satisfied in the document |
| Rebaseline: no fallback backend; offline authority only by reviewed ADR | `OFF-07`, `EXIT-01` interaction | Satisfied in the document |
| Steps: review with process owner and security; report blockers; atomic PR | Blockers in §15; review with owners | PENDING (`BLK-OPS-01`, `BLK-OPS-16`) |
| Definition of Done: evidence and source versions recorded | Evidence baseline in the header; §2 | Satisfied |
| Definition of Done: no claim of tests or approval that did not happen | §17 | Satisfied |
| Definition of Done: no private data | Synthetic and generic content only | Satisfied in the document; checker result recorded in the PR |
| Definition of Done: applicable checks and human review | Checker 0 errors recorded in the PR; human review by process owner and security | PENDING (`BLK-OPS-01`, `BLK-OPS-16`) |
| Dependency #2 | Cited by blocker ID; IDs re-checked against the merged analysis on 2026-12-10 | VERIFIED (ID alignment; `BLK-OPS-16` keeps the review part) |

## 17. What this document does not claim

- It does not claim that any target, objective, capacity figure or cost is decided, achievable or measured. Every number is a hypothesis or a quotation of an existing assumption.
- It does not claim that AWBMS can host any school workload, or that AWBMS or any frontend is ready, compliant, secure or certified.
- It does not claim that any restore, rollback, load, negative, device, consumer, user-acceptance or incident test has been run. All are `NOT_RUN`.
- It does not claim that a release, a pilot or a go-live is authorised or scheduled, and it gives no SLA.
- It does not claim that a pre-production environment, a school-edge deployment, an offline mode or a backup product exists or is chosen.
- It does not claim that `VG-05`, `VG-09` or `VG-12` have progressed; it records only that they are `OPEN`.
- It does not claim that school process owners, legal counsel, security reviewers or the repository owner have reviewed or approved anything here.
- It does not claim that an AWBMS document read only at the pin reflects AWBMS main today.
- It does not claim ISO, SLSA or other standard conformance; it uses SLSA only as a candidate framework (`REF-12`), and the SLSA specification page was fetched on 2026-12-10 only to confirm that it exists.

## Changelog
- v0.2.2 (2026-12-10): consistency sweep 2026-12-10: AWBMS main re-read at `31457d0` (18 commits after the pin; §2.3, `BLK-OPS-03`); cited `BLK-ADM` IDs re-checked against the merged issue #2 analysis and the ID re-alignment part of `BLK-OPS-16` marked resolved; no other change.
- v0.2.1 (2026-12-10): record owner decisions DEC-008…DEC-011; stale tenant-model wording aligned (FD-03).
- v0.2.0 (2026-12-10): independent review fixes F11-01…F11-19: staging wording aligned with ADR-0008 `OD-05`; verified-fact IDs renamed `VF-OPS-nn`; six long cells shortened; DEC-003 cited instead of "OD-02"; Gate 15 parity and CI rows and `E09-13`, `E09-14` added; owner question for `BLK-OPS-09`; gap table caveats; TCO table collapsed; minor wording and acceptance-criteria rows.
- v0.1.0 (2026-12-10): initial candidate operational readiness plan for issue #11 (Document Changeset OPS-01): BIA candidates, recovery and capacity hypotheses reconciled with AWBMS PRD §6–§8, deployment profiles, online-first and offline rules, backup and restore drill plan, provider outage handling, observability requirements, release and exit plan, Gate 9 and Gate 15 evidence split, TCO structure, `NOT_RUN` verification list, `VG-05/09/12` recheck, blocker register `BLK-OPS-01…16`.
