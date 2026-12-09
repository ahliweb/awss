# AWSS — AhliWeb Smart School

Multi-school digital ecosystem specification and coordination for educational institutions. **Draft, no runtime or production readiness.**

- [Rust-first architecture decision](docs/ADR-0001-RUST-BACKEND.md): selected backend, frontend candidates, compatibility and blockers.
- [Master Blueprint](docs/MASTER-BLUEPRINT.md): 21 business groups / 94 capability IDs, architecture, reuse, risks and phases.
- [Reference validation](docs/REFERENCE-VALIDATION.md): verified source metadata, limitations and conflict dispositions.
- [Decision register](docs/DECISIONS.md): owner decisions DEC-001…DEC-005 with date, record and consequence.
- [Engineering roadmap](docs/ENGINEERING-ROADMAP.md): AWSES lifecycle, gate evidence, pilot and issue dependency graph.
- [AWQS question bank standard](docs/AWQS-QUESTION-BANK-STANDARD.md): candidate canonical question-bank and CBT standard for B06/C03 (v0.2.0, #14); not an implementation authorization.
- [Agent guide](AGENTS.md) and [Changelog](CHANGELOG.md).

**Owner direction (2026-12-08): Rust-first backend using [AWBMS](https://github.com/ahliweb/awbms) as the sole target system of record; relevant AWCMS frontend templates only.** [Architecture decision](docs/ADR-0001-RUST-BACKEND.md) defines the boundary. AWCMS remains a behavioral/security reference, not AWSS runtime. AWBMS is still in specification; school module admission and frontend compatibility await review (#2). No fallback Bun business backend. Pilot I02 is a design-readiness assessment (#3–#7); no product code until Gate 9.

Public learning reference: [AWSES in Curriculum as Code](https://github.com/ahliweb/cac/blob/622d3158a1cf179149f883d96d9b3c14032dbdc7/docs/programs/awses.md). No private source documents, personal data, credentials, commercial records, or license claims. License selection is pending owner decision; public visibility alone does not grant reuse rights.

Status: v0.3.0, 2026-12-09, DRAFT pending independent review. Backlog #1–#12 and AWQS #14, #16–#21 (B06/C03, PR #15). All capability statuses are candidate; runtime tests NOT_RUN.

IDs are namespaced: capability IDs `A01`…`U03`, references `REF-nn`, conflicts `CON-nn`.
