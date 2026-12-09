# Upstream issue for `ahliweb/awbms`

Version: v0.2.2 | 2026-12-10 | Status: Filed 2026-12-10 as ahliweb/awbms#136; disposition request 4 added the same day (https://github.com/ahliweb/awbms/issues/136#issuecomment-7566434896); closed 2026-12-10 (2026-12-09T21:53:38Z) with a maintainer disposition recorded in [AWBMS ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) (candidate path accepted; request 4 not addressed) | Issue #2 | Lifecycle step: 1

Document Changeset: ADM-01

Evidence baseline: AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (read 2026-12-09); AWSS `main` e1d05d4.

This file holds the text of **one** issue for the `ahliweb/awbms` tracker. On 2026-12-10 the repository owner chose to file it ([DEC-007](../DECISIONS.md#decisions)) after choosing `ADM-OPT-1` as the AWSS placement direction ([DEC-006](../DECISIONS.md#decisions), [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md)). The text below the first rule is written to be copied into the issue unchanged. It asks the AWBMS maintainers only for dispositions. Whether and when they answer, and what they decide, is theirs.

Before filing, replace each placeholder `<AWSS-COMMIT>` with the commit of `ahliweb/awss` that contains the evidence document, so that every link is a permalink. When the issue is filed, its number is recorded on AWSS issue #2 and in the next revision of this file.

---

## Title

`[Admission / post-v1] Disposition request: AWSS school-domain modules as internal AWBMS modules after v1 Gate 9 (PD-22)`

## Body

### Context

`ahliweb/awss` (AWSS, AhliWeb Smart School) is a public specification and coordination repository for a multi-school programme: 94 candidate capabilities in 21 groups (institution and admission, academic and assessment, learning, guardian access, finance, records, assets, canteen, library, health, student affairs, reporting, boarding, mosque and religious services, activities, integrity, public website, platform, AI). It contains no product code.

The AWSS owner direction of 2026-12-08 makes AWBMS the **sole target system of record** for AWSS. AWCMS-family repositories supply frontends only. There is no second backend, no direct database access from clients, no permanent dual write and no automatic fallback backend.

On 2026-12-10 the AWSS owner chose, as the **AWSS placement direction**: school-domain modules are *candidate internal AWBMS modules*, owned by AWBMS maintainers and opened only after the AWBMS v1 platform Gate 9; AWSS stays specification and coordination. This is AWSS's direction only. It is not an AWBMS admission, it does not bind AWBMS, and it adds nothing to v1. The AWSS owner accepted two consequences: school delivery depends on AWBMS maintainer capacity, and children's data would enter AWBMS and would need coverage in the AWBMS threat model and data-protection impact assessment.

AWSS issue ahliweb/awss#2 reconciled this direction with AWBMS at `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (read 2026-12-09). Evidence document: `https://github.com/ahliweb/awss/blob/<AWSS-COMMIT>/docs/admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md`; decision record: `https://github.com/ahliweb/awss/blob/<AWSS-COMMIT>/docs/ADR-0002-SCHOOL-DOMAIN-ADMISSION.md`.

Findings that concern this repository:

- v1 is the sixteen capabilities `CAP-01`…`CAP-16` ([PRD §4](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/product/AWBMS-PRD.md)); none is a school capability, and the contracts, ERD and authorization matrix at the pin contain no school persona, role, table or path.
- `PD-22` keeps module admission internal and names "revisit when a derived product needs AWBMS" ([ADR-0009](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md)). The AWSS direction above stays on the internal side of `PD-22`.
- No existing issue covers school-domain admission. #67 (closed) produced CBT and payment research and states that CBT is not admitted into v1 by that note.

### What is asked — and what is not

**Not asked:** no expansion of v1, no change to any accepted ADR, `PD-` value or gate, no code, no module, table or path, and no timeline. The v1 Gate 9 work in #124 is unaffected.

**Requested dispositions (for AWBMS maintainers, at a time they choose):**

1. **Admission path.** Do AWBMS maintainers accept, as a candidate path, internal admission of school-domain modules after the v1 platform Gate 9, owned by AWBMS maintainers and opened through a post-v1 PRD delta and ADR? Answer: accepted as a candidate, declined, or deferred to a named milestone. If the maintainers prefer another path, state it; AWSS does not request one.
2. **Milestone.** Name the AWBMS milestone at which such an admission could be opened (for example, the recorded v1 Gate 9 outcome in #124), or state that none can be named yet.
3. **Prerequisite triage.** For each prerequisite below that carries a question, record one of: planned in a named wave or milestone, candidate for later admission, or out of scope for AWBMS.
4. **Federated sign-in (`OQ-01`), added the same day as an issue comment.** AWSS uses one AWBMS tenant per school (DEC-008), and a guardian with children in different schools, possibly of different foundations, must have exactly one identity: one login account, one password and one second factor, federated to a principal in each school tenant (DEC-012). Would AWBMS answer `OQ-01` (is federated sign-in in v1, using the provisional tables `TBL-016` and `TBL-017` kept by ADR-0014 group D) with yes, or admit it post-v1, so that one identity realm can link one guardian account to principals in several tenants? Please also record how step-up and second factor, revocation (`REQ-006`) and per-tenant session binding (ADR-0016) apply to a federated subject. Not asked: no change to ADR-0014 group A, no global identity table, no cross-tenant data read, no v1 scope change beyond what AWBMS decides for `OQ-01`. AWSS blocker IDs: `BLK-ADM-09` and `BLK-ADM-10`; see ADR-0003.

### Missing prerequisites (IDs from the AWSS register)

The AWSS blocker register is section F of the evidence document. `BLK-ADM-04`, `-05` and `-06` are the per-capability breakdown of the AWSS foundation blocker `BLK-FND-01` ([Master Blueprint](https://github.com/ahliweb/awss/blob/<AWSS-COMMIT>/docs/MASTER-BLUEPRINT.md)): foundations that AWBMS v1 excludes, which AWSS cannot take from AWCMS because AWSS forbids an AWCMS runtime dependency.

| AWSS ID | Prerequisite | AWBMS evidence at the pin | Question for AWBMS |
| --- | --- | --- | --- |
| `BLK-ADM-02` | Post-v1 admission track for a school domain | PRD §2, §13; Blueprint §8.3 | Is there, or will there be, a post-v1 admission process and milestone? |
| `BLK-ADM-03` | Platform readiness: no module, HTTP app or migrations; v1 Gate 9 pending | README; `Cargo.toml`; #124 | None beyond tracking; AWSS waits on #124 |
| `BLK-ADM-04` | Workflow and approval, reporting and projections, form drafts (part of `BLK-FND-01`) | Blueprint §8.3; PRD §11 | Will these be admitted as AWBMS platform capabilities after v1? |
| `BLK-ADM-05` | Notification beyond email: push, messaging (part of `BLK-FND-01`) | Blueprint §8.3 (`push_delivery`) | Same question |
| `BLK-ADM-06` | Inventory, procurement, booking, HR, tax, CRM, channel capabilities (part of `BLK-FND-01`) | Delta research §3 (deferred descriptors) | Which, if any, are AWBMS platform candidates? |
| `BLK-ADM-07` | School contracts and a consumer-usable mock | Step 8 status; ADR-0018 A2 | Will admitted modules follow the step 8 conventions and the same mock approach? |
| `BLK-ADM-08` | Session model for native clients (no server-side broker) | ADR-0016 group A and its revisit trigger | Does a native persona app count as "a consumer that cannot run a server-side broker"? |
| `BLK-ADM-09` | Student, guardian and teacher personas, roles, attributes; guardian–child relation; minors' data class | PRD §3; matrix §3.2; ADR-0015 group D | Would identity extensions for these belong to `CAP-03` or to a school module? |
| `BLK-ADM-10` | Organisation hierarchy; tenant model for multi-school foundations | ERD scope table (offices not modelled); ADR-0014 group A | AWSS chose one tenant per school (DEC-008); does AWBMS see a conflict with ADR-0014 group A? |
| `BLK-ADM-11` | School workload (CBT peaks) and deployment topology (school edge, offline) | PRD §8; `OD-05`; CBT research | Would a school workload profile and a deployment exception ADR be considered after v1? |
| `BLK-ADM-14` | Consumer validation and parity | Step 4 §5 (`SC-1`…`SC-5`); `VG-05` | None beyond tracking |
| `BLK-ADM-15` | Private, rights-controlled media for learning content | OpenAPI (`visibility: private` only on blog schemas) | Is private media delivery an AWBMS platform candidate? |
| `BLK-ADM-16` | Threat model and DPIA coverage for children's, health and safeguarding data; school retention classes | #63; `PD-11` | Would a school delta be reviewed in AWBMS step 3 or in the admission? |
| `BLK-ADM-17` | Payments, ledger and tax | CBT and payment research; PRD §11 | Is a payment or ledger capability ever in AWBMS scope? |
| `BLK-ADM-18` | AI capability | PRD §4: no AI capability in `CAP-01`…`CAP-16` | None now; recorded for completeness |
| `BLK-ADM-20` | Legacy baseline refresh before `VG-05` | ADR-0012; #98 | None beyond tracking |

### Suggested closing criteria

- Given this request, when AWBMS maintainers review it, then each of the four requested dispositions is answered with a recorded outcome (accepted as a candidate, declined, or deferred to a named milestone), without changing v1 scope or any gate.
- Given the prerequisite table, then each row that asks a question has a disposition: planned (with wave or milestone), candidate for later admission, or out of scope.
- Given any answer, then no AWBMS module, table or path is created by this issue.

### References

- AWBMS at `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`: [Master Blueprint §8, §14](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-MASTER-BLUEPRINT.md), [validation §10 (`AD-08`, `AD-09`)](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md), [threat model (`THR-032`, `ASM-06`)](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/security/AWBMS-THREAT-MODEL.md), [ADR-0013](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0013-pd-03-v1-slices-are-contract-only.md), [ADR-0016](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0016-step-7-algorithm-decisions.md), [step 8 contracts](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/specs/AWBMS-CONTRACTS-STEP-8.md), [ERD](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/data/AWBMS-ERD-DATA-DICTIONARY.md), [CBT and payment research](https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/research/smart-school-cbt-capacity-online-payment-2026-11-28.md).
- AWSS: ahliweb/awss#2, the two documents linked in the context section, and the [decision register](https://github.com/ahliweb/awss/blob/<AWSS-COMMIT>/docs/DECISIONS.md) (DEC-006).

---

## Note for the filer

- File only after the AWSS PR is merged, so that `<AWSS-COMMIT>` can be the merge commit (or a later commit that contains the evidence document).
- The text is in English. Many AWBMS issues are written in Indonesian; either language may be used. Keep every identifier unchanged in a translation.
- The issue text contains `<AWSS-COMMIT>` four times (evidence document, decision record, Master Blueprint, decision register links); all four are replaced by the same commit.

## Changelog

- v0.2.2 (2026-12-10): record AWBMS ADR-0022 disposition (ahliweb/awbms#136): status line, closure, and the disposition (decisions 1–3 only; request 4 and `OQ-01` not addressed). The issue text below is unchanged as filed.
- v0.2.1 (2026-12-10): status updated to filed (awbms#136); request 4 (`OQ-01`) added; `BLK-ADM-10` question aligned with DEC-008 (FD-05).
- v0.2.0 (2026-12-10), independent review fixes F2-01…F2-11: `BLK-ADM-18` evidence corrected; request 3 limited to rows that carry a question; closing criteria retitled "Suggested"; filing-after-merge note added.
- v0.2.0 (2026-12-10): finalised for `ADM-OPT-1` after the owner decision (DEC-006) and the choice to file (DEC-007); title in the AWBMS tracker style; requested decision 1 reworded as a request for disposition of a candidate path; `BLK-FND-01` mapping added; `BLK-ADM-01` removed (resolved); options 2 and 3 edit notes removed. Not yet filed.
- v0.1.0 (2026-12-09): draft for issue #2, changeset `ADM-01`. Not filed.
