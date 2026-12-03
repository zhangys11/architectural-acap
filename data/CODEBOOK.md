# Codebook — Architectural ACAP Evidence Dataset v1.0

## 1. Keys and units

| Table | Primary key | Unit | Notes |
|---|---|---|---|
| `evidence_records.csv` | `record_id` | evidence record | 360 records; not independent events |
| `pr_full_status.csv` | `pr_id` | pull request | `gh:<owner>/<repo>#<number>` |
| `affiliation_audit.csv` | `unit_id` | PR | `aff:<source>:<repo>#<number>` |
| `lineage_validation.csv` | `seed_model` | seed model | 8 models |
| `lineage_family_metrics.csv` | `family` | model family | 8 families |
| `fmti_scores_2025.csv` | `Indicator` | provider-indicator | 100 indicators × 13 providers |
| `fmti_provider_scores.csv` | `fmti_provider` | provider | 13 providers |
| `epoch_lineage_controls.csv` | `seed_model` | seed model | 8 models |
| `swh_origins.csv` | `repo` | repository origin | 12 repositories |
| `modelscope_models.csv` | `model_id` | seed model | 8 models |
| `openalex_references.csv` | `label` | reference | 10 references |
| `openweights_catalog.csv` | `id` | catalog record | 334 records; AI-generated |
| `external_sources.csv` | `resource` | resource | 31 resources |

## 2. `evidence_records.csv`

### Source families

| `source_id` | `source_dataset` | Raw | Kept | Unit |
|---|---|---|---:|---:|---|
| S01 | `existing_39_registry` | 39 | 39 | registry record |
| S02 | `existing_167_pr_screen` | 167 | 167 | merged PR |
| S03 | `new_pr_open_63` | 63 | 63 | open PR |
| S04 | `new_release_linked_43` | 43 | 37 | release-linked PR |
| S05 | `new_case_evidence_39` | 39 | 39 | governance event |
| S06 | `new_knowledge_edges_15` | 15 | 15 | knowledge edge |

### Core categorical fields

**`record_type` / `analysis_unit`**

- `merged_pr` — merged pull request in the 167 screen.
- `contribution_attempt` — open PR at collection.
- `release_linked_pr` — PR linked to an official release.
- `governance_event` — dated or undated governance/archival/release event.
- `knowledge_edge` — source → recipe → model training-data edge.
- `return_record` — registry record of an upstream return.
- `release_record` — release-level record.
- `coverage_record` — null/truncated search record.

**`layer_group`**

- `infrastructure` — code, tooling, evaluation, deployment, documentation.
- `model_layer` — knowledge-based training input, modular interface, or parameter-level pathway.
- `unknown` — insufficient information.

**`adoption_scope_group`**

- `provider_infrastructure` — contribution to provider-maintained infrastructure.
- `contribution_surface` — an open contribution attempt, not a realized return.
- `provider_training` — documented training-data edge.
- `provider_governance` — archival/reorganization/boundary-rule event.
- `provider_model_or_release` — release/production event, not contribution-level return.
- `coverage` — null/truncated search.
- `shared_or_downstream` — shared infrastructure or downstream adoption.
- `provider_module` — modular pathway with unresolved external provenance.
- `unknown` — insufficient information.

**`affiliation_class`**

- `provider_affiliated` — public profile/commit email/author association confirms provider.
- `other_affiliated` — another named organization (company/university).
- `community` — no public affiliation evidence. **This includes records previously coded `unverified`; unconfirmed ≠ verified independent.**
- `automated` — bot or automated sync account.
- `not_screened` — legacy registry record not re-screened.
- `not_applicable` — case/knowledge record without a PR author.

**`evidence_grade`**

- `A` — verified or documented artifact.
- `B` — documented candidate.
- `C` — surface/coverage record.

**`strict_recursive_return`**

- `no` — no strict recursive return established.
- `not_established` — pathway documented but return not established.

**`in_target_window`**

- `yes` — event date in 2025-12-02..2026-12-01.
- `no` — outside the window.
- `unknown` — date missing or not precise.

### Other fields

`canonical_key` is the dedupe key (`gh:owner/repo#number` for PRs/issues; normalized URL for non-PR records; `case:<id>` for governance events). `related_record_id` flags a shared URL across distinct events; it is not a duplicate. `specific_model_absorption_established` is `no` for all 360 records. `independent_event` is `no` for 37 release-linked rows that are metadata on existing records.

## 3. `pr_full_status.csv`

Window: PRs **created** 2025-12-02T00:00:00Z to 2026-12-02T00:00:00Z (right-open). Outcome at 2026-12-02T00:00:00Z.

| Field | Definition |
|---|---|
| `status_at_cutoff` | GitHub field state: `merged`, `closed_unmerged`, `open` |
| `merged` | merged at or before cutoff |
| `eligible_90d` | at least 90 days of follow-up |
| `merged_90d` | merged within 90 days and eligible |
| `closed_unmerged_90d` | closed unmerged within 90 days and eligible |
| `open_90d` | open at cutoff and eligible |
| `censored_90d` | fewer than 90 days of follow-up |
| `repo_group` | `provider_successor`, `shared_infrastructure`, `other` |
| `cohort_eligible` | 1 enters the Table 5 comparison; 0 is excluded (two archived InstructLab repositories and the OpenStack mirror) |
| `time_to_merge_days` | merge date minus creation date |

`author_association` is GitHub's `CONTRIBUTOR` / `MEMBER` / `OWNER` / `COLLABORATOR` / `NONE`. It is not an affiliation measure.

## 3b. `review_events.csv` and `review_summary.csv`

`review_events.csv` records individual public PR reviews for 230 PRs (167 merged + 63 initially open): `pr_key`, `reviewer`, `review_state` (`APPROVED`, `CHANGES_REQUESTED`, `COMMENTED`, `DISMISSED`, `PENDING`), `submitted_at`, `author_association`.

`review_summary.csv` aggregates to the PR level: `reviews`, `reviewers`, `approvals`, `changes_requested`, `comments`, `first_review_at`, `first_review_latency_days`, `reviewed`, `review_before_merge`, `first_approval_at`, `approval_before_merge`.

Coverage is partial: 130/167 merged PRs and 11/63 initially open PRs have at least one recorded review. Only 37/167 merged PRs have an approval timestamp before merge. Do not estimate a review-to-merge probability from these data.

## 4. `affiliation_audit.csv`

`affiliation_class` is the final class. `confidence` is `high`/`medium`/`low`; `evidence` records the public source (author association, profile company, commit email domain). `community` is assigned when no public evidence confirms an affiliation.

## 4b. PR-level features and network tables

`pr_features.csv` / `pr_features_analysis.csv`: 830 PRs with 90-day follow-up. Fields include `changed_files`, `additions`, `deletions`, `module_count`, `test_files_changed`, `docs_changed`, `reviews`, `reviewed`, `approved`, `merged_90d`. Test detection is a path-based proxy, not a validation-quality measure.

`pr_hypothesis_models.csv`: exploratory logistic coefficients for H1 (architectural coupling) and H2 (validation proxies), with repository-group and month fixed effects and repo-clustered standard errors. H1 is not supported; H2 is association-only.

`pr_features_improved.csv`: path-based interface, cross-layer and module features. `pr_hypothesis_models_v2.csv` and `pr_hypothesis_cox.csv` report improved H1a models. The 90-day merge probability remains null; the cause-specific Cox model shows a suggestive coupling–time association (HR 0.87, p=.022 in the 830 discovery sample). Individual components are null.

`network_by_repo.csv` / `network_top_brokers.csv`: repository-level contributor concentration and shared-author projection. Betweenness is descriptive, not a measure of causal influence.

## 4c. Case supplement

`case_supplement.csv`: six post-freeze case events (E040–E045) documenting PipelineRL adoption, the InstructLab community model and modularization, Granite modularity, and the Mistral API preview. These are not included in the 360 canonical records.

## 4c2. R6 supplement

`r6_supplement.csv`: four supplementary R6 traces (Arcee/MergeKit, MOPD, Open-MOPD, NVIDIA NeMo-RL). These are not included in the 360 canonical records.

## 4d. Documentary source cards

`documentary_sources.csv`: 16 selected primary/near-primary sources for mechanism tracing; fields include actor, source type, layer, mechanism, verbatim claim or metric, what it supports, limitation and alternative explanation. `mechanism_evidence_matrix.csv` maps each source to M1/M2/M3/governance, evidence class, direction, support and limitation. These are not counted in the 360-record denominator.

## 5. External tables

- `lineage_validation.csv`: `difference_pct = (phylogeny_n_kid - paper_descendants) / paper_descendants * 100`.
- `lineage_family_metrics.csv`: node/relation counts; `adapter`, `finetune`, `merge`, `quantized` are model-card relation categories.
- `fmti_scores_2025.csv`: 0/1 indicator scores; `Domain`/`Subdomain` from FMTI definitions.
- `swh_origins.csv`: `origin_swhid`, `visit_count`, `latest_visit_date`, `latest_status`, `latest_snapshot`.
- `modelscope_models.csv`: platform-specific downloads/stars; not comparable to Hugging Face.
- `openalex_references.csv`: DOI/title/year/venue/cited_by; citation audit only.
- `openweights_catalog.csv`: AI-generated catalog; discovery only, not evidence.

## 6. Missing values

- Blank cells mean “not recorded”.
- `unknown` means the source does not resolve the value.
- `not_applicable` means the field does not apply to that unit.
- Do not impute `affiliation_class` or `strict_recursive_return`.
