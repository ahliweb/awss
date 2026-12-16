# AI output quality and external concept adoption

## Metadata

- Version: `v1.0.0`
- Last updated: `2026-12-16`
- Changeset: `Add task-specific evidence-first quality guidance`
- Status: `DRAFT, documentation proposal, pending independent review`
- Issue: `#48`
- Tipe: `referensi`

## Scope and status
Specification and coordination repository for a multi-school digital ecosystem (draft; no code, runtime or production readiness). Documentation proposal only; follow [AGENTS.md](../AGENTS.md) and the existing ADRs. Use available internal cross-portfolio skill procedures; no duplicate canonical registry or permission grant.

## Applicable procedure
Use original learning labs and fact-checked educational media. Review student, teacher and parent portals for accessibility, mobile, real actions and privacy. Target the AWBMS Rust-first backend (AWBMS is a specification; admission pending) and AWCMS frontend templates only after the AWBMS compatibility review (ADR-0002, #2); no independent architecture change. Preserve ADR-0002 (DEC-006) and the Gate 9 records.

1. Define task, audience, acceptance criteria, approved stack and authority. For UI require design direction and real controls; check keyboard, accessibility, responsive layout, loading/empty/error/permission states and truthful claims. For comments preserve rationale, legal notices and invariants; no executable edits in comment-only review.
2. For API/cloud tasks use current contracts, input validation, authorization, isolation, retries/timeouts, secret handling and negative tests. Do not apply visual style rules to backend/data/infra/test-only work.
3. For learning/media/knowledge tasks verify facts, rights, data classification, provenance, reproducibility and human review. No copying protected expression, paid compute or external execution without authorization.
4. Record PASS / FAIL / NOT RUN / N/A per applicable check, evidence, environment, severity and remediation; justify N/A. Required FAIL/NOT RUN blocks readiness. Run native checks without weakening them; independent review precedes merge. Future implementation remains subject to the applicable AWSES gates 9 and 15 and repository controls. No production or runtime change.

## Sources and licensing
Concepts only. No code, skill, file or text is imported or copied from the sources below.

- [Anti-Slop](https://github.com/miqdadbadjuber/anti-slop), MIT: seven skills reviewed as concepts, no files imported.
- Public repositories on the GitHub account [davidalfasunarna](https://github.com/davidalfasunarna?tab=repositories), including [3D Engineering Video](https://github.com/davidalfasunarna/3d-engineering-video-claude-skills) (GPL-3.0): reviewed only as high-level concepts; no code, skill or text was read in order to copy or adapt it. Repositories without a verified licence are not used as sources.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) as references. ISO/IEC 25010 and the ISO/IEC 27001, 27002 and 27005 series are named only as reference standards; no certification or conformance is claimed. Audit and pin any future vendor import, retain notices and record provenance.

## Changelog

### 2026-12-16 - v1.0.0

- Add task-specific evidence-first quality guidance and the adoption status of external concepts (documentation proposal).
