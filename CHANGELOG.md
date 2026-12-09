# Changelog

Version: v0.3.1 | 2026-12-10 | Status: DRAFT, pending independent review | Issue #1

## Unreleased — proposed v0.3.1 (2026-12-10)
- Add AWQS discovery PRD (53 candidate requirements, SOPs, process models) and UX prototype with usability-test plan for B06/C03 (#16), v0.2.0 after independent review; AWQS standard v0.2.1 (merged foundation wording, DEC-006, PAUD scope, licence). UXT NOT_RUN.
- Add academic and master-data readiness map for groups A, B and D (#8), v0.2.0 after independent review: tenant/foundation delegation options, grade integrity and guardian access invariants, B06 mapped to AWQS, candidate slices; no implementation issues.
- Add pilot I02 discovery PRD (54 candidate requirements, SOP/process models, research protocol) and threat model and privacy analysis (STRIDE, DPIA input) for #3, v0.2.0 after independent review; research NOT_RUN, approvals PENDING.
- Record the owner decision for issue #2 (2026-12-10): school-domain placement `ADM-OPT-1`, candidate internal AWBMS modules after AWBMS v1 Gate 9 (DEC-006), and the choice to file one upstream issue in `ahliweb/awbms` (DEC-007). Add ADR-0002 v0.2.0 (`docs/ADR-0002-SCHOOL-DOMAIN-ADMISSION.md`), the AWBMS admission and frontend compatibility document v0.2.0 (`docs/admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md`, blockers `BLK-ADM-01`…`BLK-ADM-20`, mapped to `BLK-FND-01`) and the upstream issue text (`docs/admission/UPSTREAM-ISSUE-DRAFT.md`); decision register v0.2.0. The placement is a direction, not an AWBMS admission and not an implementation authorisation; AWBMS maintainer admission is pending.
- Foundation reconciliation (changeset `FND-04`): AWBMS gate count stated for both the `gates.json` register and the AWBMS documentation (16 gates, 5 pass, 11 open); `PD-22` paraphrase completed with its revisit trigger and the source of the "internal" rule; "reuse" aligned with the admission document; organisational hierarchy moved from AWBMS controls to an AWSS requirement and blocker; Astro BFF stated as not built; decision register range DEC-001…DEC-007.

## Earlier in this unreleased set — proposed v0.3.0 (2026-12-09)
- Add candidate AWQS question bank and CBT standard v0.2.0 for B06/C03 (`docs/AWQS-QUESTION-BANK-STANDARD.md`, #14), revised after independent review; no implementation, certification or Gate 9 claim.
- Initial public specification baseline: README, agent guide, ADR-0001, Master Blueprint (21 business groups, 94 capability IDs), reference register, engineering roadmap and decision register (`docs/DECISIONS.md`, DEC-001…DEC-005). The architecture was rebaselined to AWBMS as the sole target backend, with relevant AWCMS frontend templates, before the first merge; nothing was released earlier.
- Record the architecture decision, AWBMS internal admission and v1 scope, compatibility, parity and readiness constraints; revise all existing issues #1–#12.
- Independent review fixes (2026-12-09): explicit blocker for foundations outside AWBMS v1 with a status table; AWBMS baseline moved to 63c018a; SHA permalinks; register IDs renamed `REF-01`…`REF-26` and `CON-01`…`CON-18`; ADR-0001 status and Context; documentation PR checks; per-document changelogs. The first drafting pass on 2026-12-08 was versioned v0.2.0.
- No application runtime, release, license selection, deployment, upstream ADR change, Gate 9/15 approval, test execution or production claim.
