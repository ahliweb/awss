# AWSS contributor and agent guide

Version: v0.3.1 | 2026-12-10 | Status: DRAFT, pending independent review | Issue #1 | Document Changeset: FND-04
Read README, docs/ADR-0001-RUST-BACKEND.md, docs/ADR-0002-SCHOOL-DOMAIN-ADMISSION.md, docs/MASTER-BLUEPRINT.md, docs/REFERENCE-VALIDATION.md, docs/ENGINEERING-ROADMAP.md and docs/DECISIONS.md first; the AWBMS admission evidence is docs/admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md. IDs are namespaced: capability IDs `A01`…`U03`, references `REF-nn`, conflicts `CON-nn`, owner decisions `DEC-nnn`.

## Architecture boundary
Owner direction: Rust-first, AWBMS sole target business backend. Inspect current AWBMS AGENTS/README/Blueprint/PRD, ADRs, gates, tests, fixtures and HEAD. AWSS coordinates specifications; code ownership is decided in direction only (DEC-006, ADR-0002: candidate internal AWBMS modules after AWBMS v1 Gate 9), and the admission itself belongs to the AWBMS maintainers and is pending. AWBMS `PD-22` states that derived-application and module developers are not a v1 user group and that module admission stays internal (the "internal" rule is PD-22's, not Blueprint §14's); PD-22 revisits "when a derived product needs AWBMS". Do not expand v1 or invent extension paths. AWCMS is a reference only, not a source or runtime dependency or fallback backend. Reuse verified AWBMS capabilities; classify missing capabilities as port, redesign, admit or defer, and never assume current AWCMS modules exist in Rust. Foundations that AWBMS v1 excludes are BLOCKED (see the Master Blueprint). Relevant AWCMS frontend templates are Astro public/admitted USER admin, Lynx persona, and reviewed admin UI patterns; AWBMS compatibility and SYSTEM-admin ownership need explicit review. AWCMS-One is a UI reference only, with no embedded backend. No direct DB from clients, no dual authoritative writes.

## Lifecycle
Follow AWBMS ADR-0004 and the AWSES 18 steps with Gate 9 and Gate 15. Both upstream and slice readiness are required as applicable; no product implementation tickets before the applicable Gate 9. Gate 9 here means the lifecycle Definition of Ready, not verification gate VG-09 (performance evidence). User research and design may proceed while the backend is blocked, but not unapproved runtime. Do not assume AWCMS's Bun checks or staging profile apply to AWBMS. See the roadmap.

## Checks for AWSS documentation PRs
Every AWSS documentation PR records the following evidence in its body:
1. Read-back: re-read each changed file after the last edit.
2. Link resolution: every relative link and anchor resolves; external links are fetched and read before they are cited, and unreachable ones are marked `UNVERIFIED`.
3. ID coverage: the 94 capability IDs in 21 groups, the `REF-nn` and `CON-nn` registers and any other identifier registers are complete, unique and not renumbered.
4. Version, date and changelog: the version, date and `## Changelog` entry of every changed document are updated.
5. Public-safety scan: search the diff for secrets, personal data, private repository names, local paths, internal hostnames and addresses, and commercial terms.
6. No claim of compliance, readiness or executed tests without a named source.

AWBMS or frontend gates apply only to PRs in those repositories. Before release (Gate 15): contract-generated mock, consumer verification against the mock and the real backend, negative RLS tests and release evidence.

## Working rules
One issue, one branch, one PR. No direct commits to main after the initial bootstrap, no self-approval, and merges follow the decision register (DEC-002). No secrets, learner data, commercial or private source references, raw logs or unauthorized provider access. Fixtures and test data are synthetic. Usability sessions with real participants need consent (guardian consent for minors), and raw recordings and identities are never committed. Report blockers; never invent test results.

## Changelog
- v0.3.1 (2026-12-10): `PD-22` paraphrase completed (revisit trigger, source of the "internal" rule); placement decision DEC-006 and the admission documents added to the reading list (changeset `FND-04`).
- v0.3.0 (2026-12-09): independent review fixes. Checks for AWSS documentation PRs added; Gate 9 distinguished from VG-09; unscoped AWBMS gate sentence and fragments replaced; BLOCKED foundations referenced; decision register added to the reading list; header and changeset added.
- v0.2.0 (2026-12-08): initial contributor and agent guide, rebaselined to the AWBMS Rust-first direction.

## Bahasa Kode (Inggris AS)

> Standar lintas-portofolio internal pemilik (DL-165, EKS-27; penegakan DL-185).

- **EKS-27 Bahasa kode Inggris AS (DL-165).** Kode, skrip, komentar, dan teks lain di dalam kode (identifier, log, pesan galat teknis, keluaran CLI, nama uji, nama job CI) yang baru ditulis atau diubah WAJIB berbahasa Inggris ejaan Amerika Serikat, **walaupun perintah memakai bahasa lain**. Cakupannya mencakup juga nama berkas dan skrip, subperintah dan flag CLI, nama variabel lingkungan dan berkas state, serta kata kerja protokol; meniru gaya skrip lama berbahasa Indonesia bukan pengecualian. Agent menjawab dan melapor dalam bahasa prompt pengguna. Teks pengguna akhir produk mengikuti i18n produk, dan dokumen di luar kode, pesan commit, PR, serta issue tidak diatur butir ini. Identifier lama TIDAK BOLEH diganti nama di PR yang tujuannya lain, dan kontrak publik (skema basis data, API, event, variabel lingkungan, flag CLI) hanya diganti lewat migrasi kompatibel dan ADR/DL repo ini. Bila repo ini punya aturan bahasa kode lokal yang bertentangan, agent berhenti dan melapor.
