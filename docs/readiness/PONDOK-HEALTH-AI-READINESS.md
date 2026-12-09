# AWSS Readiness Map: Library, Health, Boarding, Mosque, Religious Services, Bereavement and AI (groups I, J, M, N, O, P, U)
Version: v0.2.2 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #10 | Lifecycle step(s): 1–3 (mapping only)
Document Changeset: RDY-J
Evidence baseline: AWSS main `e1d05d4` (read 2026-12-10); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (read through the local object database, 2026-12-10); the issue #2 analysis (document changeset ADM-01 and [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md); blocker IDs `BLK-ADM-01…20` as read on 2026-12-10, see the #2 pull request for the current state); the I02 documents on main (changesets I02-01…I02-06: PRD, threat and privacy analysis, UX prototype, data and access, contract and mock, Gate 9 review; as read on 2026-12-10); primary legal texts and standards pages fetched 2026-12-10 (section 2.2; independent review fixes F10-01…F10-15 applied). No interview, observation, survey or usability test has been performed.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document maps how ready seven capability groups of the AWSS catalogue are to enter the specification lifecycle: for each of the 31 capabilities it records who would own the process, how sensitive the data is, which legal mandate is needed, which AWBMS foundation it depends on, which invariant protects it, and whether it is a candidate slice, deferred or out of scope. It then groups the capabilities into small vertical slices with a suggested order, proposes discovery issues as draft text, and records the cross-cutting controls for children's data, health, money, religious services and AI.

**Scope.** Groups I (library; I02 is the pilot handled by #3 to #7 and is only mapped here), J (health, UKS, clinic), M (boarding school, "pondok"), N (mosque), O (religious services), P (bereavement) and U (AI gateway, retrieval-augmented generation, service agents). Capability IDs are those of the [Master Blueprint](../MASTER-BLUEPRINT.md).

**Non-goals.** No requirements are frozen here (atomic `REQ-` IDs follow discovery per slice). No screens, tables, APIs, access matrices, code, deployment or implementation issues. No legal advice and no legal conclusion: every legal statement is either `VERIFIED` against a named primary source or `UNVERIFIED`. No change to any ADR. Nothing here authorises implementation: product code needs the applicable AWBMS platform Gate 9 and the slice's own Gate 9, and release needs Gate 15.

**Relationships.**

| Document | Relationship |
| --- | --- |
| [MASTER-BLUEPRINT.md](../MASTER-BLUEPRINT.md) | Upstream. Source of capability IDs `I01…U03`, the group invariants and blocker `BLK-FND-01`. |
| [REFERENCE-VALIDATION.md](../REFERENCE-VALIDATION.md) | Upstream. References `REF-10`, `REF-14`, `REF-21`, `REF-22` are reused directly (this document adds no copy of them); conflicts `CON-12` and `CON-16` apply. |
| [ADR-0001-RUST-BACKEND.md](../ADR-0001-RUST-BACKEND.md) | Upstream. AWBMS is the sole target system of record; AWCMS family supplies frontends only. |
| Issue #2 analysis (ADM-01) | Upstream. Foundation mapping, frontend verdicts and `BLK-ADM-*` are cited, not re-derived. |
| I02 documents (I02-01…I02-06: PRD, threat, UX, data, contract, Gate 9 review) | Sibling. I02 requirements `REQ-I02-001…069`, threats `THR-I02-*`, `DPIA-I02-*` and blockers `BLK-I02-01…` are referenced, not restated. |
| Issues #8, #9, #11 | Sibling readiness maps for other groups; shared cross-cutting concerns are cited by name where they overlap. |
| Per-slice discovery issues (section 6.2) | Downstream, not yet filed. The orchestrator decides whether to file them. |

## 2. Evidence base and method

### 2.1 Reading rules

Owner decision of 2026-12-10 ([DEC-006](../DECISIONS.md) and [ADR-0002](../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md), option `ADM-OPT-1`, as read in the #2 analysis; `BLK-ADM-01` is shown there as resolved): school domain modules are candidate internal AWBMS modules, owned by AWBMS maintainers and admitted after AWBMS v1 Gate 9, with no AWBMS v1 expansion; an upstream admission issue is being filed (the "AWBMS upstream admission issue, linked from #2"). Until AWBMS admits a module every disposition below is a proposal. The AWBMS capability vocabulary used in the registers is the v1 list `CAP-01…CAP-16` (BLK-FND-01). A foundation is "absent" when it is not in v1: `workflow`, `reporting`, push and messaging notification, `inventory`, `booking`, and AI governance. Process owners are named by role only and every owner status is `PENDING`.

Data sensitivity classes: `public`, `internal`, `personal`, `sensitive-in-effect` (not special category in law but harmful if exposed, for example aid recipients or bereaved families), `special-category` (health data and children's data, which UU 27/2022 Art. 4(2)(a) and (e) list as specific personal data, `REF-21`).

Earliest feasible step uses the levels of the #2 analysis: `L1` consumer of the draft AWBMS contract now; `L2` after placement, admission and AWBMS Gate 9 of the wave 1 to 2 contracts; `L3` `L2` plus a non-v1 foundation capability; `L4` `L3` or `L2` plus prerequisites outside AWBMS (legal mandate, clinical authority, provider contract, deployment decision). Lifecycle step in the registers is the earliest step that could start, not a promise.

### 2.2 References checked for this document

References already in the register are cited as `REF-nn`. Sources that are new to this document are local identifiers `SRC-RDY-J-nn` until the orchestrator decides whether to add them to the reference register. "Verified" means the page or file was fetched and read on 2026-12-10 and the stated claim appears in it.

| ID | Source | Status and what it supports |
| --- | --- | --- |
| SRC-RDY-J-01 | [UU 23/2011 Pengelolaan Zakat, BPK database](https://peraturan.bpk.go.id/Details/39267/uu-no-23-tahun-2011) (full text read) | VERIFIED (full text read; details in the note below this table). Status "Berlaku" in the database on 2026-12-10; later amendments not checked (`UNVERIFIED`). |
| SRC-RDY-J-02 | [Constitutional Court (MK) decision 86/PUU-X/2012, PDF](https://peraturan.bpk.go.id/DownloadUjiMateri/84/putusan_sidang_1537_86%20PUU%202012-telah%20ucap%2031%20Okt%202013.pdf) (linked from the BPK page of UU 23/2011; PDF read) | VERIFIED (amar 1.1 to 1.6 read): mosque or musholla administrators, ulama and groups in communities not reached by BAZ and LAZ need only notify the competent official (Art. 18(2)(a), (b)), and are excluded from "Setiap orang" in Art. 38 and 41. Scope needs legal review. |
| SRC-RDY-J-03 | [UU 41/2004 Wakaf, BPK database](https://peraturan.bpk.go.id/Details/40788/uu-no-41-tahun-2004) | VERIFIED for metadata only (enacted 2004-10-27, status "Berlaku"). The text was not read, so who may receive and manage wakaf assets is `UNVERIFIED`. |
| SRC-RDY-J-04 | [UU 17/2023 Kesehatan, BPK database](https://peraturan.bpk.go.id/Details/258028/uu-no-17-tahun-2023) | VERIFIED for metadata only (enacted 2023-08-08, status "Berlaku"). The text was not read, so its rules on health services, school health, health data and licensing are `UNVERIFIED`. |
| SRC-RDY-J-05 | [Permenkes 24/2022 Rekam Medis, BPK database](https://peraturan.bpk.go.id/Details/245544/permenkes-no-24-tahun-2022) (PDF read) | VERIFIED (PDF read; details in the note below this table). Whether a pondok health post or school UKS counts as an "other" facility is `UNVERIFIED`. |
| SRC-RDY-J-06 | [SATUSEHAT platform documentation portal](https://satusehat.kemkes.go.id/platform/docs/id/playbook/) | VERIFIED only that the portal URL responds (HTTP 200); its content is rendered by script and was not machine-verified. Its integration requirements, versions and any FHIR profile were not read: `UNVERIFIED`. |
| SRC-RDY-J-07 | [HL7 FHIR index (v5.0.0 shown)](https://hl7.org/fhir/) | VERIFIED that the specification site exists. Release to use, Indonesian profiles and conformance are `UNVERIFIED`; FHIR is a data-exchange standard and grants no entitlement. |
| SRC-RDY-J-08 | [UU 18/2019 Pesantren, BPK database](https://peraturan.bpk.go.id/Details/122743/uu-no-18-tahun-2019) | VERIFIED for metadata only (enacted 2019-10-15, status "Berlaku"). Duties of pesantren toward boarders (care, safety, facilities) are `UNVERIFIED`. |
| SRC-RDY-J-09 | Indonesian rules on kurban, fidyah, prayer-time calculation, funeral rites and mosque governance; Kemenag and MUI guidance | UNVERIFIED. No primary source was fetched. Religious authority is a human role, not a document this repository can settle (`BLK-RDY-J-08`). |
| SRC-RDY-J-10 | Library law (UU 43/2007) and copyright for digital lending | Carried from the I02 drafts as metadata only; obligations `UNVERIFIED` here (`BLK-RDY-J-15`). |

Notes on the verified legal texts (what the sources say, not legal conclusions):

- UU 23/2011 (`SRC-RDY-J-01`): Art. 5 and 6 establish BAZNAS as the national zakat authority; Art. 17 and 18 provide for LAZ formed with ministerial permission; Art. 28 lets BAZNAS or LAZ also receive infak, sedekah and other religious social funds (whether anyone else may is `UNVERIFIED`); Art. 38 prohibits acting as amil in the collection, distribution or use (pendayagunaan) of zakat without permission of the competent official; Art. 41 sets the penalty for breach of Art. 38. MK 86/PUU-X/2012 (`SRC-RDY-J-02`, amar 1.5 and 1.6) excepts groups, ulama and mosque or musholla administrators in communities not reached by BAZ and LAZ who have notified the competent official. Fidyah and wakaf are not regulated in UU 23/2011.
- UU 27/2022 (`REF-21`): Art. 4(2) lists health data and children's data as specific personal data; Art. 10(1) gives a right to object to decisions based solely on automated processing, including profiling, with legal or significant effect; Art. 20(2) lists six lawful bases (explicit consent, contract, legal obligation, vital interest, public interest or public service, other legitimate interest); Art. 25(2) requires parent or guardian consent for children's data per law; Art. 34(2) requires a data protection impact assessment for, among others, automated decisions with significant effect, specific personal data and new technology.
- Permenkes 24/2022 (`SRC-RDY-J-05`): Art. 3(1) obliges every health service facility ("Fasilitas Pelayanan Kesehatan") to run electronic medical records; Art. 3(2) lists independent practices, puskesmas, clinics, hospitals, pharmacies, health laboratories, balai, and other facilities set by the Minister. UKS is not named in the list; that is a reading of the list, not a legal conclusion, and the "other facilities" item leaves the question open. Art. 3 imposes a duty on those facilities; it does not say who may offer RME or FHIR exchange.

Reused from the register: `REF-21` (UU 27/2022; its page was also read for the articles above), `REF-10` (NIST AI RMF, whose page was read on 2026-12-10 and describes four functions, Govern, Map, Measure and Manage; and the OWASP Top 10 for Agentic Applications 2026, whose page lists ASI01 to ASI10: goal hijack, tool misuse, identity and privilege abuse, supply chain, code execution, memory and context poisoning, inter-agent communication, cascading failures, human-agent trust exploitation, rogue agents) used only as vocabulary, and `REF-14` (WHO and UNESCO school health implementation guidance, eleven priority areas; guidance for systems, not a statement of what an Indonesian school may do clinically). Reused without re-verification: `REF-08` (ISO/IEC 42001, `UNVERIFIED-BY-AUTOMATION`), `REF-22` (PP 17/2025 child protection in electronic systems; applicability review pending).

## 3. Readiness summary

| Group | Capabilities | Highest sensitivity | Earliest level | Headline readiness (CANDIDATE) |
| --- | --- | --- | --- | --- |
| I Library | I01–I05 | personal (children) | `L2` (I01, I02, I03); `L3` (I04, I05) | Most ready of the seven: I02 pilot is being specified; I01 and I03 follow it. |
| J Health | J01–J05 | special-category | `L4` | Not ready. Mandate for UKS versus clinic is unverified; only non-clinical UKS slices are candidates, and only after a legal and health-authority review. |
| M Boarding | M01–M06 | special-category (children, care) | `L3` | Ready for discovery. Needs guardian–child relation and a tenant decision for pondok. |
| N Mosque | N01–N04 | personal; public timetable | `L2` (N02); `L3`; `L4` (N04) | Public timetable is the lowest-risk slice of all groups. |
| O Religious services | O01–O05 | sensitive-in-effect; money | `L3`; `L4` (O02) | O04 coupon is a small candidate. O02 is blocked on a collection mandate. |
| P Bereavement | P01–P03 | sensitive-in-effect | `L3` | P02 is a candidate for discovery; P01 (contributions) is deferred because of money. |
| U AI | U01–U03 | derived from inputs | `L4` | Not ready. AI governance is absent upstream (`BLK-ADM-18`). Discovery of governance only. |

Common precondition for every row: AWBMS-side admission of school domain modules (`BLK-ADM-02`; placement `BLK-ADM-01` is resolved in the #2 analysis) and AWBMS platform readiness (`BLK-ADM-03`). This document records them once, as `BLK-RDY-J-02`, and does not repeat them in each row.

## 4. Process-owner and legal-basis split

The issue asks for the readiness to be split per process owner and legal basis. The table names the role that would own each process, the legal basis candidates (UU 27/2022 Art. 20(2), `REF-21`) and the sector mandate that must be established separately. For any child's data, parent or guardian consent under Art. 25(2) applies in addition to the Art. 20(2) basis chosen. Every owner is `PENDING` (no person or institution is identified); every legal basis is a candidate for the privacy or legal reviewer to decide, not a decision.

| Process domain | Process owner role (PENDING) | Personal-data basis candidates | Sector mandate and status |
| --- | --- | --- | --- |
| Library (I) | Pustakawan sekolah (school librarian) | Public service or legitimate interest; guardian consent for children's reading data | Library law `UNVERIFIED` (`SRC-RDY-J-10`) |
| UKS (J01–J03) | Pembina UKS appointed by the head of school | Guardian consent (children, health); vital interest for emergencies | Whether UKS activity needs health-authority involvement: `UNVERIFIED` (`BLK-RDY-J-03`) |
| Clinic and RME (J04, J05) | Penanggung jawab fasilitas pelayanan kesehatan (person responsible for a licensed facility) | Legal obligation; health-service basis | Art. 3 of Permenkes 24/2022 obliges listed facility types to run RME (`VERIFIED`); whether a tenant is such a facility, and its licence, are `UNVERIFIED` |
| Boarding (M) | Pengasuh or mudir of the pondok | Guardian consent; contract with guardian; vital interest | UU 18/2019 duties `UNVERIFIED` (`SRC-RDY-J-08`) |
| Mosque (N) | Ketua takmir (mosque committee chair) | Consent of committee members; public timetable needs none | Mosque legal status and governance: `UNVERIFIED` |
| Zakat, wakaf, infak (O02) | Authorised amil body (BAZNAS, LAZ, or a notified mosque committee, as law allows) | Consent; legal obligation toward the supervising body | Zakat: UU 23/2011 Art. 5, 6, 17, 18, 38, 41 as read by MK 86/PUU-X/2012 `VERIFIED`; infak and sedekah: Art. 28 (BAZNAS or LAZ); fidyah and wakaf `UNVERIFIED` |
| Kurban (O03), Ramadan (O01), Eid (O05) | Panitia (event committee) under the mosque or foundation | Consent; legitimate interest for logistics | Religious rules `UNVERIFIED` (`BLK-RDY-J-08`) |
| Coupon (O04) | Panitia, with the foundation as controller | Consent or legitimate interest; minimal data | None specific for a coupon as such. If the coupons distribute zakat, Art. 38 (distribution, use) and `BLK-RDY-J-06` apply |
| Bereavement (P) | Pengurus kematian (community bereavement committee), mosque or RT/RW role | Consent of the family; vital or legitimate interest | AWSS does not issue or certify any death document; which authority issues them is `UNVERIFIED` (`BLK-RDY-J-10`) |
| AI (U) | AI governance owner and data protection officer role, both to be named | Per use case; consent for children's data; DPIA mandatory for high-risk cases (Art. 34(2)) | No AI-specific Indonesian rule verified; REF-10 vocabulary only |

## 5. Capability registers

Each group has two tables. The first gives ownership, sensitivity, mandate and disposition; the second gives dependencies and the key control. `Foundation deps` uses AWBMS capability numbers where the capability exists in v1 and "absent: name" where it does not. Blocker IDs `BLK-RDY-J-nn` are in section 8; `BLK-ADM-*` are from the #2 analysis; `BLK-I02-*` are from the I02 drafts.

### 5.1 Group I: library

Disposition for I02 is "pilot, handled by #3 to #7": it is mapped here and no requirement is restated. Its documents define `REQ-I02-001` (one active loan per copy) to `REQ-I02-069`.

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I01 | Catalogue, acquisition, copy identity | Pustakawan (PENDING) | internal | None identified | candidate slice (after I02) | 2 (`L2`) | 01, 02, 15 |
| I02 | Circulation and membership | Pustakawan (PENDING) | personal (children) | UU 27/2022 Art. 25(2) for minors | pilot, handled by #3–#7 (map only) | 2 (in progress) | `BLK-I02-01…`, 02 |
| I03 | OPAC and digital rights | Pustakawan (PENDING) | public; rights metadata | Copyright for digital items `UNVERIFIED` | candidate slice for the public OPAC; digital lending deferred (needs private media, trigger: `BLK-ADM-15` resolved and rights reviewed) | 2 (`L2`) | 02, 15 |
| I04 | Stocktake, kiosk, library network | Pustakawan, school leader (PENDING) | internal; kiosk device risk | None identified | deferred (needs inventory, device and multi-school sharing decisions; trigger: I02 Gate 9 and an inventory admission). No library size target exists; any figure is `(set by owner; not yet set)` | 1 | 02, 15 |
| I05 | Literacy programmes and search | Pustakawan, teachers (PENDING) | personal (reading history) | Purpose limitation (`REQ-I02-025`) | deferred (needs reporting; no recommendations or profiling without U governance; trigger: reporting admitted) | 1 | 02, 12 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| I01 | CAP-03, CAP-05, CAP-10 | Catalogue import formats (MARC) `UNVERIFIED` (`REF-17`) | Copy identity is unique per school; no cross-school copy. |
| I02 | CAP-03, CAP-05, CAP-06 | None | One active loan per copy; duplicate retry returns the same result. |
| I03 | CAP-10, CAP-15 (public projection; candidate, confirm at discovery) | OAI-PMH or similar `UNVERIFIED` | OPAC shows availability only; no member identity in any response, cache or log. |
| I04 | CAP-03; absent: inventory, reporting | Scanner hardware | Stocktake corrections are audited adjustments, never silent edits. |
| I05 | CAP-03; absent: reporting | None | Aggregates only; no individual reading data used for discipline, grading or counselling. |

### 5.2 Group J: health, UKS and clinic

**UKS (Usaha Kesehatan Sekolah, school health programme) is not a clinic.** This map never claims diagnosis, treatment, prescribing, dispensing or clinical record-keeping for UKS or Poskestren (pesantren health post). Section 7.4 sets out the mandate map; here the dispositions only keep non-clinical activity as candidates.

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J01 | Health programmes and screening schedule (participation, referral outcome) | Pembina UKS (PENDING) | special-category | Authority for who may screen: `UNVERIFIED` | candidate slice, schedule and participation only, no results beyond a referral flag; results deferred (trigger: DPIA and health-authority review) | 2 (`L4`) | 03, 04, 05 |
| J02 | UKS visit register and referral handoff | Pembina UKS (PENDING) | special-category | Boundary between first aid and care: `UNVERIFIED` | candidate slice, non-clinical event log and guardian notification; no diagnosis fields | 2 (`L4`) | 03, 04, 05, 02 |
| J03 | Poskestren and sanitation (inspection checklists, water, waste) | Pengasuh with a health volunteer (PENDING) | internal (facility); special-category if linked to people | Poskestren status `UNVERIFIED` | candidate slice for facility-only sanitation checklists with no personal data; person-linked data deferred | 2 (`L3`) | 02, 03 |
| J04 | Clinic, electronic medical record, FHIR exchange | Penanggung jawab fasilitas (PENDING) | special-category | Art. 3 (`VERIFIED`, `SRC-RDY-J-05`) obliges listed facility types to run RME; tenant status and licence `UNVERIFIED`. RME or FHIR only for an evidenced facility is a CANDIDATE control, not a statutory rule | out of scope unless a tenant is a lawful facility; then deferred, trigger: facility licence evidenced, legal review, health-data DPIA | 1 | 03, 04, 05 |
| J05 | Pharmacy and equipment | Penanggung jawab fasilitas (PENDING) | special-category if medicine is linked to people | Pharmacy practice rules `UNVERIFIED` | out of scope for pharmacy and dispensing; first-aid supply stock only, deferred behind inventory | 1 | 02, 03 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| J01 | CAP-03, CAP-05; absent: workflow | None | Aggregates, not individual results, leave the UKS; no use in discipline or selection. |
| J02 | CAP-03, CAP-05; absent: workflow, notification beyond email | None | Data minimisation: no diagnosis, no medication, no free-text clinical notes in the pilot form. |
| J03 | CAP-10; absent: inventory | None | Facility data carries no names of people. |
| J04 | CAP-03, CAP-05, CAP-07; absent: inventory, workflow | SATUSEHAT and FHIR (`SRC-RDY-J-06`, `SRC-RDY-J-07`) candidates, `UNVERIFIED` | Clinical authority and legal integration verified separately before any design; FHIR exchange grants no entitlement. |
| J05 | absent: inventory | Supplier systems | Stock of supplies never doubles as a medication record of a person. |

### 5.3 Group M: boarding school (pondok)

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| M01 | Boarder identity and guardian register | Pengasuh, admin (PENDING) | personal (children) | UU 27/2022 Art. 25(2); UU 18/2019 duties `UNVERIFIED` | candidate slice (as input to M02 and M04) | 2 (`L3`) | 02, 05, 09, 14, 17 |
| M02 | Bed assignment and care (non-clinical welfare notes) | Pengasuh, musyrif (PENDING) | personal (bed); special-category (care) | None identified | candidate slice for bed assignment only; care notes deferred (health, see J02; trigger: J02 mandate resolved) | 2 (`L3`) | 02, 03, 05 |
| M03 | Schedules, diniyah and tahfiz progress | Mudir diniyah, ustadz (PENDING) | personal (children) | None identified | candidate slice, schedules first; tahfiz progress deferred until a purpose-limited retention is set | 2 (`L2`) | 02, 05 |
| M04 | Leave and pickup | Pengasuh, guardian (PENDING) | personal; safety-critical | Guardian authority: `BLK-ADM-09` | candidate slice (highest safety value) | 2 (`L3`) | 02, 09, 18 |
| M05 | Daily needs, laundry, pocket money | Pengasuh, treasurer (PENDING) | personal; money | No stored value without mandate (blueprint H04) | deferred (money, trigger: ledger admitted and mandate decided) | 1 | 07 |
| M06 | Safety, incidents, drills | Pengasuh, school leader (PENDING) | special-category (incidents involving children) | Child protection (`REF-22`, applicability pending) | deferred (safeguarding is group K04; trigger: K04 specified) | 1 | 05, 14, 18 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| M01 | CAP-02, CAP-03; absent: guardian relation | None | Every boarder has at least one verified guardian before any pickup or leave. |
| M02 | CAP-03, CAP-05; absent: booking | None | One active bed assignment per boarder, and at most the room capacity per bed. |
| M03 | CAP-03; absent: workflow | Calendar of A04 | A schedule change is versioned; past attendance is not rewritten. |
| M04 | CAP-03, CAP-05, CAP-06; absent: workflow, push notification | Messaging channel (deferred, `BLK-ADM-05`) | Release of a boarder only to an authorised pickup person, recorded with the releasing staff; a leave request is approved by the role the pondok sets. |
| M05 | absent: inventory, ledger | Payment provider if any | No wallet or stored value; amounts as records, not custody. |
| M06 | CAP-05; absent: workflow | Emergency contacts | Incident records are access-restricted; no automated sanction. |

### 5.4 Group N: mosque

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| N01 | Mosque governance (committee, roles, meetings) | Ketua takmir (PENDING) | personal | Mosque legal status `UNVERIFIED` | candidate slice (low volume) | 2 (`L3`) | 02, 17 |
| N02 | Prayer times | Ketua takmir (PENDING) | public | Calculation source: `UNVERIFIED` (`SRC-RDY-J-09`) | candidate slice (lowest risk of all groups) | 2 (`L2`) | 08 |
| N03 | Friday sermons, study circles, TPQ (Quran learning for children) | Takmir, TPQ lead (PENDING) | public events; personal (TPQ children) | None identified | candidate slice, public schedule first; TPQ roster deferred behind M01-type child data controls | 2 (`L2`) | 05, 08 |
| N04 | Signage and audio | Takmir (PENDING) | public | Content approval by the takmir | deferred (hardware, trigger: N02 live and device policy) | 1 (`L4`) | 02 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| N01 | CAP-02, CAP-03, CAP-05 | None | Committee roles are time-bound and revocable; no committee member data is public by default. |
| N02 | CAP-15 (site profile; candidate, confirm at discovery), CAP-10 | Astronomical or Kemenag timetable source `UNVERIFIED` | A timetable carries its source and effective date; a local correction needs an authorised approver and is audited. |
| N03 | CAP-10, CAP-15; absent: booking | None | Public pages never list named children. |
| N04 | CAP-10; absent: device management | Display and audio hardware | A device shows only approved, published content. |

### 5.5 Group O: religious services

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| O01 | Ramadan programmes (iftar, tarawih rosters, activities) | Panitia Ramadan (PENDING) | personal; public schedule | None identified | candidate slice (shares the N02 and N03 public projection) | 2 (`L3`) | 02, 08 |
| O02 | Zakat, fidyah, infak, wakaf | Authorised amil body (PENDING) | sensitive-in-effect; money | Zakat: Art. 38 and 41 as read by MK 86/PUU-X/2012 `VERIFIED`; infak and sedekah: Art. 28 (BAZNAS or LAZ); fidyah and wakaf `UNVERIFIED` | deferred; blocked (trigger: written mandate from an authorised body, legal review and an admitted ledger) | 1 (`L4`) | 06, 07, 08, 02 |
| O03 | Kurban (registration, animals, distribution) | Panitia kurban (PENDING) | personal; money | Religious rules `UNVERIFIED`; money handling as `BLK-RDY-J-07`; whether UU 23/2011 applies to kurban funds is `UNVERIFIED` | candidate slice for distribution logistics after O04; participant payment deferred behind O02 | 2 (`L3`) | 02, 07, 08 |
| O04 | Coupon (distribution voucher) | Panitia (PENDING) | sensitive-in-effect (recipients) | None specific for a coupon as such; if it distributes zakat, UU 23/2011 Art. 38 applies (`BLK-RDY-J-06`) | candidate slice, first among religious services | 2 (`L2`/`L3`) | 02, 11 |
| O05 | Eid and distribution logistics | Panitia (PENDING) | personal; inventory | None identified | deferred (needs inventory and workflow; trigger: O03 and O04 specified) | 1 | 02 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| O01 | CAP-15, CAP-03; absent: workflow | None | Only published programme data is public. |
| O02 | CAP-03, CAP-05, CAP-07; absent: ledger, workflow, reporting | Bank or payment provider (`BLK-ADM-17`) | The system never collects or holds funds for a body without a recorded mandate; every collection is tied to the mandated body; receipts and reports go to that body. |
| O03 | CAP-03, CAP-05; absent: inventory, workflow | Slaughterhouse and food-safety rules `UNVERIFIED` | Animal and share counts reconcile; no money custody. |
| O04 | CAP-03, CAP-05, CAP-06 | Optional QR scan hardware | Opaque token; redeemed at most once through one atomic state change (section 7.3). |
| O05 | absent: inventory, booking, workflow | Transport vendors | A distribution list is a published, audited snapshot; late changes are logged. |

### 5.6 Group P: bereavement

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P01 | Membership, contributions, assistance | Pengurus kematian (PENDING) | personal; money | Regulatory status of pooled contributions `UNVERIFIED` (no insurance claim is made) | deferred (money, trigger: ledger admitted and legal review) | 1 | 02, 07, 10 |
| P02 | Death report, verification, task assignment | Pengurus kematian (PENDING) | sensitive-in-effect (family, deceased) | Verification by authorised parties named by the community process owner; AWSS issues no death certification (which authority does is `UNVERIFIED`, `BLK-RDY-J-10`) | candidate slice | 2 (`L3`) | 02, 10, 18 |
| P03 | Transport, burial, documents | Pengurus kematian (PENDING) | sensitive-in-effect | AWSS only tracks tasks and issues no official document; which authority issues them is `UNVERIFIED` | deferred (needs booking and workflow; trigger: P02 specified) | 1 | 02, 10 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| P01 | CAP-03; absent: ledger | None | No insurance-like promise or claim adjudication in the system. |
| P02 | CAP-03, CAP-05; absent: workflow, notification | None | A report is `unverified` until an authorised party verifies it; the cause of death and medical details are not recorded. |
| P03 | absent: booking, workflow | Transport or burial providers | Task completion is recorded by the assignee; no document is generated that claims official status. |

### 5.7 Group U: AI

AWBMS has no AI capability: the v1 PRD at `63c018a` lists `CAP-01…CAP-16` and none is an AI gateway, retrieval or agent capability (`BLK-ADM-18`). All three capabilities are therefore `absent — needs admission` and nothing below presumes an AWBMS AI module.

| ID | Capability | Process owner | Sensitivity | Mandate or authority | Disposition | Earliest step | Blockers |
| --- | --- | --- | --- | --- | --- | --- | --- |
| U01 | AI gateway (model access, policy, audit, quotas) | AI governance owner (PENDING) | derived from inputs | Art. 34(2) DPIA triggers `VERIFIED`; no AI-specific rule verified | deferred (trigger: AWBMS decision on AI governance and an owner-approved model and provider list) | 1 (`L4`) | 12, 13 |
| U02 | Authorised retrieval-augmented generation | AI governance owner, data owners (PENDING) | derived; may expose special-category | As U01 | deferred (trigger: U01 specified and one source group with an approved DPIA) | 1 (`L4`) | 12, 13, 05 |
| U03 | Service agents (tool-using assistants) | AI governance owner (PENDING) | derived; actions | As U01 | deferred (trigger: U02 evaluated and a human-approval workflow admitted) | 1 (`L4`) | 12, 13, 02 |

| ID | Foundation deps | External or integration | Key invariant or control |
| --- | --- | --- | --- |
| U01 | CAP-03, CAP-05, CAP-06; absent: AI governance | Model providers (none approved) | No call without policy, quota and audit; no children's or confidential data to a model that is not on the approved list. |
| U02 | CAP-03, CAP-05, CAP-10; absent: AI governance, private media | Vector or search store | Authorisation is applied before retrieval, not after generation. |
| U03 | CAP-03, CAP-05, CAP-06; absent: workflow | Tool back ends | A tool call runs with the end user's authorisation; a consequential action needs human approval. |

## 6. Proposed vertical slices

### 6.1 Slice list and order

Each slice has its own future Gate 9. Order is a suggestion for the orchestrator and owner, ranked by value, risk and dependency; it is not a schedule.

| Slice | Capabilities | Rationale | Depends on | Level |
| --- | --- | --- | --- | --- |
| SLC-RDY-J-01 | O04 coupon redemption | Small, almost no personal data, a pure atomicity invariant, reusable for Eid, kurban and canteen aid. | AWBMS admission; AWBMS idempotency (`REQ-039`, keys expire after 24 hours, so the token state must carry the invariant) | `L2`/`L3` |
| SLC-RDY-J-02 | N02 prayer times, N03 public schedule, O01 Ramadan schedule | Lowest risk, public projection, high visibility; tests the public-content path. | CAP-15, CAP-10; timetable source decision | `L2` |
| SLC-RDY-J-03 | I01 catalogue, I03 public OPAC | Follows I02 and reuses its copy identity and public-projection rules. | I02 Gate 9 | `L2` |
| SLC-RDY-J-04 | M01 boarder register, M02 bed assignment | Foundation of every boarding flow; one-active-bed invariant. | `BLK-ADM-09`, `BLK-ADM-10`, DPIA for children | `L3` |
| SLC-RDY-J-05 | M04 leave and pickup | Highest safety value; needs the guardian relation and a notification path. | SLC-RDY-J-04, `BLK-ADM-05`, `BLK-ADM-09` | `L3` |
| SLC-RDY-J-06 | P02 death report and verification | Clear actors; no money. | Community process owner; notification | `L3` |
| SLC-RDY-J-07 | J02 UKS visit register and referral handoff, J01 schedule | Real need but special-category data; only after the mandate and DPIA reviews. | `BLK-RDY-J-03`, `-04`, `-05` | `L4` |
| SLC-RDY-J-08 | J03 sanitation checklists | Facility-only data, low risk; can go earlier than J01 and J02 if the owner wants a first health-adjacent slice. | `BLK-RDY-J-03` | `L3` |
| SLC-RDY-J-09 | N01 governance, M03 schedules, O03 kurban logistics | Moderate value; each needs its group foundation first. | SLC-RDY-J-02, SLC-RDY-J-04, SLC-RDY-J-01 | `L3` |
| SLC-RDY-J-10 | O02 collection, O03 payment, P01 contributions, M05 daily needs | Money and mandate; deferred until the mandate and ledger exist. | `BLK-RDY-J-06`, `-07` | `L4` |
| SLC-RDY-J-11 | U01 gateway, then U02, then U03 | Governance first, one source group per step, human approval before any agent action. | `BLK-ADM-18`, `BLK-RDY-J-12`, `-13` | `L4` |
| SLC-RDY-J-12 | J04 clinic, RME, FHIR; J05 pharmacy | Out of scope unless a tenant is a lawful health facility; listed so the exclusion is explicit. | Facility licence, legal review | `L4` |

If the coupons distribute zakat, the issuing body must hold the mandate or notification described in `BLK-RDY-J-06` before SLC-RDY-J-01 is used for that purpose.

Recommended first discovery wave (CANDIDATE): SLC-RDY-J-01, -02 and -04, because they carry the least legal exposure, produce reusable patterns (atomic token, public projection, child roster) and need no money or health data.

| Option | First wave | Assessment |
| --- | --- | --- |
| A (recommended) | SLC-RDY-J-01, -02, -04 | Least legal exposure; reusable patterns; no money or health data. |
| B | A plus SLC-RDY-J-03 (library catalogue and OPAC) | Adds library value once the I02 Gate 9 outcome is known; depends on I02. |
| C | A plus SLC-RDY-J-08 (sanitation checklists) | Adds a health-adjacent slice with facility-only data; needs the UKS mandate position first. |

### 6.2 Draft discovery issues (draft text only; not filed)

| ID | Title | One-line scope | Depends on |
| --- | --- | --- | --- |
| DIS-RDY-J-01 | Discovery: coupon redemption | Personas, SOP of distribution day, threat model for token guessing and replay, offline policy. | `BLK-RDY-J-01`, `-11` |
| DIS-RDY-J-02 | Discovery: mosque public timetable | Source of prayer times, local correction rules, approver role, public projection rules. | `BLK-RDY-J-08` |
| DIS-RDY-J-03 | Discovery: boarding register and bed assignment | Roster and bed process with the pengasuh; DPIA for children's data. | `BLK-RDY-J-01`, `-05`, `-09`, `-14` |
| DIS-RDY-J-04 | Discovery: leave and authorised pickup | Pickup SOP, authorised-person rules, emergency override, notification needs. | DIS-RDY-J-03, `BLK-ADM-09` |
| DIS-RDY-J-05 | Legal and health-authority review: UKS versus clinic | Verify what a school UKS and a Poskestren may do and record, with the health authority; verify UU 17/2023 text. | `BLK-RDY-J-03`, `-04` |
| DIS-RDY-J-06 | Discovery: UKS visit register | Only after DIS-RDY-J-05; non-clinical event log and guardian notification. | DIS-RDY-J-05 |
| DIS-RDY-J-07 | Mandate review: zakat, infak, wakaf collection | Per tenant, which body is authorised; verify UU 41/2004; decide record-only versus collection. | `BLK-RDY-J-06` |
| DIS-RDY-J-08 | Discovery: kurban and Eid logistics | Participant and distribution flow without money; religious-rule source. | DIS-RDY-J-01, `BLK-RDY-J-08` |
| DIS-RDY-J-09 | Discovery: death report and verification | Community process, authorised verifiers, privacy of the family. | `BLK-RDY-J-10` |
| DIS-RDY-J-10 | AI governance discovery | Owner, approved-provider criteria, data classes, evaluation protocol, decision register. | `BLK-ADM-18`, `BLK-RDY-J-12`, `-13` |
| DIS-RDY-J-11 | Discovery: library catalogue and OPAC | I01 and I03 after the I02 drafts are reviewed; digital rights question. | I02 Gate 9, `BLK-RDY-J-15` |
| DIS-RDY-J-12 | Tenant model for pondok and mosque | Is a pondok or mosque a tenant, a business scope or a separate legal entity under a foundation? | `BLK-ADM-10`, `BLK-RDY-J-17` |

## 7. Cross-cutting concerns and candidate controls

### 7.1 Tenant and foundation delegation

A foundation may run a school, a pondok and a mosque. The #2 analysis leaves the tenant model open (`BLK-ADM-10`); DEC-008 settles schools only (one tenant per school), and pondok and mosque remain open (`BLK-RDY-J-17`); AWBMS ADR-0014 group A (as cited there) gives one tenant per principal. Candidate controls, each `CANDIDATE`: a mosque or pondok data scope is separable from the school scope; a person active in several scopes holds one principal per tenant, with explicit consent for any cross-scope sharing; no report merges scopes without both owners' approval. Owner decision needed (`BLK-RDY-J-17`).

### 7.2 Children's data and data minimisation

Boarders, TPQ pupils, library members and UKS pupils are children; their data is specific personal data (`REF-21`). Candidate controls: guardian consent captured per purpose (Art. 25(2)); collect only the fields a defined process uses; no public listing of named children; a DPIA before any slice in groups J, M and N03 roster work (Art. 34(2)(b)); retention set per data class by the controller after legal review (AWBMS `PD-11` is the platform default and is not school-specific, `BLK-ADM-16`); minors are not research participants unless the process owner and guardians approve (`BLK-I02-04` pattern).

### 7.3 Coupon invariant (O04)

An opaque token carries no identity and no meaning; its state is held only on the server. A redemption is one atomic conditional state change, so two stations presenting the same token at the same moment cannot both succeed.

```mermaid
stateDiagram-v2
  [*] --> Issued: issue, audited
  Issued --> Redeemed: redeem, atomic, once, not revoked or expired
  Issued --> Revoked: revoke by authorised role
  Issued --> Expired: expiry reached
  Redeemed --> [*]
  Revoked --> [*]
  Expired --> [*]
```

The redemption's conditional update also checks that the token is neither revoked nor past its expiry, in the same atomic statement. The diagram shows that a coupon leaves the `Issued` state exactly once and that `Redeemed`, `Revoked` and `Expired` are terminal.

### 7.4 Health mandate map (UKS, Poskestren, clinic)

| Service | May be modelled (CANDIDATE) | Must not be modelled or claimed | Condition |
| --- | --- | --- | --- |
| UKS (school) | Health education, hygiene routines, screening schedule and participation, first-aid event log without diagnosis, referral notice to the guardian | Diagnosis, treatment, prescribing, dispensing, clinical records, RME, any claim of clinical service | Boundary between first aid and care confirmed with the health authority (`BLK-RDY-J-03`) |
| Poskestren (pondok) | As UKS, plus facility sanitation checklists | As UKS | Legal status of a Poskestren verified (`UNVERIFIED`) |
| Clinic or other health facility | RME and FHIR exchange as candidates | Offering these to a tenant that is not a lawful facility | Facility licence evidenced; Permenkes 24/2022 Art. 3 imposes the RME duty on listed facilities; health-data DPIA; SATUSEHAT and FHIR requirements verified (`SRC-RDY-J-06`, `SRC-RDY-J-07`, `UNVERIFIED`) |

WHO and UNESCO guidance on school health services (`REF-14`) describes whole-school health work; it does not grant an Indonesian school any clinical entitlement.

### 7.5 Money and religious services

Every flow that moves or records money (O02, O03 payment, P01, M05) needs three things before specification: a written mandate naming the body that may collect (for zakat, `SRC-RDY-J-01` and `SRC-RDY-J-02` apply), an admitted ledger capability (`BLK-ADM-17`), and a provider contract where a payment provider is used. Candidate controls: payment attempt is not confirmed payment is not settlement (blueprint group E); no custody or stored value; the system records and reports for the mandated body and never decides eligibility for zakat, wakaf or aid; no religious ruling (for example on amounts, eligibility or rites) is produced or approved by the software (`BLK-RDY-J-08`).

### 7.6 AI controls

```mermaid
flowchart LR
  U["User request"] --> A["Authorise caller and purpose"]
  A --> Q["Quota and approved-model check"]
  Q --> R["Retrieve only permitted sources"]
  R --> M["Mask and minimise"]
  M --> G["Model call"]
  G --> O["Label output as AI-generated"]
  O --> H{"Consequential?"}
  H -->|No| D["Deliver and audit"]
  H -->|Yes| P["Human approval by named role"]
  P --> D
```

The diagram shows the order of the candidate controls: authorisation and the quota and approved-model check happen before retrieval, masking before the model call, and a consequential result reaches a person for approval before anything is acted on.

A decision is consequential when it affects admission, discipline, grades, health or safeguarding referral, release of a boarder, aid or zakat eligibility, or access to services. Under UU 27/2022 Art. 10(1) a person may object to a decision based solely on automated processing with significant effect, and Art. 34(2)(a) makes such processing a DPIA trigger (`REF-21`). Threat vocabulary uses the OWASP agentic list (`REF-10`) and evaluation work uses the four NIST AI RMF functions (`REF-10`); neither is a conformance claim.

| Threat (OWASP, `REF-10`) | Candidate control |
| --- | --- |
| ASI01 goal hijack | Retrieved text and user text are data; instructions come only from the signed policy. |
| ASI02 tool misuse | Tool allow-list per use case; each tool scoped to least privilege. |
| ASI03 identity and privilege abuse | An agent acts with the end user's authorisation, with no standing privileges of its own. |
| ASI06 memory and context poisoning | No unreviewed content enters a shared knowledge source; sources are versioned. |
| ASI09 human-agent trust exploitation | Approval screens show the evidence and the model's uncertainty; approval is by a named role. |
| ASI04 supply chain | Approved provider and model list with pinned versions; no unreviewed plug-in or tool package. |
| ASI05 unexpected code execution | No code-execution tool without a sandbox and human approval. |
| ASI07 inter-agent communication | No agent-to-agent calls in the first phase. |
| ASI08 cascading failures | Quotas, circuit breakers and a kill switch per use case. |
| ASI10 rogue agents | Per-agent kill switch, quota, audit of every call. |

The NIST AI RMF functions (`REF-10`) map to this document as vocabulary only:

| Function | Where it appears |
| --- | --- |
| Govern | AI governance owner, approved provider list and decision register (`BLK-RDY-J-12`). |
| Map | Data classes, use cases and consequential-decision definition (this section). |
| Measure | Evaluation protocol before enablement (`INV-RDY-J-14`, `BLK-RDY-J-13`). |
| Manage | Kill switch, quotas, audit and incident handling (ASI08, ASI10). |

Provider data-processing terms, cross-border transfer of personal data and the retention of prompts and logs are `UNVERIFIED` (the UU 27/2022 transfer provisions were not read); logged prompts are minimised and masked. This is added to the scope of `BLK-RDY-J-12`.

### 7.7 Candidate invariants and scenario seeds

These are candidate invariants, not frozen requirements. Each becomes one or more atomic `REQ-` entries (with a `TST-`) after discovery of its slice. Parent identifiers are the capability IDs in the second column.

| ID | Capability | The system SHALL … | Scenario seed (Given/When/Then) |
| --- | --- | --- | --- |
| INV-RDY-J-01 | O04 | redeem a coupon at most once. | Given an issued coupon, when two stations redeem it at once, then exactly one succeeds and the other receives a stable refusal reason. |
| INV-RDY-J-02 | O04 | generate each coupon token as opaque and unpredictable, carrying no personal data. | Given a token, when inspected, then it reveals no recipient, amount or sequence. |
| INV-RDY-J-03 | O04 | return the original outcome when a redemption repeats with the same idempotency key and content. | Given a redemption was recorded, when the same request repeats, then the result is the same and no second redemption exists. |
| INV-RDY-J-04 | M02 | allow at most one active bed assignment per boarder. | Given a boarder with an active bed, when a second assignment is requested, then it is refused until the first ends. |
| INV-RDY-J-05 | M04 | release a boarder only to a person authorised for that boarder. | Given a pickup by an unregistered person, when staff try to release, then the system refuses and records the attempt. |
| INV-RDY-J-06 | P02 | treat a death report as unverified until an authorised party verifies it. | Given a new report, when no verifier has acted, then no task or announcement is created. |
| INV-RDY-J-07 | P02, P01 | make no insurance, claim or medical statement. | Given any screen or message, when reviewed, then it contains no benefit promise or cause of death. |
| INV-RDY-J-08 | J02 | keep UKS records free of diagnosis, treatment and medication fields; a first-aid event records only date, time, an event category from a fixed list, a referral flag and a guardian-notified flag. | Given the UKS form, when inspected, then no such field exists. |
| INV-RDY-J-09 | O02 | refuse to open a collection for any body without a recorded mandate or a recorded notification of the kind MK 86/PUU-X/2012 describes. | Given no mandate record, when a collection is created, then it is refused. |
| INV-RDY-J-10 | U02 | apply the caller's authorisation before retrieving any source. | Given a user without access to a record, when a query matches it, then it is neither retrieved nor shown to the model. |
| INV-RDY-J-11 | U01 | send children's or confidential data only to models approved for that data class. | Given an unapproved model, when a request carries such data, then the call is blocked and audited. |
| INV-RDY-J-12 | U03 | require human approval of every consequential action. | Given an agent proposes a consequential action, when no approval exists, then it does not execute. |
| INV-RDY-J-13 | U01 | enforce per-tenant and per-user quotas. | Given the quota is reached, when another call arrives, then it is refused with a stable reason. |
| INV-RDY-J-14 | U01 | enable an AI use case only after its evaluation protocol is recorded as passed by the governance owner. | Given a use case without a recorded evaluation, when enablement is requested, then it is refused. |

## 8. Blocker register

Owners are roles. "Affected" lists the capability groups or IDs.

| ID | Description | Evidence | Owner | What unblocks it | Affected |
| --- | --- | --- | --- | --- | --- |
| BLK-RDY-J-01 | No process owner is named for any group in scope; personas and processes are hypotheses. | No contact exists; all owners `PENDING`. | Programme owner | Named roles at a school, pondok, mosque and foundation, plus real research sessions. | All |
| BLK-RDY-J-02 | AWBMS admission and platform readiness are open (placement is decided in #2), and workflow, inventory, booking, reporting, push notification and AI governance are absent. | `BLK-ADM-02`, `-03`, `-04`, `-05`, `-06` (the #2 analysis); BLK-FND-01. | AWBMS maintainers; repository owner | AWBMS decisions recorded in #2 and AWBMS v1 Gate 9. | All |
| BLK-RDY-J-03 | The mandate for UKS versus clinic is not verified with a health authority; the boundary between first aid and care is undefined. | Permenkes 24/2022 Art. 3 lists facilities and does not name UKS; no health-authority statement read. | Legal reviewer; school health owner; local health authority | A written position on what a UKS and a Poskestren may do and record. | J, M02, M06 |
| BLK-RDY-J-04 | Health-data rules (UU 17/2023 text, SATUSEHAT and FHIR requirements, retention) are unverified. | `SRC-RDY-J-04` and `SRC-RDY-J-06` are metadata or portal-level only. | Legal reviewer; health-information authority | Primary texts read and a counsel opinion. | J |
| BLK-RDY-J-05 | Children's, health and boarding data are not covered by the AWBMS threat model and DPIA, and no DPIA exists for groups J, M, N03. | `BLK-ADM-16`; UU 27/2022 Art. 34(2). | Privacy reviewer; AWBMS maintainers | A reviewed school delta of the AWBMS DPIA per slice. | J, M, N03, I02, U |
| BLK-RDY-J-06 | No authorised collection mandate exists for any tenant for zakat, infak, fidyah or wakaf. | UU 23/2011 Art. 38 (collection, distribution, use) and 41, as read by MK 86/PUU-X/2012 (`SRC-RDY-J-01`, `SRC-RDY-J-02`); UU 41/2004 text unread. | Foundation leader; legal counsel; authorised amil body | A written mandate or recorded notification per tenant, or a decision that AWSS records only and never collects. | O02, O03, P01 |
| BLK-RDY-J-07 | Money handling and a ledger capability are absent. | `BLK-ADM-17`. | Repository owner; AWBMS maintainers | Admitted ledger capability and provider contract. | O02, O03, P01, M05 |
| BLK-RDY-J-08 | No authoritative source is selected for religious rules (prayer-time calculation, kurban, fidyah, funeral rites). | `SRC-RDY-J-09` unverified. | Religious authority role named by the foundation | A named source and an approver role per rule set. | N02, O01–O03, P |
| BLK-RDY-J-09 | The guardian–child relation and the authorised pickup person model are absent. | `BLK-ADM-09`. | AWBMS maintainers; process owner | Identity extension admitted and pondok pickup SOP validated. | M01, M04 |
| BLK-RDY-J-10 | Verification authority and privacy rules for death reports (deceased and family) are undecided. | No community process documented. | Pengurus kematian; legal reviewer | A named verifier role and a privacy position. | P |
| BLK-RDY-J-11 | Coupon token format, redemption station model and offline policy are undecided. | AWBMS idempotency keys expire after 24 hours (`REQ-039`), so token state must carry the invariant; offline mode would create a second writer (CON-01). | Security reviewer; panitia | Threat model and an ADR on station and offline model. | O04 |
| BLK-RDY-J-12 | AI capability is deferred upstream; no AI governance owner, approved-model list or data-processing terms exist. | No AI capability among `CAP-01…16` at `63c018a`; `BLK-ADM-18`. | Repository owner; AWBMS maintainers | AWBMS decision, named owner, approved list, and a position on provider terms, cross-border transfer and prompt and log retention. | U |
| BLK-RDY-J-13 | No AI evaluation protocol or acceptance threshold exists. | None; NIST functions are vocabulary only. | AI governance owner | Protocol and thresholds `(set by owner; not yet set)`. | U |
| BLK-RDY-J-14 | Pesantren and child-protection duties (UU 18/2019 text, PP 17/2025 applicability) are unverified. | `SRC-RDY-J-08` metadata only; `REF-22`. | Legal reviewer | Primary texts read and applicability recorded. | M, J |
| BLK-RDY-J-15 | Digital lending rights and private media delivery are unresolved for the library. | `BLK-ADM-15`; `SRC-RDY-J-10`. | Pustakawan; AWBMS maintainers; legal reviewer | Rights review and admitted private-media capability. | I03, I04 |
| BLK-RDY-J-16 | Usability testing with real users is `NOT_RUN`; process-owner validation is `PENDING` for every group. | Owner decision OD-02. | Research lead; process owners | Sessions and written validation per slice. | All |
| BLK-RDY-J-17 | The tenant model for pondok and mosque (tenant, business scope, or separate legal entity) is undecided. | `BLK-ADM-10`. | Repository owner; AWBMS maintainers | Tenant-model decision. | M, N, O, P |
| BLK-RDY-J-18 | Emergency and pickup alerts need a notification channel beyond email. | `BLK-ADM-05`. | AWBMS maintainers | Admitted notification capability. | M04, M06, P02 |

I02 blockers `BLK-I02-01…` keep their own owners and are not duplicated here.

## 9. Acceptance criteria for issue #10

| Clause | Status | How and with what evidence |
| --- | --- | --- |
| Given UKS non-clinic, then no clinical service is claimed | Satisfied in this document | Sections 5.2, 7.4 and `INV-RDY-J-08`: UKS and Poskestren records exclude diagnosis, treatment and medication; clinic, RME and FHIR are out of scope unless the tenant is an evidenced health facility (candidate control). Legal position `PENDING` (`BLK-RDY-J-03`). |
| Given a coupon, then a single redemption invariant | Satisfied as a candidate | Section 7.3, `INV-RDY-J-01` to `-03`. Frozen requirement and test are later steps. |
| Given a consequential AI decision, then human approval | Satisfied as a candidate | Section 7.6, `INV-RDY-J-12`, `INV-RDY-J-14`; Art. 10(1) and 34(2) (`REF-21`). |
| No implementation before Gate 9 | Satisfied | Section 1 non-goals; every disposition is a proposal; no implementation issue is proposed. |
| Scope: mandate map UKS versus clinic; FHIR only for a lawful facility; pondok; mosque; zakat and kurban; rukun kematian; AI gateway, RAG, agent; data minimisation; split per process owner and legal basis | Satisfied as a map | Sections 4, 5, 7. All legal items beyond the verified ones are `UNVERIFIED`. |
| Rust-first acceptance addition (AWBMS sole backend; frontends only; no dual write; missing prerequisites explicit) | Satisfied | Sections 2.1, 3 and 5 name AWBMS foundation dependencies and absences; `BLK-RDY-J-02`. |
| Steps: read AGENTS and ADR and HEAD of owner repository; check existing issues | Satisfied | Section 2; AWBMS read at `63c018a`; the PRD lists no AI capability. |
| Steps: review with process owner and security | `PENDING` | No owner or security reviewer named (`BLK-RDY-J-01`). |
| Dependency: #2 done or blockers legitimately disposed | `BLOCKED` | The #2 pull request is unmerged; blockers are cited, not disposed. |
| DoD: sources and versions recorded | Satisfied | Evidence baseline and section 2.2. |
| DoD: applicable checks succeed | `PENDING` | The local documentation checker is to be run and its result recorded in the pull request body. No CI or runtime check applies to a documentation-only change. |
| DoD: human review per authority | `PENDING` | Independent reviewer and orchestrator merge per OD-01. |
| DoD: one issue, branch, pull request; `Closes #10` | `PENDING` | Orchestrator action. |
| DoD: no unreal test or approval claim; no private data | Satisfied | Section 10; all examples are role names only; no personal data. |

## 10. What this document does not claim

- It does not claim that any capability is approved, implemented, tested, certified, validated or ready for implementation; every disposition is a proposal pending independent review.
- It does not claim any legal conclusion. Verified legal items are limited to what the sources in section 2.2 say; UU 41/2004, UU 17/2023 and UU 18/2019 were read at metadata level only.
- It does not claim that UKS, Poskestren or any AWSS module provides clinical service, that a tenant is a health facility, or that FHIR or SATUSEHAT integration is permitted or required.
- It does not claim that zakat, wakaf or any funds may be collected through the system, or that a mosque, pondok or foundation holds a mandate.
- It does not claim that AWBMS has, or will admit, any capability of groups I, J, M, N, O, P or U; AWBMS has no AI, health, library or boarding capability at `63c018a`.
- It does not claim that any religious rule is correctly stated; religious authority is a human role (`BLK-RDY-J-08`).
- No user research, usability test, process-owner validation, security review or privacy review was performed; all are `NOT_RUN` or `PENDING`.
- It does not claim compliance with UU 27/2022, ISO standards, NIST AI RMF or OWASP lists; they are used as vocabulary and design references.

## Changelog

- v0.2.2 (2026-12-10): consistency sweep 2026-12-10: I02 references updated to the documents on main (`REQ-I02-001…069`, documents I02-01…I02-06); no change of mapping.
- v0.2.1 (2026-12-10): DEC-008 scope note for pondok and mosque tenant model (FD-10).
- v0.2.0 (2026-12-10): independent review fixes F10-01…F10-15 (AWBMS issue #70 misattribution removed; Permenkes 24/2022 Art. 3 and UU 23/2011 / MK 86/PUU-X/2012 statements corrected; local references renamed to `SRC-RDY-J-01…10`; AI controls extended; blocker references corrected).
- v0.1.0 (2026-12-10): initial readiness map for groups I, J, M, N, O, P and U (31 capabilities); local references (since renamed); slices `SLC-RDY-J-01…12`; discovery drafts `DIS-RDY-J-01…12`; candidate invariants `INV-RDY-J-01…14`; blockers `BLK-RDY-J-01…18`.
