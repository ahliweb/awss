# ADR-0002 — Placement and code ownership of the AWSS school domain

Version: v0.2.1 | 2026-12-10 | Issue #2 | Lifecycle step: 1

Status: Accepted (owner decision 2026-12-10, DEC-006); AWBMS disposition recorded in AWBMS ADR-0022 — candidate path accepted; actual admission PENDING AWBMS v1 Gate 9 and the post-v1 PRD delta

Document Changeset: ADM-01

Evidence baseline: AWSS main e1d05d4; AWBMS 63c018a8b89f8a4cc883194cdf7d15bf2c1e2953 (read 2026-12-09); AWCMS-Astro a197165; AWCMS-Lynx c2932ec; AWCMS-One cf1bfad; AWCMS 0fdd00a.

| Field | Value |
| --- | --- |
| Deciders | Repository owner, 2026-12-10, for AWSS placement direction ([DEC-006](DECISIONS.md#decisions)). The upstream part is decided only by the AWBMS maintainers in their own tracker. |
| Evidence | [AWBMS admission reconciliation and frontend compatibility](admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md) v0.2.0, with every source pinned in its header (AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`, read 2026-12-09) |
| Relates to | [ADR-0001](ADR-0001-RUST-BACKEND.md) (Rust-first, AWBMS sole target system of record); AWBMS `PD-22` ([ADR-0009][awbms-adr-0009]), `AD-08` and `AD-09` ([validation §10][awbms-val]), [ADR-0013][awbms-adr-0013], [ADR-0016][awbms-adr-0016], `THR-032` ([threat model][awbms-threat]) |
| Amends | Nothing. No AWBMS or AWCMS ADR is changed by this record, and no AWSS decision is reopened ([ADR-0001](ADR-0001-RUST-BACKEND.md) and DEC-001 stand). |
| Authorises | Nothing. This record is a placement direction, not an implementation authorisation. Product code needs the applicable AWBMS platform Gate 9 and the school-slice Gate 9; release needs Gate 15. |

## Context

Owner direction of 2026-12-08 makes `ahliweb/awbms` the sole target system of record for AWSS. The AWCMS family supplies frontends only. There is no second backend, no direct database access from clients, no permanent dual write and no automatic fallback backend ([ADR-0001](ADR-0001-RUST-BACKEND.md)).

What the evidence shows at the AWBMS pin (details and labels in the [evidence document](admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md) §A–§C):

- AWBMS is at the specification stage. Steps 1–2 are accepted, step 3 awaits human review, steps 4–8 are drafted with accepted direction decisions. There is no application module, no HTTP application, no migrations and no deployment. The v1 Gate 9 is not decided.
- AWBMS v1 is sixteen capabilities (`CAP-01`…`CAP-16`): the platform kernel plus the content and public-consumer compatibility wave. It contains no school capability, persona, role, table or path.
- `PD-22` (accepted): the derived-application or module developer `P-08` is "Not in v1: module admission stays internal (Blueprint §14); revisit when a derived product needs AWBMS". ADR-0009 lists that situation as a revisit trigger.
- `AD-08`: the module registry is explicit and compile-time, so "adding a module is a code change, by design". `AD-09`: each mutable table has one owning module.
- `THR-032` (in-process derived-module code inherits server privileges) is the one accepted threat, resting on `PD-22`; `ASM-06` requires re-rating and an isolation design if `P-08` enters scope.
- ADR-0013: no AWBMS-owned screen in v1; consumers carry obligations. ADR-0016: consumers run a server-side session broker.
- Most AWSS groups need foundation capabilities that AWBMS v1 does not plan (workflow, reporting, push notification, inventory, procurement, booking, HR, tax, CRM, payments, AI), and every group needs new school-domain modules.

Issue #2 must obtain an explicit disposition for school-domain admission and code ownership, without expanding AWBMS v1 and without an independent backend.

## Options

- **`ADM-OPT-1` — Internal admission into AWBMS after the v1 foundation.** The owner records now that school-domain modules are candidates for internal admission into `ahliweb/awbms`, owned by AWBMS maintainers, opened as a post-v1 scope decision (PRD delta and ADR on the AWBMS side) after the AWBMS v1 platform Gate 9. AWSS remains specification and coordination. Nothing is added to v1.
- **`ADM-OPT-2` — AWSS as a derived application with its own Rust code on AWBMS.** AWSS, or a separate product repository, owns Rust school modules built on the AWBMS kernel. AWBMS must revisit `PD-22`, re-rate `THR-032`, design isolation and expose a stable extension surface that does not exist today. The owner must rule whether a separately deployed derived backend is compatible with "no second backend".
- **`ADM-OPT-3` — Defer placement to a named AWBMS milestone.** No direction is recorded now. AWSS writes placement-neutral candidate specifications. The decision is taken when the AWBMS v1 Gate 9 outcome is recorded in ahliweb/awbms#124.

Considered and excluded: a fork of AWBMS or an independent Rust backend, the AWCMS backend (now or as fallback), a backend derived from the awcms-one template (its ADR-0024 makes derived applications own their backend), mixed backends with dual authoritative writes, and adding school modules to AWBMS v1. The reasons are in §D.1 of the evidence document; the first four contradict the owner direction, and the last contradicts the accepted AWBMS v1 definition (`OD-09`) and issue #2.

## Assessment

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
| Compatibility | Consistent with `PD-22`, `AD-08`, ADR-0013, `VG-15` and the owner direction. Frontends still need AWBMS consumer decisions. | Conflicts with `PD-22` as accepted and with the compile-time registry unless AWBMS publishes crates; the owner direction must be interpreted. | Compatible with everything because it decides nothing. |
| Operational complexity | One deployment, one migration ledger, one backup and restore, one on-call; school tenants share AWBMS operations (`OD-05`) unless an exception ADR is approved. | Two deployments or composition pipelines, two release trains, coordinated migrations; recovery evidence (`VG-12`) per deployment. | None added now. |
| Long-term implications | AWBMS becomes the school system of record; a later split is a module extraction, which the architecture plans for (`AD-07`). | Sets the ecosystem precedent for `P-08`; hard to reverse once school data lives in the derived deployment. | Time cost; risk of a de facto decision by whoever builds first. |

## Recommendation (as proposed on 2026-12-09; kept as the record)

`ADM-OPT-1` was recommended, with `ADM-OPT-3` as the fallback if the owner or the AWBMS maintainers were not ready to accept a direction. `ADM-OPT-2` was not recommended. The owner selected `ADM-OPT-1` on 2026-12-10 (see Decision).

Reasoning:

1. `ADM-OPT-1` is the only option that satisfies every decision in force — `PD-22`, `AD-08`, `AD-09`, ADR-0013, `VG-15` and the owner direction — without reopening one; `THR-032` keeps its accepted rating.
2. It does not expand v1. It asks AWBMS for a post-v1 admission track, which the AWBMS Blueprint anticipates (§3, domain-specific products; §8.3, migration "until a later wave or a product need justifies" it).
3. It gives downstream AWSS issues a stable target for their specifications, while every module, table and path remains for AWBMS maintainers to name.
4. Its costs — dependence on AWBMS capacity, children's data entering AWBMS, shared operations — are explicit and have named blockers and owners (`BLK-ADM-02`, `-03`, `-09`, `-11`, `-16`).

## Decision

On 2026-12-10 (Asia/Jakarta) the repository owner answered the standard decision dialog for issue #2 and selected the option "Admission internal AWBMS (Disarankan)", which is `ADM-OPT-1`. The decision is registered as [DEC-006](DECISIONS.md#decisions). The owner also selected "Ajukan sekarang (Disarankan)" for the upstream issue ([DEC-007](DECISIONS.md#decisions)).

**What the decision says.** School-domain modules of AWSS are **candidate internal AWBMS modules**, owned by the AWBMS maintainers and considered only after the AWBMS v1 platform Gate 9 (outcome recorded by AWBMS; ahliweb/awbms#124). AWSS stays specification and coordination: it writes requirements, process, privacy, UX evidence and logical models in AWBMS terms. No school capability is added to AWBMS v1.

**What it means.**

1. It is AWSS's **placement direction**. It tells downstream AWSS issues (#3–#12, #14, #16–#21) which target to specify against: modules inside `ahliweb/awbms`, with AWBMS conventions (module declaration, tenant fence, one owning module per table, default deny).
2. The **admission record belongs to the AWBMS maintainers**. Whether, when and how AWBMS opens a post-v1 admission track is theirs to decide through their own process. AWSS has asked for dispositions in one upstream issue (see [the draft](admission/UPSTREAM-ISSUE-DRAFT.md)); the maintainers have since answered (see "Subsequent AWBMS disposition" below), and the status of the admission itself stays `PENDING`.
3. Delivery depends on AWBMS maintainer capacity, and children's data will enter AWBMS, which needs coverage by the AWBMS threat model and data-protection impact assessment (`BLK-ADM-16`). The owner accepted both consequences.

**What it does not mean.**

- It is not an AWBMS admission, not an AWBMS decision and not a commitment by AWBMS maintainers.
- It is not an implementation authorisation: no crate, module, table, path or event is named or created, and code still needs the applicable AWBMS platform Gate 9 and the school-slice Gate 9.
- It does not expand AWBMS v1, and it does not reopen `PD-22` or any other accepted AWBMS or AWSS decision.
- It does not pass any gate and does not settle the sub-decisions that remain open under every option (tenant model, deployment topology and admin-surface ownership, listed in §D.4 of the evidence document, and the native-client session model, `BLK-ADM-08`).

The options, the assessment and the recommendation above are kept unchanged as the record of what the owner chose between.

## Consequences

**Of the chosen option `ADM-OPT-1`:**

- File the [upstream issue](admission/UPSTREAM-ISSUE-DRAFT.md) in `ahliweb/awbms` (the owner selected this on 2026-12-10, [DEC-007](DECISIONS.md#decisions)); its filing and the link to it are recorded on issue #2 and in the next revision of this record.
- AWSS issues #3–#10 write specifications in AWBMS terms but name no crate, table or path as decided; pilot I02 can reach its own Gate 9 only after the AWBMS v1 Gate 9 and an AWBMS admission record for a library module.
- `BLK-ADM-01` (placement undecided) is closed by this decision; `BLK-ADM-02` (AWBMS admission track) and `BLK-ADM-03` (AWBMS v1 Gate 9) stay open and belong to the AWBMS maintainers.

**Of the options not chosen (kept as record):**

- `ADM-OPT-2` would have required an upstream issue asking AWBMS to revisit `PD-22` and `THR-032`, the owner's ruling on "second backend", and no AWSS Rust code until AWBMS published an extension surface and passed its own Gate 9.
- `ADM-OPT-3` would have required an information-only upstream issue and a stop before steps 5–8 freeze, until ahliweb/awbms#124 recorded the v1 Gate 9 outcome.

## What does not change under any option

AWBMS remains the sole target system of record. AWCMS remains a behavioural, security and frozen-compatibility reference, not an AWSS runtime. No client accesses a database directly. No implementation starts before the applicable Gate 9s, and no release before Gate 15.

## Revisit when

- The AWBMS maintainers answer the upstream issue: an acceptance, a decline or a deferral to a named milestone changes the status line of this record.
- The AWBMS v1 Gate 9 outcome is recorded (ahliweb/awbms#124).
- A derived product needs AWBMS (the `PD-22` revisit trigger of ADR-0009) or the owner direction of 2026-12-08 changes.

## References

[Evidence document](admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md); [Decision register](DECISIONS.md); [ADR-0001](ADR-0001-RUST-BACKEND.md); [Master Blueprint](MASTER-BLUEPRINT.md); [upstream issue draft](admission/UPSTREAM-ISSUE-DRAFT.md); AWBMS at `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953`: [PRD][awbms-prd], [Master Blueprint][awbms-bp], [ADR-0009][awbms-adr-0009], [ADR-0013][awbms-adr-0013], [ADR-0016][awbms-adr-0016], [architecture validation][awbms-val], [threat model][awbms-threat].

[awbms-prd]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/product/AWBMS-PRD.md
[awbms-bp]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-MASTER-BLUEPRINT.md
[awbms-adr-0009]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0009-accept-stage-2-prd-owner-decisions-pd-01-22.md
[awbms-adr-0013]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0013-pd-03-v1-slices-are-contract-only.md
[awbms-adr-0016]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/adr/0016-step-7-algorithm-decisions.md
[awbms-val]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/architecture/AWBMS-RUST-ARCHITECTURE-VALIDATION.md
[awbms-threat]: https://github.com/ahliweb/awbms/blob/63c018a8b89f8a4cc883194cdf7d15bf2c1e2953/docs/security/AWBMS-THREAT-MODEL.md

Blockers and acceptance criteria for issue #2: see sections F and G of the evidence document.

## Subsequent AWBMS disposition

On 2026-12-10 the AWBMS repository owner accepted [AWBMS ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) (merge commit `31457d0`), and the maintainers recorded it on ahliweb/awbms#136, which was then closed. Decisions 1–3 of that ADR answer the three requests of this ADR: internal admission of school-domain modules is accepted as a candidate path, opened only after the v1 Gate 9 decision is recorded in ahliweb/awbms#124, through a post-v1 PRD delta and an ADR, with the modules owned by AWBMS maintainers; children's, health and safeguarding data need their own threat-model and data-protection impact assessment pass before any admission; the earliest milestone is the recorded v1 Gate 9 outcome and no later date or wave is named; the prerequisites `BLK-ADM-02`, `-04`…`-11` and `-15`…`-18` are candidates assessed one by one in the PRD delta, while `BLK-ADM-03`, `-14` and `-20` are tracking only (ahliweb/awbms#124, #101, #98). Nothing is admitted, created or scheduled, and AWBMS v1 does not change. The AWSS decision above (`ADM-OPT-1`, DEC-006) is unchanged. The recorded answer is on the [issue #2 comment](https://github.com/ahliweb/awss/issues/2#issuecomment-7567151606); the blocker rows are in the [compatibility document](admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md).

## Changelog

- v0.2.1 (2026-12-10): record AWBMS ADR-0022 disposition (ahliweb/awbms#136): status line, "Subsequent AWBMS disposition" section; the AWSS decision is unchanged.
- v0.2.0 (2026-12-10), independent review fixes F2-01…F2-11: Gate 9 wording aligned with DEC-006; evidence baseline line and pointer to the blocker register and acceptance criteria added.
- v0.2.0 (2026-12-10): owner decision recorded: `ADM-OPT-1` selected (DEC-006), upstream issue to be filed (DEC-007); Status, Deciders, Decision and Consequences sections rewritten; options, assessment and recommendation kept as the record; evidence document v0.2.0. No AWBMS admission, gate or implementation authorisation is claimed.
- v0.1.0 (2026-12-09): proposed for issue #2, changeset `ADM-01`. Three options, eleven-criterion assessment, recommendation; decision pending.
