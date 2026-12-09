# AWSS decision register
Version: v0.2.0 | 2026-12-10 | Status: DRAFT, pending independent review | Issues #1 and #2 | Lifecycle step: 1
Document Changeset: ADM-01
Evidence baseline: AWSS main e1d05d4; issue #1 and its owner-decision comment read on 2026-12-09; owner answers of 2026-12-10 (DEC-006, DEC-007) transcribed from the standard decision dialog.

IDs are namespaced: capability IDs `A01`…`U03`, references `REF-nn`, conflicts `CON-nn`, owner decisions `DEC-nnn`.

## Purpose and scope
This register lists the decisions that the repository owner has made for the AWSS specification programme, with the date, the role that decided, where the decision is recorded and what follows from it. It exists so that a reader of the repository can find a decision without reading issue threads. It records programme governance only.

It does not authorize product implementation, does not pass any Gate 9 or Gate 15, and does not replace real human activities such as user testing, process-owner validation, or legal or retention approval. It adds no decision that the owner did not make: each entry below is transcribed from its recorded source. Where this register and its source differ, the source wins and this register is corrected. Related documents: [ADR-0001](ADR-0001-RUST-BACKEND.md) holds the architecture decision in full; the [engineering roadmap](ENGINEERING-ROADMAP.md) holds the issue backlog.

## Decisions
| ID | Date | Decision | Decided by | How recorded | Consequence |
| --- | --- | --- | --- | --- | --- |
| DEC-001 | 2026-12-08 | Rust-first direction: AWBMS is the sole target system of record; the AWCMS family supplies frontends only | Repository owner | [Issue #1, section "Architecture rebaseline"](https://github.com/ahliweb/awss/issues/1); [ADR-0001](ADR-0001-RUST-BACKEND.md) | No second business backend, no permanent dual write, no automatic fallback backend. AWCMS is a behavioural and security reference, not a runtime dependency. Placement of the school domain is recorded in DEC-006; AWBMS-side admission stays with the AWBMS maintainers. |
| DEC-002 | 2026-12-09 | OD-01, who merges the documentation PRs (#13, #15 and the PRs for #2–#12, #16–#21): selected "Orchestrator merge berurutan (Disarankan)" | Repository owner | [Issue #1 comment, "Owner decisions and audit trail"](https://github.com/ahliweb/awss/issues/1#issuecomment-7551660078) | After an independent agent review, fixes, and all checks `SUCCESS`, the orchestrator merges each documentation PR in dependency order and records the action on the PR. This replaces per-PR human review for this documentation backlog; each merge is reversible by a revert PR. |
| DEC-003 | 2026-12-09 | OD-02, disposition of blockers that need real human activity (user testing, school process owner, retention or legal approval): selected "Lanjut sebagai kandidat (Disarankan)" | Repository owner | [Issue #1 comment, "Owner decisions and audit trail"](https://github.com/ahliweb/awss/issues/1#issuecomment-7551660078) | Downstream specifications are written as candidates marked pre-UXT and not frozen. User testing (UXT) is recorded `NOT_RUN`. The Gate 9 reviews (#7, #21) record "not passed" with blockers and owners. Issues #3, #4 and #16 stay open with a list of remaining activities. |
| DEC-004 | 2026-12-09 | OD-03, GitHub setting "Automatically delete head branches": selected "Aktifkan (Disarankan)" | Repository owner | [Issue #1 comment, "Owner decisions and audit trail"](https://github.com/ahliweb/awss/issues/1#issuecomment-7551660078) | Enabled for this repository. |
| DEC-005 | 2026-12-09 | OD-04, standard issue labels and triage: selected "Sinkronkan dan triase (Disarankan)" | Repository owner | [Issue #1 comment, "Owner decisions and audit trail"](https://github.com/ahliweb/awss/issues/1#issuecomment-7551660078) | Standard labels added (additive only); all 19 open issues triaged. |
| DEC-006 | 2026-12-10 | Placement and code ownership of the school domain (issue #2): selected "Admission internal AWBMS (Disarankan)" = `ADM-OPT-1` | Repository owner | [ADR-0002](ADR-0002-SCHOOL-DOMAIN-ADMISSION.md); [issue #2](https://github.com/ahliweb/awss/issues/2) | Candidate internal AWBMS modules owned by AWBMS maintainers, opened only after AWBMS v1 Gate 9; AWSS stays specification and coordination. No v1 expansion; `PD-22` not reopened. Not an admission or implementation authorisation. Accepted costs: AWBMS capacity; DPIA coverage of children's data. |
| DEC-007 | 2026-12-10 | Upstream request (issue #2): selected "Ajukan sekarang (Disarankan)" | Repository owner | [Upstream issue text](admission/UPSTREAM-ISSUE-DRAFT.md); [ADR-0002](ADR-0002-SCHOOL-DOMAIN-ADMISSION.md) | One issue is filed in `ahliweb/awbms`, asking the AWBMS maintainers only for dispositions (admission path, milestone, prerequisite triage); no code, no ADR change, no v1 expansion. The AWBMS answer is theirs and is awaited; until then admission is `PENDING`. |

The selected options are quoted in Indonesian as the owner chose them; the consequence column is the English text recorded in the comment. The comment was written by the orchestrating agent on the owner's instruction after the owner answered a standard decision dialog on 2026-12-09 (Asia/Jakarta). DEC-006 and DEC-007 come from a later standard decision dialog answered on 2026-12-10 (Asia/Jakarta); the options are quoted as the owner selected them and the consequence text is English. The issue #1 comment also lists the label, repository-setting and triage actions taken outside the repository tree, with their evidence; those actions are not repeated here.

## What this document does not claim
- It does not claim that any gate, review or test has passed or been executed.
- It does not record a decision about licence (open, owner), nor any AWBMS-side admission, milestone or scope decision (open, AWBMS maintainers); DEC-006 records only the AWSS placement direction.
- It does not record any decision that is not listed in the table.

## Changelog
- v0.2.0 (2026-12-10), independent review fixes F2-01…F2-11: DEC-006 consequence cell shortened.
- v0.2.0 (2026-12-10): add DEC-006 (placement `ADM-OPT-1`, issue #2) and DEC-007 (file the upstream AWBMS issue); DEC-001 consequence and the non-claims updated accordingly. Changeset `ADM-01`.
- v0.1.0 (2026-12-09): initial register with DEC-001 (owner direction 2026-12-08) and DEC-002…DEC-005 (owner decisions OD-01…OD-04 recorded 2026-12-09).
