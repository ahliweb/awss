# ADR-0003 — One identity for a guardian across school tenants

Version: v0.1.2 | 2026-12-10 | Status: Accepted as AWSS direction (requirement and mechanism, owner 2026-12-10, DEC-012); AWBMS realization PENDING (`OQ-01`, ahliweb/awbms#136) | Issue #8 | Lifecycle step: 1
Document Changeset: ID-01
IDs introduced here: `REQ-ID-001…007`, `TST-ID-001…007`, `BLK-ID-01…06`: AWSS guardian-identity requirements, unrelated to AWBMS `REQ-nnn`.
Evidence baseline: AWSS main a185cbd; AWBMS 63c018a8b89f8a4cc883194cdf7d15bf2c1e2953 (read through the object database: ADR-0014, the ERD and data dictionary, the PRD), 2026-12-10.

## Purpose and scope
This ADR records the owner direction that a guardian (parent) of children in different schools has exactly one identity, and the mechanism the owner chose to meet it. It is a requirement and a mechanism direction for AWSS. It is not an AWBMS decision, not an admission, and not an implementation authorisation: whether and when AWBMS provides federated sign-in is the AWBMS maintainers' answer to their open question `OQ-01`, requested in ahliweb/awbms#136 (disposition request 4).

Non-goals: students and staff who work or study in several schools (open, `BLK-ID-04`); the guardian–child verification process (issue #8, `INV-RDY-A-09`…`-12`); any schema, API or code.

Upstream: [DEC-008](DECISIONS.md) (one tenant per school) and the [readiness map](readiness/ACADEMIC-MASTER-DATA-READINESS.md) section 3. Downstream: the D01 slice and the AWBMS admission document ([BLK-ADM-09 and BLK-ADM-10](admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md)).

## Context
- DEC-008 (2026-12-10): every school is its own AWBMS tenant.
- AWBMS ADR-0014 group A (`VERIFIED` at 63c018a): "A principal belongs to **one tenant**. A person working in two tenants has two principals, and there is no global identity table." Alternative A2 (a global person with per-tenant accounts) was rejected there because it needs a global identity table and a cross-tenant second-factor exemption fix.
- AWBMS ADR-0014 group D (`VERIFIED`): the provisional federation tables `TBL-016` (`external_identities`) and `TBL-017` (`auth_providers`) are kept until `OQ-01` ("is federated sign-in in v1?") is answered. The data dictionary marks both as provisional and the OIDC request table as not modelled.
- Without a further decision, DEC-008 would give a guardian with an SD child and an SMP child two principals. The owner instructed that this must not happen (DEC-012; instruction recorded in the register).

## Decision
The owner chose "Login tunggal terfederasi (Disarankan)" (DEC-012). In AWSS terms:
1. A guardian has one account: one credential and one second factor.
2. That account is federated to one principal in each school tenant where the guardian has a verified relation.
3. School data stays isolated per tenant; there is no cross-tenant read and no global person table in AWBMS tenant data. The identity realm necessarily holds one account per guardian across schools; whether it lives inside or outside AWBMS is not decided (`BLK-ID-06`).
4. Each school verifies, and can revoke, the guardian–child relation for its own learners.
5. Open question, not decided: whether and how a client holds a session per school after the single sign-in (`BLK-ID-03`, AWBMS ADR-0016).

## Options considered
| Criterion | (1) Federated single sign-on (chosen) | (2) Global identity in AWBMS (ADR-0014 A2) | (3) Foundation as tenant |
| --- | --- | --- | --- |
| Advantages | One login, tenant isolation kept | One person table, simple linking | One identity inside a foundation |
| Disadvantages | Needs `OQ-01` yes and an identity realm; guardian login depends on realm availability; cross-school linkage is a privacy exposure (`BLK-ID-05`) | Reopens a rejected AWBMS decision | Fails across foundations; reverses DEC-008 |
| Security | Principals stay per tenant; federated second factor and step-up to design; the realm is a shared point of failure and a linkage map | Global table widens the blast radius; cross-tenant second-factor fix needed | One tenant administrator or defect reaches every school |
| Performance | One extra sign-in hop; not measured (`NOT_RUN`) | Single lookup; not measured | No hop; not measured |
| Maintainability | Reuses provisional tables; realm to operate | Large model change | Needs a unit hierarchy AWBMS lacks |
| Scalability | Scales by tenant; realm is shared | Shared table across all tenants | Scales poorly with many schools |
| Accessibility | One sign-in and second factor; fewer steps for the guardian | Same | Fewer steps inside one foundation, two logins across foundations |
| SEO impact | Not relevant: sign-in is not public content | Not relevant | Not relevant |
| UI/UX | Guardian sees one account and picks a school; consent prompt for linkage | One account | One account, but separate logins across foundations |
| Compatibility | Keeps ADR-0014 group A; uses the federation direction of group D | Contradicts group A | Contradicts DEC-008 |
| Operational complexity | Realm operations, recovery and revocation across tenants | Lower for sign-in, higher for isolation proof | Lower |
| Long-term implications | Extendable to staff and students later | Hard to narrow later (ADR-0014) | Blocks multi-foundation use |

Options (2) and (3) are recorded as rejected by the owner for traceability.

## Consequences and candidate requirements
These are CANDIDATES. For `REQ-ID-003`, AWBMS `REQ-006` states no relation coverage. Realm availability, recovery and location are open (`BLK-ID-02`, `BLK-ID-06`). Planned tests `TST-ID-nnn` are `NOT_RUN`.

| ID | Requirement (candidate) | Scenario |
| --- | --- | --- |
| `REQ-ID-001` | The system SHALL let a guardian reach each linked school with one sign-in. | Given a guardian linked in School A and School B, when the guardian signs in once, then each school's data is reachable under a tenant-bound session. (`TST-ID-001`) |
| `REQ-ID-002` | The system SHALL keep a relation revoked in one school from affecting access to another school. | Given links in both schools, when School A revokes the relation, then School A access ends and School B access is unchanged. (`TST-ID-002`) |
| `REQ-ID-003` | The system SHALL end all of a guardian's sessions when the account is deactivated, within 5 seconds (candidate bound from AWBMS `REQ-006`). | Given sessions in two schools, when the account is deactivated at T0, then both sessions are refused at T0+5 s. (`TST-ID-003`) |
| `REQ-ID-004` | The system SHALL NOT reveal a guardian's other-school link without consent, nor give schools matching identifiers for one guardian. | Given no consent, then School A sees no other-school link and no identifier it receives matches one School B receives. (`TST-ID-004`) |
| `REQ-ID-005` | The system SHALL NOT merge or split tenant principals silently during account recovery. | Given a recovery, when it completes, then each school's principal and relation are unchanged and the recovery is audited. (`TST-ID-005`) |
| `REQ-ID-006` | The system SHALL NOT require a guardian to hold more than one credential or second factor to reach linked schools. | Given links in School A and School B, when the guardian enrols a second factor, then it is the only second factor required for both. (`TST-ID-006`) |
| `REQ-ID-007` | The system SHALL NOT link a guardian's existing account to a school principal on an unverified claim alone. | Given an unverified e-mail claim, when linking is attempted, then it is refused until the school verifies the relation. (`TST-ID-007`) |

## Blockers
| ID | Description | Owner | Unblocks when |
| --- | --- | --- | --- |
| `BLK-ID-01` | AWBMS `OQ-01` unanswered; identity realm not provided (see the note below the table) | AWBMS maintainers | An explicit AWBMS answer to request 4 (`OQ-01`), or its assessment in the post-v1 PRD delta |
| `BLK-ID-02` | Second factor and step-up for federated subjects, and revocation per tenant, not designed | AWBMS maintainers; security reviewer | Reviewed design |
| `BLK-ID-03` | Native-client session model undefined (`BLK-ADM-08`) | AWBMS and Lynx maintainers | Native session decision |
| `BLK-ID-04` | Students and staff across schools are outside DEC-012; open question | Repository owner | Owner decision |
| `BLK-ID-05` | Privacy review of the guardian linkage across schools not done | Privacy reviewer; counsel | Reviewed assessment |
| `BLK-ID-06` | Location and operator of the identity realm not decided (inside or outside AWBMS) | AWBMS maintainers | An explicit AWBMS answer to request 4, or the post-v1 PRD delta |

Note on `BLK-ID-01` (2026-12-10): [AWBMS ADR-0022](https://github.com/ahliweb/awbms/blob/31457d01ec922442cafe1fe5ba07e9eb9fd20073/docs/adr/0022-school-domain-admission-path-and-adr-0021-open-items.md) does not mention `OQ-01`, federated sign-in or request 4. It lists `BLK-ADM-09` (guardian identity) only as a candidate for later admission, assessed in the post-v1 PRD delta, and decides nothing about the identity realm. `OQ-01` therefore remains unanswered.

## What this document does not claim
- It does not claim AWBMS will provide federated sign-in, or that any table, protocol or product is chosen.
- It does not claim any test, benchmark or review has been run.
- It does not change AWBMS ADR-0014 and asks for no global identity table.
- It does not authorise implementation.

## Acceptance criteria (issue #8, guardian-identity clause)
| Clause | Status | Evidence |
| --- | --- | --- |
| A guardian with children in two schools has one identity | Recorded as owner decision and candidate requirements; realization `PENDING` | DEC-012; `REQ-ID-001…007` `NOT_RUN`; `BLK-ID-01…06` |

## Changelog
- v0.1.0 (2026-12-10): initial ADR for DEC-012, changeset `ID-01`; `REQ-ID-001`…`005`, `BLK-ID-01`…`05`.
- v0.1.2 (2026-12-10): record AWBMS ADR-0022 disposition (ahliweb/awbms#136): `BLK-ID-01` and `BLK-ID-06` updated; `OQ-01` remains unanswered.
- v0.1.1 (2026-12-10): review fixes FD-01, FD-02, FD-06, FD-07, FD-08, FD-12: realm location caveat and `BLK-ID-06`, session item reworded as open question, `REQ-ID-006` and `007`, `REQ-ID-004` extension, shortened `REQ-ID-003`, fairer comparison cells, ID declaration, acceptance table.
