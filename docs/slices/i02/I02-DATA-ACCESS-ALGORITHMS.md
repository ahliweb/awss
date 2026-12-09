# I02 School Library Circulation and Membership: Data Model, Access Model and Algorithms

Version: v0.2.4 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, pending independent review | Issue #5 | Lifecycle step(s): 5, 6, 7

Document Changeset: I02-04

Evidence baseline: AWSS main `83f7942` (v0.2.2 aligned at `8c6b218`: PRD v0.4.0, threat and privacy analysis v0.4.0, UX document v0.2.2, `DEC-001` to `DEC-012` in DECISIONS v0.3.1 including its "Upstream dispositions" section, admission documents; read 2026-12-10); AWBMS `63c018a8b89f8a4cc883194cdf7d15bf2c1e2953` (ERD and data dictionary v0.4.0, authorization matrix v0.2.1, algorithm specification v0.2.0, ADR-0014 to ADR-0016, PRD; read through the local object database, 2026-12-10); awbms#136 observed `CLOSED` (completed 2026-12-09T21:53:38Z) with AWBMS ADR-0022, which accepts a candidate admission path opened only after the v1 Gate 9 decision in awbms#124, through a post-v1 PRD delta and an ADR; admission itself stays `PENDING` and request 4 (`OQ-01`, `DEC-012`) is not answered (read-only, 2026-12-10); PostgreSQL current documentation pages listed in section 2 (fetched 2026-12-10). No process owner, security reviewer, privacy reviewer or database specialist has reviewed this document, and nothing here was executed.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** This document carries pilot slice I02 (school library circulation: lending a physical copy to a member and recording its return) through lifecycle steps 5 to 7: the entity-relationship design and data dictionary (step 5), the permission, attribute, separation-of-duties and row-level-security design (step 6), and the domain algorithms with state machines, invariants and negative test oracles (step 7). It exists so that the invariant "one copy, one active loan" and the privacy posture of the PRD can be reviewed as a data and algorithm design before contracts (issue #6) and the Gate 9 review (issue #7).

**Scope.** Ten candidate tables `TBL-I02-001` to `010`, three derived views `VW-I02-001` to `003`, permissions `PERM-I02-001` to `018`, role templates `RT-I02-01` to `04`, separation-of-duties rules `SOD-I02-01` to `05`, row-level-security policies `RLS-I02-001` to `009` with negative cases `RLN-I02-01` to `12`, algorithms `ALG-I02-001` to `017`, invariants `INV-I02-001` to `018`, failure modes `FM-I02-01` to `17`, worked examples `WE-I02-01` to `05`, the anonymous action `AA-I02-01` and negative test oracles `TST-I02-DM-001` to `045`, all `NOT_RUN`.

**Non-goals.** No migration, no executable DDL, no product code and no API contract (issue #6). Illustrative SQL and pseudocode are non-normative. No new AWBMS table is numbered and no AWBMS document is changed; AWBMS platform tables are referenced by the identifiers they already have at `63c018a`. Nothing here decides retention periods, lawful basis, policy values or placement.

**Placement.** Under `DEC-006` ([DECISIONS.md](../../DECISIONS.md)) the library is a candidate INTERNAL AWBMS module, admitted only after AWBMS v1 Gate 9, and under [ADR-0001](../../ADR-0001-RUST-BACKEND.md) AWBMS is the sole system of record. Admission, reuse of platform capabilities and the Gate 9 outcome stay `BLOCKED` on `BLK-I02-01` and on the post-v1 PRD delta and ADR that AWBMS ADR-0022 requires (awbms#136 is closed). The module key `library_circulation` used below is a `CANDIDATE` name only. Under `DEC-008` each school is its own tenant, so every table is tenant-scoped and a library belongs to exactly one school.

**Relationships.** Upstream: [PRD](I02-DISCOVERY-PRD.md) (`REQ-I02-001` to `069`, `PAR-I02-`, `RSN-I02-`, SOP and process models), [threat and privacy analysis](I02-THREAT-PRIVACY.md) (`DPI-`, `RET-`, `ACC-`, `OPR-`, `AUD-`, `THR-`), [UX document](I02-UX-PROTOTYPE-UXT.md) (`DN-I02-01` to `18`), [admission evidence](../../admission/AWBMS-ADMISSION-FRONTEND-COMPATIBILITY.md), [ADR-0002](../../ADR-0002-SCHOOL-DOMAIN-ADMISSION.md). Downstream: issue #6 (contracts consume the permissions, refusal codes and data needs), issue #7 (Gate 9). This document follows the AWBMS conventions at `63c018a` (composite tenant keys, five classification levels, retention classes, forced row-level security, append-only audit, one owning module per table, idempotency records, outbox) by reference and does not redefine them.

**Notation.** Classification `Cl` uses the AWBMS codes: `P` Public, `I` Internal, `C` Confidential, `R` Restricted-personal, `S` Secret-credential (no `S` column exists here). PII flag: `N` no, `Y` personal data, `Y*` personal data that is specific data when the member is a child (UU 27/2022 Art. 4(2)(e), as read in the threat document). `Ret` names the candidate retention class of the threat document: `01` to `15` stand for `RET-I02-01` to `15`, `reference` means reference data that lives with the tenant, `rebuilt` means a derived copy, `gap` means no `RET-I02` row exists (none remains since the threat analysis v0.4.0), `n/a` means no personal data; every period is `(set by owner; not yet set)`. Actor letters follow the AWBMS matrix: `H` human staff principal, `A` anonymous caller resolved to a tenant by verified host, `W` worker (one tenant at a time), `O` operator, `IM` importer.

## 2. Evidence and external references

| ID | Source | What it supports | Status |
| --- | --- | --- | --- |
| EV-I02-DM-01 | AWBMS ERD v0.4.0 at `63c018a`, sections 2, 3, 5 | Composite keys, classification, retention classes, tenant fence, audit append-only, idempotency table, one writer per table | VERIFIED (2026-12-10) |
| EV-I02-DM-02 | AWBMS authorization matrix v0.2.1 at `63c018a`, sections 2 to 8 | Permission key format, flags, role templates, ABAC attributes, separation of duties, policy patterns, hold policy | VERIFIED (2026-12-10) |
| EV-I02-DM-03 | AWBMS algorithm specification v0.2.0 at `63c018a`: `ALG-01`, `04`, `05`, `12`, `15`, `16`, `17` | Request pipeline, authorization decision, atomic audit and outbox, idempotency, retention and hold, restore gate, subject requests | VERIFIED (2026-12-10) |
| EV-I02-DM-04 | AWBMS PRD at `63c018a`: `REQ-006`, `REQ-024`, `REQ-039`, `REQ-041`, `REQ-042`, `PD-07` | Revocation bound 5 seconds, 24-hour idempotency expiry, hold and retention duties | VERIFIED (2026-12-10) |
| EV-I02-DM-05 | [PostgreSQL: partial indexes](https://www.postgresql.org/docs/current/indexes-partial.html) | A unique index over a subset of rows enforces uniqueness among rows that satisfy its predicate | VERIFIED (fetched 2026-12-10) |
| EV-I02-DM-06 | [PostgreSQL: transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) | Read Committed updaters and lockers wait for a concurrent updater and then re-evaluate the `WHERE`; each Read Committed statement sees data committed before it began; Repeatable Read and Serializable require retry after a serialization failure | VERIFIED (fetched 2026-12-10) |
| EV-I02-DM-07 | [PostgreSQL: explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html) | Row locks last until transaction end; explicit locking can cause deadlocks, which the server resolves by aborting one transaction | VERIFIED (fetched 2026-12-10) |
| EV-I02-DM-08 | [PostgreSQL: CREATE POLICY](https://www.postgresql.org/docs/current/sql-createpolicy.html) | `SELECT FOR UPDATE` and `FOR SHARE` are subject to the `UPDATE` policy as well as the `SELECT` policy | VERIFIED (fetched 2026-12-10) |
| EV-I02-DM-09 | [PostgreSQL: CREATE VIEW](https://www.postgresql.org/docs/current/sql-createview.html) | A view with `security_invoker` checks base relations with the caller's privileges | VERIFIED for the property; the minimum PostgreSQL version `UNVERIFIED` (not read) |
| EV-I02-DM-10 | [PostgreSQL: error codes](https://www.postgresql.org/docs/current/errcodes-appendix.html) | `40001` serialization_failure, `40P01` deadlock_detected, `23505` unique_violation, `55P03` lock_not_available, `23P01` exclusion_violation (the codes only; see the `UNVERIFIED` list for their triggers) | VERIFIED (fetched 2026-12-10) |
| EV-I02-DM-11 | [PostgreSQL: client connection defaults](https://www.postgresql.org/docs/current/runtime-config-client.html) | `default_transaction_isolation` defaults to read committed; `lock_timeout` applies to each lock acquisition and is disabled at zero | VERIFIED (fetched 2026-12-10) |

`UNVERIFIED` and not read: exclusion constraints and the `btree_gist` extension (used only by an optional candidate in `ALG-I02-010`); that a plain `INSERT` waits for a concurrent uncommitted insert of the same unique key and then fails with `23505` (described in the PostgreSQL index-uniqueness documentation, not read); that expiry of `lock_timeout` raises `55P03` (not stated on the pages read); the PostgreSQL version in which `security_invoker` appeared; the PostgreSQL version that AWBMS targets; the cost of the proposed locks under load (no measurement exists, `BLK-I02-DM-08`).

## 3. Step 5: candidate data model

### 3.1 Module, ownership and inputs

| Item | Candidate rule |
| --- | --- |
| Owning module | One module, `library_circulation` (`CANDIDATE`), is the only writer of `TBL-I02-001` to `010`. Other modules read only through a published read model or port, as AWBMS section 3.1 requires |
| Copy identity (I01) | Not specified by any slice (`BLK-I02-06`). I02 holds only an opaque `title_ref` and an optional `catalogue_copy_ref` supplied by I01 and no copy or title metadata. A composite foreign key replaces the opaque reference once I01 defines a table (`OQ-I02-DM-01`) |
| Member identity (A03) | Not specified (`BLK-I02-06`). I02 holds an opaque `member_ref` and a card code. Name, class and photo are never copied (`DPI-I02-02`); the desk resolves them for display from the identity source |
| Tenant | Every table is tenant-scoped under the AWBMS tenant fence; the tenant is the school (`DEC-008`). No foundation-level table and no cross-tenant read exist |
| Platform tables used by reference | AWBMS tables listed under the diagram below, owned by AWBMS modules; I02 never writes them except through the platform audit, outbox and idempotency paths |

```mermaid
flowchart LR
  I01["I01 catalogue, input only, not specified"] -->|"title and copy references"| MOD
  A03["A03 identity, input only, not specified"] -->|"opaque member reference"| MOD
  subgraph MOD["Candidate module library_circulation, one owning module"]
    T["TBL-I02-001 to 010 and VW-I02-001 to 003"]
  end
  MOD -->|"audit, outbox, idempotency in the same transaction"| PLAT["AWBMS platform tables, owned by AWBMS modules"]
  PLAT -->|"outbox events, no member data"| W["Worker: OPAC projection and retention"]
  W --> T
  OPAC["Anonymous OPAC, no key"] -->|"reads TBL-I02-010 only"| T
```

AWBMS platform tables referenced at `63c018a` (verified in the ERD, section 5): `TBL-001` tenants, `TBL-004` principals (opaque staff references), `TBL-018` to `025` access control, `TBL-027` tenant modules, `TBL-029` audit events, `TBL-030` authorization decisions, `TBL-032` outbox events, `TBL-034` event consumer effects, `TBL-035` jobs, `TBL-038` idempotency keys, `TBL-039` and `040` retention registry, `TBL-041` subject requests, `TBL-042` legal holds, `TBL-043` lifecycle runs, `TBL-044` erasure ledger, `TBL-045` revocation ledger, `TBL-076` operator access grants.

The diagram shows that I02 owns its tables, consumes two unspecified inputs by opaque reference, writes audit, events and idempotency records only through platform tables in its own transaction, and exposes the public side through one derived table.

### 3.2 Entity-relationship diagram

```mermaid
erDiagram
  member_categories ||--o{ memberships : "classifies"
  member_categories ||--o{ loans : "category snapshot"
  memberships |o--o{ loans : "borrows until dissociated"
  circulation_copies ||--o{ loans : "lent as"
  circulation_copies ||--o{ copy_status_history : "changes"
  reason_codes |o--o{ loans : "override or late reason"
  reason_codes |o--o{ copy_status_history : "restore or found reason"
  circulation_copies |o--o{ refusal_records : "named in"
  memberships |o--o{ refusal_records : "named until purge"
  circulation_copies }o..o| opac_availability : "recomputed by title_ref"
  member_categories {
    uuid tenant_id PK
    uuid id PK
    text category_code
    integer loan_period_days
    integer max_active_loans
  }
  memberships {
    uuid tenant_id PK
    uuid id PK
    uuid member_ref
    text member_code
    text status
  }
  circulation_copies {
    uuid tenant_id PK
    uuid id PK
    text copy_code
    uuid title_ref
    text status
  }
  loans {
    uuid tenant_id PK
    uuid id PK
    uuid copy_id FK
    uuid membership_id FK
    text state
    date due_on
    text close_outcome
  }
  copy_status_history {
    uuid tenant_id PK
    uuid id PK
    uuid copy_id FK
    text transition_kind
  }
  refusal_records {
    uuid tenant_id PK
    uuid id PK
    text reason_code
  }
  opac_availability {
    uuid tenant_id PK
    uuid id PK
    uuid title_ref
    integer available_count
  }
```

The diagram shows the relationships among the circulation tables; every reference is a composite foreign key `(tenant_id, x_id)`, the public projection is related to copies only by the opaque `title_ref`, and `library_settings`, `lookup_records` and the AWBMS platform tables are described in section 3.5.

### 3.3 Table register

| TBL | Table | Owner | Contents | `Ret` (candidate) | Hold |
| --- | --- | --- | --- | --- | --- |
| `TBL-I02-001` | `library_settings` | `library_circulation` | One row per school: lookup switches, time zone, closed-loan retention override (`PAR-I02-09`) | Reference data, lives with the tenant | no |
| `TBL-I02-002` | `member_categories` | `library_circulation` | Member categories with loan period, limit, overdue threshold (`PAR-I02-01` to `04`) | Reference data | no |
| `TBL-I02-003` | `reason_codes` | `library_circulation` | Coded lists for override, late entry, restore or found (`PAR-I02-07`, `08`, `11`) | Reference data | no |
| `TBL-I02-004` | `memberships` | `library_circulation` | One membership per person per school: opaque member reference, card code, category, status, validity | `RET-I02-12`; period `(set by owner; not yet set)` (`BLK-I02-DM-02`) | by row |
| `TBL-I02-005` | `circulation_copies` | `library_circulation` | Circulation state of one physical copy: code, title reference, status, version | Lives while the copy exists; no personal data | no |
| `TBL-I02-006` | `loans` | `library_circulation` | One row per loan with state, dates, outcome, closure facts (the return outcome is part of the row) | `RET-I02-01`, `02`, `03`, `05`; periods `(set by owner; not yet set)` | by row |
| `TBL-I02-007` | `copy_status_history` | `library_circulation` | Append-only record of each copy status change; it has no `purge_after` until the period of `RET-I02-13` is set | `RET-I02-13`; period `(set by owner; not yet set)` (`BLK-I02-DM-02`) | by row |
| `TBL-I02-008` | `refusal_records` | `library_circulation` | Refused staff requests: reason code, operation, opaque references | `RET-I02-04` | by row |
| `TBL-I02-009` | `lookup_records` | `library_circulation` | Lookups without a card: actor, time, key type; never the key value | `RET-I02-11` | by row |
| `TBL-I02-010` | `opac_availability` | `library_circulation` | Public projection per title: availability flag, count, projection time | Derived, rebuilt; no personal data | no |

Views (derived, no table, `security_invoker`, `EV-I02-DM-09`): `VW-I02-001` `overdue_loans` (active loans past due in the school's local day, `REQ-I02-022`, `023`), `VW-I02-002` `member_active_loans` (`REQ-I02-065`), `VW-I02-003` `closed_loan_history` (closed loans of one membership, `REQ-I02-037`). No view is readable by an anonymous caller.

Mapping of the threat document's data inventory: `DPI-I02-01`, `03` to `TBL-I02-004`; `DPI-I02-02` not stored; `DPI-I02-04` to `TBL-I02-005`; `DPI-I02-05`, `06`, `08` to `TBL-I02-006`; `DPI-I02-07` to `TBL-I02-008`; `DPI-I02-09`, `10` to staff references and AWBMS `TBL-029`; `DPI-I02-11` to `TBL-I02-010`; `DPI-I02-12` outside I02 (edge and AWBMS limiter); `DPI-I02-13` to AWBMS `TBL-038`; `DPI-I02-14` paper, outside the system; `DPI-I02-15` to AWBMS `TBL-041`; `DPI-I02-16` platform backups; `DPI-I02-17` to `TBL-I02-009`.

### 3.4 What is not stored

| Not stored | Why | Trace |
| --- | --- | --- |
| Member name, class, photo, contact details | Resolved from the identity source for display only | `DPI-I02-02`, `REQ-I02-041`, `062` |
| Reading profile, recommendations, member-level analytics | Purpose limitation; no column or table supports them | `REQ-I02-025`, `PUR-I02-X` |
| Loan history beyond retention | Member link removed at the end of the period, or at closing when no period is set | `REQ-I02-039`, `040` |
| Any fine, fee, deposit or payment amount | No money handling; lost is a status only | `REQ-I02-024` |
| Member data on a desk device | Server-side only; the idempotency key is an opaque value, not member data | `REQ-I02-045`, `050` |
| Free-text reasons | Reasons are coded; free text could hold personal facts | `DPI-I02-08` |
| Lookup key values, search text | Only the key type is recorded | `REQ-I02-056` |
| Network address, user agent, session identifier | Platform concerns; none appears in any I02 table | `OPR-I02-05` |
| Reservations, renewals, class sets, kiosk, stocktake | Deferred or out of the first slice | PRD section 4 |

### 3.5 Data dictionary

Every table carries the AWBMS standard columns: `tenant_id uuid NOT NULL` (first column, `I`, `N`), `id uuid NOT NULL` (`I`, `N`), `created_at timestamptz NOT NULL DEFAULT now()` (`I`, `N`) and, unless the table is append-only (`S0-ro`), `updated_at timestamptz NOT NULL DEFAULT now()`. The primary key is `(tenant_id, id)`. Only additional columns are listed. A column marked `FT` is free text and is redacted from logs. Text enumerations are `text` with a `CHECK`, as AWBMS section 2.1 requires.

**Cross-tenant protection.** Every reference between I02 tables is `FOREIGN KEY (tenant_id, x_id) REFERENCES x (tenant_id, id)`; a single-column reference is a defect. A loan therefore cannot name a copy or a member of another school even if the row-level policy were absent (`INV-I02-002`). References to AWBMS `TBL-004` principals use the same composite form.

#### `TBL-I02-001` library_settings (S0)

`UNIQUE (tenant_id)`. A missing row means no policy is configured and lending is refused `POLICY_MISSING`.

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `time_zone` | `text` | `NOT NULL`; an IANA zone name from a list the owner sets; defines the school-local day for due and overdue (`REQ-I02-022`); AWBMS holds no tenant time zone at `63c018a` | I | N | reference |
| `lookup_by_member_code` | `boolean` | `NOT NULL DEFAULT false` (`PAR-I02-09`, `OQ-I02-08`) | I | N | reference |
| `lookup_by_member_name` | `boolean` | `NOT NULL DEFAULT false`; candidate of `OQ-I02-08` option 2 only | I | N | reference |
| `closed_loan_retention_days` | `integer` | `NULL`, `CHECK (> 0)`; `NULL` means not configured (`REQ-I02-040`); a tenant override that AWBMS would clamp to its class bounds (`ALG-15`) | I | N | reference |
| `settings_version` | `integer` | `NOT NULL DEFAULT 1`; incremented on each audited change | I | N | reference |

#### `TBL-I02-002` member_categories (S0)

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `category_code` | `text` | `NOT NULL`, `UNIQUE (tenant_id, category_code)` (`PAR-I02-04`) | I | N | reference |
| `label_text` | `text` | `NOT NULL`, `FT`; school-authored display label | I | N | reference |
| `loan_period_days` | `integer` | `NULL`, `CHECK (> 0)`; `NULL` means not configured (`PAR-I02-01`, `REQ-I02-051`) | I | N | reference |
| `max_active_loans` | `integer` | `NULL`, `CHECK (> 0)`; `NULL` means not configured (`PAR-I02-02`) | I | N | reference |
| `overdue_block_threshold` | `integer` | `NULL`, `CHECK (> 0)`; `NULL` means no overdue block (`PAR-I02-03`, `OQ-I02-04`) | I | N | reference |
| `status` | `text` | `NOT NULL DEFAULT 'active'`, `CHECK` in (`active`, `retired`) | I | N | reference |

#### `TBL-I02-003` reason_codes (S0)

`UNIQUE (tenant_id, list_kind, code)`.

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `list_kind` | `text` | `NOT NULL`, `CHECK` in (`override`, `late_entry`, `restore_or_found`) | I | N | reference |
| `code` | `text` | `NOT NULL`, length-bounded, upper snake case | I | N | reference |
| `label_text` | `text` | `NOT NULL`, `FT`; Indonesian label | I | N | reference |
| `status` | `text` | `NOT NULL DEFAULT 'active'`, `CHECK` in (`active`, `retired`); a retired code stays referenceable | I | N | reference |

#### `TBL-I02-004` memberships (S0)

`UNIQUE (tenant_id, member_ref)`, `UNIQUE (tenant_id, member_code)`.

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `member_ref` | `uuid` | `NOT NULL`; opaque reference to the A03 identity, no foreign key until A03 exists | R | Y* | 12 |
| `member_code` | `text` | `NOT NULL`; the code on the card, pseudonymous, never a name | R | Y* | 12 |
| `category_id` | `uuid` | `NOT NULL`; `(tenant_id, category_id)` references `member_categories` | I | N | 12 |
| `status` | `text` | `NOT NULL`, `CHECK` in (`active`, `suspended`, `ended`) | R | Y* | 12 |
| `valid_from`, `valid_until` | `date` | `NOT NULL` / `NULL`; `CHECK (valid_until IS NULL OR valid_until >= valid_from)` | R | Y* | 12 |
| `status_changed_by_principal_id` | `uuid` | `NULL`; references `principals`; opaque staff reference | R | Y | 12 |
| `circulation_version` | `bigint` | `NOT NULL DEFAULT 0`; bumped by each lend; the row lock target of `ALG-I02-002` | I | N | 12 |
| `purge_after` | `timestamptz` | `NULL`; for erasure and membership end; the period is `(set by owner; not yet set)` | I | N | 12 |

#### `TBL-I02-005` circulation_copies (S0)

`UNIQUE (tenant_id, copy_code)`.

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `copy_code` | `text` | `NOT NULL`; the code scanned at the desk | I | N | n/a |
| `title_ref` | `uuid` | `NOT NULL`; opaque I01 reference | I | N | n/a |
| `catalogue_copy_ref` | `uuid` | `NULL`; opaque I01 reference | I | N | n/a |
| `shelf_location` | `text` | `NULL`, `FT`, length-bounded (`DPI-I02-04`) | I | N | n/a |
| `catalogue_lendable` | `boolean` | `NOT NULL DEFAULT true`; I01 says the copy may circulate (candidate realization of `PAR-I02-05`) | I | N | n/a |
| `status` | `text` | `NOT NULL DEFAULT 'lendable'`, `CHECK` in (`lendable`, `damaged`, `lost`, `found`); "on loan" is derived from an active loan, not a status | I | N | n/a |
| `status_changed_at` | `timestamptz` | `NOT NULL DEFAULT now()` | I | N | n/a |
| `has_active_loan` | `boolean` | `NOT NULL DEFAULT false`; candidate (`OQ-I02-DM-02`, `INV-I02-017`): true exactly while an active loan of the copy exists; written in the same transaction as the loan insert and closure, under the copy lock; lets the OPAC projection read copies only | I | N | n/a |
| `circulation_version` | `bigint` | `NOT NULL DEFAULT 0`; bumped by every lend, return and status change; the row lock target and the aggregate version carried by events | I | N | n/a |

#### `TBL-I02-006` loans (S0)

The return outcome is part of the row so that one row has one state and a closure can only be written once (`INV-I02-003`). A separate return table is an alternative (`OQ-I02-DM-03`).

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `copy_id` | `uuid` | `NOT NULL`; references `circulation_copies` | I | N | 02 |
| `membership_id` | `uuid` | `NULL`; references `memberships`; `CHECK (state = 'closed' OR membership_id IS NOT NULL)`; set to `NULL` when the link is removed (`REQ-I02-039`, `040`) | R | Y* | 01, 02 |
| `category_id` | `uuid` | `NOT NULL`; references `member_categories`; snapshot kept for non-identifying counts; small groups are suppressed at read (`PUR-I02-05`) | I | N | 03 |
| `state` | `text` | `NOT NULL`, `CHECK` in (`active`, `closed`) | I | N | 01 |
| `loan_start_at` | `timestamptz` | `NOT NULL`; the actual time, which differs from `created_at` for a late entry; for a live loan read from `clock_timestamp()` after the copy lock, never `now()` (`INV-I02-018`) | R | Y* | 02 |
| `due_on` | `date` | `NOT NULL`; computed from the category period in the school-local day; overdue is derived, never stored | R | Y* | 02 |
| `entry_mode` | `text` | `NOT NULL DEFAULT 'live'`, `CHECK` in (`live`, `late`) | I | N | 05 |
| `late_reason_id` | `uuid` | `NULL`; references `reason_codes`; `CHECK ((entry_mode = 'late') = (late_reason_id IS NOT NULL))` | I | N | 05 |
| `override_reason_id` | `uuid` | `NULL`; references `reason_codes`; set only when a limit or overdue refusal was overridden | I | N | 05 |
| `opened_by_principal_id` | `uuid` | `NOT NULL`; references `principals` | R | Y | 02 |
| `opened_correlation_id` | `uuid` | `NOT NULL`; the correlation identifier of the audit row | I | N | 02 |
| `closed_at` | `timestamptz` | `NULL`; required iff `state = 'closed'`; `CHECK (closed_at >= loan_start_at)`; for a live closure read from `clock_timestamp()` after the copy lock, never `now()` | R | Y* | 02 |
| `close_outcome` | `text` | `NULL`, `CHECK` in (`returned_lendable`, `returned_damaged`, `lost`); required iff closed | I | N | 02 |
| `closed_by_principal_id` | `uuid` | `NULL`; references `principals`; required iff closed | R | Y | 02 |
| `closed_entry_mode`, `close_late_reason_id` | `text`, `uuid` | `NULL`; same pairing rule as the opening columns | I | N | 05 |
| `closed_correlation_id` | `uuid` | `NULL`; required iff closed | I | N | 02 |
| `purge_after` | `timestamptz` | `NULL`; when the member link must be removed (`RET-I02-02`); `NULL` after removal or when held | I | N | 02 |

Candidate indexes: `UNIQUE (tenant_id, copy_id) WHERE state = 'active'` (`INV-I02-001`, `EV-I02-DM-05`); `(tenant_id, membership_id) WHERE state = 'active'` (limit count, `VW-I02-002`); `(tenant_id, due_on) WHERE state = 'active'` (`VW-I02-001`); `(tenant_id, purge_after) WHERE purge_after IS NOT NULL AND membership_id IS NOT NULL` (retention).

#### `TBL-I02-007` copy_status_history (S0-ro, append-only)

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `copy_id` | `uuid` | `NOT NULL`; references `circulation_copies` | I | N | 13 |
| `transition_kind` | `text` | `NOT NULL`, `CHECK` in (`register`, `damaged_at_return`, `lost`, `found`, `restore`) | I | N | 13 |
| `from_status`, `to_status` | `text` | `NULL` / `NOT NULL`; same value set as the copy status | I | N | 13 |
| `loan_ref` | `uuid` | `NULL`; opaque, no foreign key, so removing a loan never blocks | I | N | 13 |
| `reason_id` | `uuid` | `NULL`; references `reason_codes`; required for `found` and `restore` (`PAR-I02-11`) | I | N | 13 |
| `actor_principal_id` | `uuid` | `NULL` only for `register` made by a system port, otherwise `NOT NULL` (`CHECK (actor_principal_id IS NOT NULL OR transition_kind = 'register')`); references `principals` | R | Y | 13 |
| `occurred_at` | `timestamptz` | `NOT NULL DEFAULT clock_timestamp()` | I | N | 13 |
| `correlation_id` | `uuid` | `NOT NULL` | I | N | 13 |

#### `TBL-I02-008` refusal_records (S0-ro)

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `operation` | `text` | `NOT NULL`, `CHECK` in (`lend`, `return`, `record_lost`, `record_found`, `restore`, `late_entry`) | I | N | 04 |
| `reason_code` | `text` | `NOT NULL`, `CHECK` in the names of `RSN-I02-01` to `10`, `15` and `16`; session-ended and OPAC refusals are not recorded here | I | N | 04 |
| `copy_id` | `uuid` | `NULL`; references `circulation_copies`; `NULL` when the code was unknown | I | N | 04 |
| `membership_id` | `uuid` | `NULL`; references `memberships`; removed with the row at the end of `RET-I02-04` (`REQ-I02-044`) | R | Y* | 04 |
| `actor_principal_id` | `uuid` | `NULL`; references `principals` | R | Y | 04 |
| `correlation_id`, `occurred_at` | `uuid`, `timestamptz` | `NOT NULL`; `occurred_at` defaults to `clock_timestamp()` | I | N | 04 |
| `purge_after` | `timestamptz` | `NOT NULL`; the period is `(set by owner; not yet set)` | I | N | 04 |

The table is a `CANDIDATE`. Dropping it and relying on the audit row alone (no member reference at all) is the privacy-strongest alternative (`OQ-I02-DM-05`).

#### `TBL-I02-009` lookup_records (S0-ro)

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `actor_principal_id` | `uuid` | `NOT NULL`; references `principals` | R | Y | 11 |
| `key_type` | `text` | `NOT NULL`, `CHECK` in (`member_code`, `member_name`); never the key value (`REQ-I02-056`) | I | N | 11 |
| `outcome` | `text` | `NOT NULL`, `CHECK` in (`found`, `not_found`); no member reference | I | N | 11 |
| `correlation_id`, `occurred_at` | `uuid`, `timestamptz` | `NOT NULL` | I | N | 11 |
| `purge_after` | `timestamptz` | `NOT NULL`; the period is `(set by owner; not yet set)` | I | N | 11 |

#### `TBL-I02-010` opac_availability (S0)

`UNIQUE (tenant_id, title_ref)`. Written only by the worker; read by the anonymous caller.

| Column | Type | Null, default and checks | Cl | PII | Ret |
| --- | --- | --- | --- | --- | --- |
| `title_ref` | `uuid` | `NOT NULL`; opaque I01 reference | P | N | rebuilt |
| `any_available` | `boolean` | `NOT NULL`; `CHECK (any_available = (available_count > 0))` | P | N | rebuilt |
| `available_count` | `integer` | `NOT NULL`, `CHECK (>= 0)` | P | N | rebuilt |
| `shelf_location` | `text` | `NULL`; set only when every copy of the title shares it (`OPR-I02-02`) | P | N | rebuilt |
| `projected_at` | `timestamptz` | `NOT NULL`; the one value shown for the page (`DN-I02-11`) | P | N | rebuilt |

No column holds a due date, a member, a staff reference, a copy code or a per-copy timeline (`OPR-I02-03`, `04`).

## 4. Step 6: access model

### 4.1 Permission catalogue

Key format `<module_key>:<resource>.<action>` as in the AWBMS matrix; the module prefix `library_circulation:` is omitted below. Flags follow AWBMS: `^P` privileged (step-up window of 10 minutes, `PD-06`), `^M` machine-eligible. No key is machine-eligible here: machine credentials have no role in the first slice. Which keys are privileged is a `CANDIDATE`; step-up on every desk override would slow the desk (`OQ-I02-DM-04`).

| PERM | Key | Guards operation | Flags | REQ |
| --- | --- | --- | --- | --- |
| `PERM-I02-001` | `loan.lend` | Lend a copy (`ALG-I02-002`) | none | `REQ-I02-001`, `002`, `003`, `004`, `008` to `010`, `014`, `051`, `059` |
| `PERM-I02-002` | `loan.return` | Return a copy, with condition lendable or damaged (`ALG-I02-003`) | none | `REQ-I02-015` to `020` |
| `PERM-I02-003` | `loan.override` | Override a limit or overdue refusal with a coded reason | candidate `^P`, open | `REQ-I02-012`, `013` |
| `PERM-I02-004` | `copy.record-lost` | Record a copy lost, closing its loan (`ALG-I02-004`) | none | `REQ-I02-021` |
| `PERM-I02-005` | `copy.record-found` | Record a lost copy as found (`ALG-I02-005`) | none | `REQ-I02-058` |
| `PERM-I02-006` | `copy.restore` | Make a damaged or found copy lendable (`ALG-I02-006`) | `^P` candidate | `REQ-I02-057` |
| `PERM-I02-007` | `member.lookup` | Find a member without a card (`ALG-I02-015`) | none | `REQ-I02-055`, `056` |
| `PERM-I02-008` | `member-loans.read` | Show a member's active loans (`VW-I02-002`) | none | `REQ-I02-065` |
| `PERM-I02-009` | `overdue.read` | Open the school's overdue list (`VW-I02-001`) | none | `REQ-I02-023`, `061` |
| `PERM-I02-010` | `history.read` | Show the closed loans of a member (`VW-I02-003`); granted only to roles the school designates (`PAR-I02-06`) | none | `REQ-I02-037`, `053` |
| `PERM-I02-011` | `late-entry.record` | Enter a marked late loan or return (`ALG-I02-010`) | none | `REQ-I02-028` |
| `PERM-I02-012` | `exceptions.review` | List overrides and late entries for review, without member names (`THR-I02-012`) | none | `REQ-I02-012`, `029` |
| `PERM-I02-013` | `membership.manage` | Create, suspend, end or recategorize a membership | `^P` candidate | `REQ-I02-009`, `014`, `029` |
| `PERM-I02-014` | `policy.manage` | Change settings, categories and reason lists (`ALG-I02-016`); register copies, candidate (`ALG-I02-017`) | `^P` (AWBMS `settings.write` is `^P`) | `REQ-I02-029`, `051` |
| `PERM-I02-015` | `audit.read` | Read I02 audit entries; alias of AWBMS `audit.search` filtered to I02 operations (`OQ-I02-DM-07`) | none | `REQ-I02-054` |
| `PERM-I02-016` | `export.member-data` | Export member-linked circulation data | `DEFERRED` | `REQ-I02-048` |
| `PERM-I02-017` | none (anonymous action `AA-I02-01`) | Read the public OPAC projection | no key, as AWBMS anonymous actions | `REQ-I02-033` to `036` |
| `PERM-I02-018` | none (AWBMS `tenant-data.support-read`, `^S^H`) | Operator read of member-linked data under a time-limited grant | not an I02 key | `REQ-I02-047` |

`PERM-I02-016` is `DEFERRED`: the PRD makes export a Must (`REQ-I02-048`) but step 4 has no export screen or data need, and the only mandated route (`REQ-I02-038`, a recorded subject request) runs through AWBMS subject-request handling (`ALG-17`, `TBL-041`) and its registry-declared export behaviour, not through an I02 key. Trigger: the process owner names a school-side export need. Until then no principal can export and the default is deny. `REQ-I02-048` is traced to this deferred key and to the AWBMS path, which is a finding for issue #3 (section 8.1).

`AA-I02-01` (anonymous action, `CANDIDATE`): read the public OPAC projection of the school that a verified host resolves to. It is one of the fixed action set of actor `A` (no role, no session, no key), is limited to `SELECT` on `TBL-I02-010`, and is bounded by the AWBMS endpoint class and rate limit (`REQ-I02-036`).

Not I02 keys, by reference: granting and revoking library roles uses AWBMS `role.grant`, `role.approve` and `role.revoke`; ending a staff session uses AWBMS session revocation. Foundation-level roles across schools do not exist (`THR-I02-032`, `DEC-008`).

### 4.2 Role templates and matrix

Four candidate templates are seeded per tenant with `is_system = true` as AWBMS requires; a tenant may compose custom roles from keys its administrator holds. The "assistant" is not a persona of the PRD: it is an `ASSUMPTION` drawn from `UA-I02-02` (a teacher with other duties covers the desk) and is dropped if the process owner does not recognize it. Teachers and students as members hold no key in the first slice (`ACC-I02-02`, `03`, own-history views are deferred). Cell codes: `A` allowed, `A+` allowed with step-up, `D` allowed only when the school designates the role (`PAR-I02-06`), `-` not allowed.

| Key | `RT-I02-01` librarian | `RT-I02-02` assistant | `RT-I02-03` school administrator | `RT-I02-04` auditor | Anonymous OPAC |
| --- | --- | --- | --- | --- | --- |
| `loan.lend` | A | A | - | - | - |
| `loan.return` | A | A | - | - | - |
| `loan.override` | A | - | - | - | - |
| `copy.record-lost` | A | - | A | - | - |
| `copy.record-found` | A | - | A | - | - |
| `copy.restore` | A | - | A | - | - |
| `member.lookup` | A (if enabled) | A (if enabled) | - | - | - |
| `member-loans.read` | A | A | A | - | - |
| `overdue.read` | A | - | A | - | - |
| `history.read` | D | - | D | - | - |
| `late-entry.record` | A | - | - | - | - |
| `exceptions.review` | - | - | A | A | - |
| `membership.manage` | - | - | A+ | - | - |
| `policy.manage` | - | - | A+ | - | - |
| `audit.read` | - | - | - | A | - |
| `export.member-data` | - | - | `DEFERRED` | - | - |
| OPAC read (`AA-I02-01`) | - | - | - | - | A |

The auditor sees no member names (`ACC-I02-06`); the school administrator holds `copy.restore` so that a school with one librarian still has a second holder (`SOD-I02-02`).

### 4.3 Attributes (ABAC)

As in AWBMS, an attribute comes from a trusted server-side source; no attribute is taken from a request body or header except the asserted tenant, which is only checked. The business-scope assignments of AWBMS `TBL-023` are not used because the tenant is the school (`DEC-008`).

| AT | Attribute | Source | Applies to | Enforced | If missing |
| --- | --- | --- | --- | --- | --- |
| `AT-I02-01` | Tenant is the school | Session tenant, AWBMS `AT-01` | Every I02 table | Application and database fence | Deny |
| `AT-I02-02` | Staff role assignment valid and unrevoked | AWBMS `TBL-021`, `AT-04` | Every staff operation | Application on each request, no cross-request cache (`ALG-04`); database inside `PERM` | Deny |
| `AT-I02-03` | Copy status | `TBL-I02-005` | Lend, return, restore | Application under row lock; database trigger (`INV-I02-005`, `006`) | Refuse |
| `AT-I02-04` | Membership status and validity window in the school-local day | `TBL-I02-004`, `TBL-I02-001` | Lend only, never return (`INV-I02-012`) | Application under row lock | Refuse `MEMBER_INACTIVE` |
| `AT-I02-05` | Category policy configured | `TBL-I02-002` | Lend | Application | Refuse `POLICY_MISSING` |
| `AT-I02-06` | Refusal is overridable | Computed by the service from the refusal class, never from the request | Override | Application | Not overridable |
| `AT-I02-07` | Actor recorded the latest loss of the copy | `TBL-I02-007`, latest row of kind `lost` | Found, restore | Application action-time check (`SOD-I02-02`) | Deny when the lookup fails |
| `AT-I02-08` | Entry mode and actual time | Request, validated against the server clock | Late entry | Application | Refuse |
| `AT-I02-09` | Legal hold | AWBMS `TBL-042`, `AT-11` | Every delete and every member-link removal | Application and database (`RLS-I02-008`) | Treat as held |

### 4.4 Separation of duties

| SoD | Duty A | Duty B | Candidate rule | Status |
| --- | --- | --- | --- | --- |
| `SOD-I02-01` | Request a library role grant (`role.grant`) | Approve it (`role.approve`) | Inherits AWBMS `SOD-01`: approver differs from requester and target for a role that carries a privileged key | By reference to AWBMS |
| `SOD-I02-02` | Record a copy as lost | Record it found or restore it (`THR-I02-034`) | Action-time: the actor who recorded the loss may not record it found or restore it; the second holder is the school administrator | `CANDIDATE`, `OQ-I02-DM-04` |
| `SOD-I02-03` | Request a limit or overdue override | Approve it | Not adopted: `REQ-I02-012` needs no approver; review is after the fact by `exceptions.review` | Not required by the PRD |
| `SOD-I02-04` | Read audit evidence (`audit.read`) | Change the controls it covers (`policy.manage`, `membership.manage`, `copy.restore`) | Assignment-time conflict pairs added to the tenant's rules, following AWBMS `SOD-08`; seeding of module-contributed pairs is an AWBMS capability not confirmed (`BLK-I02-DM-06`) | `CANDIDATE` |
| `SOD-I02-05` | Staff member who is also a member | Lend to oneself | Needs a link from a staff principal to a member reference, which no table models; compare AWBMS `SOD-07` | `DEFERRED` (trigger: A03 defines the link) |

### 4.5 Row-level security policies

Database roles, the transaction-local context carriers (`app.current_tenant_id`, `app.current_actor_kind`, `app.current_actor_id`) and the predicates `F`, `FS`, `PERM`, `DUE`, `HOLD` are those of the AWBMS matrix and are not redefined. Policies below are `CANDIDATE`s for `ENABLE` and `FORCE ROW LEVEL SECURITY` on every I02 table.

| RLS | Policy | Applies to | Rule |
| --- | --- | --- | --- |
| `RLS-I02-001` | Tenant fence `F` | All I02 tables | `RESTRICTIVE`, all commands, for the AWBMS application, worker, operator and importer roles; `tenant_id` equals the transaction-local tenant; unset yields `NULL` and denies. Every query also carries an explicit `tenant_id` predicate |
| `RLS-I02-002` | Active-tenant test `FS` | All I02 tables, application role | `RESTRICTIVE`; a suspended tenant is denied at once (AWBMS `REQ-004`, 60-second bound of `PD-07`) |
| `RLS-I02-003` | Permissive per-command policies | Registry below | Reads and writes by actor and permission; the `UPDATE` policy must admit every actor that takes a row lock (`EV-I02-DM-08`); worker statements need their own `SELECT` policy (note 1) |
| `RLS-I02-004` | No bypass | Roles, functions, views | No role holds `BYPASSRLS` and none owns an I02 table at runtime; no definer function reads I02 tables; every I02 view is `security_invoker`; a catalogue check fails the build otherwise (AWBMS `VG-06` style) |
| `RLS-I02-005` | OPAC public projection | `TBL-I02-010` only | Actor `A`: `SELECT` of the five public columns, inside the fence, for the tenant resolved from a verified host. No policy for `A` exists on any other I02 table, so default deny applies |
| `RLS-I02-006` | Worker scope | Two workloads | `WL-I02-01` projection reads copies only (recommended: `has_active_loan`) and writes `TBL-I02-010`. `WL-I02-02` retention removes links on due rows and deletes under `DUE` and `HOLD`. One tenant transaction each; see note 2 |
| `RLS-I02-007` | Append-only and closure immutability | `TBL-I02-007`, `008`, `009`; closed `TBL-I02-006` rows | No `UPDATE` grant on the first three, except the worker's removal of `membership_id` on `TBL-I02-008` (`ALG-I02-014`); a `BEFORE UPDATE` trigger on `loans` accepts only the transitions of `INV-I02-003` and rejects any change to a closed row except the member-link removal columns |
| `RLS-I02-008` | Legal hold | `TBL-I02-004`, `006`, `007`, `008`, `009` | `RESTRICTIVE` `DELETE` policy `HOLD` as AWBMS section 3.7. Because AWBMS `HOLD` covers `DELETE` only, a `BEFORE UPDATE OF membership_id` trigger on `loans` rejects removing a link while a hold covers the row (`BLK-I02-DM-06`) |
| `RLS-I02-009` | Operator and importer | All I02 tables | No grant to `awbms_importer` (no legacy library data is imported); `awbms_operator` has no standing grant and reads member-linked columns only under a time-boxed `TBL-076` grant (`REQ-I02-047`) |

Notes on the policies above.

1. A lock that returns no row because an `UPDATE` policy is missing is a defect and must not be reported as `NOT_FOUND` (`FM-I02-17`). A `W` `DELETE` also needs a `W` `SELECT` policy, otherwise it affects no row (`EV-I02-DM-08`, CREATE POLICY); batches over tables with no `W` `UPDATE` policy (`TBL-I02-007`, `009`) select without `FOR UPDATE`.
2. AWBMS has one `awbms_worker` role carrying the union of workload grants (ERD section 3.2, ADR-0015 group A); a split is open (matrix section 3.4 and section 14). A column grant therefore cannot keep `WL-I02-01` away from `membership_id`. The separation is a code and catalogue-test property unless the owner splits the role (`BLK-I02-DM-10`). The alternative that reads `loans` in the projection needs the split (`OQ-I02-DM-02`).

| TBL | `SELECT` | `INSERT` | `UPDATE` | `DELETE` |
| --- | --- | --- | --- | --- |
| `TBL-I02-001` to `003` | `H`: any I02 key; `W`: inside the fence | `H`: `PERM(policy.manage)` | `H`: `PERM(policy.manage)` | none |
| `TBL-I02-004` | `H`: `PERM(loan.lend)`, `member.lookup`, `member-loans.read`, `membership.manage` or `history.read`; `W`: inside the fence, columns `tenant_id`, `id`, `purge_after` | `H`: `PERM(membership.manage)` | `H`: `PERM(membership.manage)`, or `PERM(loan.lend)` for the lock and `circulation_version` bump (a `BEFORE UPDATE` trigger limits a lend-only actor to `circulation_version`); `W`: column `purge_after` | `W`: `DUE` and `HOLD` (erasure path, `ALG-I02-014`) |
| `TBL-I02-005` | `H`: any I02 key; `W`: inside the fence | `H`: `PERM(policy.manage)` (registration by port from I01 once it exists) | `H`: `PERM` of lend, return, record-lost, record-found, restore, late-entry | none |
| `TBL-I02-006` | `H`, state `active`: `PERM` of lend, return, `overdue.read`, `member-loans.read`; `H`, closed: `history.read` or return; `H`, override or late rows: `exceptions.review`; `W`: columns `tenant_id`, `id`, `state`, `membership_id`, `purge_after` | `H`: `PERM(loan.lend)` or `PERM(late-entry.record)`, state `active` only | `H`: closing by `PERM` of return, record-lost or late-entry; `W`: link removal, columns `membership_id`, `purge_after` | none (rows are dissociated, not deleted) |
| `TBL-I02-007` | `H`: `PERM(exceptions.review)` or `PERM(audit.read)`; `H`: `PERM(copy.record-found)` or `PERM(copy.restore)` on rows of kind `lost` only (`AT-I02-07`) | `H`: `PERM` of return, record-lost, record-found, restore; `PERM(policy.manage)` for `register` | none | none until the period of `RET-I02-13` is set and the table has `purge_after` (`BLK-I02-DM-02`) |
| `TBL-I02-008` | `H`: `PERM(exceptions.review)`; `W`: inside the fence, columns `tenant_id`, `id`, `purge_after` | `H`: any actor in the refusal transaction, `WITH CHECK` actor equals context | `W`: column `membership_id` set to `NULL` only (`ALG-I02-014`) | `W`: `DUE` and `HOLD` |
| `TBL-I02-009` | `H`: `PERM(exceptions.review)`; `W`: inside the fence, columns `tenant_id`, `id`, `purge_after` | `H`: `PERM(member.lookup)`, actor equals context | none | `W`: `DUE` and `HOLD` |
| `TBL-I02-010` | `A`: inside the fence; `H`: inside the fence | `W` only | `W` only | `W`: rebuild |

The permission-keyed policies sit on the writes and on the member-linked reads, following the tiered depth of AWBMS ADR-0015 group A; finer enforcement (which column an `UPDATE` touches) is by column grants, the transition trigger and the application, because a row-level policy cannot see which column changed. Audit rows are inserted through the AWBMS append-only policy (`RP-05`); audit reads use AWBMS `PERM(audit.search)`.

### 4.6 Negative cases

| ID | Negative case | Expected result | Policy | TST-I02-DM |
| --- | --- | --- | --- | --- |
| `RLN-I02-01` | Staff of school A reads a loan or copy of school B by identifier | No row, answered `NOT_FOUND` (`RSN-I02-07`), nothing disclosed | `RLS-I02-001` | 003 |
| `RLN-I02-02` | Staff of school A inserts a loan naming a copy of school B | Composite foreign key violation and `WITH CHECK` failure | `RLS-I02-001`, section 3.5 | 004 |
| `RLN-I02-03` | Transaction without tenant context queries any I02 table | Zero rows; writes fail | `RLS-I02-001` | 005 |
| `RLN-I02-04` | Anonymous caller selects `loans`, `memberships` or any view | Permission denied or zero rows | `RLS-I02-005` | 016 |
| `RLN-I02-05` | The projection workload selects a `loans` column, including `membership_id` | A code and catalogue test fails the build; a database denial exists only if the worker role is split (`RLS-I02-006`) | `RLS-I02-006` | 019 |
| `RLN-I02-06` | Application role updates or deletes a history, refusal or lookup row | Permission denied | `RLS-I02-007` | 021 |
| `RLN-I02-07` | Update of a closed loan's outcome, or reopening it | Rejected by the transition trigger | `RLS-I02-007` | 011 |
| `RLN-I02-08` | Principal without `loan.lend` writes a loan directly | Refused by the application and by the `INSERT` policy | `RLS-I02-003` | 025 |
| `RLN-I02-09` | Dissociation or deletion of a held row, including by `UPDATE` | Blocked and counted as held | `RLS-I02-008` | 017 |
| `RLN-I02-10` | Operator without a grant reads member-linked columns | Permission denied | `RLS-I02-009` | 020 |
| `RLN-I02-11` | Role created with `BYPASSRLS`, a definer function over I02 tables, or a view without `security_invoker` | Catalogue check fails | `RLS-I02-004` | 020 |
| `RLN-I02-12` | Principal whose library role was revoked | Next request after the bound is denied | `AT-I02-02` | 009 |

## 5. Step 7: domain algorithms

### 5.1 Conventions and parameters

Pseudocode follows the AWBMS algorithm specification style: `tx.*` is a statement inside the tenant-bound transaction `BB-01` (set up with `set_config(..., true)`), `clock.now()` is the injected clock, and every algorithm ends in an AWBMS symbolic outcome (`OK`, `OK_REPLAY`, `DENY_AUTHZ`, `NOT_FOUND_NEUTRAL`, `CONFLICT_KEY_REUSED`, `CONFLICT_IN_FLIGHT`, `OVERLOADED`, `UNAVAILABLE`, `INVALID`) or an I02 refusal (`RSN-I02-nn`). Local identifiers: `ALG-I02-nnn`, invariants `INV-I02-nnn`, failure modes `FM-I02-nn`.

| ID | Parameter | Value |
| --- | --- | --- |
| `PRM-I02-01` | Idempotency key retention | 24 hours, inherited from AWBMS `PRM-09` (`REQ-039`); `REQ-I02-005` asks for an owner-set period `(set by owner; not yet set)` |
| `PRM-I02-02` | Revocation bound | 5 seconds for sessions, inherited from AWBMS `PRM-05` (`PD-07`, owner); `REQ-I02-046` asks for an I02 period `(set by owner; not yet set)` |
| `PRM-I02-03` | Transaction retries on `40001`, `40P01`, `55P03` | A small bound, `(set by owner; not yet set)` |
| `PRM-I02-04` | `lock_timeout` for the lock steps | Not above the statement timeout of AWBMS `PRM-24`; value `(set by owner; not yet set)` |
| `PRM-I02-05` | Maximum back-dating of a late entry | `(set by owner; not yet set)` |
| `PRM-I02-06` | OPAC projection freshness | `(set by owner; not yet set)` (`REQ-I02-035`, `OPR-I02-08`) |
| `PRM-I02-07` | Purge batch | 1,000 rows, inherited from AWBMS `PRM-21` |

### 5.2 State machines

```mermaid
stateDiagram-v2
  [*] --> lendable : register
  lendable --> damaged : return recorded damaged
  lendable --> lost : lost recorded with an active loan
  lost --> found : found recorded
  found --> lendable : restore with reason
  damaged --> lendable : restore with reason
```

The diagram shows the copy status machine of `circulation_copies.status`: only `lendable` can be lent, a lost copy must be recorded found and then restored (two audited steps, `OQ-I02-DM-06`), and "on loan" is not a status but the overlay of `lendable` with an active loan.

```mermaid
stateDiagram-v2
  [*] --> active : lend accepted
  active --> closed : return lendable, return damaged or recorded lost
  closed --> [*]
```

The diagram shows the loan state machine: a loan is opened once, closed once and never reopened; after closing, the member link is removed at the end of the retention period (or at closing when no period is set), which changes no state.

| Guard ID | Transition | Guard (all under the row lock of `ALG-I02-001`) |
| --- | --- | --- |
| `G-I02-01` | copy `lendable` to lent (loan `active`) | Status `lendable`, `catalogue_lendable`, no active loan of the copy, membership active in its window, policy configured, limit and overdue threshold not reached or overridden |
| `G-I02-02` | loan `active` to `closed` | The loan is the one active loan of the locked copy; the update is guarded by `state = 'active'` and affects exactly one row |
| `G-I02-03` | copy to `damaged` | Only inside a return of an active loan (`REQ-I02-020`, `OQ-I02-13`) |
| `G-I02-04` | copy to `lost` | Only inside closing an active loan with outcome `lost` (`REQ-I02-021`) |
| `G-I02-05` | `lost` to `found` | Status `lost`; actor differs from the one who recorded the loss if `SOD-I02-02` is adopted |
| `G-I02-06` | `damaged` or `found` to `lendable` | Reason code from the `restore_or_found` list; `SOD-I02-02` for a copy that was lost |

### 5.3 Invariants

| INV | Invariant | Mechanism candidate | REQ |
| --- | --- | --- | --- |
| `INV-I02-001` | At most one active loan exists for a copy | Partial unique index `(tenant_id, copy_id) WHERE state = 'active'`, plus the copy row lock (`ALG-I02-001`) | `REQ-I02-001` |
| `INV-I02-002` | A loan, its copy and its member belong to one tenant | Composite foreign keys, tenant fence | `REQ-I02-002`, `032` |
| `INV-I02-003` | A loan is closed once and never reopened; closure columns are written once | State `CHECK`s, transition trigger, guarded update with row count 1 | `REQ-I02-015`, `058` |
| `INV-I02-004` | A member's active loans never exceed the category limit except by an audited override | Membership row lock then count | `REQ-I02-010`, `012` |
| `INV-I02-005` | A loan is opened only for a copy whose status is `lendable` | Application guard under lock; trigger backstop on insert | `REQ-I02-008` |
| `INV-I02-006` | A copy with an active loan has status `lendable`; status leaves `lendable` only together with closing the loan | Transition trigger and the single-transaction rule | `REQ-I02-020`, `021` |
| `INV-I02-007` | Only limit and overdue refusals can be overridden, and only with an active coded reason | Service-computed overridable flag, `PERM(loan.override)` | `REQ-I02-012`, `013` |
| `INV-I02-008` | Mutation, audit row, outbox rows and idempotency completion commit or roll back together | One transaction (AWBMS `ALG-05.I1`, `I2`) | `REQ-I02-026`, `029` |
| `INV-I02-009` | At most one committed effect exists per `(tenant, scope, actor, key)` within 24 hours; different content is refused | AWBMS `ALG-12.I1` | `REQ-I02-005`, `006`, `050` |
| `INV-I02-010` | Audit rows, events and logs hold no member name and no member reference | Allow-listed `detail`, loan reference only, event payload review | `REQ-I02-041`, `044` |
| `INV-I02-011` | A closed loan keeps its member link only while an approved period runs; with no period set the link is removed at closing | `ALG-I02-014` | `REQ-I02-039`, `040` |
| `INV-I02-012` | A return is accepted whatever the membership status; the return path reads no membership column for eligibility | `ALG-I02-003` has no membership guard | `REQ-I02-018` |
| `INV-I02-013` | The OPAC projection holds no member data and equals a recompute of authoritative state within the freshness bound | `ALG-I02-012` | `REQ-I02-034`, `035` |
| `INV-I02-014` | A revoked staff principal is denied after the revocation bound | No cross-request permission cache (AWBMS `ALG-04`) | `REQ-I02-046` |
| `INV-I02-015` | A row under an unreleased legal hold is neither deleted nor stripped of its member link | `RLS-I02-008`, `ALG-I02-014` | AWBMS `REQ-042` |
| `INV-I02-016` | History, refusal and lookup rows are append-only for the request path | No `UPDATE` grant (one worker column on refusals); retention `DELETE` only under `DUE` and `HOLD` | `REQ-I02-031` |
| `INV-I02-017` | `has_active_loan` of a copy is true exactly while an active loan of that copy exists | Written in the transaction that inserts or closes the loan, under the copy lock; reconcile check by the projection job | `REQ-I02-033`, `001` |
| `INV-I02-018` | A live loan starts no earlier than the closure of the copy's previous loan | Times from `clock_timestamp()` read after the copy lock, not `now()`; trigger candidate on insert; late entries are exempt (`ALG-I02-010`) | `REQ-I02-001` |

### 5.4 Algorithms

#### ALG-I02-001 Transaction template and locking

**Trigger.** Every state-changing operation. **Permission.** The operation's key. **Tables.** `TBL-I02-004` to `007` and the AWBMS platform tables.

```text
fn circulation_tx(op, req)
  tx = begin_tenant_tx(session.tenant, Human{session.principal}, deadline)      # tenant from the session, never the body
  authorize(tx, actor, op.key)                                                   # AWBMS ALG-04; revocation bound met by no cache
  claim = idempotency_claim(tx, actor, scope(op), req.key, fingerprint(op, req)) # AWBMS ALG-12, after authorize
    Replay(r)   -> commit; return OK_REPLAY(r)
    Conflict(c) -> rollback; return c                                            # CONFLICT_KEY_REUSED or CONFLICT_IN_FLIGHT
  SELECT … FROM circulation_copies WHERE (tenant_id, id) = … FOR UPDATE          # lock order LO-1: copy first
  SELECT … FROM memberships WHERE (tenant_id, id) = … FOR UPDATE                 # only lend, then second
  guards in the order of the operation; mutate; bump circulation_version of every locked row
    # times written come from clock.now() read after the locks, i.e. clock_timestamp(), never now() (transaction start; AWBMS ALG-05, X-03)
  write_audit_and_outbox(tx, …)                                                   # AWBMS ALG-05, same transaction
  idempotency_complete(tx, claim, result); commit
on refusal: rollback, then ALG-I02-009 in a second short transaction; return the refusal
on 40001, 40P01, 55P03: rollback and retry the whole transaction up to PRM-I02-03 times, then OVERLOADED
```

Mechanism candidates for the guarantee of `INV-I02-001` (`OQ-I02-DM-02`). AWBMS fixes no isolation level at `63c018a` (no statement found in the ERD, the matrix or the algorithm specification), so the choice is I02's to propose and AWBMS's to confirm.

| Option | Mechanism | Assessment |
| --- | --- | --- |
| M1 (recommended) | Read Committed, explicit row locks (copy, then membership) and the partial unique index as a backstop; retry on `40001`, `40P01`, `55P03` | A waiting locker re-evaluates after the first commits and its next statement sees the loan (`EV-I02-DM-06`), so the second desk is refused; the index still stops a second active row if a lock is forgotten (`23505` becomes `COPY_ON_LOAN`). Needs `UPDATE` policies for lock-takers |
| M2 | Serializable for lend and return, no explicit locks, partial unique index kept; retry on `40001` | Simple reasoning, but more retries and predicate-lock overhead under contention; every code path must retry |
| M3 | Partial unique index only, `23505` mapped to a refusal | Guarantees `INV-I02-001` but not the member limit (`INV-I02-004`), which becomes best effort |

M1 assumes the PostgreSQL default isolation level, Read Committed (`EV-I02-DM-11`). Under Repeatable Read or Serializable the second desk would receive `40001` at the lock and the retry would then refuse it, so the guarantee holds but the retry path becomes the normal path; AWBMS should state its level (`OQ-I02-DM-02`).

Lock order `LO-1` is copy then membership in every algorithm that takes both; return, lost, found and restore take only the copy; membership changes take only the membership. No algorithm takes a membership lock and then a copy lock, so no cycle exists between them; deadlock handling stays in place regardless (`EV-I02-DM-07`, `FM-I02-01`).

**Failure modes.** `FM-I02-01` to `04`, `06`.

#### ALG-I02-002 Lend

**Permission.** `PERM-I02-001`; step 8 additionally needs `PERM-I02-003`. **Request content (fingerprint).** copy code, member reference or code, override reason id, entry mode. Order of checks follows `BPM-I02-02`.

```text
1  circulation_tx steps up to the locks
2  copy = locked copy                    ; none (another school's code is also none) -> NOT_FOUND            # RSN-I02-07
3  copy.status <> 'lendable' or not catalogue_lendable                    -> COPY_NOT_LENDABLE               # RSN-I02-02
4  active = SELECT … FROM loans WHERE copy_id = copy.id AND state = 'active'     # visible: the copy lock is held
   active exists -> if active.membership_id = req.member then ALREADY_ON_LOAN_TO_MEMBER else COPY_ON_LOAN      # RSN-I02-15, 01; never overridable
5  member = locked membership            ; none -> NOT_FOUND
   status <> 'active' or school-local today outside valid_from..valid_until -> MEMBER_INACTIVE               # RSN-I02-03; never overridable
6  cat = category(member); cat.loan_period_days is NULL or cat.max_active_loans is NULL -> POLICY_MISSING     # RSN-I02-10
7  n = count of the member's active loans; n >= cat.max_active_loans            -> LIMIT_REACHED (overridable)
   m = count of the member's active loans with due_on < school-local today; threshold set and m >= threshold -> OVERDUE_BLOCK (overridable)
8  if a refusal from step 7 stands: continue only if req.override_reason is an active 'override' code and actor holds loan.override; else refuse
9  t = clock.now()                                                              # read after the locks (clock_timestamp())
   INSERT loans(state 'active', loan_start_at = t, due_on = local_date(t) + cat.loan_period_days, override_reason_id, …)
   UPDATE copy SET has_active_loan = true, circulation_version = circulation_version + 1; UPDATE member SET circulation_version = circulation_version + 1
10 write_audit_and_outbox; idempotency_complete; commit
```

**Guards and invariants.** `G-I02-01`, `INV-I02-001` to `005`, `007`, `008`, `009`. **Failure modes.** `FM-I02-01` to `07`. The same-member confirmation of step 4 reveals the holder only to the staff member who named that member (`THR-I02-036`).

#### ALG-I02-003 Return

**Permission.** `PERM-I02-002`. **Fingerprint.** copy id, expected loan id, condition (`lendable` or `damaged`), entry mode. The request names the copy and the loan the screen saw (`expected_loan_id`, `NULL` when the copy lookup showed none): Option 1b of `OQ-I02-18`: decided (`DEC-015`), still a candidate design, not frozen.

```text
1  circulation_tx steps up to the copy lock                               # no membership lock, no membership read (INV-I02-012)
2  copy = locked copy named in the request                                # none, or another school's -> NOT_FOUND
3  loan = the active loan of the copy                                     # none (including a copy whose loan closed lost) -> NO_ACTIVE_LOAN  # RSN-I02-08
   expected_loan_id is NULL or differs from loan.id                       # stale repeat after the copy was lent again, or a mis-scan -> NO_ACTIVE_LOAN  # RSN-I02-08
4  UPDATE loans SET state = 'closed', closed_at = clock.now() (after the copy lock), close_outcome = (lendable | damaged), closed_by_principal_id, closed_correlation_id
        WHERE (tenant_id, id) = loan AND state = 'active'                 # row count must be 1, else rollback and count a defect
5  if damaged: UPDATE copy SET status = 'damaged'; INSERT copy_status_history('damaged_at_return', loan_ref)   # G-I02-03
6  retention: ALG-I02-014 closing rule (set purge_after, or remove the member link when no period is set, unless held)
7  UPDATE copy SET has_active_loan = false (or status lost, ALG-I02-004); bump the copy version; write_audit_and_outbox; idempotency_complete; commit
```

A refusal at step 2 or 3 is recorded as any refusal is (`ALG-I02-009`, `REQ-I02-017`, `030`); a return that expects no loan is refused even when the copy now has an active loan, so the service never closes a loan the caller did not see.

A repeated return with the same key and content within 24 hours replays the first outcome (`REQ-I02-016`); after the key expires the repeat expects a closed loan and is refused `NO_ACTIVE_LOAN`, also when the copy has been lent again meanwhile, so the new loan is never closed by a stale repeat (`FM-I02-15`, `TST-I02-DM-045`). **Invariants.** `INV-I02-003`, `006`, `008`, `012`.

#### ALG-I02-004 Record lost

**Permission.** `PERM-I02-004`. Steps as `ALG-I02-003` with outcome `lost`, the copy and the expected loan named in the request as there: an active loan that is the expected one is required (`NO_ACTIVE_LOAN` otherwise), the loan closes with `close_outcome = 'lost'`, the copy status becomes `lost`, a `copy_status_history` row of kind `lost` is written, and no amount or payment step exists (`REQ-I02-021`, `024`). Follow-up with the member happens outside the system. **Guard.** `G-I02-04`. **Invariants.** `INV-I02-003`, `006`.

#### ALG-I02-005 Record found

**Permission.** `PERM-I02-005`. Lock the copy; require status `lost`, otherwise refuse `STATUS_CHANGE_NOT_ALLOWED` (`RSN-I02-16`, defined in PRD v0.4.0); apply `SOD-I02-02` if adopted; set status `found`; write a history row with a reason from the `restore_or_found` list; touch no loan. The closed loan is not reopened and a return request for the copy is still refused `NO_ACTIVE_LOAN` (`REQ-I02-058`). **Guard.** `G-I02-05`.

#### ALG-I02-006 Restore

**Permission.** `PERM-I02-006`. Lock the copy; require status `damaged` or `found` and a reason code; apply `SOD-I02-02` when the copy was lost; set status `lendable`; write a history row of kind `restore`. A restore request for a `lost` copy is refused `STATUS_CHANGE_NOT_ALLOWED` (`RSN-I02-16`) under the strict two-step reading (`OQ-I02-DM-06`). **Guard.** `G-I02-06`.

#### ALG-I02-007 Eligibility evaluation

A pure function `evaluate_lend(copy, active_loan, member, category, counts, today, override) -> Allow | Refuse(code, overridable)` implements steps 3 to 8 of `ALG-I02-002`, so it can be property-tested. Properties: the refusal order is fixed; a non-overridable refusal never becomes `Allow` for any override input; `Allow` implies `INV-I02-001`, `004`, `005`. Date arithmetic uses `settings.time_zone` and the injected clock, never the system clock (`FM-I02-12`).

#### ALG-I02-008 Idempotency binding

Uses AWBMS `TBL-038` and `ALG-12` unchanged. Scope strings (`CANDIDATE`): `library_circulation:loan.lend`, `loan.return`, `copy.record-lost`, `copy.record-found`, `copy.restore`, `late-entry.record`. The key is bound to tenant, scope and the typed actor, so another principal's identical key is a different row (AWBMS `THR-037`). The fingerprint covers content only; an override request differs from the refused request by its reason id, so it needs a new key (`REQ-I02-006`, UX document). A refused request stores no key row (AWBMS stores only successful responses), so a retry of a refused request is evaluated again and may succeed if circumstances changed (`FM-I02-16`). The stored response holds the loan reference and due date, no member name. Retention is 24 hours (`PRM-I02-01`).

#### ALG-I02-009 Refusal recording

After a business transaction rolls back with a refusal, a second short tenant-bound transaction inserts one `refusal_records` row and one AWBMS `audit_events` row with `outcome = deny`, the reason code, the loan or copy reference and no member reference (`REQ-I02-030`, `INV-I02-010`). If this second transaction fails, the refusal stands, nothing was created, and an alert is raised (AWBMS `ALG-05.F2`); the member reference in `refusal_records` is removed with the row at the end of `RET-I02-04`. A refused copy status change (`record_lost`, `record_found`, `restore`) is recorded the same way, with `STATUS_CHANGE_NOT_ALLOWED` (`RSN-I02-16`) when the change is not allowed (`REQ-I02-030`, `069`). An ended session has no actor and is not recorded here (`REQ-I02-060`).

#### ALG-I02-010 Late entry

**Permission.** `PERM-I02-011`. A late loan or return is the same algorithm as `ALG-I02-002` or `003` with `entry_mode = 'late'`, a reason from the `late_entry` list and an actual time. Added guards: actual time not after the server time and not earlier than `PRM-I02-05` allows; for a late return, which names the copy and the expected loan like a live return, the actual time is not before `loan_start_at`; the member and copy checks use the actual day. The invariant is unchanged: a late loan for a copy that has an active loan is refused `COPY_ON_LOAN`, so there is never a second writer and no offline queue on a device (`REQ-I02-026`, `028`; blueprint rule that offline is resilience, not a dual writer). Optional candidate: an exclusion constraint over `tstzrange(loan_start_at, closed_at)` per copy (`btree_gist`, `UNVERIFIED`) would also refuse a late loan that overlaps a closed loan of the same copy; live loans must use `clock_timestamp()` (`INV-I02-018`) or the constraint would reject legitimate lends. Entries made after the 24-hour key period are late entries with new keys (`OQ-I02-07`).

#### ALG-I02-011 Membership change and staff revocation

A membership update takes the membership row lock, so a concurrent lend either commits before the change (it was before the change, `REQ-I02-014`) or waits and then sees the new status. Staff revocation is an AWBMS operation (`role.revoke`, session revocation); I02 adds no cache, so the next request after the bound is denied (`INV-I02-014`, `REQ-I02-046`). A request in flight at the moment of revocation completes (the AWBMS `REQ-006` boundary). A request waiting on a row lock was authorized before the wait; the window is bounded by `PRM-I02-04` (`FM-I02-13`). Revoking a principal never alters loans: past actions stay attributed to the opaque staff reference. Each change is audited with the actor and the opaque membership id, not the member reference (`REQ-I02-029`).

#### ALG-I02-012 OPAC projection refresh

A consumer of the outbox events of `ALG-I02-002` to `006` and `017` (event names and payloads belong to issue #6; payloads carry copy, loan and title references and never a member reference, `INV-I02-010`) runs in a worker tenant transaction. For each affected `title_ref` it recomputes, not increments: `available_count` = copies of the title with status `lendable`, `catalogue_lendable` and `has_active_loan = false`; it reads `circulation_copies` only and no `loans` column (`RLS-I02-006`). The alternative that reads `loans` needs a worker role split. It upserts `TBL-I02-010` with `projected_at = clock.now()` and records the event in AWBMS `TBL-034`, so duplicate or out-of-order delivery gives the same result (AWBMS `ALG-13`). A periodic reconcile job recomputes all titles. The anonymous read path is rate limited by AWBMS endpoint classes (`REQ-I02-036`). **Invariant.** `INV-I02-013`. **Failure mode.** `FM-I02-09`.

#### ALG-I02-013 Active-loan and history views

`VW-I02-001` and `VW-I02-002` are read in the actor's tenant transaction under `PERM-I02-009` and `008`; results are paged by cursor. Under the first option of `OQ-I02-10`, each opening of the overdue list inserts one audit row (actor, time, no member, `REQ-I02-061`) in the same transaction, and the per-member view is not recorded. `VW-I02-003` requires `PERM-I02-010` and inserts an audit row (`REQ-I02-053`). That row cannot name the member without breaking `REQ-I02-044` (`OQ-I02-DM-05`); the candidate records actor and time only. A view on a member of another school returns no row.

#### ALG-I02-014 Retention, dissociation, legal hold, erasure and restore

Guard `G-RET-0`: no I02 table whose retention class has an unset period is admitted for real data (AWBMS `REQ-040`, `PRQ-16`: a data-owning module needs registry rows; `ALG-15.F1`: a table without a period is not purged and raises an alert). Today every period is `(set by owner; not yet set)`, so the module is `BLOCKED` on `BLK-I02-DM-02` (`TST-I02-DM-006`).

```text
closing rule (inside ALG-I02-003 and 004):
  if held(loan): leave the link and purge_after NULL                      # hold wins; the worker retries after release
  else if settings.closed_loan_retention_days is NULL: SET membership_id = NULL      # REQ-I02-040, OQ-I02-06 option 1
  else: SET purge_after = closed_at + settings.closed_loan_retention_days            # clamped to the AWBMS class bounds
WL-I02-02, per tenant, batch PRM-I02-07, FOR UPDATE SKIP LOCKED:
  SELECT due rows (purge_after <= now(), membership_id IS NOT NULL) that are not held
  UPDATE loans SET membership_id = NULL, purge_after = NULL               # REQ-I02-039; counts remain as non-identifying rows
  DELETE refusal_records and lookup_records past purge_after, not held     # RLS-I02-008
  write a count-only audit row (AWBMS lifecycle.purge.run)
```

Legal hold (AWBMS `TBL-042`, `ALG-15`): place and release are AWBMS operations, audited, with `SOD-03`; I02 registers each member-linked column in the retention registry so subject holds expand to `loans`, `memberships` and `refusal_records`. A hold on a loan row blocks dissociation and deletion (`INV-I02-015`, `RLS-I02-008`). Erasure on a recorded subject request (AWBMS `ALG-17`, `REQ-I02-038`) first takes the membership row lock (lock order `LO-1`; no copy lock is needed). It is refused with a coded outcome while the member has an active loan, because an active loan must keep its member link (`CHECK` of `TBL-I02-006`); staff close or record the loan first. It then severs the links of closed loans and of `refusal_records` (`membership_id` set to `NULL`, by the worker's column-limited `UPDATE`), removes the membership row, and follows AWBMS `ALG-15` and `ALG-17`: a covering hold gives `blocked_by_hold`, and the erasure ledger is written write-ahead in the external store before the erasure transaction, then in the database ledger in the same transaction. After any restore from backup the AWBMS restore gate (`ALG-16`) re-applies the erasure and revocation ledgers before traffic is served; I02 only has to keep every member-linked column in the registry (`REQ-I02-052`, `TST-I02-DM-026`). Dissociated loan rows keep dates and category, which can single out a person in a small school; aggregating into counts and deleting the row is the alternative (`OQ-I02-DM-03`).

#### ALG-I02-015 Member lookup

**Permission.** `PERM-I02-007`, and the switch in `TBL-I02-001` (`OQ-I02-08`). Exact match on `member_code` (or school-scoped name match if enabled), own tenant only, never a partial-match browse; the result is the minimum fields of the screen. One `lookup_records` row and one audit row are inserted with actor, time, key type and outcome, never the key value or a member reference (`REQ-I02-056`). No match or another school's member gives `NOT_FOUND`. **Failure mode.** `FM-I02-08`.

#### ALG-I02-016 Policy, category and reason-list change

**Permission.** `PERM-I02-014`. **Fingerprint.** table, row identifier, changed values. Take the row lock of the setting, category or reason code (copy-first order does not apply: no copy or membership lock is taken); validate that periods and limits are positive, that the time zone is on the owner's list, and that a retired reason code stays referenceable; increment `settings_version` for settings; write one audit row (actor, operation, target identifier, names of the changed fields, no free text) and the outbox row in the same transaction; idempotency scope `library_circulation:policy.manage`. A change applies to loans opened after it commits; the `due_on` of an open loan does not change (`CANDIDATE`). **Invariant.** `INV-I02-008`. **Traces.** `REQ-I02-029`, `051`.

#### ALG-I02-017 Copy registration

**Permission.** `PERM-I02-014` (`CANDIDATE`; registration by an I01 port once it exists, `BLK-I02-06`). Insert the copy with status `lendable`, `has_active_loan = false` and version 0; a duplicate `copy_code` (`23505`) is refused without disclosing any record of another school; write a `copy_status_history` row of kind `register` (`actor_principal_id` is `NULL` when a system port registers), the audit row and the outbox row that refreshes the projection (`ALG-I02-012`), all in one transaction. Withdrawal or retirement of a copy has no PRD requirement and is `DEFERRED`. **Invariants.** `INV-I02-008`, `017`.

### 5.5 Worked concurrency examples

**WE-I02-01 Two desks lend the same copy (M1).** Copy E-001 is `lendable` with no active loan; Siswa Contoh A and Siswa Contoh B are active members.

```mermaid
sequenceDiagram
  participant X as Desk X
  participant D as Database
  participant Y as Desk Y
  X->>D: lock copy E-001, key K1
  Y->>D: lock copy E-001, key K2
  Note over D: Desk Y waits for the row lock
  X->>D: no active loan, insert loan, audit, outbox, commit
  D-->>Y: lock released, row re-read
  Y->>D: active loan found
  D-->>Y: refuse COPY_ON_LOAN, nothing created
```

The diagram shows that the second desk waits for the copy lock, then sees the committed loan and is refused, so exactly one loan exists. If the lock were forgotten by a defect, Desk Y's insert would wait on the unique index entry of Desk X and then fail with `23505`, which is mapped to `COPY_ON_LOAN` (`TST-I02-DM-002`).

| ID | Scenario | Outcome |
| --- | --- | --- |
| `WE-I02-02` | Member M has one loan left under the limit; desk X lends E-001 and desk Y lends E-002 to M at the same moment | Different copy locks, then both need the membership lock; the second waits, counts the first loan and is refused `LIMIT_REACHED`, overridable. No deadlock: both take copy then membership |
| `WE-I02-03` | A staff member scans twice and the page resubmits lend with key K1 and identical content | The second request waits on the idempotency unique entry, then replays the first result: one loan, `OK_REPLAY` |
| `WE-I02-04` | The page was reloaded and the key is lost; the lend is submitted again for the same member | Refused `ALREADY_ON_LOAN_TO_MEMBER`: the first loan exists; for another member the refusal is `COPY_ON_LOAN` |
| `WE-I02-05` | Desk X returns E-001 while desk Y lends it | Both lock the copy, one first. Return first: Y finds the copy lendable and lends. Lend first (still on loan): Y is refused `COPY_ON_LOAN`, then X's return closes the loan. At most one active loan either way; a new loan starts no earlier than the closure (`INV-I02-018`) |

### 5.6 Failure modes

| FM | Failure | Behavior | ALG |
| --- | --- | --- | --- |
| `FM-I02-01` | Serialization failure, deadlock or lock timeout | Roll back, retry up to `PRM-I02-03`, then `OVERLOADED` with a retry hint; nothing committed | 001 |
| `FM-I02-02` | `23505` on the active-loan index | Map to `COPY_ON_LOAN`; count a defect metric because the lock should have prevented it | 001, 002 |
| `FM-I02-03` | Connection lost around commit (uncertain outcome) | Retry with the same key resolves to one effect (AWBMS `ALG-12.F1`); the screen says the outcome is unknown (`REQ-I02-027`) | 001 |
| `FM-I02-04` | Idempotency table unavailable | Fail closed, `UNAVAILABLE`; no loan without a key row | 001, 008 |
| `FM-I02-05` | Audit store unavailable | Allowed operations fail; refusals stay refusals with an alert | 001, 009 |
| `FM-I02-06` | Statement or deadline timeout inside the lock steps | Roll back; no partial state; same as `FM-I02-01` | 001 |
| `FM-I02-07` | Category policy missing | `POLICY_MISSING`, nothing created | 002, 007 |
| `FM-I02-08` | Member code unknown, erased or of another school | `NOT_FOUND`, no existence signal | 002, 015 |
| `FM-I02-09` | Projection consumer fails or lags | OPAC shows stale data beyond `PRM-I02-06`; reconcile job repairs; never an optimistic edit | 012 |
| `FM-I02-10` | Retention period or registry row missing | Table not purged, alert, module not admitted for real data | 014 |
| `FM-I02-11` | Hold lookup error | Batch aborts, nothing deleted or dissociated | 014 |
| `FM-I02-12` | Wrong or missing school time zone, clock skew | Due and overdue off by a day; time zone `NOT NULL`; fake-clock tests | 002, 007 |
| `FM-I02-13` | Revocation during a lock wait | Request authorized before the wait completes within `PRM-I02-04`; later requests denied | 011 |
| `FM-I02-14` | Late entries made in the wrong order | The later loan is refused `COPY_ON_LOAN`; staff enter the earlier return first | 010 |
| `FM-I02-15` | Return repeated after the 24-hour key expired | `NO_ACTIVE_LOAN`, also when the copy was lent again meanwhile because the request expects the closed loan (`OQ-I02-18` option 1b, decided by `DEC-015`, still a candidate design not frozen); staff check the member's active loans (`OQ-I02-07`) | 003, 008 |
| `FM-I02-16` | A refused request is retried | Evaluated again; the key row of a refusal does not exist; the outcome may differ | 008 |
| `FM-I02-17` | A row lock or a retention statement returns no row because an `UPDATE` or `SELECT` policy is missing | Treated as a configuration defect with an alert, never reported as `NOT_FOUND`; caught by `TST-I02-DM-038` and `036` | 001, 014 |

## 6. Negative test oracles

All entries are `NOT_RUN`. No test exists and none was executed. "Parent" is the requirement or invariant the oracle checks; the PRD's own `TST-I02-001` to `069` stay as written and are not renumbered.

| TST | Parent | Given / When / Then | Level |
| --- | --- | --- | --- |
| `TST-I02-DM-001` | `REQ-I02-001`, `INV-I02-001` | Given E-001 is lendable, when two sessions lend it at the same moment (and again in 50 parallel attempts), then exactly one loan exists and the others are refused `COPY_ON_LOAN` | P |
| `TST-I02-DM-002` | `INV-I02-001` | Given the application lock is disabled in a test harness, when two transactions insert an active loan for one copy, then the unique index rejects the second | P |
| `TST-I02-DM-003` | `REQ-I02-032`, `RLN-I02-01` | Given two schools, when staff of one request the other's loan or copy by identifier, then no row is returned and the answer is `NOT_FOUND` | S |
| `TST-I02-DM-004` | `REQ-I02-002`, `RLN-I02-02` | Given a copy of school B, when school A's session inserts a loan naming it, then the insert fails by foreign key and policy | S |
| `TST-I02-DM-005` | `REQ-I02-032`, `RLN-I02-03` | Given a transaction without tenant context, when any I02 table is queried or written, then no row is read and the write fails | S |
| `TST-I02-DM-006` | `REQ-I02-039`, `040`, `ALG-I02-014` | Given a retention period that is not set or approved, when the module is enabled or a loan closes, then the module is not admitted for real data, nothing is purged by default, and a closing loan has its member link removed | S |
| `TST-I02-DM-007` | `REQ-I02-006`, `INV-I02-009` | Given K1 used for a lend, when K1 is reused with another copy or with an override reason, then `CONFLICT_KEY_REUSED` and no effect; after 24 hours (fake clock) the key is reusable | S |
| `TST-I02-DM-008` | `REQ-I02-005` | Given a lend with K1, when it is repeated with identical content, then one loan exists and the response is identical | P |
| `TST-I02-DM-009` | `REQ-I02-046`, `INV-I02-014` | Given a librarian whose role is revoked at T0, when a request is made after the bound, then `NOT_AUTHORIZED`; a request in flight at T0 completes | S |
| `TST-I02-DM-010` | `REQ-I02-015`, `INV-I02-003` | Given an active loan, when two sessions return the copy at once, then exactly one closes it and the other is refused `NO_ACTIVE_LOAN` or replays | P |
| `TST-I02-DM-011` | `REQ-I02-058`, `RLN-I02-07` | Given a closed loan, when its outcome is updated or its state set to active, then the transition trigger rejects it | S |
| `TST-I02-DM-012` | `REQ-I02-057`, `058`, `SOD-I02-02` | Given a copy recorded lost by actor U, when U records it found or restores it, then it is refused if the rule is adopted; a second holder succeeds and each step is audited | I |
| `TST-I02-DM-013` | `REQ-I02-029`, `030`, `INV-I02-008` | Given a failure injected after the audit write, then neither loan nor audit exists; given a refusal, then one refusal row and one deny audit row exist and no loan | P |
| `TST-I02-DM-014` | `REQ-I02-010`, `INV-I02-004` | Given a member one loan below the limit, when two desks lend two copies at once, then one succeeds and one is refused `LIMIT_REACHED` | P |
| `TST-I02-DM-015` | `REQ-I02-041`, `044`, `INV-I02-010` | Given canary names and member references through all operations, when audit rows, outbox payloads, idempotency bodies and logs are searched, then there are 0 matches | S |
| `TST-I02-DM-016` | `REQ-I02-034`, `RLN-I02-04` | Given loans exist, when the anonymous role queries any table other than `TBL-I02-010`, then it is denied; the projection holds no member data | S |
| `TST-I02-DM-017` | `INV-I02-015`, `RLN-I02-09` | Given a hold on a loan row, when retention tries to dissociate or delete it, including by `UPDATE`, then the row is unchanged and counted as held | S |
| `TST-I02-DM-018` | `REQ-I02-028`, `FM-I02-14` | Given an outage, when a late loan is entered before the earlier late return, then it is refused; in the right order both succeed | I |
| `TST-I02-DM-019` | `RLN-I02-05`, `RLS-I02-006` | Given the projection workload, when its statements are inspected, then it reads no `loans` column; and only if the worker role is split, when it selects `membership_id`, then permission is denied | S |
| `TST-I02-DM-020` | `RLN-I02-10`, `11`, `REQ-I02-047` | Given the catalogue, when roles, functions and views are checked, then no `BYPASSRLS`, no definer access and no view without `security_invoker`; the operator without a grant is denied | S |
| `TST-I02-DM-021` | `REQ-I02-031`, `RLN-I02-06` | Given history, refusal and lookup rows, when the application role updates or deletes one, then it is denied | S |
| `TST-I02-DM-022` | `REQ-I02-014`, `018` | Given a membership suspended at T, when a lend is made after T it is refused `MEMBER_INACTIVE` and a return of its loan is accepted | I |
| `TST-I02-DM-023` | `REQ-I02-004`, `022`, `FM-I02-12` | Given a school time zone and a fake clock near midnight UTC, when a loan is due on D, then it is overdue on D plus 1 by the school-local day, not on D | I |
| `TST-I02-DM-024` | `REQ-I02-050`, `FM-I02-03` | Given the connection drops after commit, when the retry arrives with the same key, then one loan exists and the true outcome is returned | P |
| `TST-I02-DM-025` | `REQ-I02-003`, `RLN-I02-08` | Given a principal without `loan.lend`, when it lends or writes a loan directly, then it is refused and the refusal is recorded | S |
| `TST-I02-DM-026` | `REQ-I02-052`, `ALG-I02-014` | Given a member reference erased at T, when state is restored from a backup made before T, then the link is not present before traffic is served | S |
| `TST-I02-DM-027` | `REQ-I02-023`, `061` | Given overdue loans in two schools, when staff of one open the list, then only their school appears and the opening is recorded without members | S |
| `TST-I02-DM-028` | `REQ-I02-037`, `053`, `OQ-I02-DM-05` | Given a role not designated for history, when it requests a member's closed loans, then it is denied; a designated role is allowed and the view is recorded | S |
| `TST-I02-DM-029` | `REQ-I02-055`, `056` | Given lookup is enabled for member code only, when staff search by name or by another school's code, then `NOT_FOUND`; each lookup row holds no key value | S |
| `TST-I02-DM-030` | `REQ-I02-059` | Given Siswa Contoh A holds E-001 and the key was lost, when lend is requested again for A, then `ALREADY_ON_LOAN_TO_MEMBER`; for B, `COPY_ON_LOAN` | I |
| `TST-I02-DM-031` | `REQ-I02-035`, `INV-I02-013` | Given duplicate and out-of-order projection events, when they are consumed, then the projection equals a recompute and holds no member data | P |
| `TST-I02-DM-032` | `REQ-I02-008`, `013`, `ALG-I02-007` | Given a non-lendable copy, a copy on loan, an inactive member or another school's record, when any override input is supplied, then the request is still refused (property test over all override inputs) | P |
| `TST-I02-DM-033` | `REQ-I02-051`, `FM-I02-07` | Given a category with no loan period or no limit, when a lend is requested, then `POLICY_MISSING` and nothing is created | I |
| `TST-I02-DM-034` | `REQ-I02-019`, `020`, `021` | Given a return recorded damaged, then the copy is not lendable and not counted by the projection; given a lost record, then the loan closes with outcome `lost` and the copy is not lendable | I |
| `TST-I02-DM-035` | `REQ-I02-012`, `INV-I02-007` | Given a refused limit or overdue lend, when it is repeated with an active coded reason by a holder of `loan.override`, then it succeeds with the reason recorded; with no reason, a retired reason or no `loan.override`, it is refused | S |
| `TST-I02-DM-036` | `REQ-I02-039`, `FM-I02-17` | Given due rows in every purgeable table and the worker role, when retention runs, then the rows are purged or dissociated and the run reports the row count; a missing `W` policy raises an alert instead of silently affecting no row | S |
| `TST-I02-DM-037` | `SOD-I02-02`, `AT-I02-07` | Given a copy recorded lost by actor U, when a librarian who is not U and holds no `exceptions.review` records it found, then it succeeds; U is refused | I |
| `TST-I02-DM-038` | `RLS-I02-003`, `FM-I02-17` | Given a principal holding only `loan.lend`, when it locks a copy and a membership and bumps their versions, then it succeeds; with the `UPDATE` policy removed, the defect is reported and not `NOT_FOUND`; a lend-only actor cannot change a membership status | S |
| `TST-I02-DM-039` | `INV-I02-018`, `REQ-I02-001` | Given a lend that began before a return of the same copy committed, when both finish, then the new loan starts no earlier than the closure and the history does not overlap | P |
| `TST-I02-DM-040` | `ALG-I02-014`, `REQ-I02-038` | Given a member with an active loan, when erasure is requested, then it is refused with a coded outcome; after the loan closes it severs links, removes the membership and writes the ledgers; under a covering hold it is `blocked_by_hold` | S |
| `TST-I02-DM-041` | `INV-I02-017`, `REQ-I02-033` | Given concurrent lends and returns, when they finish, then `has_active_loan` equals the existence of an active loan for every copy | P |
| `TST-I02-DM-042` | `REQ-I02-037`, `029`, `ACC-I02-06` | Given closed loans, when a holder of `overdue.read` or `member-loans.read` selects closed rows, then none is returned; a holder of `exceptions.review` sees only override and late rows; `history.read` sees closed rows and the view is recorded | S |
| `TST-I02-DM-043` | `REQ-I02-029`, `ALG-I02-016`, `017` | Given a policy, category, reason-list or copy-registration change, when it commits, then one audit row exists with the changed field names and no free text; on rollback none exists | P |
| `TST-I02-DM-044` | `REQ-I02-011` | Given an overdue threshold of N and a member with N overdue loans in the school-local day, when a lend is requested, then `OVERDUE_BLOCK`, overridable under `REQ-I02-012`; with no threshold set, no block | I |
| `TST-I02-DM-045` | `REQ-I02-068`, `OQ-I02-18`, `ALG-I02-003`, `FM-I02-15` | Given a return for E-001 expecting loan L1 closed it under key K4, the key retention period has ended and E-001 was lent again as loan L2, when the same return expecting L1 is sent with K4, then it is refused `NO_ACTIVE_LOAN`, the refusal is recorded, L2 stays active and nothing changes | I |

## 7. Trace: REQ to TBL to PERM to RLS to ALG to TST

PRD requirements that concern screens, copy and the client only (`REQ-I02-042`, `043`, `045`, `049`, `062`, `063`, `064`, `066`) have no table, permission or algorithm in this document and are `N/A (screen and client concerns, issue #4 and #6)`; `REQ-I02-060` is `N/A (carried by the AWBMS request pipeline, which must map an ended session to RSN-I02-11; contract question for issue #6; PRD test TST-I02-060)`; `REQ-I02-007` is carried by the refusal codes in `ALG-I02-002` and the PRD test `TST-I02-007`. `REQ-I02-024` and `025` are carried by the absence of any column or feed (section 3.4) and the PRD tests `TST-I02-024`, `025`.

| REQ-I02 | TBL-I02 | PERM-I02 | RLS-I02 | ALG-I02 | TST-I02-DM |
| --- | --- | --- | --- | --- | --- |
| 001, 013 | 005, 006 | 001, 003 | 003, 007 | 001, 002, 007 | 001, 002, 014, 032, 035, 039 |
| 002, 032 | 004, 005, 006 | all | 001, 002, 005, 009 | 001 | 003, 004, 005, 016, 020 |
| 003, 046 | none | 001 to 014 | 003 | 001, 011 | 009, 025 |
| 004, 009, 010, 011, 014, 051 | 001, 002, 004, 006 | 001, 013, 014 | 003 | 002, 007, 011, 016 | 014, 022, 023, 033, 044 |
| 005, 006, 026, 027, 050 | 006 and AWBMS `TBL-038` | 001, 002 | 003 | 001, 008 | 007, 008, 013, 024 |
| 007, 030 | 008 | none | 003 | 009 | 013 |
| 008, 019, 020, 021, 057, 058 | 005, 007 | 002, 004, 005, 006 | 003, 007 | 003 to 006, 017 | 011, 012, 032, 034, 037, 041 |
| 012 | 003, 006 | 003, 012 | 003 | 002, 007 | 007, 035 |
| 015, 016, 017, 018 | 006 | 002 | 003 | 003 | 010, 022 |
| 022, 023, 061, 065 | views 001, 002 | 008, 009 | 003 | 013 | 023, 027 |
| 028 | 006 | 011, 012 | 003 | 010 | 018 |
| 029, 031, 054 | AWBMS `TBL-029`; 007 | 015 | 003, 007 | 001, 009, 016, 017 | 013, 021, 043 |
| 033, 034, 035, 036 | 010 | 017 | 005, 006 | 012 | 016, 019, 031, 041 |
| 037, 053 | view 003 | 010 | 003 | 013 | 028, 042 |
| 038, 048 | AWBMS `TBL-041` | 016 deferred | none | 014 (AWBMS `ALG-17`) | none; `DEFERRED` |
| 039, 040, 044, 052 | 006, 008, 009 | none | 008 | 014 | 006, 015, 017, 026, 036, 040 |
| 041 | none | none | none | 001, 009 | 015 |
| 047 | AWBMS `TBL-076` | 018 | 009 | none | 020 |
| 055, 056 | 001, 009 | 007 | 003 | 015 | 029 |
| 059 | 006 | 001 | 003 | 002 | 030 |

Data needs of the UX document (`DN-I02-01` to `18`) against this document. A need that no I02 table holds is served by an AWBMS platform capability, named as such.

| DN-I02 | Served by | Notes |
| --- | --- | --- |
| 01 member by code | `TBL-I02-004`, `002`; `ALG-I02-015`, `002` steps 5 to 7; `PERM-I02-001`, `007`, `008` | The display name comes from the identity source (A03, `BLK-I02-06`), not from I02 |
| 02 copy by code | `TBL-I02-005`, `006` (id and due date of the active loan); `ALG-I02-002`, `003`; `PERM-I02-001`, `002` | No borrower is returned; the title comes from I01 by `title_ref`; the loan id is the `expected_loan_id` that a return or lost request sends |
| 03 lend request and outcome | `TBL-I02-006`; AWBMS `TBL-038`; `ALG-I02-002`, `008`; `PERM-I02-001`, `003` | Refusal codes `RSN-I02-nn` |
| 04 return request | `TBL-I02-006`, `007`; `ALG-I02-003`; `PERM-I02-002` | |
| 05 refusal catalogue | none; PRD section 4.2 and the contract (issue #6) | `N/A (static catalogue)` |
| 06 policy configured | `TBL-I02-002`; `ALG-I02-007` | `POLICY_MISSING` |
| 07 coded reason lists | `TBL-I02-003`; `ALG-I02-002`, `010`, `016` | |
| 08 overdue list | `VW-I02-001`, `TBL-I02-006`, `004`; `ALG-I02-013`; `PERM-I02-009` | Member display resolved from the identity source |
| 09 member lookup | `TBL-I02-001`, `004`, `009`; `ALG-I02-015`; `PERM-I02-007` | |
| 10 public projection | `TBL-I02-010`; `ALG-I02-012`; `AA-I02-01` | |
| 11 projection time | `TBL-I02-010` `projected_at` | |
| 12 staff session state | AWBMS sessions and roles (`TBL-021`, `ALG-04`, `ALG-07`) | `N/A (platform capability)` |
| 13 school display name | AWBMS `TBL-001` `display_name` | `N/A (platform capability)` |
| 14 late entry | `TBL-I02-006` entry-mode columns; `ALG-I02-010`; `PERM-I02-011` | |
| 15 error envelope | AWBMS request pipeline (`ALG-01`) and `RSN-I02-nn` | `N/A (contract, issue #6)` |
| 16 replay of the original outcome | AWBMS `TBL-038`; `ALG-I02-008` | Only successful outcomes are stored (`ALG-12`) |
| 17 rate-limit signal | AWBMS limiter (`ALG-02`) | `N/A (platform capability)` |
| 18 copy status change request | `TBL-I02-005`, `007`; `ALG-I02-004`, `005`, `006`; `PERM-I02-004`, `005`, `006` | Target "damaged" exists only inside a return (`REQ-I02-020`); see section 8.1 |

Threat coverage: `THR-I02-005`, `006`, `008`, `014`, `015`, `025`, `034` are addressed by `INV-I02-001`, `003`, `009`, `002`, `013`, `015`, `SOD-I02-02` respectively; none is closed by this document.

## 8. Open questions and options

Recommended option first. None is decided here.

| ID | Question | Options | Consequence |
| --- | --- | --- | --- |
| `OQ-I02-DM-01` | How does I02 hold copy and member identity while I01 and A03 are unspecified? | 1. Opaque references with no foreign key, as in section 3.1. 2. I01 owns the copy table and I02 adds a one-to-one circulation-state table with a composite key. 3. Wait for I01 and A03 | 1 lets design proceed but loses referential integrity; 2 is cleaner after I01 exists; 3 stalls issues #6 and #7 |
| `OQ-I02-DM-02` | Which concurrency mechanism, and does the projection read `loans` or a `has_active_loan` copy column? | M1, M2, M3 of `ALG-I02-001`; for the projection: (a) `has_active_loan` on copies, copies-only reads (recommended); (b) read `loans`, which needs an `awbms_worker` role split | M1 and (a) recommended; AWBMS must confirm isolation level, the lock-taker policy and whether it splits the worker role; no measurement exists (`BLK-I02-DM-08`) |
| `OQ-I02-DM-03` | What remains of a closed loan after the member link is removed, and are return outcomes a separate table? | 1. Keep the row with the link removed (as written). 2. Roll up to counts by month and category, delete the row. 3. Separate return table | 1 is simplest but dates can single out a person in a small school; 2 is stronger and adds a counts store; 3 splits one state across two rows |
| `OQ-I02-DM-04` | Separation of duties for restore and override, and step-up for them | 1. `SOD-I02-02` on restore of a lost copy, override reviewed afterward, step-up only for restore and settings. 2. No SoD, review only. 3. Second-person approval of every override | 1 balances `THR-I02-034` against one-person schools (the administrator is the second holder); 3 slows the desk and is not required by `REQ-I02-012` |
| `OQ-I02-DM-05` | May audit rows of history views and refusal rows name the member? | 1. Audit holds actor and time only; `refusal_records` kept short or dropped. 2. Audit holds the opaque membership id | 1 satisfies `REQ-I02-044` but weakens detection of targeted browsing (`THR-I02-017`); 2 needs a per-row audit retention that AWBMS does not offer at `63c018a` |
| `OQ-I02-DM-06` | Is `lost` to `lendable` allowed directly (`REQ-I02-057`), and what is the refusal for a disallowed status change? | 1. Strict `lost`, `found`, `lendable`, with a new refusal code. 2. Allow the direct step with a reason | 1 matches SOP case G and `THR-I02-034` and uses `RSN-I02-16` (PRD v0.4.0); 2 needs no refusal and weakens the audit trail |
| `OQ-I02-DM-07` | How is audit read by the auditor? | 1. Reuse AWBMS `audit.search`, and ask AWBMS to record the read (`REQ-I02-054`). 2. An I02 read model | 1 reuses the platform but sees all modules' rows; 2 adds a store |
| `OQ-I02-DM-08` | Are library settings a typed table or rows of AWBMS `TBL-028` `module_settings`? | 1. Typed `TBL-I02-001` (recommended: `CHECK`s on period, zone and limits). 2. Reuse `TBL-028` key-value rows | 1 adds a table to own and review; 2 reuses platform storage but loses typed checks and needs `value_class` handling. AWBMS has no tenant time zone; `TBL-006` holds a nullable per-principal `time_zone` only |

### 8.1 Findings returned to steps 2 and 3

This document does not edit the PRD or the threat analysis; a separate pull request applies these. Each was found while designing steps 5 to 7 and confirmed against the sources named.

| ID | Document | Finding | Evidence |
| --- | --- | --- | --- |
| F5-R01 | Threat analysis | Raised against threat analysis v0.3.0: no `RET-I02` row existed for memberships (`DPI-I02-01`, `03`) or for copy status history; `DPI-I02-04` said "no personal data", but the history holds a staff reference. Resolved in threat analysis v0.4.0 by `RET-I02-12` and `13` (periods still unset) | `RET-I02-01` to `15`; `TBL-I02-004`, `007` |
| F5-R02 | PRD | `REQ-I02-005` and `006` say "original outcome" but AWBMS stores only successful outcomes; a repeated refused request is evaluated again and key reuse after a refusal is not detected | AWBMS `ALG-12` ("4xx and 5xx are not stored") |
| F5-R03 | PRD | `REQ-I02-016` has no time bound, but replay lasts 24 hours; after expiry the repeat is `NO_ACTIVE_LOAN` | AWBMS `ALG-12`; `FM-I02-15` |
| F5-R04 | PRD, threat analysis | `REQ-I02-044` (no identifiable member in audit) conflicts with `REQ-I02-053` (record each view of a member's history): naming the member keeps them identifiable, omitting them weakens `THR-I02-017`. Third option: an I02-owned view-record table aligned to `RET-I02-02` | `OQ-I02-DM-05`; AWBMS audit retention is per class (`ALG-05`) |
| F5-R05 | PRD | `REQ-I02-057` literally allows a lost copy to become lendable, while SOP case G and this document require found, then restore | `REQ-I02-057`, `058`; `OQ-I02-DM-06` |
| F5-R06 | PRD | `REQ-I02-048` (export) has no screen, no data need and no school-side path; only the AWBMS subject-request export exists | `PERM-I02-016` `DEFERRED`; AWBMS `ALG-17` |
| F5-R07 | PRD | `REQ-I02-022` needs a school-local day; AWBMS has no tenant time zone (only a nullable per-principal `time_zone`) | AWBMS ERD `TBL-006`; `TBL-I02-001` |
| F5-R08 | PRD | `BLK-I02-01` still says "issue #2 not yet disposed" although AWBMS ADR-0022 and awbms#136 closed it | DECISIONS v0.3.1 |
| F5-R09 | Threat analysis | `AUD-I02-03` lets refusal audit entries hold an expiring opaque reference; AWBMS audit rows are append-only, so this document keeps the member reference out of audit | AWBMS `ALG-05` |
| F5-R10 | Threat analysis | `ACC-I02-05` lists counts and the overdue list for the school administrator, while `RT-I02-03` also holds `member-loans.read` and `copy.record-*`, `copy.restore` | Section 4.2 |
| F5-R11 | UX document | `DN-I02-18` names "damaged" as a status-change target, but `REQ-I02-020` allows damage only at return (`OQ-I02-13`) | Section 7 |

## 9. Blocker register

| ID | Description | Evidence | Owner role | What unblocks it | Affects |
| --- | --- | --- | --- | --- | --- |
| `BLK-I02-DM-01` | AWBMS has not admitted a library module and AWBMS v1 Gate 9 has not passed; capability reuse (tenancy, audit, idempotency, retention, hold) is unconfirmed | `BLK-I02-01`; AWBMS ADR-0022 on awbms#136 (closed 2026-12-09T21:53:38Z; candidate path only, admission `PENDING`); `DEC-006` | AWBMS maintainers and repository owner | The AWBMS v1 Gate 9 decision (awbms#124), a post-v1 PRD delta and ADR, and an admission record | #5, #6, #7 |
| `BLK-I02-DM-02` | Retention periods and the approval of retention scope are not set: closed loans, refusal and lookup records, audit, memberships and copy history; the threat document has rows `RET-I02-12` (membership) and `RET-I02-13` (copy status history) since v0.4.0, but their periods are unset | `BLK-I02-05`; `APR-I02-03`; `RET-I02-01` to `15` | Process owner and privacy or legal reviewer | A decision per data class, and added retention rows | #5, #7 |
| `BLK-I02-DM-03` | No process owner has validated the exceptions, the roles, the "assistant" role, the separation-of-duties candidates or the policy values | `BLK-I02-02`, `07`; section 11 of the PRD | Programme owner to name the role | A named role and a review session | #5, #7 |
| `BLK-I02-DM-04` | `OQ-I02-08` to `11` and `13` change data and algorithms (lookup, request-code recovery, active-loan recording, staff accounts, damage outside return); the refusal code for a disallowed status change, `RSN-I02-16`, was added in PRD v0.4.0 | PRD section 12; `OQ-I02-DM-06` | Process owner; PRD owner | Owner decisions; a PRD change | #3, #5, #6 |
| `BLK-I02-DM-05` | Copy identity (I01) and member identity (A03) inputs are unspecified | `BLK-I02-06`; `OQ-I02-DM-01` | Owners of issues #8 and #10 | An input contract for I02 | #5, #6 |
| `BLK-I02-DM-06` | Not confirmed at `63c018a`: hold covers `DELETE` only, not link removal by `UPDATE` (so `anonymise` is unguarded); no recorded audit reads (`REQ-I02-054`); no per-row audit retention; no module-contributed separation-of-duties rules | AWBMS ERD v0.4.0 section 3.7, matrix section 7, `ALG-15` | AWBMS maintainers | A post-v1 PRD delta or an AWBMS ADR that dispositions these capabilities (ADR-0022 does not) | #5, #6 |
| `BLK-I02-DM-07` | No security reviewer or database specialist reviewed the locking, the triggers or the policies | `BLK-I02-12` | Security reviewer; database specialist | Named reviewers and dated reviews | #5, #7 |
| `BLK-I02-DM-08` | No performance baseline for lock contention, the active-loan index or purge cost exists | No measurement | Operations planning with AWBMS | A baseline before any target | #5, #7 |
| `BLK-I02-DM-09` | Issue #4 is incomplete (usability tests `NOT_RUN`), so the data needs `DN-I02-01` to `18` are candidates; no school time zone source exists in AWBMS | UX document `BLK-I02-UX-03`; `FM-I02-12` | Research lead; AWBMS maintainers | Step 4 evidence; a tenant time zone decision | #4, #5 |
| `BLK-I02-DM-10` | AWBMS has one `awbms_worker` role carrying the union of workload grants; per-workload column grants (projection versus retention) need a role split that AWBMS leaves open | AWBMS ERD v0.4.0 section 3.2; matrix section 3.4 and section 14 group A | AWBMS maintainers | An AWBMS decision to split the worker role, or acceptance of the copies-only projection (`OQ-I02-DM-02`) | #5, #6 |

## 10. Acceptance criteria for issue #5 (this document's contribution)

Process and human reviews stay `PENDING`; the issue stays open (`DEC-003`).

| Clause | Status in this document | Evidence or reason |
| --- | --- | --- |
| AC1: two concurrent transactions on one copy, then the specification allows only one active | Satisfied as specification; review `PENDING`; tests `NOT_RUN` | `INV-I02-001`, `ALG-I02-001`, `002`, `WE-I02-01`, `TST-I02-DM-001`, `002` |
| AC2: different tenant, then deny | Satisfied as specification; review `PENDING`; tests `NOT_RUN` | `RLS-I02-001`, composite keys in section 3.5, `RLN-I02-01` to `03`, `TST-I02-DM-003` to `005` |
| AC3: retention scope not approved, then blocked | Satisfied as specification; the approval itself is open | `G-RET-0` in `ALG-I02-014`, `BLK-I02-DM-02`, `TST-I02-DM-006` |
| Architecture addition: AWBMS sole backend, AWCMS frontends only, no dual write, no direct database, missing prerequisites explicit | Backend boundary satisfied in text; use of approved AWCMS frontend components belongs to issue #4; review `PENDING` | Section 1; `ALG-I02-010` (no offline writer); `BLK-I02-DM-01`, `05`, `06` |
| Scope: ERD and data dictionary, owner reuse, tenant foreign keys | Drafted, `CANDIDATE` | Sections 3.1 to 3.5; reuse question `OQ-I02-DM-08` |
| Scope: RLS, ABAC, permissions | Drafted, `CANDIDATE` | Sections 4.1 to 4.6 |
| Scope: state machine, atomic loan, idempotency, race, revocation, retention and legal hold | Drafted, `CANDIDATE` | Sections 5.2 to 5.6 |
| Scope: BPMN modeler, XSD and walk-through | `DEFERRED` | This document produces no BPMN 2.0 XML; `BPM-I02-01` to `03` remain Mermaid only and no XSD validation is claimed. Trigger: process owner validation (`PV-I02-03`) and a chosen modeler. Walk-through `PENDING` |
| Scope: negative oracle | Drafted; `NOT_RUN` | Section 6 (`TST-I02-DM-001` to `045`) |
| Scope: no database migration | Satisfied | No DDL; illustrative fragments only |
| Steps: review with process owner and security | `PENDING` | `BLK-I02-DM-03`, `07` |
| DoD: evidence and source versions recorded | Drafted; independent review `PENDING` | Header and section 2 |
| DoD: applicable checks pass | See pull request | Documentation checker result is reported on the pull request |
| DoD: human review per authority | `PENDING` | Independent reviewer (`DEC-002`) and the roles of section 9 |
| DoD: no claim of unexecuted tests or approvals | Drafted; independent review `PENDING` | All `TST-I02-DM` are `NOT_RUN`; approvals are `PENDING` |
| DoD: single issue, branch, PR, `Closes #<number>` | One issue, branch and PR; the PR body uses `Refs #5`, not `Closes #5` | Issue #5 stays open because human reviews and the BPMN walk-through remain `PENDING` (`DEC-003`) |
| Dependency: issue #4 disposed | `BLOCKED` | `BLK-I02-DM-09` |

## 11. What this document does not claim

It does not claim that any process owner, school, librarian, security reviewer, privacy reviewer or database specialist reviewed or approved anything; that any table, permission, policy, algorithm, invariant or locking choice is decided, implemented, measured or safe under load; that any test exists or was run; that AWBMS has admitted or can host the library module, or provides the capabilities named by reference; that any retention period, lawful basis, policy value or reason list is set; that PostgreSQL behaves as described beyond the documentation pages cited in section 2 (the version and cost questions are open); or that the design is compliant, certified or ready for implementation. It produces no migration, no BPMN XML and no code, and it does not pass any Gate 9 or Gate 15.

## Changelog

- v0.2.4 (2026-12-10): option 1b of `OQ-I02-18` marked decided (`DEC-015`), still a candidate design not frozen; no change of design intent.
- v0.2.3 (2026-12-10): consistency sweep 2026-12-10: references to the threat analysis v0.4.0 retention rows `RET-I02-12` (membership) and `RET-I02-13` (copy status history) replace the "gap" statements for `TBL-I02-004` and `007` (section 3.3, column tables, access row, `F5-R01`, `BLK-I02-DM-02`); periods remain unset; no design change.
- v0.2.2 (2026-12-10): independent review fixes of the contract changeset `I02-05` (issue #6, finding `F6-01`, `F6-13`): the return and lost requests name the copy and the expected loan (`expected_loan_id`, `NULL` when none) instead of the loan alone, so that a return for a copy with no active loan is still refused and recorded (`REQ-I02-017`, `030`) and a stale repeat cannot close a later loan (`ALG-I02-003`, `004`, `010`, `FM-I02-15`, `TST-I02-DM-045`, data need `02`); stale statements corrected (baseline versions, `REQ-I02-001` to `069`, `TST-I02-001` to `069`).
- v0.2.1 (2026-12-10): alignment edits from the contract changeset `I02-05` (issue #6), no change of design intent: `RSN-I02-16` added to the `refusal_records.reason_code` `CHECK` and to `ALG-I02-009` (recording of refused copy status changes, finding returned by PRD v0.4.0 section 17.1); `ALG-I02-005` and `006` refuse with `RSN-I02-16`; stale statements about the missing refusal code corrected (`BLK-I02-DM-04`, `OQ-I02-DM-06`); the return and lost requests name the loan they close, as a candidate for `OQ-I02-18` option 1 (`ALG-I02-003`, `004`, `010`, `FM-I02-15`, data need `02`), with the new oracle `TST-I02-DM-045` (`NOT_RUN`).
- v0.2.0 (2026-12-10): independent review fixes F5-01 to F5-17 (Document Changeset `I02-04`). Stale awbms#136 statements and the baseline corrected (main `83f7942`, AWBMS ADR-0022); worker-role limits made explicit (`BLK-I02-DM-10`) and `has_active_loan` added as the recommended projection source (`INV-I02-017`); worker `SELECT` and `UPDATE` policies and a state-split `SELECT` policy on `loans` added; separation-of-duties lookup made readable; loan times read from `clock_timestamp()` (`INV-I02-018`); erasure specified for active loans, holds and refusal rows; `member-loans.read` renamed; algorithms `ALG-I02-016` and `017`, failure mode `FM-I02-17`, action `AA-I02-01`, oracles `TST-I02-DM-032` to `044`, question `OQ-I02-DM-08`, the data-need trace table, evidence `EV-I02-DM-11`, the list of findings returned to steps 2 and 3 (section 8.1), and the isolation-level note added; acceptance rows reworded (`Refs #5`).
- v0.1.0 (2026-12-10): First candidate data model, access model and algorithms for pilot I02 (Document Changeset `I02-04`): tables `TBL-I02-001` to `010`, views `VW-I02-001` to `003`, permissions `PERM-I02-001` to `018`, role templates `RT-I02-01` to `04`, separation of duties `SOD-I02-01` to `05`, policies `RLS-I02-001` to `009`, negative cases `RLN-I02-01` to `12`, algorithms `ALG-I02-001` to `015`, guards `G-I02-01` to `06`, invariants `INV-I02-001` to `016`, failure modes `FM-I02-01` to `16`, worked examples `WE-I02-01` to `05`, oracles `TST-I02-DM-001` to `031` (`NOT_RUN`), questions `OQ-I02-DM-01` to `07`, blockers `BLK-I02-DM-01` to `09`.
