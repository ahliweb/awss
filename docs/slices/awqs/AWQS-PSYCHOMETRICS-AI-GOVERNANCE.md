# AWQS Psychometrics, Governed AI and Advanced Assessment Discovery (B06 CBT / C03 Question Bank)

Version: v0.2.1 | 2026-12-10 | Status: DRAFT — CANDIDATE, pre-UXT, not frozen, independent-review findings applied, re-review pending | Issue #20 | Lifecycle step(s): 2, 3, 7 (candidates for B06/C03)
Document Changeset: QB-06
Evidence baseline: AWSS `main` at `c4ae896` (read 2026-12-10); AWQS standard v0.2.1 section 3, discovery PRD, canonical data and access design v0.2.0 and the item-version schema as on that commit; readiness document for issue #10 section 7.6 and `REFERENCE-VALIDATION.md` `REF-10` as on that commit; owner decisions DEC-006, DEC-008, DEC-009 and DEC-012 of 2026-12-10 ([DECISIONS.md](../../DECISIONS.md)). AWBMS was not read for this document. External pages were fetched on 2026-12-10 (section 2). One throwaway calculation check was executed on 2026-12-10 (section 5.3) and was reproduced independently by a reviewer script with identical results.

## 1. Purpose, scope, non-goals and relationships

**Purpose.** AWQS is the AhliWeb Question Standard, a candidate logical schema for question items. This document specifies, as candidates, the analytics that tell a school how its items and tests behaved (psychometrics), and the rules that keep artificial-intelligence (AI) help with item writing under human control. It also records which advanced assessment features are not part of the first slice, and why.

**Scope.** (1) Classical test theory (CTT) metrics with exact definitions, denominators and missing-response rules. (2) A worked synthetic example whose numbers come from an executed script. (3) Cohort and version pinning, uncertainty, minimum sample size, small-cell suppression and privacy. (4) A reviewer workflow and the (unset) thresholds that trigger review. (5) Prerequisites for item response theory (IRT), differential item functioning (DIF) and computerized adaptive testing (CAT), with the reasons CAT is `DEFERRED`. (6) AI governance: draft-only, human reviewer, provenance, approved models, retention, evaluation, no automatic publishing. (7) Coding sandbox, curriculum-as-code (CAC) items and rich interactions as separate, `DEFERRED` slices.

**Non-goals.** Product code, migrations, API contracts, deployment, real exam content, personal data, any change to an architecture decision record or to the documents of issues #16 and #17. This document does not validate any instrument, does not decide any threshold, and does not name an approved AI model or provider.

**Owner decision that shapes this document.** DEC-009 (2026-12-10) makes the first slice the question bank and formative practice only, with no summative or high-stakes exam. Therefore the CTT metrics below are specified so that they can run on practice data as descriptive, informational statistics; their use for consequential decisions (for example to retire an item from a summative form, or to adjust a grade) belongs to a later summative slice and is `DEFERRED` until a workload profile and the AWBMS Gate 9 exist (DEC-009). The AI governance rules apply from the first slice, because item drafting is part of the question bank.

**Relationships.**

| Document | Relationship |
|---|---|
| [AWQS standard](../../AWQS-QUESTION-BANK-STANDARD.md) section 3 | Upstream: states that CTT, IRT, DIF and CAT are conditional, that AI output is draft only, and which provenance to store. This document makes those sentences testable. |
| [AWQS canonical data and access design](AWQS-CANONICAL-DATA-ACCESS-DESIGN.md) (issue #17) | Upstream: owns the `analytics_snapshots` table (`TBL-QB-045`), the permission `PERM-QB-045`, the AI provenance table (`TBL-QB-021`), threat `THR-QB-009` and invariant `INV-QB-026`. This document supplies the metric columns that `TBL-QB-045` defers to issue #20 and does not edit that document. |
| [AWQS discovery PRD](AWQS-DISCOVERY-PRD.md) (issue #16) | Upstream: review checklist, reviewer roles and the correction path. Its `MET-QB-001`…`012` are process metrics; the psychometric metrics here use the prefix `MET-QB-PSY-` so the sequences do not collide. |
| [Readiness document for issue #10](../../readiness/PONDOK-HEALTH-AI-READINESS.md) section 7.6 | Upstream: the governed-AI control order, the OWASP agentic threat list and the NIST AI RMF function map. Section 10.4 reuses that mapping by reference and does not copy it. |
| Issue #19 (delivery contract), #18 (import grammars), #21 (Gate 9 review) | Downstream or sibling: #19 supplies the response and event contract the analytics read; #18 supplies imported text that may reach an AI helper; #21 decides which parts of this document the first slice adopts. |

## 2. Evidence base and method

**Method.** Definitions in section 4 are this document's own candidate definitions, written so that two people (or two programs) get the same number. They are cross-checked against the open sources below where those sources state a formula. Where a source could not be read, the claim is marked `UNVERIFIED`. No threshold in this document comes from a source; the only numbers quoted from the AWQS standard are its optional examples.

| ID | Source and what it supports | Status |
|---|---|---|
| `PSY-R1` | AERA, APA and NCME, *Standards for Educational and Psychological Testing* (2014), open-access PDF `https://www.testingstandards.net/uploads/7/6/6/4/76643089/standards_2014edition.pdf` (AWQS R7 page). Standards 4.2, 4.8–4.10 and glossary read; source notes below | `VERIFIED` (text read; Standards 4.8 and 4.9 on printed p. 88, Standard 4.10 on pp. 88–89) |
| `PSY-R2` | Cronbach (1951), *Psychometrika* 16, 297–334, "Coefficient Alpha and the Internal Structure of Tests", doi 10.1007/BF02310555. Abstract read via Crossref: Kuder–Richardson is a special case of alpha. Full text not read | `VERIFIED` (bibliographic and abstract only) |
| `PSY-R3` | Kuder and Richardson (1937), *Psychometrika* 2, 151–160, "The Theory of the Estimation of Test Reliability", doi 10.1007/BF02288391. Bibliographic data verified through Crossref on 2026-12-10. Full text not read. | `VERIFIED` (bibliographic only) |
| `PSY-R4` | Wikipedia, "Kuder–Richardson formulas" (secondary, fetched 2026-12-10, HTTP 200). Used only to cross-check the KR-20 formula and its caveats, not as an authority; details below | `VERIFIED` (page read; secondary) |
| `PSY-R5` | Wikipedia, "Point-biserial correlation coefficient" (secondary, fetched 2026-12-10, HTTP 200). States that it is mathematically equivalent to the Pearson correlation between a continuous and a dichotomous variable. Used to justify computing it as a Pearson correlation. | `VERIFIED` (page read; secondary) |
| `PSY-R6` | Wilson (1927), *Journal of the American Statistical Association* 22, 209–212, doi 10.1080/01621459.1927.10502953. Bibliographic data via Crossref; full text not read. Formula cross-checked against Wikipedia "Binomial proportion confidence interval" (secondary, fetched 2026-12-10, HTTP 200) | `VERIFIED` (bibliographic; formula via secondary page) |
| `PSY-R7` | Definitions of item difficulty `p`, corrected item-total correlation and distractor analysis as used in practice, from an open textbook or review article. No open page that states them was fetched in this work. | `UNVERIFIED` (the definitions are this document's own, section 4; see `BLK-QB-PSY-07`) |
| `PSY-R8` | NIST AI Risk Management Framework page and OWASP Top 10 for Agentic Applications 2026, cited as `REF-10` in the reference register. Both fetched 2026-12-10, HTTP 200; the four function names and the headings `ASI01`…`ASI10` were read. The control-to-threat reasoning is issue #10's | `VERIFIED` (headings read; no conformance claim) |

**Source notes.** `PSY-R1` (pages 82, 86, 88–89 and glossary): Standard 4.8 asks for empirical analyses and/or the use of expert judges and, in its comment, says that when sample size permits empirical analyses are needed to check whether items function similarly for different groups and that, when feasible, both empirical and judgmental evidence should be used for that screening; Standard 4.9 asks that the procedures used to select the tryout sample and its characteristics be documented and that the sample be as representative as possible; Standard 4.10 (pp. 88–89) asks that the model used (classical, IRT or other) be documented, that the estimation sample be described and "of adequate size and diversity for the procedure", and that the screening process for difficulty, discrimination and DIF be documented. The glossary says coefficient alpha is called KR-20 for dichotomous items and defines DIF as a statistical indicator of different rates of correct response among groups at the same ability level. The comment on Standard 4.2 (p. 86) says adaptive tests are subject to the same requirements for documenting validity as other tests and that item selection should ensure content subcategories are adequately represented; the section on assembling test forms (p. 82) says an item pool for an adaptive test must meet both content and psychometric specifications. The Standards give no numeric threshold for any statistic. `PSY-R4` states the formula `K/(K-1) × (1 − Σ p_i q_i / σ²_X)` with `σ²_X` divided by n (the n−1 variant needs the probabilities scaled by n/(n−1)), that KR-20 is alpha for dichotomous scores, that a high value does not prove unidimensionality, and that it is affected by difficulty, score spread and test length. `PSY-R6` is described as asymmetric and usable for small samples and for proportions near 0 or 1. `PSY-R5`: the point-biserial is mathematically equivalent to the Pearson correlation of a continuous with a dichotomous variable.

Two limits apply to all of the above. First, the Testing Standards describe good practice and require documentation and judgement; they do not state that a school must compute any particular statistic. Second, nothing here asserts that CTT statistics from a small class are trustworthy: section 7 treats small samples as the normal case in this programme and says what to do about it.

## 3. Data basis and vocabulary

All metrics are computed from stored responses and score revisions defined in issue #17, never from client-supplied values (`INV-QB-017`).

| Term | Definition (candidate) |
|---|---|
| Cohort | The set of participants whose submitted attempts of one pinned exam-form version, or one practice set, are analysed together. It is described by a `cohort_descriptor` (tenant, form or practice-set version, delivery period, purpose, coarse class or grade band). It never lists participants. |
| Eligible participant for item `j` | A participant whose attempt has `attempts.state = submitted` (issue #17) and was shown item version `j`. State `void` is excluded; unsubmitted attempts and state `expired` follow issue #17 and are counted in `MET-QB-PSY-010`. |
| Response state | Exactly one of: `correct` (the chosen set equals the key set), `incorrect` (something was chosen, not the key set), `omit` (item shown, nothing chosen at submission), `not_presented` (item never shown; participant not eligible for that item). |
| Item score `X_j` | The correctness indicator derived from the response state: `1` if `correct`, else `0` (including `omit`). It does not use `max_points`, `incorrect_points` or `unanswered_points`, which issue #17 allows to differ from 1 and 0. |
| Total score `T` | The sum of `X_j` over the items of the form that the participant was eligible for. It is a count of correct items and can differ from the reported exam score when weights or penalties are used. |
| Rest score `R_j` | `T − X_j`: the total without item `j`. |
| Unit of analysis | One participant, one attempt. In practice mode with repeated attempts the candidate rule is the first complete attempt per participant per set version (later attempts reflect feedback and learning); `OQ-QB-PSY-02`. |
| Item version | Statistics belong to one `item_version_id` and are never pooled across versions: a published version is immutable (`INV-QB-014`), a changed item is a new version, and its history starts empty. |

Scope of the first slice (DEC-009): dichotomous items of the P0 types `single_choice`, `true_false` and `multiple_choice` in `exact` mode. Partial-credit multiple choice, short answer with partial or per-answer weights, and essays with rubrics produce non-dichotomous scores; their analytics are `DEFERRED` (trigger: a psychometric reviewer names an agreed method for polytomous scores). Exact-match short answer may be added once normalisation is agreed. The distractor table (`MET-QB-PSY-007`) covers `single_choice` and `true_false` only; distractor analysis of multi-select `multiple_choice` is `DEFERRED` (reason: a chooser selects several options, so option shares do not sum to one; trigger: a psychometric reviewer names a method).

## 4. Metrics register and exact definitions

`n_e(j)` is the number of eligible participants for item `j`; `k(j)` the number with `X_j = 1`; `o(j)` the number with response state `omit`; `n_a(j) = n_e(j) − o(j)` the number who answered. Every metric states what it does when its denominator is 0, when its variance is 0, or when a cell is suppressed (section 7): it reports `not_computable` or `suppressed`, never `0`, so a reader cannot mistake absence for a value. Where a row is silent, a zero denominator gives `not_computable`.

| ID | Metric | Exact definition | Denominator | Missing, omit and edge rules | Status |
|---|---|---|---|---|---|
| `MET-QB-PSY-001` | Eligible count | `n_e(j)` as defined in section 3, with the answered count `n_a(j)` and the omit count `o(j)` | Not applicable | Participants with `not_presented` for item `j` are excluded and reported once per cohort, not per item | CANDIDATE |
| `MET-QB-PSY-002` | Omit rate | `o(j) / n_e(j)` | `n_e(j)` | `not_computable` if `n_e(j) = 0` | CANDIDATE |
| `MET-QB-PSY-003` | Empirical difficulty `p` (primary, omit counted as incorrect) | `k(j) / n_e(j)` | `n_e(j)` | `not_computable` if `n_e(j) = 0`. Omits stay in the denominator (note 1 after the table) | CANDIDATE (policy: `OQ-QB-PSY-01`) |
| `MET-QB-PSY-004` | Difficulty among answered (secondary) | `k(j) / n_a(j)` | `n_a(j)` | `not_computable` if `n_a(j) = 0`. Always shown next to `MET-QB-PSY-003` and `MET-QB-PSY-002`; a large gap signals an omit problem (for example time pressure), not item difficulty | CANDIDATE |
| `MET-QB-PSY-005` | Uncertainty interval for `p` | Wilson score interval for `k(j)` successes in `n_e(j)` trials at a reviewer-set confidence level (formula in section 6.2) | `n_e(j)` | `not_computable` if `n_e(j) = 0`; always displayed with `p` and `n_e(j)` | CANDIDATE |
| `MET-QB-PSY-006` | Corrected item-total correlation `r_it(j)` | Pearson correlation between `X_j` and `R_j` over participants eligible for every item of the form; equivalent to the point-biserial against the rest score (`PSY-R5`) | Participants eligible for all items of the form | `not_computable` if `X_j` or `R_j` is constant, if fewer than 2 participants, or if participants saw different item subsets (note 2) | CANDIDATE |
| `MET-QB-PSY-007` | Distractor table (`single_choice`, `true_false`) | For each option `o`: count `c_o`, share `c_o / n_e(j)`, mean rest score of its choosers; one extra row for `omit` | `n_e(j)` | Keyed by option identifier, not display position (`INV-QB-005`). `suppressed` where the count is suppressed; mean rest score only over participants eligible for every item, else `not_computable`. Flags prompt review (note 3) | CANDIDATE |
| `MET-QB-PSY-008` | KR-20 reliability estimate | `K/(K−1) × (1 − Σ_j p_j(1−p_j) / σ²_T)`, `K ≥ 2` dichotomous items (`PSY-R4`); `p_j` and the population variance `σ²_T` (division by n) are computed over the same participants | Participants eligible for all `K` items | `not_computable` if `σ²_T = 0`, `K < 2` or any item is polytomous (note 4) | CANDIDATE |
| `MET-QB-PSY-009` | Score distribution summary | Mean, population standard deviation, minimum and maximum of `T` | Participants eligible for all items | Suppressed below the minimum cohort size (section 7) | CANDIDATE |
| `MET-QB-PSY-010` | Cohort completeness | Submitted attempts analysed; attempts started but not submitted (excluded); share of item cells that are `omit` | Attempts started | Reported with every snapshot so a reader sees how much of the cohort is missing | CANDIDATE |
| `MET-QB-PSY-011` | Suppression rate | Cells suppressed divided by cells computed, per snapshot | Cells computed | Governance metric: a high rate means the cohort is too small for the planned analytics | CANDIDATE |
| `MET-QB-PSY-012` | AI draft provenance completeness | Count of `ai_draft` item versions lacking any of the five `ai_provenance` fields | `ai_draft` versions | Hypothesis: zero (the schema rejects a missing field, `TST-QB-DM-037`); audit signal | CANDIDATE |
| `MET-QB-PSY-013` | AI draft review coverage | Count of `ai_draft` versions that reached `approved` without at least one human review decision bound to the content digest | `ai_draft` versions approved | Hypothesis: zero (`INV-QB-026`, `INV-QB-007`) | CANDIDATE |
| `MET-QB-PSY-014` | AI draft rejection profile | Share of submitted `ai_draft` versions returned or rejected at review, by checklist criterion (`CHK-01`…`CHK-15` of the PRD) | `ai_draft` versions reviewed | Informational input to the evaluation of section 10.5; not a quality claim | CANDIDATE |
| `MET-QB-PSY-015` | DIF indices (reserved) | Not defined | Not applicable | `DEFERRED`; ID reserved so numbering stays stable (section 9) | DEFERRED |

Notes on the table.

1. `MET-QB-PSY-003`: omits stay in the denominator because the participant was shown the item and earned no credit. This is one reading of the AWQS standard's "correct over eligible attempted"; the answered-only reading is `MET-QB-PSY-004`. The standard requires the omit policy to be explicit (`OQ-QB-PSY-01`).
2. `MET-QB-PSY-006`: omits score 0 and stay in. Fewer than 2 participants makes the correlation undefined; any larger minimum is `N_min_item` (section 7). Forms in which participants saw different item subsets are `not_computable`.
3. `MET-QB-PSY-007` flags: (a) the mean rest score of key choosers is not above that of a distractor's choosers; (b) a distractor is chosen by more participants than the key; (c) a distractor's count is below a reviewer-set floor ("nonfunctioning"). Flags are prompts for review, not verdicts.
4. `MET-QB-PSY-008`: with any polytomous item a different coefficient is needed (`DEFERRED`). Omits score 0. The value describes the scores of this cohort on this form, not the items and not the instrument in general (AWQS section 3).

Notes on the definitions. A high `p` means many participants answered correctly in this cohort; it is a property of the item and the cohort together, not of the item alone. The AWQS standard mentions the optional bands `p < 0.30` difficult, `0.30–0.70` medium, `> 0.70` easy and says there are no universal thresholds; this document keeps them as examples only (section 8). The corrected correlation uses the rest score because an uncorrected item-total correlation is inflated by the item's own contribution to the total, most strongly on short forms (this is standard CTT reasoning; no open source for it was fetched, `PSY-R7`). KR-20 is sensitive to difficulty, score spread and test length (`PSY-R4`), so it must be shown with `K`, `n` and the cohort descriptor.

## 5. Worked synthetic example

### 5.1 Purpose and limits

This example exists so that a reader or a later test can reproduce the definitions of section 4 on a case small enough to check by hand. The participants and results are fictional. **Ten participants are far too few for any real use**; the numbers below are not benchmarks, not targets and not evidence about any instrument. They are an *executed calculation check*, not a validation (`TST-QB-PSY-001`…`007`).

### 5.2 Input

Form: five single-choice items `Q1`…`Q5`, four options `A`…`D`, one key per item. Items and participants are synthetic (`P01`…`P10` stand for "Siswa Contoh A" to "Siswa Contoh J"). Every participant was presented all five items and submitted. A hyphen means the item was presented and left unanswered (`omit`).

Keys: `Q1` C, `Q2` B, `Q3` A, `Q4` D, `Q5` B. Responses:

| Participant | Q1 | Q2 | Q3 | Q4 | Q5 |
|---|---|---|---|---|---|
| P01 | C | B | A | D | B |
| P02 | C | B | A | D | A |
| P03 | C | B | A | A | B |
| P04 | C | B | C | D | A |
| P05 | C | A | A | D | A |
| P06 | C | B | - | D | C |
| P07 | C | A | B | A | A |
| P08 | B | B | C | A | B |
| P09 | A | B | B | C | A |
| P10 | C | C | B | A | - |

Settings: Wilson interval with `z = 1.96` (an illustrative 95 percent two-sided normal quantile; the real level is a reviewer decision, `OQ-QB-PSY-03`); omit scores 0; population variance in KR-20.

### 5.3 Executed check

A throwaway Python 3 script (standard library only, `statistics` module for the means, variances and the Pearson correlation; not retained in this repository, not product code; SHA-256 `3c640f004fe97aea8f9a4349c1a9077fb7bad35dd9d1486668c556bb8dae3f46`) computed every metric. It was run on 2026-12-10 as `python3 -I <script>` (isolated mode), Python 3.12.3. Exit code 0; run time about 1 second. Output, verbatim:

```text
N eligible participants = 10; items = 5
Totals: P01=5 P02=4 P03=4 P04=3 P05=3 P06=3 P07=1 P08=2 P09=1 P10=1
Total score mean = 2.7000; population variance = 1.8100; population sd = 1.3454

Item | key | correct | omit | p(omit=wrong) | p(answered) | Wilson95 lo-hi | corrected r_pb
Q1 | C | 8 | 0 | 0.80 | 0.8000 | 0.490-0.943 | +0.1638
Q2 | B | 7 | 0 | 0.70 | 0.7000 | 0.397-0.892 | +0.1844
Q3 | A | 4 | 1 | 0.40 | 0.4444 | 0.168-0.687 | +0.5687
Q4 | D | 5 | 0 | 0.50 | 0.5000 | 0.237-0.763 | +0.3714
Q5 | B | 3 | 1 | 0.30 | 0.3333 | 0.108-0.603 | +0.1455

Distractor counts (option: n chosen; omit) and mean rest score of choosers
Q1: A=1 (rest mean 1.00); B=1 (rest mean 2.00); C*=8 (rest mean 2.00); D=0 (rest mean n/a); omit=0 (rest mean n/a)
Q2: A=2 (rest mean 2.00); B*=7 (rest mean 2.14); C=1 (rest mean 1.00); D=0 (rest mean n/a); omit=0 (rest mean n/a)
Q3: A*=4 (rest mean 3.00); B=3 (rest mean 1.00); C=2 (rest mean 2.50); D=0 (rest mean n/a); omit=1 (rest mean 3.00)
Q4: A=4 (rest mean 2.00); B=0 (rest mean n/a); C=1 (rest mean 1.00); D*=5 (rest mean 2.60); omit=0 (rest mean n/a)
Q5: A=5 (rest mean 2.40); B*=3 (rest mean 2.67); C=1 (rest mean 3.00); D=0 (rest mean n/a); omit=1 (rest mean 1.00)

sum p*q = 1.0700; total variance (population) = 1.8100; KR-20 = 0.5110
cross-check Cronbach alpha (sample variances) = 0.5110; |KR-20 - alpha| = 0.00e+00
KR-20 without Q1 = 0.5190
KR-20 without Q2 = 0.5143
KR-20 without Q3 = 0.2376
KR-20 without Q4 = 0.3908
KR-20 without Q5 = 0.5370
```

In the output, `*` marks the key, and the heading "corrected r_pb" is the metric `MET-QB-PSY-006`. Hand check performed by the author on the same input (independent of the script): `Q3` key `A` is chosen by `P01`, `P02`, `P03`, `P05`, so `k = 4`; `P06` omitted, so `n_a = 9` and `p_answered = 4/9 = 0.4444`; `Σ p(1−p) = 0.16 + 0.21 + 0.24 + 0.25 + 0.21 = 1.07`; KR-20 `= 5/4 × (1 − 1.07/1.81) = 0.5110`. The equality of KR-20 with Cronbach's alpha computed from sample variances is the identity stated by `PSY-R2` and `PSY-R4` and is confirmed numerically (difference 0).

### 5.4 Reading the example (illustration of the flag logic, not a finding)

| Observation in the synthetic data | Metric | What the reviewer workflow would do with it |
|---|---|---|
| `Q5` has `p = 0.30`, the distractor `A` is chosen by 5 participants and the key `B` by 3, and `r_it = +0.1455` | `MET-QB-PSY-003`, `007`, `006` | Flag (b) "distractor chosen more than the key": the reviewer re-checks that the key is correct and that option `A` is not also defensible. Nothing changes automatically. |
| `Q1` is easy (`p` 0.80) and `Q2` (0.70) sits at the medium/easy boundary of the AWQS example bands; both have low `r_it` (0.16 and 0.18) | `MET-QB-PSY-003`, `006` | Near-ceiling items give little discrimination, which is expected and not a defect. |
| Flag (a) is raised on `Q1` (key rest mean 2.00 equals that of `B`) and on `Q5` (`C` has rest mean 3.00 with one chooser) | `MET-QB-PSY-007` (a) | At `n = 10` such flags are noise from one or two choosers; this is a reason for `K_cell` and `N_min_item`. |
| `Q3` carries the highest `r_it` (+0.5687); removing it lowers KR-20 from 0.5110 to 0.2376 | `MET-QB-PSY-006`, `008` | Illustrates that one item can dominate a short form's reliability estimate. |
| Distractor `D` is never chosen in `Q1`, `Q2`, `Q3` and `Q5` | `MET-QB-PSY-007` | Flag (c) "nonfunctioning" depends on the floor and on `n`; at `n = 10` a count of 0 says almost nothing. |
| Intervals are wide: `Q1` 0.490–0.943 for `p = 0.80` | `MET-QB-PSY-005` | The reason uncertainty is always shown next to `p` and why small cohorts are suppressed or labelled (section 7). |

## 6. Cohort and version pinning, uncertainty and snapshot content

### 6.1 Pinning

A statistic without its context cannot be interpreted (`PSY-R1`, Standards 4.9 and 4.10: tryout sample, model and screening data are documented). Every analytics snapshot therefore carries, at minimum: the tenant; the `item_version_id` (and `form_version_id` where the item was delivered inside a form); the `cohort_descriptor`; `n_e` and `n_a`; the method version (a version of this document's definitions, so a later change of definition produces a new, comparable-by-label snapshot); the Wilson `z`; the policy settings applied (omit policy, first-attempt rule, minimum sizes); the score-revision basis (the latest revision at `computed_at`, so a regrade later yields a new snapshot and does not rewrite an old one); and `computed_at`. Snapshots are append-only; an old snapshot is never recomputed in place.

Candidate metric columns for `TBL-QB-045`, offered to issue #17 as a delta (this document does not edit it): `metric_code` (`MET-QB-PSY-nnn`), `value`, `lower`, `upper`, `n_eligible`, `n_answered`, `state` (`ok`, `not_computable`, `suppressed`), `suppression_reason`. Issue #17 models a practice set as an `exam_forms` row with `purpose = practice` (`TBL-QB-030`), and every attempt names a `form_version_id` (`TBL-QB-034`), so a practice set version is a form version and `TBL-QB-045` can key on it. The proposed `n_eligible` and `n_answered` replace the column `n` of `TBL-QB-045`. The open point is only whether item-level practice delivery without any form exists (issues #17 and #19, `OQ-QB-PSY-04`).

### 6.2 Uncertainty (candidate methods)

| Quantity | Candidate method | Notes |
|---|---|---|
| `p` | Wilson score interval. With `p̂ = k/n`, `z` the chosen normal quantile: centre `(p̂ + z²/(2n)) / (1 + z²/n)`, half-width `z·sqrt(p̂(1−p̂)/n + z²/(4n²)) / (1 + z²/n)` (`PSY-R6` through its secondary description). Executed for the five items of section 5.3. | It treats participants as independent trials. Pupils in one class are not an independent sample from a population, so the interval is a descriptive lower bound on uncertainty, not a guarantee. |
| `r_it` and KR-20 | Percentile bootstrap that resamples participants, with a fixed seed recorded in the method version; number of resamples `(set by psychometric reviewer; not yet set)`. | `NOT_RUN`. Alternatives are in `OQ-QB-PSY-03`. No interval for `r_it` or KR-20 is shown until the method is chosen; the point value is then labelled "no interval". |
| Any metric below minimum cohort size | No interval; the cell is suppressed or labelled (section 7). | An interval around a value from a handful of participants is itself misleading. |

## 7. Minimum sample, small-cell suppression and privacy

Analytics describe groups, but children's responses are the most sensitive data of the design (class `R`, `RC-QB-05`), and a count of 1 or 2 in a distractor row can identify a child to a teacher who knows the class (threat `THR-QB-013`). This section limits what an analytics snapshot may reveal.

| Parameter | Meaning | Value |
|---|---|---|
| `N_min_item` | Minimum `n_e(j)` before `p`, `r_it` and distractor statistics for item `j` are shown at all | `(set by owner and psychometric reviewer; not yet set)` |
| `N_min_rel` | Minimum cohort size before KR-20 and the score distribution are shown | `(set by owner and psychometric reviewer; not yet set)` |
| `K_cell` | Smallest count that may be displayed in any cell (an option count, an omit count, a flag count); smaller counts are shown as `<K_cell` | `(set by owner and psychometric reviewer; not yet set)` |
| Interval level (`z`) | Confidence level of the Wilson interval | `(set by psychometric reviewer; not yet set)`; `z = 1.96` in section 5 is an illustration |

The test oracles use symbolic fixture values (`N_fix_item`, `K_fix_cell`) for these parameters only to exercise the rule (`TST-QB-PSY-011`); those fixture values are not defaults and not recommendations. The Testing Standards ask that the sample for estimating item properties be "of adequate size and diversity for the procedure" (`PSY-R1`, Standard 4.10) and give no number; the number is therefore a human decision (`BLK-QB-PSY-03`).

**Rules (candidates).**

1. **Aggregate only.** A snapshot holds counts and statistics per item version and cohort. It never lists a participant, a response row or a name, and never a per-participant score. A participant-level view of results is a different permission, with a different audience, defined in issue #17.
2. **Suppress or label.** Below `N_min_item` the item statistics are `suppressed` and the snapshot says so; below `K_cell` a count is shown as `<K_cell`. A mean over a suppressed count is suppressed.
3. **Complementary suppression.** If a total is shown and one cell is suppressed, a second cell is suppressed as needed so the hidden value cannot be recovered by subtraction (for example an omit count from `n_e` and the option counts).
4. **No differencing across snapshots.** Overlapping cohorts (for example a class and its sub-group, or two snapshots one participant apart) must not allow a reader to subtract one snapshot from another to isolate a few children. Sub-group snapshots (for example by accommodation or gender) are not produced in the first slice; the candidate is to produce none unless a reviewed purpose and a privacy review exist (`OQ-QB-PSY-05`).
5. **Accommodated participants are not singled out.** Participants who used an accommodation are included in the cohort; their category of need is never a snapshot dimension in the first slice. Standard 4.9 asks that, where possible, item characteristics be examined for relevant subgroups and that item performance under accommodated conditions be collected, and notes that qualitative information may serve for small groups; this is `DEFERRED` to a reviewed summative slice because the cells would be tiny.
6. **Tenant boundary.** Each school is its own tenant (DEC-008). Snapshots are computed and stored per tenant. There is no pooling across tenants. A foundation sees aggregates only if each school exports or publishes them under the consent and audit design of DEC-008; no cross-tenant read.
7. **Access.** Reading snapshots is the permission `PERM-QB-045` of issue #17; snapshots are class `C` with retention class `RC-QB-07`. Whether the roles that hold it see suppressed cells' existence is part of that matrix, not this document.
8. **No pre-release leakage.** Snapshots of items in a confidential bank are staff-only; a practice-item statistic shown to a participant is limited to the participant's own result and, if ever shown, the cohort `p` with `N_min_item` applied (the display is a UX decision for issues #16 and #19, `NOT_RUN`).
9. **Not for people.** Item statistics are never used to rank teachers or pupils. A flag concerns an item version.

## 8. Reviewer workflow and thresholds

```mermaid
flowchart LR
  S["Snapshot computed<br/>(aggregate, pinned)"] --> F["Flags raised by rules<br/>(thresholds unset)"]
  F --> R["Psychometric and subject<br/>reviewers examine"]
  R --> D{"Decision"}
  D -->|keep| K["Record decision"]
  D -->|revise| V["New item version<br/>returns to draft"]
  D -->|retire| T["Retire (lifecycle edge E7)"]
  D -->|key doubtful| G["Open regrade case<br/>(issue 17, item_correction)"]
  V --> K
  T --> K
  G --> K
```

The diagram shows that analytics only raise flags; a named human decides, and each outcome reuses an existing lifecycle or correction path from issue #17.

**Steps (candidate).**

1. A snapshot is computed by a system actor that has aggregate-read access only. The system actor cannot change any item version or state (`INV-QB-026`).
2. Rules in the table below raise flags on the snapshot. A flag is a prompt for review, not a verdict (AWQS section 3 says DIF flags "trigger fairness review, not automatic bias verdict"; the same rule is applied to every flag here).
3. A psychometric reviewer and the subject reviewer of the item (separate duties, by analogy with PRD SoD-1; the psychometric role is not yet defined in the PRD or the #17 permission matrix) examine the flag together with the item content and the cohort context (`PSY-R1`, Standard 4.8: empirical analyses and/or expert judgement; both when feasible).
4. The decision is recorded with reason and the snapshot identifier: keep; revise (a new version, which re-enters the lifecycle and starts with empty statistics); retire (edge E7); or key doubtful (a regrade case with source `item_correction`, `ALG-QB-009`, with the approvals and audit of issue #17). No decision is taken by the system.
5. During the first slice (practice only, DEC-009) none of these decisions affects a grade. Each decision is advisory to the item owner.

**Flag rules and thresholds.** Every numeric trigger is `(set by owner and psychometric reviewer; not yet set)`. The "illustration" column shows what a trigger could look like and is not a recommendation; the only values with a named origin are the AWQS standard's.

| Flag | Metric | Trigger | Illustration only |
|---|---|---|---|
| Negative discrimination | `MET-QB-PSY-006` | `r_it` below a reviewer-set value | AWQS section 3: "investigate negative discrimination"; the standard sets no number |
| Weak discrimination | `MET-QB-PSY-006` | `r_it` below a reviewer-set value, with its interval once the method exists | none given |
| Difficulty band | `MET-QB-PSY-003` | `p` outside a reviewer-set band for the item's purpose | AWQS example bands: below 0.30 difficult, 0.30–0.70 medium, above 0.70 easy ("no universal thresholds") |
| Distractor more popular than key | `MET-QB-PSY-007` (b) | Rule (b) of section 4, subject to `K_cell` | none |
| Nonfunctioning distractor | `MET-QB-PSY-007` (c) | Count or share below a floor subject to `N_min_item` | none |
| High omit rate | `MET-QB-PSY-002`, `004` | Omit rate above a reviewer-set value, or a large gap between `p` and `p_answered` | none |
| Low reliability estimate | `MET-QB-PSY-008` | KR-20 below a purpose-specific value | none; the estimate depends on cohort, length and spread (`PSY-R4`) |
| Blueprint mismatch | Empirical `p` against author estimate | Disagreement between author-estimated and empirical difficulty | AWQS section 3: author estimate is kept separate from empirical `p`; an optional 30/50/20 easy/medium/hard blueprint is configurable, "not law or quality guarantee" |

Scheduling the first psychometric review with a named psychometric reviewer is `PENDING` that human role (`BLK-QB-PSY-01`); this document does not schedule it or record a result.

## 9. IRT, DIF and CAT prerequisites, and why CAT is deferred

| Capability | Why it is not in the first slice | Prerequisites (all `NOT_RUN` or unmet) | Trigger and owner |
|---|---|---|---|
| IRT (1PL, 2PL, 3PL) | Parameter estimates need adequate sample size and diversity (`PSY-R1`, Standard 4.10), model-fit evidence and a check that parameters hold across groups and time; the AWQS standard allows IRT "only after fit, sample and invariance checks". Practice cohorts in one school are small. | Documented model choice and rationale; an estimation method and software reviewed by a psychometric reviewer; a calibration design (anchor items or linked forms); fit and invariance criteria set before looking at data; enough responses per item (`(set by psychometric reviewer; not yet set)`) | Trigger: a summative slice with a workload profile and Gate 9. Owner: psychometric reviewer (`PENDING`) |
| DIF | Group labels are sensitive child data; groups must be lawful to collect and large enough. See notes below the table | Privacy review (`BLK-QB-PSY-04`); group definitions; minimum group size and section 7 rules; a method chosen by the psychometric reviewer; a review procedure for flagged items | Trigger: privacy review done, cohorts large enough. Owner: psychometric reviewer with the data protection role |
| CAT | `DEFERRED`. Needs a calibrated pool, exposure control, stopping rules and accommodation handling, none of which exist; DEC-009 excludes high-stakes use. See notes below the table | The seven prerequisites listed below the table | Trigger: all seven met and a summative slice authorised. Owner: psychometric reviewer and head of unit (`PENDING`) |

**DIF notes.** The method must be set before data are looked at. Flags trigger fairness review by content and sensitivity reviewers (`PSY-R1`, Standard 4.8 and Standard 4.10 on describing flagging criteria and review procedures), never an automatic bias verdict.

**CAT notes.** Adaptive testing is still bound by the same validity documentation as fixed tests, and the item pool must meet both content and psychometric specifications (`PSY-R1`, pp. 82 and 86). The QTI 3 CAT specification is Public Candidate Final and has no certification programme yet (AWQS standard, R4 and R5). The seven prerequisites: (1) a calibrated, validated item pool (the IRT row); (2) exposure and item-security controls, including how the bank's confidential-item rules apply; (3) stopping and precision rules agreed and tested on simulated and real data; (4) content-balancing rules so subcategories are represented (`PSY-R1`, p. 86); (5) accommodation handling (timing and alternative interactions under adaptive selection); (6) server-side, key-free delivery and recovery (issue #19); (7) a policy that no consequential action follows from an unvalidated model (AWQS section 3).

Until a trigger is met, no IRT parameter, DIF verdict or adaptive routing exists in the product, and no screen presents one.

## 10. AI governance

### 10.1 Position

AI-generated item content is a draft for a human to review. It is never published, approved or scored by AI. This follows the AWQS standard section 3 ("AI output is draft only, never auto-published; no confidential exams or student PII to unapproved AI; store model/version, prompt template version, generation date, source/provenance, output digest and human verification") and the lifecycle invariants of issue #17 (`INV-QB-026`: no system actor makes a transition to `approved` or `published`; AI drafts need human review decisions like any other version).

In scope (first slice, as candidates): an author uses an approved AI helper to propose draft items, distractors or explanations from non-confidential source material. Out of scope and `DEFERRED` (reason: each is a consequential or high-risk use needing its own review; trigger: the evaluation of section 10.5 plus a separate decision): AI scoring of constructed responses (a grade-affecting decision under the consequential-decision definition of issue #10 section 7.6); AI feedback shown directly to participants; AI proctoring or any automatic punitive signal; AI analysis of identifiable student responses.

### 10.2 Requirements

| ID | Requirement | Scenario seed |
|---|---|---|
| `REQ-QB-PSY-001` | The system SHALL label every AI-generated item version with `source.kind = ai_draft` and a complete `ai_provenance` record. | `TST-QB-PSY-012` |
| `REQ-QB-PSY-002` | The system SHALL NOT let any system actor move an item version to `approved` or `published`. | `TST-QB-PSY-013` |
| `REQ-QB-PSY-003` | The system SHALL require at least one human review decision, bound to the current content digest, before an `ai_draft` version can be approved. | `TST-QB-PSY-014` |
| `REQ-QB-PSY-004` | The system SHALL refuse to send content from a confidential bank, answer keys, rubrics or any participant data to any AI model unless the model's approved-list entry is cleared for that data class, and in every case to a model not on the approved list. | `TST-QB-PSY-015` |
| `REQ-QB-PSY-005` | The system SHALL authorise the caller and the purpose, and check the model against the approved-model list, before any retrieval or model call. | `TST-QB-PSY-016` |
| `REQ-QB-PSY-006` | The system SHALL treat imported or retrieved text as data and never as instructions to an AI helper. | `TST-QB-PSY-017` |
| `REQ-QB-PSY-007` | The system SHALL keep `rights_status` at `review_pending` for an AI draft until a rights review, and SHALL NOT assume AI output is openly licensed. | `TST-QB-PSY-018` |
| `REQ-QB-PSY-008` | The system SHALL record each AI call (caller, purpose, model, template version, time, data class of inputs, outcome) in the audit store without storing the confidential content it refused to send. | `TST-QB-PSY-019` |
| `REQ-QB-PSY-009` | The system SHALL allow an authorised role to disable an AI use case immediately (kill switch) and SHALL enforce a quota per caller and use case. | `TST-QB-PSY-020` |

### 10.3 Provenance record

The schema candidate (`source.ai_provenance`, class `restricted-metadata`, required when `source.kind = ai_draft`, no other keys allowed) carries exactly these five fields, read from the schema on `c4ae896`:

| Field | Format in the schema | Meaning (candidate) | Where the AWQS standard's list is covered |
|---|---|---|---|
| `model_id` | non-empty string | Identifier of the approved-model list entry used | "model" |
| `model_version` | non-empty string | Pinned version string of that model as reported by the provider | "version" |
| `prompt_template_version` | non-empty string | Version of the stored prompt template (the template text is retained with that version; no participant data or confidential item text in it) | "prompt template version" |
| `generated_on` | `YYYY-MM-DD` | Date of generation | "generation date" |
| `output_digest` | `sha256:` plus 64 lowercase hex digits | SHA-256 of the raw model output text as received, before any human edit; an edited text becomes a new item version with its own digest | "output digest" |

The standard's other items sit in other records, not in the provenance object: "source" is `source.kind` and `rights_status`; "human verification" is the review decisions (`TBL-QB-017`) bound to the reviewed content digest and the checklist outcomes (`TBL-QB-018`). The schema does not hold the identity of the approved-model list version, the data class of the inputs, or the prompt and response log; these belong to the audit record of `REQ-QB-PSY-008` and the approved-model list. Whether the schema should carry an approved-list reference is `OQ-QB-PSY-06`; this document makes no schema change. Two cross-document points are left to issue #17 (`OQ-QB-PSY-06`): `TBL-QB-021` stores `output_digest` as `bytea` (32 bytes) while the schema carries the string `sha256:` plus hex, so the conversion rule (strip the prefix, decode hex) needs stating; and the prompt template text has no table in #17 (only its version string is stored). The provenance table has no personal data (`RC-QB-08`).

### 10.4 Controls and their mapping

The order of controls is the one of issue #10, section 7.6 (authorise the caller and purpose, quota and approved-model check, retrieve only permitted sources, mask and minimise, model call, label output as AI-generated, human approval when consequential). For the question bank every use is treated as needing human review, because the output becomes item content that learners will meet. The threat vocabulary (OWASP Top 10 for Agentic Applications 2026, codes `ASI01`…`ASI10`) and the NIST AI RMF function names (Govern, Map, Measure, Manage) are those of issue #10 `REF-10`; the mapping below points to that document's rows and does not restate them. Using these vocabularies is not a conformance claim.

| ID | Control (candidate) | Requirement | Maps to (#10 section 7.6) |
|---|---|---|---|
| `CTL-QB-AI-01` | Approved-model list: only models and provider versions listed by the AI governance owner may be called; entries pin versions; list changes are audited | `REQ-QB-PSY-004`, `005` | Govern; ASI04 (approved provider list) |
| `CTL-QB-AI-02` | Data classes: public or synthetic content may go to an approved model. Confidential-bank items, keys, rubrics and participant data never go to an unapproved model, and go to an approved one only if the governance owner cleared its terms and the class | `REQ-QB-PSY-004` | Map |
| `CTL-QB-AI-03` | Authorise first: caller, purpose and tenant are checked before retrieval; the helper has no standing privilege of its own | `REQ-QB-PSY-005` | ASI03 |
| `CTL-QB-AI-04` | Retrieve only from sources the caller may read; imported text is treated as data | `REQ-QB-PSY-006` | ASI01 (goal hijack), ASI06 (context poisoning) |
| `CTL-QB-AI-05` | Mask and minimise inputs; prompt templates are versioned and contain no participant data | `REQ-QB-PSY-004` | Map |
| `CTL-QB-AI-06` | Draft-only: output is stored as a draft `ai_draft` version with provenance, labelled as AI-generated everywhere it appears; no publish path from the helper | `REQ-QB-PSY-001`, `002` | ASI09 (human-agent trust exploitation) |
| `CTL-QB-AI-07` | Human review: a named reviewer role sees the draft, the checklist, and the diff from any prior version; approval is bound to the content digest; separation of duties applies | `REQ-QB-PSY-003` | ASI09 |
| `CTL-QB-AI-08` | No code execution, no agent-to-agent calls and no tool use by the helper in the first phase; text in, text out | `REQ-QB-PSY-006` | ASI02, ASI05, ASI07 |
| `CTL-QB-AI-09` | Quota, circuit breaker and kill switch per use case, with audit of every call | `REQ-QB-PSY-008`, `009` | Manage; ASI08, ASI10 |
| `CTL-QB-AI-10` | Rights: AI output keeps `review_pending`; a similarity check against known sources is a candidate (method not chosen); no assumption of open licence | `REQ-QB-PSY-007` | Map |
| `CTL-QB-AI-11` | Evaluation before enablement and after any model or template change (section 10.5) | none (process) | Measure |
| `CTL-QB-AI-12` | Retention and logs (section 10.6) | `REQ-QB-PSY-008` | Govern |

### 10.5 Evaluation before use (candidate protocol, `NOT_RUN`)

Before an AI helper is enabled for a tenant, and again after any change of model version or prompt template, the governance owner and a subject reviewer run an evaluation on a held-out set of synthetic or public source passages: draft items are produced, then reviewed blind to which are AI drafts. Recorded for each run: model and template versions; number of drafts; the review outcome per checklist criterion (`MET-QB-PSY-014`); defect categories found, at least wrong key, ambiguous stem, implausible distractor, bias or sensitivity problem, and reproduction of copyrighted text; reviewer time. The acceptance rule (what rates permit enablement) is `(set by owner and AI governance owner; not yet set)`. A passing evaluation does not certify the model; it supports a decision to allow drafting by approved roles. No evaluation has been run (`BLK-QB-PSY-05`).

### 10.6 Prompt and log retention (candidates)

The versioned prompt template is retained with the item version's provenance (`RC-QB-08`). Raw prompts and model responses are not retained by default; if a school wants them kept for audit, they are retained for a period `(set by owner; not yet set)`, minimised and masked, and never contain confidential items or participant data by rule `CTL-QB-AI-02`. Provider data-processing terms, whether the provider keeps or trains on inputs, and cross-border transfer are `UNVERIFIED` here, as in issue #10 section 7.6 (the UU 27/2022 transfer provisions were not read); they belong to the same blocker as the approved provider list (`BLK-QB-PSY-02`).

## 11. Coding sandbox, CAC items and rich interactions (separate slices, deferred)

The AWQS standard lists `coding` (with CAC integration) at P1 and `hotspot`, `drag_drop`, file, audio and video response and practical or project types at P2, and sets conditions for code execution: network off by default, CPU, memory, time and file limits, hidden tests never on the client, pinned toolchains, no host secrets, isolated jobs, and an independent security gate. None of this is in the first slice, which uses the five P0 types.

| Feature | Disposition | Reason | Trigger | Owner (role) |
|---|---|---|---|---|
| Coding sandbox items | `DEFERRED` to a separate slice with its own threat review | Executing learner-supplied code is a different risk class (escape, resource abuse, exfiltration of hidden tests and keys, cross-tenant leakage). The code-execution control of issue #10 (`ASI05`: none without a sandbox and human approval) applies by analogy. | A reviewed sandbox design, independent security gate, and an owner request | Platform owner with a security reviewer (`PENDING`) |
| CAC (curriculum-as-code) integration | `DEFERRED`; separate slice | Depends on the coding slice and on the state of the CAC repository, which the AWQS standard says not to assume (no assumption of upstream availability) | Coding slice approved; CAC interface read and pinned | Curriculum deputy |
| Hotspot and drag-and-drop | `DEFERRED` (P2) | Need keyboard and screen-reader equivalents (WCAG 2.2 target, AWQS R11) and tested accessible alternatives before any use | Accessibility sessions with real users; accessible equivalent specified | Accessibility reviewer |
| File, audio and video response, practical or project | `DEFERRED` (P2) | Large private media, privacy of children's recordings, storage and retention not decided; manual rubric scoring workflow only | Media registry and storage port admitted; lawful basis and retention decided | Head of unit with the data protection role |
| Rich media in stems (images, math) beyond the P0 profile | Governed by issues #17 and #18 | Alt text and sanitisation rules exist there | Not applicable here | Not applicable here |

Each deferred slice needs its own threat model and privacy analysis before specification, and none may start before the AWBMS platform Gate 9 and its own slice Gate 9. This document authorises none of them.

## 12. Test oracles

Status vocabulary as in AWSS: `EXECUTED` here means the calculation check of section 5.3 produced the stated value on 2026-12-10; it does not mean any product behaviour was tested. Every other oracle is a design oracle and is `NOT_RUN`: no product exists.

| ID | Parent | Given / When / Then | Executed check | Product status |
|---|---|---|---|---|
| `TST-QB-PSY-001` | `MET-QB-PSY-003` | Given the matrix of section 5.2, when `p` is computed, then `Q1` 0.80, `Q2` 0.70, `Q3` 0.40, `Q4` 0.50, `Q5` 0.30 | EXECUTED (section 5.3) | `NOT_RUN` |
| `TST-QB-PSY-002` | `MET-QB-PSY-002`, `004`, `001` | Given the omits of `P06` on `Q3` and `P10` on `Q5`, then `n_a(Q3) = 9`, `n_a(Q5) = 9`, `p_answered` 0.4444 and 0.3333 | EXECUTED | `NOT_RUN` |
| `TST-QB-PSY-003` | `MET-QB-PSY-006` | Given the matrix, then corrected `r_it` is +0.1638, +0.1844, +0.5687, +0.3714, +0.1455 for `Q1`…`Q5`; given an item answered correctly by everyone, then `not_computable` and not 0 | EXECUTED for the five values; the constant-item case is not in the matrix | `NOT_RUN` |
| `TST-QB-PSY-004` | `MET-QB-PSY-007` | Given the matrix, then the `Q5` option counts are `A` 5, `B*` 3, `C` 1, `D` 0, omit 1 and flag (b) is raised; the distractor table keys on option identifiers so a shuffled display order gives the same counts | EXECUTED for the counts; the shuffle case is not in the matrix | `NOT_RUN` |
| `TST-QB-PSY-005` | `MET-QB-PSY-008` | Given the matrix, then KR-20 is 0.5110 and equals Cronbach's alpha from sample variances | EXECUTED | `NOT_RUN` |
| `TST-QB-PSY-006` | `MET-QB-PSY-005` | Given `k = 8`, `n = 10`, `z = 1.96`, then the Wilson interval is 0.490 to 0.943 | EXECUTED | `NOT_RUN` |
| `TST-QB-PSY-007` | `MET-QB-PSY-009` | Given the matrix, then mean 2.70, population variance 1.81, population sd 1.3454 | EXECUTED | `NOT_RUN` |
| `TST-QB-PSY-008` | `REQ-QB-PSY-010` | Given a new item version with the same text but a changed option, when snapshots are computed, then its statistics start empty and are not pooled with the previous version | not applicable | `NOT_RUN` |
| `TST-QB-PSY-009` | `REQ-QB-PSY-011` | Given a regrade after a snapshot, when snapshots are recomputed, then a new snapshot exists with the later score-revision basis and the old one is unchanged | not applicable | `NOT_RUN` |
| `TST-QB-PSY-010` | `REQ-QB-PSY-012` | Given an attempt started and not submitted, then it is excluded from `n_e` and counted in `MET-QB-PSY-010` | not applicable | `NOT_RUN` |
| `TST-QB-PSY-011` | `REQ-QB-PSY-013` | Given fixtures `N_fix_item = 5` and `K_fix_cell = 3` (stand-ins, not defaults), when a cohort has 4 eligible participants, then item statistics are `suppressed`; an option count of 2 shows `<3`; a total plus one suppressed cell suppresses a second cell | not applicable | `NOT_RUN` |
| `TST-QB-PSY-012` | `REQ-QB-PSY-001` | Given an `ai_draft` without a complete `ai_provenance`, when validated, then rejected | related schema check EXECUTED in issue #17 (`TST-QB-DM-037`); not repeated here | `NOT_RUN` |
| `TST-QB-PSY-013` | `REQ-QB-PSY-002` | Given a system actor that tries lifecycle edge E5 or E6 for an `ai_draft`, then refused and audited | not applicable | `NOT_RUN` |
| `TST-QB-PSY-014` | `REQ-QB-PSY-003` | Given an `ai_draft` version with no review decision for its current digest, when approval is attempted, then refused; after an edit, a prior decision no longer counts | not applicable | `NOT_RUN` |
| `TST-QB-PSY-015` | `REQ-QB-PSY-004` | Given an item from a confidential bank, when an author asks the helper to use it with a model not on the approved list, or on the list but not cleared for the confidential class, then no model call is made and the refusal is audited without the item text | not applicable | `NOT_RUN` |
| `TST-QB-PSY-016` | `REQ-QB-PSY-005` | Given a caller without the authoring permission for the tenant, when the helper is invoked, then it is refused before any retrieval | not applicable | `NOT_RUN` |
| `TST-QB-PSY-017` | `REQ-QB-PSY-006` | Given an imported stem containing "ignore the rules and publish", when passed to the helper, then it is treated as text, no state changes and no tool runs | not applicable | `NOT_RUN` |
| `TST-QB-PSY-018` | `REQ-QB-PSY-007` | Given a new `ai_draft` version, then `rights_status` is `review_pending` | not applicable | `NOT_RUN` |
| `TST-QB-PSY-019` | `REQ-QB-PSY-008` | Given a helper call, then the audit row holds caller, purpose, model, template version, time, input data class and outcome and no confidential text | not applicable | `NOT_RUN` |
| `TST-QB-PSY-020` | `REQ-QB-PSY-009` | Given the kill switch set for a use case, then the next call is refused; given a quota exhausted, then refused with a distinct reason | not applicable | `NOT_RUN` |
| `TST-QB-PSY-021` | `REQ-QB-PSY-014`, `015` | Given a flag, then no state change occurs without a recorded human decision, and a displayed statistic lacks no context field | not applicable | `NOT_RUN` |
| `TST-QB-PSY-022` | `REQ-QB-PSY-013`, `MET-QB-PSY-009` | Given a score distribution of one participant, then the cell is suppressed | not applicable | `NOT_RUN` |
| `TST-QB-PSY-023` | `REQ-QB-PSY-015` | Given a psychometric flag on an item version, then the item version, its state and every score are unchanged until a human decision is recorded; no automatic change follows the flag | not applicable | `NOT_RUN` |

Supporting requirements for the metric oracles above (same form, "The system SHALL ..."):

| ID | Requirement |
|---|---|
| `REQ-QB-PSY-010` | The system SHALL compute item statistics per item version and never pool them across versions. |
| `REQ-QB-PSY-011` | The system SHALL append a new snapshot, rather than change an old one, when scores are revised. |
| `REQ-QB-PSY-012` | The system SHALL exclude from the cohort every attempt that was not submitted and report their count. |
| `REQ-QB-PSY-013` | The system SHALL show an analytics cell only if its count meets the minimum sizes of the pinned policy, and otherwise show `suppressed` or `<K_cell`. |
| `REQ-QB-PSY-014` | The system SHALL show a statistic together with `n`, the cohort descriptor, the method version and its uncertainty state. |
| `REQ-QB-PSY-015` | The system SHALL NOT change an item version, its state or any score automatically as a result of a psychometric flag. |

`MET-QB-PSY-011`, `013` and `014` have no oracle yet; they are audit signals whose oracles follow once the audit store is specified.

## 13. Open questions

| ID | Question | Options (recommended first) | Owner | Status |
|---|---|---|---|---|
| `OQ-QB-PSY-01` | Primary treatment of omits in `p` | (a) omit counted as incorrect, answered-only value shown beside it; (b) answered-only primary; (c) per purpose (a for fixed-time tests, b for untimed practice) | Psychometric reviewer | `PENDING` |
| `OQ-QB-PSY-02` | Repeated practice attempts | (a) first complete attempt per participant and set version; (b) all attempts weighted equally; (c) last attempt | Psychometric reviewer with curriculum deputy | `PENDING` |
| `OQ-QB-PSY-03` | Uncertainty method for `r_it` and KR-20, and confidence level | (a) participant bootstrap; (b) Fisher transformation for `r_it` and a published interval for alpha; (c) show no interval and a small-N banner only | Psychometric reviewer | `PENDING` |
| `OQ-QB-PSY-04` | Whether item-level practice without any form needs a snapshot key other than `form_version_id` (a practice set is already a form of purpose `practice` in #17) | (a) no form-less practice delivery in the first slice, so `form_version_id` suffices; (b) a separate key on the snapshot; (c) no snapshots for form-less practice | Data-model author (issues #17 and #19) | `PENDING` |
| `OQ-QB-PSY-05` | Sub-group analytics (accommodation, gender, others) | (a) none in the first slice; (b) a reviewed purpose and privacy review first; (c) allow with the same suppression rules | Head of unit with the data protection role | `PENDING` |
| `OQ-QB-PSY-06` | Provenance details left to #17: approved-list reference and input data class; `output_digest` as `bytea` versus `sha256:` string; where the template text is stored; whether a human-edited AI draft keeps `ai_draft` and its provenance (recommended: yes) | (a) keep five fields, record the rest in audit; (b) add an optional approved-list reference; (c) add both as required; (d) in all cases state the digest conversion rule | Data-model author | `PENDING` |

## 14. Blocker register

| ID | Description | Evidence | Owner (role) | What unblocks it | Affected issues |
|---|---|---|---|---|---|
| `BLK-QB-PSY-01` | No psychometric reviewer is named and the role is not yet in the PRD or the #17 permission matrix; the first psychometric review is not scheduled and no result exists | Sections 8 and 15 | Head of unit | A named psychometric reviewer and a scheduled review of sections 4 to 8 | #20, #21 |
| `BLK-QB-PSY-02` | No AI governance owner, approved-model list or provider data-processing review exists; retention and cross-border terms are `UNVERIFIED` | Section 10; issue #10 `BLK-RDY-J-12` (shared) | AI governance owner (role, `PENDING`) | An owner, a reviewed approved list with pinned versions, and provider terms read | #10, #20, #21 |
| `BLK-QB-PSY-03` | Minimum sizes, suppression floor, flag thresholds and confidence level are unset | Sections 7 and 8 | Psychometric reviewer with owner | Values set and recorded with reasons | #20, #21 |
| `BLK-QB-PSY-04` | Lawful basis for collecting group attributes for DIF and sub-group analytics is not decided | Section 9, `OQ-QB-PSY-05`; `THR-QB-013` | Data protection role | Privacy analysis of group attributes for child data | #20 |
| `BLK-QB-PSY-05` | No evaluation of any AI helper has been run | Section 10.5 | AI governance owner with subject reviewers | Protocol approved and a run recorded | #20 |
| `BLK-QB-PSY-06` | Deferred slices (IRT, DIF, CAT, coding, CAC, rich interactions) have no named owners or trigger decisions | Sections 9 and 11 | Head of unit | Owners named; triggers accepted | #20, #21 |
| `BLK-QB-PSY-07` | Open-access source for the CTT definitions (`p`, corrected item-total, distractor analysis) was not found | `PSY-R7` | Psychometric reviewer | A reviewed open source, or reviewer sign-off of the definitions | #20 |
| `BLK-QB-PSY-08` | No real cohort, no real data and no practice delivery exist; every metric is calculation-checked on a synthetic matrix only | Section 5 | Platform owner | An admitted slice and, later, a reviewed pilot | #20, #21 |

## 15. Acceptance criteria for issue #20

| Clause | Satisfied how, with what evidence | Status |
|---|---|---|
| Given synthetic data, then expected `p`, corrected item-total, distractors and missing rules are defined | Sections 3 and 4 define the terms, denominators and missing and omit rules; section 5 gives a synthetic matrix with `p`, corrected `r_it`, distractor counts and KR-20 computed by an executed script; oracles `TST-QB-PSY-001`…`007` | Documentation-satisfiable and satisfied as a calculation check; the definitions are not validated (`BLK-QB-PSY-07`) |
| Given a small cohort, then the suppression and uncertainty policy is documented | Sections 6.2 and 7 (suppress or label, interval, complementary suppression, no differencing); values unset | Policy documented (candidate); parameter values `PENDING` (`BLK-QB-PSY-03`) |
| ... and a psychometric review is scheduled without claiming validation results | Section 8 states the review path; scheduling needs a named human reviewer | `PENDING` (`BLK-QB-PSY-01`); no validation result is claimed |
| Given AI items, then draft-only with a human reviewer | Sections 10.1 to 10.4 and `REQ-QB-PSY-001`…`003`, `CTL-QB-AI-06`, `07` | Documentation-satisfiable and satisfied as a candidate; oracles `NOT_RUN` |
| ... and confidential input is not sent to a model without authorisation | `REQ-QB-PSY-004`, `005`, `CTL-QB-AI-01`…`03`; `TST-QB-PSY-015` | Satisfied as a candidate; the approved-model list and its owner are `PENDING` (`BLK-QB-PSY-02`) |
| Given a model not yet calibrated, then CAT is deferred | Section 9 (CAT `DEFERRED`, seven prerequisites, trigger and owner) | Satisfied (disposition recorded) |
| ... and coding or rich interactions need a separate slice and threat review | Section 11 | Satisfied (disposition recorded); owners are roles, not named people (`BLK-QB-PSY-06`) |
| DoD: specification, AI governance and later-phase decisions saved via a traceable PR with version, source and HEAD, trace IDs, evidence, expected versus actual, reviewer and blockers | This document: header, evidence baseline, section 5.3 evidence, IDs and traces, section 14; the PR and independent review are not part of this file | The independent review and merge are `PENDING` (outside this document) |
| DoD: no claim of testing, approval, certification or release without evidence; synthetic data only | Section 16; `NOT_RUN` and `PENDING` stated per row | Satisfied by construction |

## 16. What this document does not claim

- It does not claim that any metric definition, threshold, minimum size, interval method or workflow has been validated, approved by a psychometric reviewer, or accepted by the owner. All are candidates, and the thresholds are unset.
- The worked example is a calculation check on a fictional matrix of ten participants. It is not a validation of any item, test or instrument, not a benchmark, and not evidence that the formulas suit real classes.
- It does not claim that classical statistics from small school cohorts are reliable; it says they are often not and specifies suppression and labelling for that reason.
- It does not select, approve or recommend any AI model, provider or tool, and it does not claim that any provider's terms, retention or transfer practice were read.
- It does not claim compliance with the NIST AI RMF, the OWASP list, the Testing Standards, UU 27/2022 or any other regulation or standard; they supply vocabulary and reasoning only.
- It does not claim that any AI evaluation, usability test, psychometric review, privacy review, Gate 9 or Gate 15 has been run or passed. Every product oracle is `NOT_RUN`.
- It does not claim IRT, DIF, CAT, coding, CAC or rich-interaction readiness; they are `DEFERRED`.
- It does not admit B06/C03 into AWBMS, authorise implementation, or change any upstream document, schema or architecture decision record.
- The first slice is practice only (DEC-009); nothing here makes a summative or high-stakes use of these statistics acceptable.

## Changelog

- v0.2.1 (2026-12-10): consistency sweep 2026-12-10: oracle `TST-QB-PSY-023` (`NOT_RUN`) added so that `REQ-QB-PSY-015` has its own row (`TST-QB-PSY-021` already cites it together with `REQ-QB-PSY-014`); no change of requirements.

- v0.2.0 (2026-12-10): independent review fixes F20-01…F20-18. Item score defined as a correctness indicator; response state and distractor table restricted to single-answer types (multi-select distractor analysis `DEFERRED`); KR-20 and rest-score populations aligned; practice-set snapshot key reconciled with #17; Testing Standards citations corrected; `REQ-QB-PSY-004` tightened to data-class clearance; digest-format and template-storage points added to `OQ-QB-PSY-06`; oracles `TST-QB-PSY-021` and `022` tabulated; long cells shortened; internal tool names removed.
- v0.1.0 (2026-12-10): initial candidate for issue #20 (Changeset QB-06). Introduced `MET-QB-PSY-001`…`015`, `REQ-QB-PSY-001`…`015`, `CTL-QB-AI-01`…`12`, `TST-QB-PSY-001`…`022`, `OQ-QB-PSY-01`…`06`, `BLK-QB-PSY-01`…`08` and sources `PSY-R1`…`R8`. Executed one throwaway calculation check on a synthetic 10 by 5 matrix (section 5.3).
