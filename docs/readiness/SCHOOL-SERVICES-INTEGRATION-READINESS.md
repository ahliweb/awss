# AWSS — Readiness map: school services and priority integrations (groups C, E, F, G, H, K, L, Q, R, S, T)

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #9 | Lifecycle step(s): 1–3 (mapping; no design is frozen)

Document Changeset: RDY-C

Evidence baseline: AWSS `main` ae399d8 (foundation v0.3.0, AWQS v0.2.0; issue #2 analysis, DEC-006 and DEC-007 merged); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (committed 2026-12-08, read 2026-12-10 through the object database); the issue #2 analysis (`docs/admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md`, merged v0.2.0, sections C, E and F, re-read 2026-12-10; its blocker IDs `BLK-ADM-01…20` are cited, not re-derived); issues #9, #14 and #16–#21 read 2026-12-10. External pages fetched on 2026-12-10 are listed in section 2. No frontend repository was read for this document; frontend facts come from the #2 analysis.

## 1. Purpose, scope, non-goals and relations

**Purpose.** For each of the 48 capabilities in groups C, E, F, G, H, K, L, Q, R, S and T of the [Master Blueprint](../MASTER-BLUEPRINT.md), this document records who would own the process, how sensitive the data is, which legal mandate is needed, which AWBMS foundation and external providers it depends on, the key control, and a disposition (candidate slice, deferred, or out of scope). It then proposes small vertical slices with a suggested order, and draft discovery issues for the orchestrator to file or not.

**Scope.** Readiness mapping only (lifecycle steps 1–3 content). The payments chapter (section 5) goes further than a table because the issue requires the reconciliation approach to be determined; it is still a set of candidates for the owner.

**Non-goals.**
- It is not a PRD, SOP, threat model or contract; atomic requirements (`REQ-`) are written in the per-slice discovery issues, not here.
- It does not authorise implementation. Product code for any slice needs the applicable AWBMS platform Gate 9 and the slice Gate 9; release needs Gate 15.
- It does not decide AWBMS scope. Per owner decision [DEC-006](../DECISIONS.md) (2026-12-10; see also [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md) and the issue #2 analysis) school-domain modules are candidate internal AWBMS modules owned by AWBMS maintainers and admitted only after AWBMS v1 Gate 9; no AWBMS v1 expansion. The upstream admission request is "AWBMS upstream admission issue (linked from #2)".
- It does not give legal advice, does not assert that any regulation applies to any school, and substitutes for no human activity (process-owner validation, legal review, user testing).
- It does not duplicate the AWQS work: C03 is mapped here only for owner, content rights, curriculum and learning-management practice policy, and the shared assessment contract; the detail lives in the [AWQS standard](../AWQS-QUESTION-BANK-STANDARD.md) and issues #16–#21.

**Upstream and downstream.** Upstream: [Master Blueprint](../MASTER-BLUEPRINT.md) (capability IDs, `BLK-FND-01`), [ADR-0001](../ADR-0001-RUST-BACKEND.md), [reference register](../REFERENCE-VALIDATION.md) (`REF-nn`, `CON-nn`), the [decision register](../DECISIONS.md), and the issue #2 analysis. This document extends `CON-10` (DOKU), `CON-12` (high-risk domains), `CON-16` (AWBMS v1 scope against the 94 capabilities) and `CON-17` (frozen paths against school APIs); it does not resolve them. Peers: issue #8 (groups A, B, D; B06 CBT shares an assessment contract with C03) and issues #10 and #11. Downstream: the discovery issues in section 8, then per-slice PRD, SOP, threat model and the rest of the lifecycle.

## 2. Evidence and verification register

All entries were read on 2026-12-10 unless stated. `VERIFIED` means read at the named source; nothing here is a statement that a rule applies to a given school.

| ID | Source | What was read | Status |
| --- | --- | --- | --- |
| VF-RDY-C-01 | AWBMS PRD at 63c018a, section 4 and section 11 (`Won't have`) | 16 capabilities `CAP-01…16`; "Blockchain, custody or ledger features" are out of v1; `REQ-037` (no provider call inside an open transaction), `REQ-038`/`039` (idempotency, 24 hours), `REQ-040…044` (retention, legal hold, erasure) | VERIFIED |
| VF-RDY-C-02 | AWBMS research note `docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md` at 63c018a, section 5 "Connectivity and provider guard" | Fail closed for new checkout, virtual account, QR, top-up, refund or disbursement while offline or unknown; a pending payment is never declared failed or paid from network state or a screenshot; signed callback, durable inbox, replay protection, status inquiry, one ledger. | VERIFIED; a research note, not an accepted decision; DOKU sandbox and legal review still required |
| VF-RDY-C-03 | DOKU notification, best-practice and simulation pages (`REF-20`; links below the table) | HTTP 200. Best practice: acknowledge with a 2xx before other logic; verify the `Signature` header (HMAC-SHA256 over client id, request id, timestamp, request target and body digest, keyed with the back-office secret); status is `SUCCESS` or `FAILED`; for Checkout integrations `FAILED` is ignored. | VERIFIED (page content); contract applicability UNVERIFIED |
| VF-RDY-C-09 | Same DOKU pages (`REF-20`) | Duplicates are processed idempotently; JSON is parsed non-strictly. After payment the customer is redirected to `callback_url`; the notification is a separate event. | VERIFIED (page content) |
| VF-RDY-C-10 | Same DOKU pages (`REF-20`) | The site is labelled "Legacy Documentation"; pages show "last updated 2 years ago" and "3 months ago". Re-read the SNAP or non-SNAP contract at contract time. The Check Status API and Retry Notification pages in the same navigation were not read; reliance on them (OPT-RDY-C-02C) is UNVERIFIED. | VERIFIED (page content); contract applicability UNVERIFIED |
| VF-RDY-C-04 | DOKU Checkout, webhook payment notification and transaction report pages named by the AWBMS note (links below the table) | HTTP 200. Checkout is a DOKU-hosted payment page with a configurable expiry; the notification URL is set per payment method in the dashboard; the Transaction Report lists all statuses (successful, pending, failed, expired). No fee terms read. | VERIFIED (page content) |
| VF-RDY-C-11 | The transaction report page (same site), FAQ | The Settlement Report lists only successful, settled transactions and is recommended for reconciliation; data is retained one year; scheduled exports are emailed daily at 08:00 WIB, cannot be edited and take no date filter. | VERIFIED (page content) |
| VF-RDY-C-05 | Permendikdasmen 8/2026 (BOSP technical guidance), [JDIH BPK page](https://peraturan.bpk.go.id/Details/345734/permendikdasmen-no-8-tahun-2026) and its PDF (46 pages, text extracted); Berlaku, in force 2026-02-06 | Art. 66(1), "in managing BOSP funds", bars the school head and BOS team from (d) buying BOSP financial-reporting software, (e) renting data-collection or admission applications, (g) financing activities by dues (iuran). Art. 69(1)(a), for local governments, forbids any levy on schools. | VERIFIED (text of the articles); applicability to a given school UNVERIFIED |
| VF-RDY-C-06 | UU 27/2022 (personal data protection), [JDIH BPK page](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) and PDF (text extracted by OCR, so wording is approximate) | Art. 4(2): specific data includes health, biometric, children's and personal financial data. Art. 25: children's data processed specially with parent or guardian consent. Art. 34: impact assessment for high-risk processing (specific data, large scale, systematic scoring or monitoring). | VERIFIED (OCR text); legal review of current text and court rulings still required (see `REF-21`) |
| VF-RDY-C-07 | PP 17/2025 (child protection in electronic systems), [JDIH BPK page](https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025) | Title and abstract only (governance of electronic systems for child protection; supervision; sanctions). Applicability to a school service was not analysed. | VERIFIED (metadata); applicability UNVERIFIED |
| VF-RDY-C-08 | Issue #2 analysis, sections C.3 (levels `L1…L4`), E (frontend verdicts), F (`BLK-ADM-01…20`) | S01 is the only slice at `L1` and only for the frozen content paths; Astro verdict "compatible for frozen content paths only", `NOT_RUN`; Lynx and the admin UI "requires decision". | VERIFIED as a statement of that analysis (itself pending review) |

DOKU links for VF-RDY-C-03, -04, -09, -10 and -11: [notification](https://developers.doku.com/get-started-with-doku-api/notification), [best practice](https://developers.doku.com/get-started-with-doku-api/notification/best-practice), [simulate payment and notification](https://developers.doku.com/accept-payments/doku-checkout/integration-guide/simulate-payment-and-notification) (`REF-20`); [Checkout](https://docs.doku.com/accept-payments/integration-tools/doku-checkout), [webhook payment notification](https://docs.doku.com/get-started/manage-business/set-up-integration/webhook-payment-notification), [transaction report](https://docs.doku.com/get-started/manage-business/manage-reports/transaction-report) (the newer docs site, not labelled legacy).

**Not located or not fetched (all `UNVERIFIED`).** No primary source was read for: school fee and levy rules beyond the BOSP articles above (for example rules on school committees, on levies versus donations, and on free basic education); payment-service-provider and e-money licensing; electronic signature and electronic certification; archives and records retention law; whistleblower protection law; labour, social-security and tax law for HR and payroll; food-safety rules for canteens; fundraising and donation permits; official school data reporting (Dapodik, EMIS) access rules; child-protection reporting duties. No regulation number for these is given in this document on purpose. Registering and verifying them is the job of slice `SLC-RDY-C-01` (section 7).

## 3. Legend

| Term | Meaning |
| --- | --- |
| Owner (role) | The process owner role that would have to accept the process. Every owner in this document is `PENDING`: no person or role has accepted. |
| Data class | `public`, `internal`, `personal`, `sensitive-in-effect` (harmful if exposed; legal class undecided, for example arrears, discipline, whistleblowing), `special-category` (health, children's data and similar, VF-RDY-C-06; legal reading pending). |
| Learner and financial data | Learner data is children's data. Personal financial data is also listed in Art. 4(2), so the legal class of financial rows is `UNVERIFIED`. |
| Disposition | `candidate slice` (can be specified now or after named prerequisites), `deferred` (reason and trigger given), `out of scope` (reason given). A disposition is a proposal, not a decision. |
| Earliest step | Earliest lifecycle step writable now, plus #2 level: `L1` draft AWBMS content contract; `L2` AWBMS admission record and v1 contracts; `L3` also a non-v1 foundation capability; `L4` also a legal mandate, provider contract, clinical or safeguarding authority, or deployment ADR. No timeline. |
| Foundation status | From `BLK-FND-01` and #2: `CAP-nn` is planned in AWBMS v1 and not implemented; `absent` means not in AWBMS v1 or scope (blocked until an AWBMS owner decision); the foundation reference in the Blueprint is legacy AWCMS and not a runtime dependency. |
| Mandate | The legal authority or permission a process needs. Only sources in section 2 are cited; the rest is `UNVERIFIED`. |

## 4. Cross-cutting findings and controls

These controls (`CTL-RDY-C-nn`) apply to the capability rows below. They are candidates; each becomes atomic requirements and threat-model entries in discovery.

| ID | Candidate control | Applies to |
| --- | --- | --- |
| CTL-RDY-C-01 | Default deny for every read model, export, portal view, report and job: no access path exists until a permission, a data-class rule and an audit event are specified for it. | all, especially L, E, K, R, S |
| CTL-RDY-C-02 | Export is an authorised, audited job: permission, purpose, field allowlist (no direct identifiers by default), row cap, expiry, recorded recipient. A guardian or student portal view needs a verified, unrevoked relation (group D, issue #8) and shows only that person's own records. | L02, E02, K, S, Q |
| CTL-RDY-C-03 | Small-cell suppression and minimum cohort size for any aggregate (dashboard, survey, report), threshold `(set by owner; not yet set)`. | L01, L03, K, C03 analytics |
| CTL-RDY-C-04 | Money rules: exact amounts (no floating point), explicit currency, append-only ledger, corrections by reversing entry, three separate states (attempt, confirmed payment, settlement), see section 5. | E, H, Q05 |
| CTL-RDY-C-05 | No stored value: no prepaid balance, wallet, top-up, transferable credit or per-learner cash-equivalent balance anywhere, unless the owner records a lawful mandate verified by legal counsel. | E, H, O, Q05 |
| CTL-RDY-C-06 | No custody: funds flow from payer to the bank account of the school or foundation legal entity under that entity's own provider agreement; AWSS holds no customer funds. | E03, E04, Q05 |
| CTL-RDY-C-07 | Every external integration is `DEFERRED` until a register entry exists with permission or agreement, data-flow description, data-processing terms, provider-callback verification method, kill switch and named owner. Provider callbacks are untrusted until verified. | T03, E03, F02, S03, S04 |
| CTL-RDY-C-08 | Sensitive case records (K02–K04, R03, F04) use separate, narrowly granted roles, no automated consequential decisions, access by need with recusal on conflict of interest, and audit of every read, itself access-controlled. | K, R, F04 |
| CTL-RDY-C-09 | Children's data: collect the minimum, obtain parental or guardian consent where the processing needs it (VF-RDY-C-06, Art. 25), no learner photograph, name or result in a public projection without recorded consent, and an impact assessment before high-risk processing (VF-RDY-C-06, Art. 34). | all groups with learner data |
| CTL-RDY-C-10 | Retention and legal hold are declared per record class before a module is admitted (AWBMS `REQ-040`); purge never removes data under legal hold (AWBMS `REQ-042`). Schedules `(set by owner and legal counsel; not yet set)`. | F03, T04, R, K |
| CTL-RDY-C-11 | Public projection is never the master database: only approved, published content is exposed; unpublish takes effect within the AWBMS limit for blog posts (AWBMS `REQ-057`, 60 seconds, CAP-11; the same limit for other projections is a candidate). | S01, N, Q01 |
| CTL-RDY-C-12 | Funding-source check: before an AWSS-related service is charged to a public-fund source, the school finance owner and legal counsel confirm the rule (see Art. 66(1)(d), (e) in VF-RDY-C-05: BOSP reporting software, rented admission applications); AWSS makes no statement on whether use is permitted. | E05, S02, T |

```mermaid
flowchart TD
  OWN["Process owner and mandate: PENDING"] --> DISC["Slice discovery issue"]
  LEG["Legal register verifies mandate: UNVERIFIED today"] --> DISC
  FND["AWBMS admission and v1 Gate 9: PENDING"] --> GATE["Slice Gate 9"]
  DISC --> GATE
  GATE --> IMPL["Implementation in AWBMS after both Gate 9s"]
  INT["Integration register: default DEFERRED"] --> GATE
```

The diagram shows that a slice needs a named owner, a verified mandate where one applies, an integration-register entry for any provider, and both Gate 9 reviews before any implementation issue exists.

## 5. Payments, reconciliation, fees and canteen (groups E, H, Q05)

### 5.1 Three states that must never be merged

| State | What it is | What proves it | What it is not |
| --- | --- | --- | --- |
| Payment attempt | A checkout session created for one bill at the provider (E03) | The provider returned a session or payment reference for our order | A payment. It may be abandoned, expire, or be paid by another method after a `FAILED` signal (VF-RDY-C-03). |
| Confirmed payment | The provider says this order was paid | A notification whose signature verified, whose order, tenant, amount and currency match the bill, and which is not a duplicate; optionally cross-checked by a status inquiry | The customer's redirect to `callback_url`, a screenshot, a browser or network flag, or a `FAILED` status on a Checkout integration |
| Settlement | The money has reached the school or foundation bank account net of provider fees | A provider Settlement Report line (successful, settled transactions only) and a bank statement line (E04). A Transaction Report line is not settlement evidence: it also lists pending, failed and expired transactions. | A confirmed payment. Funds may be delayed, netted, reduced by fees or disputed. |

```mermaid
stateDiagram-v2
  [*] --> Attempted: checkout session created
  Attempted --> Expired: provider-reported or inquiry-confirmed expiry, no verified success
  Expired --> Confirmed: late verified notification, raises an exception record
  Attempted --> Confirmed: verified notification, matched amount and order
  Confirmed --> Settled: report and bank line matched
  Confirmed --> Exception: no settlement within owner-set window or amount differs
  Confirmed --> RefundPending: authorised refund, maker and checker
  Settled --> RefundPending: authorised refund, maker and checker
  RefundPending --> Refunded: refund total equals the payment
  RefundPending --> PartlyRefunded: refund total below the payment
  Exception --> Settled: resolved by authorised adjustment
```

The diagram shows the candidate lifecycle of one payment: an attempt becomes a confirmed payment only on verified evidence, and only a matched settlement closes it; mismatches go to an exception queue with a named owner. A session that expires locally is not declared failed until the provider or a status inquiry confirms it.

### 5.2 Candidate invariants (`INV-RDY-C-nn`)

| ID | Invariant (candidate) | Evidence or source |
| --- | --- | --- |
| INV-RDY-C-01 | Creating an attempt SHALL NOT change a bill's paid amount or status. | Section 5.1 |
| INV-RDY-C-02 | A payment SHALL be confirmed only from a signature-verified provider notification whose order, tenant, amount and currency match the bill. | VF-RDY-C-02, VF-RDY-C-03 |
| INV-RDY-C-03 | A `FAILED` notification on a Checkout integration SHALL NOT end an attempt; the attempt ends by expiry or by a verified success. | VF-RDY-C-03 |
| INV-RDY-C-04 | Notification handling SHALL be idempotent per provider event or reference; a duplicate changes nothing. | VF-RDY-C-03; same pattern as AWBMS `REQ-038` (client retries; not a provider-event requirement) |
| INV-RDY-C-05 | Settlement SHALL be recorded as its own fact from a provider settlement report or bank statement, with the fee and net amount; it SHALL NOT be inferred from confirmation. | Section 5.1; VF-RDY-C-11 |
| INV-RDY-C-06 | Ledger entries SHALL be append-only; a correction is a reversing entry with a reason and an actor. | CTL-RDY-C-04 |
| INV-RDY-C-07 | The system SHALL NOT call a provider while a business transaction is open. | AWBMS `REQ-037` |
| INV-RDY-C-08 | While provider reachability is unknown or stale, the system SHALL NOT create a new checkout session, and SHALL keep an already initiated payment as pending verification, never failed or paid. | VF-RDY-C-02 |
| INV-RDY-C-09 | A refund SHALL link to one confirmed payment, SHALL NOT exceed it in total, and SHALL need maker and checker. | Candidate |
| INV-RDY-C-10 | The system SHALL hold no customer funds and no stored value. | CTL-RDY-C-05, CTL-RDY-C-06 |
| INV-RDY-C-11 | A notification outside a replay window set by the owner `(set by owner; not yet set)`, or repeating a request identifier already processed, SHALL NOT change state. | VF-RDY-C-02 (replay protection) |

Each invariant needs a Given/When/Then scenario that becomes a `TST-` in the E-slice discovery; none is written here.

### 5.3 Reconciliation design candidates

Reconciliation compares up to three independent records of the same money: the internal ledger, the provider's transaction or settlement report (VF-RDY-C-04, -11: transaction and settlement reports can be exported once or on a schedule; the settlement report is the reconciliation source and provider data is retained for one year only), and the bank statement. Provider reports must be ingested well inside the provider's one-year retention window. Match keys: order or invoice reference, provider reference, amount, currency, timestamp, fee.

| Option | Design | Strengths | Weaknesses |
| --- | --- | --- | --- |
| OPT-RDY-C-02A | Daily three-way match (ledger, provider report, bank statement) with an exception queue | Detects missing, duplicate, late and mismatched funds; strongest audit trail | Needs bank statement ingestion, which is a further integration and data-protection question |
| OPT-RDY-C-02B | Daily two-way match (ledger against provider report); settlement confirmed by a finance officer comparing the bank statement, recorded with maker and checker | No bank integration; fits a first pilot | Settlement confirmation is manual; error-prone at volume |
| OPT-RDY-C-02C | Status inquiry for every attempt still pending after a short interval, plus a periodic sweep of pending attempts | Closes the gap when a notification is lost; complements 02A or 02B | Adds provider calls, which must obey the connectivity guard (VF-RDY-C-02) |

Recommendation (candidate): OPT-RDY-C-02C always, OPT-RDY-C-02B for the first pilot, OPT-RDY-C-02A as the target once bank statement handling is reviewed. Exception classes: matched; amount mismatch; paid at provider but missing internally; internal confirmation with no provider record; duplicate; late settlement; refund-linked. Each class has an owner role and a resolution window `(set by owner; not yet set)`. Owner decision ([DEC-011](../DECISIONS.md), 2026-12-10, "Bertahap"): the pilot reconciles against the provider settlement report plus a status inquiry before declaring failure (02B with 02C); bank-statement reconciliation (02A) is the target; no bank integration at the start.

### 5.4 DOKU as an online-only candidate

| Aspect | Position (candidate) |
| --- | --- |
| Status | `DEFERRED`. `REF-20` and VF-RDY-C-03/04 describe the provider's public documentation. They do not establish an agreement, fees, settlement terms, product availability for schools, or wallet capability; none is assumed. |
| Precondition 1 | A signed agreement between the provider and the school or foundation legal entity (the merchant), reviewed by legal counsel, covering product, fees, settlement, dispute and refund. Who is the merchant and whether any aggregator or licensing question arises is `UNVERIFIED`. |
| Precondition 2 | A tested contract: sandbox-verified signature validation and notification handling against the signed product (SNAP or non-SNAP), recorded with version and date. `NOT_RUN`. |
| Precondition 3 | An admitted AWBMS ledger capability (PRD section 11 Won't have lists "Blockchain, custody or ledger features", and no payment capability exists; `BLK-ADM-17`), a payment provider adapter (AWBMS has a provider port only for email, `CAP-08`), and the outbox and jobs of `CAP-06` (outline only). |
| Operating mode | Online only. No new checkout, virtual account, QR, top-up, refund or disbursement while connectivity is unknown or offline (VF-RDY-C-02). Local bill creation, reading and separately authorised cash recording remain available. |
| Excluded | Wallet, top-up, stored value, auto-debit, instalment financing and disbursement. |

### 5.5 Fee legality

| Point | Position |
| --- | --- |
| What is verified | Article 66(1)(g), among the BOSP-management prohibitions, bars financing activities by dues (iuran); whether it reaches parent fees is not established. Article 69(1)(a) binds local governments, not schools (VF-RDY-C-05). Both texts are in force per the JDIH page. |
| What is not verified | Whether the BOSP regulation applies to a given school (REF-23 already warns not to assume all schools receive BOSP); rules on school committees, donations versus levies, free basic education, boarding or pesantren fees, scholarship criteria, and foundation-run private schools. All `UNVERIFIED`. |
| Control | `E01` stores, for every fee item, a legal-basis reference (to a register entry from `SLC-RDY-C-01`), the approving body, an effective date and the school profile it applies to; no fee is hard-coded; an item without a verified basis cannot be billed. |
| Not a claim | AWSS does not say any fee is lawful. It makes the basis visible so the school owner and counsel can. |

### 5.6 Canteen (group H) without stored value

| Item | Candidate position |
| --- | --- |
| Recording | Purchases are recorded as bills to the guardian or settled at point of sale by cash recorded by an authorised cashier or by the E-group payment path. |
| Limits and subsidy (H04) | A spending limit is a policy cap on recorded purchases, charged afterwards (postpaid) or per transaction. A subsidy is an entitlement record applied to a bill. Neither is a prepaid balance. |
| Ambiguous cases | A meal count or voucher that behaves like prepaid value, a balance that carries over, or a transfer between learners is `BLOCKED` until counsel reads it (e-money licensing is `UNVERIFIED`). |
| Allergens (H01) | Menu allergen information is public. A learner's allergy is health data (VF-RDY-C-06); canteen staff see only a minimal restriction flag set by an authorised health or guardian role, with consent. |

## 6. Capability register by group

All owner roles are `PENDING`. "Mandate" lists only what the sources in section 2 support; otherwise `UNVERIFIED`. Each table A is followed by table B for the same group. Blocker IDs `BLK-ADM-nn` come from the #2 analysis; `BLK-RDY-C-nn` are in section 9. `BLK-RDY-C-05` applies to every row marked `L3` or `L4`.

### Group C — Learning

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| C01 | LMS materials | Head of curriculum — PENDING | internal; learner access personal | Copyright and licence of third-party material: `UNVERIFIED` | Rights metadata (owner, licence, expiry) required before publishing; access by enrolment |
| C02 | Assignments and submissions | Subject teacher lead — PENDING | personal (children) | Parental consent for children's data (VF-RDY-C-06, Article 25) | Assignment version is immutable once released; submission only by the enrolled learner; late rule is school policy |
| C03 | Question bank and practice | Assessment coordinator — PENDING | internal (items); personal (responses) | Content rights of items `UNVERIFIED`; consent for children's data | Practice separated from summative; one canonical assessment contract shared with B06; detail in AWQS |
| C04 | Forums and video | Head of student services — PENDING | personal (children), user content | Child-protection duties for electronic systems: applicability `UNVERIFIED` (VF-RDY-C-07) | Moderation role and report path before any post; no unmoderated public space for learners |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| C01 | `CAP-10` public media planned; private learning media `absent`; `workflow` `absent`; enrolment from group A (issue #8) | Optional video or document host | candidate slice (`SLC-RDY-C-06`) | 2 (`L3`) | `BLK-ADM-15`, `BLK-ADM-04`, `BLK-RDY-C-04`, `BLK-RDY-C-09` |
| C02 | `CAP-10` private media `absent`; `workflow` `absent`; `CAP-03` | None | deferred: needs private media and workflow; trigger: C01 slice at Gate 9 | 2 (`L3`) | `BLK-ADM-15`, `BLK-ADM-04`, `BLK-RDY-C-09` |
| C03 | `CAP-03`; `CAP-10` private media `absent`; B06 contract (issue #8) | None for the bank | candidate slice (`SLC-RDY-C-06`), detailed by issues #14, #16–#21; this map adds no PRD | 2 (`L3`) | `BLK-ADM-15`, `BLK-ADM-02`, `BLK-RDY-C-04`, `BLK-RDY-C-09` |
| C04 | `comments` remains in AWCMS (AWBMS PRD sections 2 and 11; absent for AWSS); `CAP-03`; `CAP-10` | Video host `UNVERIFIED` | deferred: moderation, child-protection and hosting undecided; trigger: C01 slice done and moderation SOP approved | 2 (`L3`) | `BLK-ADM-04`, `BLK-RDY-C-04`, `BLK-RDY-C-11` |

**C03 map (no duplication of AWQS).** Owner: assessment coordinator `PENDING`. Content rights: every item and stimulus carries an owner and licence field; no third-party exam content enters a public repository or a shared bank without a recorded right. Curriculum and learning-management practice policy: practice, formative and summative are distinct purposes with separate banks and access; practice items are never reused as secret summative items without a policy decision by the owner; PAUD is non-CBT. Shared assessment contract: B06 (CBT, issue #8) and C03 use one canonical item and attempt contract defined by AWQS issue #17 (canonical schema) and delivered through #19 (CBT delivery); this document adds only that the contract is owned by one AWBMS module and read by both, with no second writer.

### Group E — Finance and payment

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| E01 | Fee policy | Foundation treasurer or school finance head — PENDING | internal; per-learner assignment personal | Fee rules: BOSP Article 66(1)(g) read (VF-RDY-C-05), reach to parent fees `UNVERIFIED`; all other rules `UNVERIFIED` | Each fee item has legal-basis reference, approver, effective date; none hard-coded |
| E02 | Billing and scholarship | School finance head — PENDING | personal; financial (Art. 4(2) candidate special-category, legal reading pending); sensitive-in-effect (arrears, scholarship status) | Consent for children's data; scholarship criteria `UNVERIFIED` | Issued bill is immutable; corrections by adjustment; arrears never in a public or class-wide view |
| E03 | Payment-gateway checkout (DOKU candidate) | Foundation treasurer with legal counsel — PENDING | personal; financial (as E02) | Provider agreement and licensing position `UNVERIFIED`; `REF-20` is documentation only | `INV-RDY-C-01…04`, `07`, `08`, `11`; online only; signed agreement and tested contract first |
| E04 | Settlement and refund | Finance head and cashier (maker, checker) — PENDING | personal; financial (as E02) | As E03 | `INV-RDY-C-05`, `06`, `09`; reconciliation per section 5.3 |
| E05 | Budget and accounting | Foundation treasurer — PENDING | internal; financial | Public-fund reporting rules in the Ministry application: `UNVERIFIED`; Article 66(1)(d) read (VF-RDY-C-05) | AWSS does not replace statutory reporting systems; funding-source check `CTL-RDY-C-12` |
| E06 | Tax and advanced payments | Foundation treasurer, tax adviser — PENDING | financial | Tax law, rates and registration `UNVERIFIED` | Out of first scope; no tax computation until verified rules and an owner exist |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| E01 | `CAP-03`; `workflow` `absent` (approval); organisation hierarchy for foundation-level policy | None | candidate slice (`SLC-RDY-C-07`) | 2 (`L4`) | `BLK-ADM-10`, `BLK-ADM-17`, `BLK-RDY-C-01`, `BLK-RDY-C-04` |
| E02 | `CAP-03`; `CAP-05`; `reporting` `absent`; guardian relation (issue #8) | None for manual recording | candidate slice (`SLC-RDY-C-07`) without a gateway | 2 (`L4`) | `BLK-ADM-09`, `BLK-ADM-17`, `BLK-RDY-C-03`, `BLK-RDY-C-04` |
| E03 | Ledger `absent` (PRD Won't); `CAP-06` outline; `CAP-05`; connectivity guard | DOKU: agreement, sandbox, notification endpoint | deferred (`SLC-RDY-C-08`); trigger: owner mandate, signed agreement, tested contract, ledger admitted, E01/E02 at Gate 9 | 2 (`L4`) | `BLK-ADM-17`, `BLK-ADM-11`, `BLK-RDY-C-02`, `BLK-RDY-C-03` |
| E04 | As E03; `reporting` `absent` | Provider settlement report export; bank statement (OPT-RDY-C-02A) | deferred (`SLC-RDY-C-08`) | 2 (`L4`) | `BLK-ADM-17`, `BLK-RDY-C-02`, `BLK-RDY-C-03` |
| E05 | `reporting` `absent`; ledger `absent` | Possibly external accounting software | deferred: statutory reporting is outside AWSS; trigger: owner states the accounting boundary | 2 (`L4`) | `BLK-ADM-04`, `BLK-ADM-17`, `BLK-RDY-C-14` |
| E06 | `tax` `absent` | Tax authority systems `UNVERIFIED` | deferred: no verified rules or owner; trigger: legal register entry and tax adviser | 2 (`L4`) | `BLK-ADM-06`, `BLK-RDY-C-01` |

### Group F — Records and HR

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| F01 | Incoming letters | School administration head — PENDING | internal; may contain personal data | Records rules `UNVERIFIED` | Every item registered once, routed to a named role, disposition recorded |
| F02 | Outgoing numbering and electronic signature | School administration head — PENDING | internal | Electronic signature and certified provider: `UNVERIFIED` | Document number unique per sequence and atomic; signature only by an authorised signer and verified provider |
| F03 | Records and legal hold | Records officer with legal counsel — PENDING | internal to sensitive-in-effect | Archives and retention law `UNVERIFIED` | Retention class declared per record; hold cannot be bypassed (AWBMS `REQ-042`) |
| F04 | HR | Foundation HR lead — PENDING | personal; sensitive-in-effect (pay, discipline, leave, health) | Labour, social-security and tax law `UNVERIFIED` | Separate roles for school head and foundation HR; salary and discipline not visible to peers; no automated consequential decisions |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| F01 | `workflow` `absent`; `CAP-10`; `CAP-05` | None | candidate slice (`SLC-RDY-C-04`) | 2 (`L3`) | `BLK-ADM-04`, `BLK-RDY-C-04` |
| F02 | `CAP-06` outline; secrets handling (`T02`) | Certified electronic-signature provider `UNVERIFIED` | split: numbering is a candidate slice (`SLC-RDY-C-04`); signature deferred; trigger: verified legal basis and provider agreement | 2 (`L4`) | `BLK-RDY-C-01`, `BLK-RDY-C-11`, `BLK-RDY-C-13` |
| F03 | `CAP-07` planned (wave 2, outline); `CAP-05` | None | candidate slice (`SLC-RDY-C-04`) for the retention schedule | 2 (`L3`) | `BLK-ADM-16`, `BLK-RDY-C-01`, `BLK-RDY-C-12` |
| F04 | `hr_workforce` `absent`; `CAP-02`; `CAP-03`; `workflow` `absent` | Payroll, tax and social-security systems `UNVERIFIED` | deferred: legal basis, owner and access design missing; trigger: HR owner named and legal register entry; payroll stays out of scope | 2 (`L3`) | `BLK-ADM-06`, `BLK-ADM-09`, `BLK-RDY-C-01`, `BLK-RDY-C-04` |

### Group G — Assets

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| G01 | Assets and QR labels | Facilities manager — PENDING | internal | Public-asset recording rules `UNVERIFIED` | Unique asset identity; QR carries an opaque reference, not data |
| G02 | Reservations | Facilities manager — PENDING | internal; personal (requester) | None identified | At most one active reservation per exclusive resource and time slot, atomic |
| G03 | Maintenance | Facilities manager — PENDING | internal | None identified | Work order lifecycle with approver; history is append-only |
| G04 | Procurement and disposal | School finance head — PENDING | internal; financial | Public-procurement and asset-disposal rules `UNVERIFIED` | Separation of duties (requester, approver, receiver) |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| G01 | `inventory` `absent`; `CAP-10` | None | candidate slice (`SLC-RDY-C-05`) | 2 (`L3`) | `BLK-ADM-06`, `BLK-RDY-C-04` |
| G02 | `booking` `absent` | None | candidate slice (`SLC-RDY-C-05`), similar to the I02 loan invariant | 2 (`L3`) | `BLK-ADM-06`, `BLK-RDY-C-04` |
| G03 | `workflow` `absent`; `inventory` `absent` | None | deferred; trigger: G01 at Gate 9 and workflow decision | 2 (`L3`) | `BLK-ADM-04`, `BLK-ADM-06` |
| G04 | `procurement` `absent`; `workflow` `absent` | None | deferred; trigger: procurement capability admitted and R02 control design | 2 (`L3`) | `BLK-ADM-06`, `BLK-RDY-C-01` |

### Group H — Canteen

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| H01 | Merchants, menu, allergens | Canteen coordinator — PENDING | public (menu); special-category (a learner's allergy) | Food-safety and vendor rules `UNVERIFIED`; consent for children's data | Allergen text on every menu item; learner allergy only as a minimal flag (section 5.6) |
| H02 | Point of sale | Canteen coordinator, cashier — PENDING | personal; financial (as E02) | Payment-provider and e-money position `UNVERIFIED` | Records sales; no wallet or stored value (`CTL-RDY-C-05`); cash recorded by authorised cashier |
| H03 | Kitchen, stock, food safety | Canteen coordinator — PENDING | internal | Food-safety rules `UNVERIFIED` | Batch and expiry recorded; recall path |
| H04 | Subsidy and limits | Head of student services with finance — PENDING | sensitive-in-effect (subsidy implies need) | E-money reading `UNVERIFIED` | Limits and subsidies as policy and entitlement on bills, not as balances |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| H01 | `CAP-10` public media; `CAP-03` | None | candidate slice (`SLC-RDY-C-10`) | 2 (`L3`) | `BLK-ADM-06`, `BLK-RDY-C-04` |
| H02 | `inventory` `absent`; ledger `absent`; edge or offline behaviour | Payment provider only via group E | candidate slice (`SLC-RDY-C-10`) recording and billing only | 2 (`L4`) | `BLK-ADM-06`, `BLK-ADM-11`, `BLK-ADM-17`, `BLK-RDY-C-08`, `BLK-RDY-C-15` |
| H03 | `inventory` `absent`; `procurement` `absent` | None | deferred; trigger: H01 and inventory admitted | 2 (`L3`) | `BLK-ADM-06`, `BLK-RDY-C-01` |
| H04 | Ledger `absent`; `CAP-02` | None | deferred; trigger: legal reading of limits and subsidies and E02 at Gate 9 | 2 (`L4`) | `BLK-ADM-17`, `BLK-RDY-C-08` |

### Group K — Student affairs

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| K01 | Achievements and OSIS | Head of student services — PENDING | personal (children) | Consent for children's data and any publication (VF-RDY-C-06, Article 25) | Public listing only with recorded consent |
| K02 | Discipline and appeal | Head of student services — PENDING | children's data (special-category per Art. 4(2) as read); sensitive-in-effect | School discipline rules `UNVERIFIED` | No automated consequential decision; appeal path; sanction by authorised human |
| K03 | Counselling | Counsellor — PENDING | special-category in effect | Professional confidentiality duties `UNVERIFIED` | Sealed notes visible only to the counsellor; no automatic sharing; emergency disclosure by a defined, audited path |
| K04 | Safeguarding | Designated safeguarding lead — PENDING | special-category in effect | Child-protection reporting duties `UNVERIFIED` (VF-RDY-C-07 metadata only) | Restricted roles; access audited; escalation to authorities by a human |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| K01 | `CAP-03`; `CAP-10` | None | candidate slice (`SLC-RDY-C-09`) | 2 (`L3`) | `BLK-ADM-09`, `BLK-RDY-C-04` |
| K02 | `workflow` `absent`; `CAP-05` | None | deferred (`SLC-RDY-C-13`); trigger: process owner, appeal SOP, and K01 at Gate 9 | 2 (`L3`) | `BLK-ADM-04`, `BLK-ADM-09`, `BLK-RDY-C-04` |
| K03 | Restricted domain; AWBMS DPIA does not cover it | None | deferred (`SLC-RDY-C-13`); trigger: counsellor policy, reviewed threat model and privacy analysis | 2 (`L4`) | `BLK-ADM-16`, `BLK-RDY-C-07` |
| K04 | As K03 | Possible referral to authorities | deferred (`SLC-RDY-C-13`); trigger: safeguarding lead and verified reporting duties | 2 (`L4`) | `BLK-ADM-16`, `BLK-RDY-C-07` |

### Group L — Dashboards and reports

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| L01 | Dashboards | School head, foundation board — PENDING | derived; personal when small cells | None identified | Aggregates only, role and tenant scoped, small-cell suppression (`CTL-RDY-C-03`) |
| L02 | Export and official reports | School administration head — PENDING | personal to sensitive-in-effect | Official reporting channels and data-access rules `UNVERIFIED` | Export is an authorised, audited job (`CTL-RDY-C-02`); default deny |
| L03 | Quality and evaluation | School head — PENDING | personal; sensitive-in-effect (staff evaluation) | Labour rules for staff evaluation `UNVERIFIED` | Anonymity with minimum cohort; staff evaluation under F04 rules |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| L01 | `reporting` `absent`; source slices | None | deferred; trigger: at least one source slice at Gate 9 and an authorised-projection design | 2 (`L3`) | `BLK-ADM-04`, `BLK-RDY-C-04` |
| L02 | `reporting` `absent`; `CAP-06` jobs; `CAP-07` | Possible government data application | deferred; trigger: export control design and a verified reporting channel | 2 (`L3`) | `BLK-ADM-04`, `BLK-RDY-C-01`, `BLK-RDY-C-11` |
| L03 | `reporting` `absent` | Survey tool none | deferred; trigger: F04 rules and an evaluation policy | 2 (`L3`) | `BLK-ADM-04`, `BLK-RDY-C-04` |

### Group Q — Activities and credentials

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| Q01 | Activities and events | Head of student services — PENDING | personal (participants) | Consent for photographs and participation | Public event page only with approval and consent |
| Q02 | Sponsors | Foundation relations lead — PENDING | internal; contractual | Sponsorship contracts: `UNVERIFIED` | Conflict-of-interest check; sponsor never sees learner data |
| Q03 | Committees | Event lead — PENDING | internal | None identified | Roles scoped to one event |
| Q04 | Credentials and alumni | Registrar — PENDING | personal; signed claims | Electronic-signature basis `UNVERIFIED` | Signed, revocable credential; verification page shows validity only |
| Q05 | Aid and donations | Foundation treasurer, aid committee — PENDING | sensitive-in-effect (beneficiaries) | Fundraising and donation permits `UNVERIFIED` | Collection only under a recorded mandate; beneficiary data restricted; no stored value |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| Q01 | `CAP-10`; `CAP-11`; `workflow` `absent` | None | candidate slice (`SLC-RDY-C-09`) | 2 (`L3`) | `BLK-ADM-04`, `BLK-RDY-C-04` |
| Q02 | CRM `absent` | None | deferred; trigger: CRM decision and a sponsor policy | 2 (`L3`) | `BLK-ADM-06`, `BLK-RDY-C-04` |
| Q03 | `CAP-03` | None | candidate slice (`SLC-RDY-C-09`) | 2 (`L3`) | `BLK-RDY-C-04` |
| Q04 | `CAP-03`; key management (`T02`) | Signature or credential method `UNVERIFIED` | deferred; trigger: key-management ADR and verified method | 2 (`L4`) | `BLK-RDY-C-01`, `BLK-RDY-C-13` |
| Q05 | Ledger `absent`; `CAP-10` | Provider only via group E | deferred; trigger: verified mandate (as O02 in issue #10) and E-group readiness | 2 (`L4`) | `BLK-ADM-17`, `BLK-RDY-C-01`, `BLK-RDY-C-02` |

### Group R — Integrity

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| R01 | Legal register | Legal counsel or foundation secretary — PENDING | public or internal | The register is the means to verify mandates; it is not legal advice | Each entry: source URL, title, verification date, applicability per school profile, reviewer |
| R02 | Anti-levy, BOSP and procurement control | School head with internal auditor — PENDING | internal; sensitive-in-effect | BOSP Articles 66 and 69 read (VF-RDY-C-05); applicability `UNVERIFIED` | Maker and checker; AWSS makes no BOSP compliance claim |
| R03 | Whistleblowing and conflicts of interest | Independent receiver designated by the foundation — PENDING | sensitive-in-effect; may reveal a reporter | Whistleblower-protection and anti-retaliation law `UNVERIFIED` | Reporter confidentiality; no retaliation; section 6.1 |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| R01 | `CAP-05`; `CAP-11` for publication of a public subset | None | candidate slice (`SLC-RDY-C-01`), first | 2 (`L2`) | `BLK-ADM-02`, `BLK-RDY-C-04` |
| R02 | `procurement` `absent`; `workflow` `absent`; `CAP-05` | Ministry BOSP reporting application (not integrated) | deferred; trigger: procurement admitted, R01 entries for BOSP, G04 design | 2 (`L3`) | `BLK-ADM-04`, `BLK-ADM-06`, `BLK-RDY-C-01`, `BLK-RDY-C-14` |
| R03 | `workflow` `absent`; `CAP-05` (audit must not expose the reporter); `CAP-03` | Optional external channel | deferred (`SLC-RDY-C-12`); trigger: designated receiver, approved policy, reviewed insider-threat model | 2 (`L3`) | `BLK-ADM-04`, `BLK-ADM-16`, `BLK-RDY-C-06` |

### Group S — Public website and outreach

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| S01 | Public website | Communications lead — PENDING | public; subscriber email and visitor analytics are personal | Consent for children's images and names (VF-RDY-C-06, Article 25) | Only approved publication; public projection is not the master database (`CTL-RDY-C-11`) |
| S02 | Admission CRM | Admissions officer — PENDING | personal (child and parent contacts) | Admission rules `UNVERIFIED`; BOSP Article 66(1)(e) read (VF-RDY-C-05), applicability `UNVERIFIED` | Lead data minimal; consent; funding-source check (`CTL-RDY-C-12`) |
| S03 | Omnichannel messaging | Communications lead — PENDING | personal | Channel provider terms and consent for messaging `UNVERIFIED` | No channel without a register entry and consent record (`CTL-RDY-C-07`) |
| S04 | Verified data gateway | School administration head — PENDING | personal; official data | Authority to access government data `UNVERIFIED` | No integration without written permission |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| S01 | `CAP-11`, `CAP-15`, `CAP-10`, `CAP-12`, `CAP-13`, `CAP-14`, `CAP-16`, `CAP-09` planned; contract for the 15 consumer paths (13 consumed and 2 committed future paths) | Public-site frontend (Astro) | candidate slice (`SLC-RDY-C-02`); the only slice that may use the frozen content paths (section 6.2) | 2 now; contract draft exists (`L1`) | `BLK-ADM-03`, `BLK-ADM-12`, `BLK-ADM-14`, `BLK-ADM-20`, `BLK-RDY-C-10` |
| S02 | CRM `absent`; `form_drafts` `absent` | Email via `CAP-08` (outline) | deferred; trigger: CRM decision, A02 map (issue #8) and consent design | 2 (`L3`) | `BLK-ADM-06`, `BLK-ADM-04`, `BLK-RDY-C-14` |
| S03 | `channel_accounts`, `omnichannel_inbox`, push `absent` | Messaging providers | deferred: no permission or agreement; trigger: a register entry per channel | 2 (`L4`) | `BLK-ADM-05`, `BLK-ADM-06`, `BLK-RDY-C-11` |
| S04 | `CAP-06` outline; jobs | Government data systems | deferred: no permission; trigger: written access authority | 2 (`L4`) | `BLK-RDY-C-01`, `BLK-RDY-C-11` |

### Group T — Platform

| ID | Capability | Owner (role) | Data class | Mandate / authority | Key control |
| --- | --- | --- | --- | --- | --- |
| T01 | Tenancy | Platform owner (AWBMS maintainers) — PENDING | internal | None identified | School and foundation scopes explicit; no cross-tenant access |
| T02 | Configuration and secrets | Platform operator — PENDING | internal; secrets | None identified | No secret in a repository, log or screen; operators use an audited command line, no screen (AWBMS `REQ-083`) |
| T03 | Integrations | Platform owner with data-protection lead — PENDING | internal | Data-processing terms per provider `UNVERIFIED` | Integration register; default `DEFERRED` (`CTL-RDY-C-07`) |
| T04 | Media and retention | Records officer — PENDING | internal to personal | Retention law `UNVERIFIED` | Retention class per media; hold; removal at retention end incl. derived copies (AWBMS `REQ-041`) |
| T05 | Infrastructure and edge | Platform operator — PENDING | internal | None identified | One shared deployment per environment is the AWBMS default (AWBMS `OD-05`) |
| T06 | Backup and restore | Platform operator — PENDING | all classes | None identified | Restore does not reintroduce erased data (AWBMS `REQ-044`) |
| T07 | Helpdesk and service levels | Support lead — PENDING | personal (requesters) | None identified | Tickets carry no sensitive case content |

| ID | Foundation dependencies (status) | External dependencies | Disposition | Earliest step (level) | Blockers |
| --- | --- | --- | --- | --- | --- |
| T01 | `CAP-01` planned; organisation hierarchy absent | None | candidate: consume from AWBMS (`SLC-RDY-C-03`) | 2 (`L2`) | `BLK-ADM-10`, `BLK-ADM-02` |
| T02 | AWBMS operator plane (command line); no school catalogue | Secret store `UNVERIFIED` | candidate: school configuration catalogue only (`SLC-RDY-C-03`) | 2 (`L2`) | `BLK-ADM-02`, `BLK-RDY-C-13` |
| T03 | `CAP-06` outline; provider ports exist for email only (`CAP-08`) | Every provider | candidate: the register and deny-by-default policy (`SLC-RDY-C-03`); each integration deferred | 2 (`L2`) | `BLK-ADM-02`, `BLK-RDY-C-11` |
| T04 | `CAP-10` (private media `absent`), `CAP-07` planned, outline | Object store (R2 port) | candidate (`SLC-RDY-C-03`) | 2 (`L2`) | `BLK-ADM-15`, `BLK-ADM-16`, `BLK-RDY-C-12` |
| T05 | Deployment assumptions of v1 (AWBMS `OD-05`); `sync_storage` `absent` | Hosting, edge hardware | deferred; owner is issue #11; trigger: deployment ADR | 2 (`L4`) | `BLK-ADM-11`, `BLK-RDY-C-15` |
| T06 | Restore evidence; `CAP-07` | Backup target | deferred to issue #11 | 2 (`L4`) | `BLK-ADM-11` |
| T07 | `workflow` `absent`; `reporting` `absent` | Optional ticket tool | deferred; trigger: workflow decision | 2 (`L3`) | `BLK-ADM-04` |

**T and `BLK-FND-01`.** Reuse is limited to capabilities planned in AWBMS v1 (`CAP-01`, `CAP-03`, `CAP-05`, `CAP-06`, `CAP-07`, `CAP-10`), each still unimplemented. `sync_storage` and `reporting` are v1 Won't have and stay `absent`; no row in group T assumes them. Two levels refine the #2 table: Q05 at `L4` (donation mandate, as O02 in issue #10) and R01 at `L2` (needs only `CAP-05` and `CAP-11`); the #2 table should be aligned when next edited. Reuse of a planned capability means consuming its AWBMS contract after Gate 9, never importing legacy AWCMS code.

### 6.1 Whistleblowing (R03): confidentiality and no retaliation

Candidate controls, all `CANDIDATE`, none validated with a process owner:

| ID | Control |
| --- | --- |
| CTL-RDY-C-13 | The receiver is a designated role independent of the school's line management; a report about the receiver goes to a second, named alternate. |
| CTL-RDY-C-14 | A reporter may submit without identifying themselves; if identified, the identity is stored separately from the case content and shown only to the receiver. |
| CTL-RDY-C-15 | The case record and audit trail do not store or show network metadata, device details or exact submission time to anyone below the receiver; log redaction is specified, not assumed (AWBMS `CAP-05` redaction behaviour to be read at admission). |
| CTL-RDY-C-16 | Platform operators and database administrators are an insider threat for this data. Options are in section 10 (OPT-RDY-C-03A…D). Until one is chosen the capability stays deferred. |
| CTL-RDY-C-17 | Retaliation is a first-class case type: a later negative action against a reporter (discipline, schedule, evaluation) raises an alert to the receiver and the foundation board. |
| CTL-RDY-C-18 | Recusal: anyone named in a case is blocked from its record, search results and counts. |
| CTL-RDY-C-19 | Retention and deletion of cases follow a schedule set by the foundation and counsel `(set by owner and legal counsel; not yet set)`. |

### 6.2 S01 and the AWBMS frozen content paths

The #2 analysis (VF-RDY-C-08) establishes that S01 is the only slice in groups C, E, F, G, H, K, L, Q, R, S and T that can be specified against a real AWBMS contract now, because the AWBMS step 8 draft contract covers 15 consumer paths frozen against the AWCMS-Astro content surface: build-time reads (blog, media, site profile), anonymous search reads, anonymous newsletter writes, anonymous analytics write, plus two committed future paths (machine credentials, auth session). Constraints that keep this candidate honest: compatibility is by contract design and `NOT_RUN` (no AWBMS runtime, consumer harness `SC-2` not performed, `VG-05` open); the Astro repository still names AWCMS as its backend (`BLK-ADM-12`); the legacy baseline refresh is pending (`BLK-ADM-20`); AWBMS v1 Gate 9 is undecided (`BLK-ADM-03`); the newsletter and analytics paths carry personal data and need their own privacy review; and any S01 page beyond those 15 paths (for example a school admission page) is outside the guarantee.

## 7. Proposed vertical slices and order

Each slice has its own future Gate 9. No implementation issue is proposed. "Order" is a suggestion by value, risk and dependency, not a schedule.

| ID | Order | Capabilities | Rationale | Status | Depends on |
| --- | --- | --- | --- | --- | --- |
| SLC-RDY-C-01 | 1 | R01 legal and mandate register | No money or child data; closes the `UNVERIFIED` items that block half the table; low risk | candidate | AWBMS admission (`BLK-ADM-02`), owner role |
| SLC-RDY-C-02 | 2 | S01 public website on the frozen content paths | The only `L1` slice; value is visible; public data | candidate | AWBMS v1 Gate 9, Astro consumer decision |
| SLC-RDY-C-03 | 3 | T01–T04 consumed from AWBMS; T03 integration register and deny-by-default policy | Foundation consumption; sets the rule that integrations are deferred without permission | candidate | AWBMS contracts for wave 1–2 |
| SLC-RDY-C-04 | 4 | F01 incoming letters; F02 numbering only; F03 retention schedule | Low sensitivity, no money; exercises numbering atomicity and retention | candidate | Workflow decision (`BLK-ADM-04`), `CAP-07` |
| SLC-RDY-C-05 | 5 | G01 assets, G02 reservations | Simple invariants; internal data | candidate | Inventory and booking decisions (`BLK-ADM-06`) |
| SLC-RDY-C-06 | 6 | C01 materials, C03 question bank and practice (with AWQS) | Core learning value; rights and private media are the risk | candidate | Private media (`BLK-ADM-15`), issues #16–#21, issue #8 |
| SLC-RDY-C-07 | 7 | E01 fee policy, E02 billing and scholarship, without a gateway | Money visibility without moving money; manual or cash recording | candidate | Ledger decision, legal register entries |
| SLC-RDY-C-08 | 8 | E03 DOKU checkout, E04 settlement and refund, reconciliation | Highest financial risk; needs mandate, agreement and tested contract | deferred | SLC-RDY-C-07 at Gate 9, `BLK-RDY-C-02/03` |
| SLC-RDY-C-09 | 9 | K01 achievements, Q01 events, Q03 committees | Lower risk student-life data; consent-driven | candidate | Guardian relation (issue #8) |
| SLC-RDY-C-10 | 10 | H01 menu and allergens, H02 recording only, H03 later | Canteen without wallet | candidate | SLC-RDY-C-07, legal reading of H02 and H04 |
| SLC-RDY-C-11 | 11 | L01 dashboards, L02 exports, L03 evaluation | Needs source slices; export is the main risk | deferred | At least one source slice at Gate 9 |
| SLC-RDY-C-12 | 12 | R02 control design, R03 whistleblowing | Restricted; needs an insider-threat decision | deferred | `BLK-RDY-C-06` |
| SLC-RDY-C-13 | 13 | K02 discipline, K03 counselling, K04 safeguarding | Special-category in effect; needs authority and a reviewed threat model | deferred | `BLK-RDY-C-07`, `BLK-ADM-16` |
| SLC-RDY-C-14 | 14 | F04 HR, C02, C04, E05, E06, G03, G04, H04, Q02, Q04, Q05, S02, S03, S04, T05–T07 | Each deferred with a stated trigger in section 6 | deferred | Per row |

## 8. Draft discovery issues (text only; the orchestrator decides whether to file)

| ID | Draft title | One-line scope | Depends on |
| --- | --- | --- | --- |
| DSC-RDY-C-01 | docs: legal and mandate register for school services (R01) | Define the register format; verify each `UNVERIFIED` item in section 2 from primary sources; no legal advice | #2 |
| DSC-RDY-C-02 | docs: S01 public website discovery against frozen content paths | PRD, privacy review for newsletter and analytics, consumer trace for the 15 paths | #2, #9 |
| DSC-RDY-C-03 | docs: platform consumption and integration register (T01–T04) | Map to `CAP-01/03/05/06/07/10`; write the register template and deny-by-default policy | #2, #11 |
| DSC-RDY-C-04 | docs: records slice discovery (F01, F02 numbering, F03) | Owner, SOP for incoming and outgoing letters, retention schedule inputs | #2, DSC-RDY-C-01 |
| DSC-RDY-C-05 | docs: assets and reservations discovery (G01, G02) | Exclusive-resource invariant, QR reference design, owners | #2 |
| DSC-RDY-C-06 | docs: C01 materials and C03 practice policy alignment with AWQS | Rights, practice-versus-summative policy, shared contract with B06 | #14, #16–#21, #8 |
| DSC-RDY-C-07 | docs: fee policy and billing discovery without a gateway (E01, E02) | Fee legal-basis fields, bill lifecycle, scholarship privacy, manual recording | DSC-RDY-C-01, #2 |
| DSC-RDY-C-08 | docs: payment and reconciliation discovery (E03, E04) | Invariants `INV-RDY-C-01…11`, reconciliation option choice, DOKU agreement checklist; no code | DSC-RDY-C-07 |
| DSC-RDY-C-09 | docs: student activities and achievements discovery (K01, Q01, Q03) | Consent model, publication rules, roles | #8 |
| DSC-RDY-C-10 | docs: canteen discovery without stored value (H01–H04) | Legal reading of limits and subsidy, allergen flag design | DSC-RDY-C-07 |
| DSC-RDY-C-11 | docs: whistleblowing and integrity discovery (R02, R03) | Insider-threat options, receiver role, retention | DSC-RDY-C-01 |
| DSC-RDY-C-12 | docs: restricted student affairs discovery (K02–K04) | Authority, sealed-note design, safeguarding path; needs a school delta of the AWBMS privacy analysis | #2 |
| DSC-RDY-C-13 | docs: reports and exports control design (L01–L03) | Export job model, small-cell rule, source dependencies | at least one source slice |

## 9. Blocker register

Owners are roles. All rows are `BLOCKED` until the stated condition is met.

| ID | Blocker | Evidence | Owner (role) | Unblocked by | Affected issues |
| --- | --- | --- | --- | --- | --- |
| BLK-RDY-C-01 | Legal mandates for fees, payments, e-signature, archives, whistleblowing, labour, tax, food safety, donations and official reporting are not verified | Section 2, "Not located or not fetched" | Legal counsel | `SLC-RDY-C-01` entries verified from primary sources | #9, #10, #11 |
| BLK-RDY-C-02 | No payment mandate, provider agreement or tested contract exists for DOKU | VF-RDY-C-02, VF-RDY-C-03; `REF-20` | Foundation treasurer; legal counsel | Signed agreement and sandbox-tested contract recorded | #9 |
| BLK-RDY-C-03 | AWBMS has no ledger capability (PRD Won't have: custody or ledger) and the provider port is outline only | VF-RDY-C-01; `BLK-ADM-17` | AWBMS maintainers | AWBMS decision admitting a ledger and provider port | #9 |
| BLK-RDY-C-04 | No process owner is named for any capability in groups C, E, F, G, H, K, L, Q, R, S, T | Section 6, all rows `PENDING` | Repository owner with school heads | Named roles accepting each process | #9 |
| BLK-RDY-C-05 | Capabilities absent from AWBMS v1 limit most slices to `L3` or `L4` | `BLK-FND-01`; `BLK-ADM-04`, `-05`, `-06` | AWBMS maintainers; repository owner | Admission decisions per capability | #9 |
| BLK-RDY-C-06 | Whistleblowing design cannot guarantee reporter confidentiality against operator and administrator access; no insider-threat analysis | Section 6.1 | Foundation board; security reviewer | Chosen option (OPT-RDY-C-03A…D) and reviewed threat model | #9, #10 |
| BLK-RDY-C-07 | Counselling and safeguarding authority and reporting duties are unverified; AWBMS privacy analysis does not cover them | `BLK-ADM-16`; VF-RDY-C-07 metadata only | Designated safeguarding lead; legal counsel | Verified duties; school delta of the AWBMS privacy analysis | #9 |
| BLK-RDY-C-08 | Legal reading of canteen limits and subsidies (stored-value risk) is missing | Section 5.6 | Legal counsel | Written reading recorded in the register | #9 |
| BLK-RDY-C-09 | Private, rights-controlled learning media is not in the AWBMS contract | `BLK-ADM-15` | AWBMS maintainers | Admitted private-media capability | #9, #14 |
| BLK-RDY-C-10 | S01 consumer binding and parity are not established | `BLK-ADM-12`, `BLK-ADM-14`, `BLK-ADM-20` | Frontend maintainers; AWBMS maintainers | Consumer ADR and parity evidence | #9 |
| BLK-RDY-C-11 | No integration register, data-processing terms or kill-switch policy for any provider (email, channels, government data, signature) | Section 4, `CTL-RDY-C-07` | Platform owner; data-protection lead | `SLC-RDY-C-03` register with entries | #9, #11 |
| BLK-RDY-C-12 | Retention schedules per record class are not set | `BLK-ADM-16`; `CTL-RDY-C-10` | Records officer; legal counsel | Approved schedules | #9, #10 |
| BLK-RDY-C-13 | Key management for signatures and credentials and secret handling for school configuration are unspecified | Rows F02, Q04, T02 | Platform operator; security reviewer | Key-management decision record | #9, #11 |
| BLK-RDY-C-14 | Whether public-fund rules (BOSP Article 66(1)(d), (e)) constrain how an AWSS service is paid for is unknown for each school | VF-RDY-C-05 | School finance head; legal counsel | Written reading per school type | #9 |
| BLK-RDY-C-15 | Point-of-sale and records behaviour when the network is down has no authority rule | VF-RDY-C-02; `BLK-ADM-11` | Repository owner; AWBMS maintainers | Offline-authority ADR (issue #11) | #9, #11 |

## 10. Decision options for the owner (candidates; none is decided)

| ID | Question | Options (recommended first where a recommendation is given) | Consequence of the option |
| --- | --- | --- | --- |
| OPT-RDY-C-01 | Which slice discovery starts first | (a) R01 legal register, then S01; (b) S01 first; (c) E-group first; (d) all in parallel | (a) clears `UNVERIFIED` items early and costs no money risk; (b) shows value sooner but its privacy review still needs R01 |
| OPT-RDY-C-02 | Reconciliation approach | (a) 02B for the pilot, 02C always, 02A as target (SELECTED by DEC-011, 2026-12-10); (b) 02A from the start; (c) 02B only (letters refer to OPT-RDY-C-02A, 02B and 02C in section 5.3) | (a) needs no bank integration at first; (b) strongest but adds a bank data flow |
| OPT-RDY-C-03A | Whistleblowing channel (no recommendation before a threat model) | Interim: existing external or official channel plus a minimal referral register in AWSS | Avoids the insider problem inside AWSS; channel legitimacy `UNVERIFIED`; the register is itself sensitive metadata; lowest-risk interim |
| OPT-RDY-C-03B | Whistleblowing channel | In-platform, application-level encryption and split key custody, after a threat model | Raises the cost of operator access but not against an operator controlling deployed code; needs key management (`BLK-RDY-C-13`) |
| OPT-RDY-C-03C | Whistleblowing channel | In-platform, strict access and audit only | Leaves operator and administrator access in place |
| OPT-RDY-C-03D | Whistleblowing channel | Independent third party, or a separate instance run independently of the platform operator | Strongest independence; adds a contract and a data-processing question |
| OPT-RDY-C-04 | Canteen funding model | (a) postpaid bills and cash recording, no balances; (b) per-transaction payment through group E; (c) prepaid wallet only after a legal mandate | (a) avoids stored value; (b) depends on E03; (c) blocked today |

## 11. Acceptance criteria of issue #9

| Clause | How this document addresses it | Status |
| --- | --- | --- |
| Given settlement is not the same as a payment attempt, then reconciliation is determined | Section 5.1 separates attempt, confirmed payment and settlement; section 5.2 gives invariants; section 5.3 gives reconciliation options with a recommendation | Addressed as a CANDIDATE; owner chose OPT-RDY-C-02 (a) in DEC-011 |
| Given sensitive data, then export and portal are default deny | `CTL-RDY-C-01`, `CTL-RDY-C-02`, `CTL-RDY-C-03`; capability rows L01–L03 | Addressed as a CANDIDATE; threat model `NOT_RUN` |
| Given an integration without permission, then it is deferred | `CTL-RDY-C-07`; E03, F02 signature, S03, S04, Q04 and Q05 marked deferred with triggers | Addressed |
| Rebaseline: AWBMS is the sole backend; frontend uses relevant approved AWCMS components only; no dual write, direct database access or legacy runtime dependency; missing upstream prerequisites are explicit blockers | Section 1 and section 6 (foundation columns); section 9 and the `BLK-ADM-nn` references | Addressed |
| Map C/E/F/G/H/K/L/Q/R/S/T to AWBMS ownership and provider ports, outbox and jobs, R2 port | Section 6 foundation columns (`CAP-06`, `CAP-10`, `CAP-07`, `CAP-05`) | Addressed (CANDIDATE) |
| DOKU integration and payments need explicit mandate and tested contract | Section 5.4; `BLK-RDY-C-02` | Addressed; mandate and contract `PENDING` and `NOT_RUN` |
| Scope items: reuse, process, dependency and owner map; DOKU, reconciliation, fee legality, canteen, whistleblowing, HR, media, portal | Sections 5 and 6 | Addressed |
| Scope: split slices into separate discovery issues | Sections 7 and 8 (draft text only) | Addressed; filing is the orchestrator's decision |
| AWQS coordination: map C03 owner, content rights, practice policy, shared contract | Group C, "C03 map" | Addressed; owner `PENDING` |
| Steps: read AGENTS, ADR and owner repositories at HEAD; check existing issues | AWBMS read at 63c018a; issues #2, #9, #14, #16–#21 read | Partly addressed: AGENTS of the owner repositories and AWBMS ADR-0004/0009 and the AWSES guide were not separately read here (`NOT_RUN`) |
| Steps: review with process owners and security | Not held | `PENDING` |
| DoD: sources and versions recorded | Header and section 2 | Addressed |
| DoD: applicable checks succeed | Documentation checker result is recorded in the delivery report, not claimed here | `PENDING` |
| DoD: human review per authority; one issue, branch, PR; `Closes #9` | Independent agent review and PR are outside this file. The PR uses `Refs #9` per DEC-003, because process-owner, security and human review need real human activity | `PENDING` |
| DoD: no claimed test or approval; no private data | No test, approval or compliance is claimed; synthetic and public sources only | Addressed |
| Dependency #2 done or blockers lawfully dispositioned | #2 analysis read; its blockers are cited | Addressed; #2 acceptance `PENDING` |

## 12. What this document does not claim

- It does not claim that any gate, review, usability test, sandbox test, benchmark or legal review has taken place or passed.
- It does not claim that DOKU is available to any school, that it has been or will be contracted, or that its documentation matches a signed product.
- It does not claim that any fee, levy, subsidy, donation, whistleblowing arrangement, HR process or canteen model is lawful; it records which rules were read, which were not, and that applicability is unverified.
- It does not claim that BOSP or any other regulation applies to a school, or that AWSS complies with it.
- It does not decide AWBMS scope, module placement or admission; DEC-006 gives a placement direction and the AWBMS maintainers decide admission.
- It does not claim that a role named here has accepted a process, or that any data class assignment has been reviewed by a privacy officer.
- It does not authorise implementation, schema, contract freeze or any integration.
- Numbers (windows, thresholds, retention, cohorts) are not set; wherever one is needed the text says it is set by the owner.

## Changelog
- v0.2.1 (2026-12-10): record owner decisions DEC-008…DEC-011.
- v0.2.0 (2026-12-10): independent review fixes F9-01…F9-13. Settlement evidence corrected to the DOKU Settlement Report (Transaction Report is not settlement evidence; one-year retention); payment state machine gains late-notification and refund states; Article 66/69 framing and data-class legend aligned with VF-RDY-C-05 and -06; identifiers renamed to the `…-RDY-C-nn` scheme (`VF-RDY-C`, `CTL-RDY-C`, `INV-RDY-C`, `SLC-RDY-C`, `DSC-RDY-C`, `OPT-RDY-C-01…04`); `INV-RDY-C-11` (replay) and `VF-RDY-C-09` added; whistleblowing options widened to four without a premature recommendation; DEC-006 and ADR-0002 linked; AWBMS identifiers qualified; ten long table cells shortened; acceptance statuses corrected; PR uses `Refs #9`.
- v0.1.0 (2026-12-10): first draft for issue #9, changeset `RDY-C`. Capability map for 48 capabilities in 11 groups; payments, reconciliation, fee legality and canteen chapter; whistleblowing controls; proposed slices `SLC-RDY-C-01…14`; discovery issue drafts `DSC-RDY-C-01…13`; controls `CTL-RDY-C-01…19`; invariants `INV-RDY-C-01…10`; blockers `BLK-RDY-C-01…15`; options `OPT-RDY-C-01`, `OPT-RDY-C-02`, `OPT-RDY-C-03A…D`, `OPT-RDY-C-04`. Evidence at AWBMS 63c018a and AWSS e1d05d4.
