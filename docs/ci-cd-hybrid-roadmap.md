# CI portabel, integrasi dan load test Smart School

## Metadata

- Version: `v1.2.0`
- Last updated: `2026-12-12`
- Changeset: `Menambah kondisi nyata terverifikasi 2026-12-12: AWSS repo spesifikasi tanpa kode, workflow, atau runner; CBT 10.000 hanya hipotesis.`
- Tipe: `referensi`

Status: usulan implementasi. Pelacak: https://github.com/ahliweb/awss/issues/46.

## Lingkup P1

Petakan stack dan ADR aktual; backend Rust/AWBMS dan frontend keluarga AWCMS sesuai keputusan produk. Test tenancy/RLS, role, CBT concurrency target 10.000 sebagai benchmark bukan klaim, offline sync/reconciliation, payment stub, backup/restore dan migration. Pisahkan heavy load test dari PR, data siswa sintetis, public hosted CI untuk untrusted PR, portable local CI untuk trusted work. Artifact digest, evidence, staging/UAT sesuai applicability.

## Kontrak dan acceptance

Review AGENTS/ADR, issue dan pipeline; gunakan entrypoint kanonik yang sama di CI lokal dan hosted. Catat dependency pin, exit status, resource profile, exact SHA, pipeline digest, test report dan artifact digest jika relevan. NOT_RUN bukan verified. Test failure/retry; check wajib SUCCESS, approval manusia sesuai kebijakan, release lock dan rollback. Tidak mengubah workflow/host/secret dalam PR docs ini. Update indeks dan changelog.

## Kondisi nyata (diverifikasi 2026-12-12 terhadap `main`)

AWSS adalah repo spesifikasi dan koordinasi (README: "Draft, no runtime or production readiness"). Dokumen ini adalah rencana untuk repo implementasi pemilik di masa depan, bukan deskripsi pipeline AWSS.

| Pernyataan | Status | Bukti |
| --- | --- | --- |
| Workflow CI, runner, atau skrip uji di repo ini | Tidak ada | tidak ada `.github/workflows/`, `.changeset/`, maupun berkas kode; isi repo hanya `docs/`, `README.md`, `AGENTS.md`, `CHANGELOG.md` |
| Test tenancy/RLS, CBT, offline sync, payment, backup/restore | Belum ada; semua `NOT_RUN` | dokumen kesiapan menyatakan uji runtime `NOT_RUN`; kode produk tidak ada sebelum Gate 9 slice yang berlaku |
| Gate 9 slice | Belum lolos | `docs/slices/i02/I02-GATE-9-RECORD.md` (SLC-I02-P0) dan `docs/slices/awqs/AWQS-GATE-9-RECORD.md` (SLC-QB-P0): hasil checklist tidak lolos, keputusan DEC-013 |
| CBT 10.000 konkuren | Hipotesis, bukan benchmark | `docs/AWQS-QUESTION-BANK-STANDARD.md` dan `docs/readiness/OPERATIONAL-READINESS-PLAN.md` (WLD-01: kandidat, tidak diterima AWBMS); CBT belum diterima di AWBMS v1 |
| Backend Rust/AWBMS sebagai target tunggal | Arah pemilik | `docs/ADR-0001-RUST-BACKEND.md`, `docs/ADR-0002-SCHOOL-DOMAIN-ADMISSION.md` (modul kandidat setelah Gate 9 v1 AWBMS) |
| Pemeriksaan PR dokumen AWSS | Berlaku | `AGENTS.md` "Checks for AWSS documentation PRs": read-back, tautan, cakupan ID, versi, pemindaian keamanan publik, tanpa klaim tanpa sumber |
| Entrypoint CI kanonik, runner, Ansible | Belum ada | semua isi bagian Lingkup, Kontrak, dan Ansible di bawah adalah usulan untuk repo implementasi |

Seluruh item acceptance yang menyangkut pipeline, digest artefak, dan uji kegagalan berstatus `NOT_RUN` sampai repo implementasi ada; dokumen ini tidak boleh dikutip sebagai bukti uji atau kesiapan.

## Referensi

- [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [SLSA](https://slsa.dev/)

## Ansible dan DevSecOps (validasi 2026-12-12)

Ansible pada operator untuk parity lab lokal/cloud, provisioning DB/test runner dan rollout; tidak mengelola data siswa atau kunci payment di playbook. Uji tenant, RBAC, CBT anti-fraud, offline reconciliation, backup/restore, payment stub dan beban secara terisolasi. Benchmark concurrency terpisah dari PR, data sintetis, tidak mengklaim kapasitas tanpa hasil.

DevSecOps end-to-end: threat model/data classification, review, secret/SAST/SCA dan IaC lint sesuai ekosistem, pin dependency/toolchain, SBOM/provenance/signing sesuai artifact, negative/integration/security test, release gate dan least privilege deployment, monitoring/drift/CVE/incident/rollback. Reuse pipeline kanonik dan kontrol existing; tidak menambah scanner redundan. Jika memakai Ansible, operator memakai reviewed role/inventory dan pinned isolated EE; check mode bukan sandbox, preview credential read-only, approval bound to plan/target/digest, no free-form shell/extra-vars, no secrets from PR. Uji syntax/lint, idempotence dua run dan postcondition. Bukti exact SHA/toolchain/policy/artifact digest, NOT_RUN bukan verified. Tidak ada runtime atau deployment lewat dokumen ini.

Referensi: [Ansible check mode](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html), [SSDF](https://csrc.nist.gov/pubs/sp/800/218/final), [SLSA](https://slsa.dev/).

## Changelog

### 2026-12-12 - v1.2.0

- Menambah bagian kondisi nyata terverifikasi: tanpa workflow, runner, atau kode di AWSS; CBT 10.000 hipotesis; semua uji `NOT_RUN`.

### 2026-12-12 - v1.1.0

- Rencana DevSecOps/Ansible dan acceptance criteria.

### 2026-12-12 - v1.0.0

- Baseline roadmap; belum ada perubahan runtime.
