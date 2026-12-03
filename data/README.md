# Architectural ACAP Evidence Dataset v1.0

**Dataset ID:** `technovation-architectural-acap-evidence-v1.0`  
**Version:** 1.0.0  
**Date:** 2026-12-02  
**Author:** Yinsheng Zhang  
**Companion manuscript:** *Opening the Core, Governing the Layers: Absorptive Capacity and the Reconfiguration of Foundation-Model Innovation Ecosystems* (working paper, 2026-12-03)

## What this is

A reproducible, multi-table evidence package for a study of **architectural absorptive capacity** in foundation-model ecosystems. It combines:

- 360 canonical evidence records from six source families;
- a 93,613-PR all-state cohort across 41 repositories;
- a public-account affiliation audit of 63 initially open and 37 unique release-linked PRs;
- lineage validation against an independent open-model phylogeny;
- provider-level transparency (FMTI), training-data provenance and supplementary archival/citation metadata.

The tables have **different units** and are deliberately not pooled into one flat file. `evidence_records.csv` is a curated record set; `pr_full_status.csv` is a PR-level denominator; `lineage_validation.csv` is a model-level validation table.

## Quick start

```python
import pandas as pd
r = pd.read_csv('tables/evidence_records.csv')
c = pd.read_csv('tables/pr_full_status.csv')
a = pd.read_csv('tables/affiliation_audit.csv')
print(r.shape, c.shape, a.shape)
```

Key columns:

- `evidence_records.record_type`: registry record, merged PR, open PR, release link, governance event, knowledge edge.
- `evidence_records.layer_group`: `infrastructure`, `model_layer`, `unknown`.
- `evidence_records.affiliation_class`: provider, other organization, community (including unconfirmed), automated, not screened, not applicable.
- `pr_full_status.status_at_cutoff`: GitHub field state (`merged`, `closed_unmerged`, `open`).
- `pr_full_status.merged_90d`: merged within 90 days and observed at least 90 days.

## Tables

| Table | Rows | Unit | What it is |
|---|---:|---|---|
| `tables/evidence_records.csv` | 360 | record | canonical evidence records; 45 harmonized fields |
| `tables/pr_full_status.csv` | 93,613 | PR | all-state PR cohort, 41 repositories |
| `tables/affiliation_audit.csv` | 100 | PR | 63 initially open + 37 unique release-linked PRs |
| `tables/review_events.csv` | 507 | review | public review events for 230 PRs |
| `tables/review_summary.csv` | 230 | PR | review coverage, approvals, latency |
| `tables/pr_features.csv` | 830 | PR | stratified PR sample with code/test/review features |
| `tables/pr_hypothesis_models.csv` | 36 | model term | exploratory H1/H2 coefficients |
| `tables/pr_features_improved.csv` | 830 | PR | path-based coupling features |
| `tables/pr_hypothesis_models_v2.csv` | 68 | model term | improved H1a logit estimates |
| `tables/pr_hypothesis_cox.csv` | 15 | model term | cause-specific Cox estimates for time to merge |
| `tables/documentary_sources.csv` | 16 | source | documentary mechanism-tracing cards |
| `tables/case_supplement.csv` | 6 | case event | post-freeze case evidence; not in 360 |
| `tables/r6_supplement.csv` | 4 | evidence | R6 mechanism evidence; not in 360 |
| `tables/mechanism_evidence_matrix.csv` | 16 | source-mechanism pair | unified M1/M2/M3/governance coding |
| `tables/network_by_repo.csv` | 41 | repository | contributor concentration and cross-repo participation |
| `tables/network_top_brokers.csv` | 41 | repository | shared-author betweenness and edges |
| `tables/lineage_validation.csv` | 8 | seed model | manuscript vs phylogeny descendant count |
| `tables/lineage_family_metrics.csv` | 8 | family | family-level nodes/relations |
| `tables/fmti_scores_2025.csv` | 100 | indicator | FMTI Dec-2025 indicator matrix (13 providers) |
| `tables/fmti_provider_scores.csv` | 13 | provider | FMTI domain means |
| `tables/epoch_lineage_controls.csv` | 8 | seed model | Epoch AI controls |
| `tables/swh_origins.csv` | 12 | origin | Software Heritage metadata |
| `tables/modelscope_models.csv` | 8 | seed model | ModelScope metadata |
| `tables/openalex_references.csv` | 10 | reference | OpenAlex citation metadata |
| `tables/openweights_catalog.csv` | 334 | catalog record | OpenWeights 2026 Atlas (AI-generated; discovery only) |
| `tables/external_sources.csv` | 31 | resource | verified download inventory |
| `tables/dedupe_log.csv` | 7 | action | record-level dedupe actions |
| `tables/source_summary.csv` | 6 | source family | raw vs kept counts |

`manifest.csv` gives rows, columns, unit, primary key, license and description. `schemas.json` is machine-readable.

## Key descriptive numbers

- **360** canonical records: 323 infrastructure, 34 model-layer, 3 unknown; 259 in the target window, 32 outside, 69 unknown.
- **0** strict recursive returns; 15 knowledge edges are documented training-data pathways, not independent returns.
- **93,613** PRs in the all-state file: 46,664 GitHub-merged, 28,188 closed unmerged, 18,761 open at cutoff.
- **93,585** PRs enter the comparison after excluding 28 PRs from two archived InstructLab repositories and the OpenStack mirror; four Granite 4.1 PRs are provider infrastructure.
- 90-day merge rate: **60.5%** provider/successor, **53.2%** shared infrastructure; **53.7%** overall.
- Affiliation audit: **40 provider / 30 other organization / 28 community / 2 automated**.
- Eight seed models match the independent phylogeny within **4.03%**.

## Analysis

`analysis/ANALYSIS_REPORT.md` is the integrated memo. `analysis/*.csv` are the tables behind it; `analysis/figures/` contains three publication-ready figures.

## Reproduction

The package was built from the parent evidence directory:

```bash
python normalize_dataset.py
python analyze_dataset.py
python build_dataset_docs.py
```

The parent package also contains `collect_full_status_prs.py`, `audit_affiliations.py`, `review_downloads.py`, and `external_data/DOWNLOAD_REVIEW.md`.

## License and citation

Compilation and original coding: **CC BY 4.0**. Source tables retain their upstream licenses; see `manifest.csv` and `tables/external_sources.csv`. The OpenWeights catalog is AI-generated and is included for discovery only; it is **not** used as evidence in the manuscript.

If you use the package, cite the dataset and the companion manuscript. See `CITATION.cff`.

## Important limitations

- The PR cohort is a **repository-frame cohort**, not a random sample of GitHub or of all foundation-model ecosystems.
- Shared infrastructure repositories dominate the comparison (87,524 of 93,585 PRs); the overall 53.7% rate is **not** a provider absorption rate.
- Review-event data are **partial**: 130/167 merged PRs and 11/63 initially open PRs have at least one recorded review. Do not estimate “review → merge” probabilities.
- The 360 records are heterogeneous and do not represent 360 independent return events.
- The phylogeny is a **declared-lineage** snapshot, not a weight-similarity measurement.
- FMTI measures **transparency**, not openness or absorptive capacity.
