# CI portabel, integrasi dan load test Smart School

## Metadata

- Version: `v1.0.0`
- Last updated: `2026-12-12`
- Changeset: `Rencana CI/CD portabel dan evidence.`
- Tipe: `referensi`

Status: usulan implementasi. Pelacak: https://github.com/ahliweb/awss/issues/46.

## Lingkup P1

Petakan stack dan ADR aktual; backend Rust/AWBMS dan frontend keluarga AWCMS sesuai keputusan produk. Test tenancy/RLS, role, CBT concurrency target 10.000 sebagai benchmark bukan klaim, offline sync/reconciliation, payment stub, backup/restore dan migration. Pisahkan heavy load test dari PR, data siswa sintetis, public hosted CI untuk untrusted PR, portable local CI untuk trusted work. Artifact digest, evidence, staging/UAT sesuai applicability.

## Kontrak dan acceptance

Review AGENTS/ADR, issue dan pipeline; gunakan entrypoint kanonik yang sama di CI lokal dan hosted. Catat dependency pin, exit status, resource profile, exact SHA, pipeline digest, test report dan artifact digest jika relevan. NOT_RUN bukan verified. Test failure/retry; check wajib SUCCESS, approval manusia sesuai kebijakan, release lock dan rollback. Tidak mengubah workflow/host/secret dalam PR docs ini. Update indeks dan changelog.

## Referensi

- [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use)
- [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)
- [SLSA](https://slsa.dev/)

## Changelog

### 2026-12-12 - v1.0.0

- Baseline roadmap; belum ada perubahan runtime.
