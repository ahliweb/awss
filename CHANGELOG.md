# Changelog

Version: v0.3.0 | 2026-12-09 | Status: DRAFT, pending independent review | Issue #1

## Unreleased — proposed v0.3.0 (2026-12-09)
- Add candidate AWQS question bank and CBT standard v0.2.0 for B06/C03 (`docs/AWQS-QUESTION-BANK-STANDARD.md`, #14), revised after independent review; no implementation, certification or Gate 9 claim.
- Initial public specification baseline: README, agent guide, ADR-0001, Master Blueprint (21 business groups, 94 capability IDs), reference register, engineering roadmap and decision register (`docs/DECISIONS.md`, DEC-001…DEC-005). The architecture was rebaselined to AWBMS as the sole target backend, with relevant AWCMS frontend templates, before the first merge; nothing was released earlier.
- Record the architecture decision, AWBMS internal admission and v1 scope, compatibility, parity and readiness constraints; revise all existing issues #1–#12.
- Independent review fixes (2026-12-09): explicit blocker for foundations outside AWBMS v1 with a status table; AWBMS baseline moved to 63c018a; SHA permalinks; register IDs renamed `REF-01`…`REF-26` and `CON-01`…`CON-18`; ADR-0001 status and Context; documentation PR checks; per-document changelogs. The first drafting pass on 2026-12-08 was versioned v0.2.0.
- No application runtime, release, license selection, deployment, upstream ADR change, Gate 9/15 approval, test execution or production claim.
