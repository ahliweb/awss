# AWSS — AhliWeb Smart School

Multi-school digital ecosystem specification and coordination for educational institutions. **Draft, no runtime or production readiness.**

- [Rust-first architecture decision](docs/ADR-0001-RUST-BACKEND.md): selected backend, frontend candidates, compatibility and blockers.
- [Master Blueprint](docs/MASTER-BLUEPRINT.md): 21 business groups / 94 capability IDs, architecture, reuse, risks and phases.
- [Reference validation](docs/REFERENCE-VALIDATION.md): verified source metadata, limitations and conflict dispositions.
- [Engineering roadmap](docs/ENGINEERING-ROADMAP.md): AWSES lifecycle, gate evidence, pilot and issue dependency graph.
- [Agent guide](AGENTS.md) and [Changelog](CHANGELOG.md).

**Owner direction (2026-12-08): Rust-first backend using [AWBMS](https://github.com/ahliweb/awbms) as the sole target system of record; relevant AWCMS frontend templates only.** [Architecture decision](docs/ADR-0001-RUST-BACKEND.md) defines the boundary. AWCMS remains a behavioral/security reference, not AWSS runtime. AWBMS is still in specification; school module admission and frontend compatibility await review (#2). No fallback Bun business backend. Pilot I02 is a design-readiness assessment (#3–#7); no product code until Gate 9.

Public learning reference: [AWSES in Curriculum as Code](https://github.com/ahliweb/cac/blob/main/docs/programs/awses.md). No private source documents, personal data, credentials, commercial records, or license claims. License selection is pending owner decision; public visibility alone does not grant reuse rights.

Status: v0.2.0 proposed, 2026-12-08. Backlog #1–#12. All capability statuses are candidate; runtime tests NOT_RUN.
