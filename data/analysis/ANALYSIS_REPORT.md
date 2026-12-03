# Integrated Analysis Report — Architectural ACAP Evidence Dataset v1.0

**Date:** 2026-12-02  
**Data:** `tables/` (v1.0.0)  
**Scope:** descriptive and measurement analysis; no causal identification.

## 1. Dataset at a glance

| Unit | Records | Core question |
|---|---:|---|
| Canonical evidence records | 360 | What public evidence exists, and at which layer? |
| All-state PRs | 93,613 | What is the denominator for merge/close outcomes? |
| Audited PRs (63 + 37) | 100 | Who contributes, after public-affiliation screening? |
| Lineage validations | 8 | Are descendant counts reproducible? |
| FMTI provider controls | 13 | How transparent are providers? |

The dataset is multi-table because the units are not interchangeable. A PR is not an "independent return"; a lineage descendant is not a contribution; a transparency score is not openness.

## 2. Evidence composition

- **360** canonical records; **323 infrastructure**, **34 model-layer**, **3 unknown**.
- **259** in the target window; **32** outside; **69** unknown.
- **0** strict recursive returns; **15** knowledge edges are `not_established` for return.
- Model-layer 34 = 15 knowledge edges + 18 governance events + 1 legacy registry record.

| Source | Records |
|---|---:|
| Existing 167 merged PR screen | 167 |
| New 63 initially open PRs | 63 |
| Existing 39 registry | 39 |
| New 39 governance events | 39 |
| New 37 unique release links | 37 |
| New 15 knowledge edges | 15 |

![Evidence composition](figures/fig1_evidence_composition.png)

**Interpretation.** The evidence is heavily concentrated at the infrastructure layer. That is an empirical fact about *observable public records*, not proof that model-layer absorption is absent. The 15 Dolci edges document a knowledge-based path; none identifies a contribution-level parametric or modular return.

## 3. All-state PR cohort

Window: PRs created **2025-12-02** to **2026-12-01**; outcome at **2026-12-02**.

| Status (GitHub fields) | PRs |
|---|---:|
| GitHub-merged (`merged_at`) | 46,664 |
| Closed unmerged | 28,188 |
| Open | 18,761 |
| **Total** | **93,613** |

Of these, **56,449** had at least 90 days of follow-up.

The comparison excludes 28 PRs from two archived InstructLab repositories and OpenStack's GitHub mirror, and classifies four Granite 4.1 PRs as provider infrastructure. It therefore covers **93,585** PRs.

| Group | PRs | Eligible 90+ days | Merged within 90 days | Merge rate |
|---|---:|---:|---:|---:|
| Provider + successor | 6,061 | 4,305 | 2,606 | **60.5%** |
| Shared infrastructure | 87,524 | 52,116 | 27,714 | **53.2%** |
| **Total** | **93,585** | **56,421** | **30,320** | **53.7%** |

![Cohort merge rates](figures/fig2_cohort_merge_rates.png)

**Interpretation.** Provider/successor and shared-infrastructure repositories both integrate a majority of submissions within 90 days (60.5% and 53.2%). The overall rate is 53.7%; it is not a provider absorption rate because shared repositories account for 87,524 of 93,585 PRs.

## 3b. Review-event audit

| Source | PRs | Reviewed | Reviews | Approvals | Changes requested | Review before merge | Approval before merge | Median first review (days) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 167 merged PRs | 167 | 130 (77.8%) | 453 | 102 | 12 | 75 | 37 | 0.46 |
| 63 initially open PRs | 63 | 11 (17.5%) | 54 | 3 | 0 | 0 | 0 | 0.01 |

Review metadata are partial. The 167 screen has substantial review activity, but only 37 approvals are timestamped before merge; the 63 initially open PRs have thinner coverage (11/63). The data describe recorded review activity, not a complete review-to-merge process.

## 3c. Cross-source overlap

| Source | Records | In cohort | Outside cohort | Merged by cutoff | Open by cutoff |
|---|---:|---:|---:|---:|---:|
| 167 merged PR screen | 167 | 147 | 20 | 147 | 0 |
| 63 initially open PRs | 63 | 63 | 0 | 2 | 61 |
| 37 unique release links | 37 | 4 | 33 | 4 | 0 |

**Interpretation.** The 167-PR screen is largely (147/167) within the cohort window; the 20 outside records predate it. All 63 initially open PRs are in the cohort; by the cutoff only **2 had merged** and **61 remained open**. The 37 release links mostly sit outside the cohort window and cannot be used as a merge denominator.

## 4. Affiliation audit

| Class | 63 open | 37 release links | Total |
|---|---:|---:|---:|
| Provider-affiliated | 7 | 33 | **40** |
| Other organization | 27 | 3 | **30** |
| Community (incl. unconfirmed) | 27 | 1 | **28** |
| Automated | 2 | 0 | **2** |

![Affiliation audit](figures/fig3_affiliation.png)

**Interpretation.** The user-specified rule was applied: if public account information does not confirm an affiliation, the record is classified as **community**. Therefore 28 is a conservative "no public affiliation evidence" count, not a verified independent-community count. The 63 initially open-PR set is much more mixed than the OLMo release-linked set, which is overwhelmingly provider-affiliated (33/37).

## 4b. Ecosystem coordination

| Metric | Value |
|:---|---:|
| PRs | 93,613 |
| Authors | 14,900 |
| Repositories | 41 |
| Authors in >1 repository | 14.7% |
| PRs by multi-repository authors | 34.4% |
| Authors spanning provider and shared groups | 1.9% |
| PRs by cross-group authors | 6.7% |
| PRs by top 1% of authors | 35.3% |
| Top betweenness | `huggingface/transformers` (0.112), `vllm-project/vllm` (0.096) |
| Provider PRs by shared-active authors | 31.2% |
| Shared PRs by provider-active authors | 4.7% |
| Cross-group authors switching first/last group | 59.3% |

Coordination is concentrated: a small share of authors accounts for a large share of PRs, and few contributors cross the provider/shared boundary. Shared repositories bridge provider ecosystems, but the data do not show broad role transition or a causal reconfiguration.

## 4c. PR-level exploratory tests

The path-based coupling index combines interface change, cross-layer change and module count; code size and changed files are controls. Sample: 830 PRs with 90-day follow-up. Models use repository-group and month fixed effects with repository-clustered standard errors; time-to-merge models are cause-specific Cox models with closure as a competing event.

| Outcome | Specification | Estimate | p |
|:---|:---|---:|---:|
| 90-day merge | H1a coupling index (per SD) | OR 0.95 | 0.737 |
| Time to merge | H1a coupling index (per SD) | HR 0.87 [0.77, 0.98] | 0.022 |
| 90-day merge | H2 test files changed | OR 3.17 | <0.001 |
| 90-day merge | H2 reviewed | OR 8.04 | <0.001 |

H1a is supported only for **time to merge**, and only by the composite index; interface, cross-layer and module components are individually null. H2 is association-only. The 90-day probability result remains null. This is exploratory model-layer evidence, not a test of layer asymmetry.

## 4d. Documentary mechanism traces

`documentary_sources.csv` and `mechanism_evidence_matrix.csv` contain a 16-source pilot corpus for mechanism tracing. These sources are **not** added to the 360-record denominator and are not treated as independent return events.

- **M1 technical grounding:** TIES-Merging (redundant updates/sign conflict), MergeBench (task/scale-dependent merging losses), Sculley et al. (entanglement/technical debt), Amershi et al. (ML engineering differences), Carnegie (models not analyzable like code), Longpre et al. (licence omission >70%, error >50% across 1,800+ datasets).
- **M2 practice evidence:** InstructLab interview and LAB paper document taxonomy/Q&A representation redesign; Olmo 3 documents distributed microanneal plus centralized integration tests (25 math sources, 80 runs, 5 selected).
- **M3 process trace:** ServiceNow PipelineRL → Ai2 Olmo 3: 881→975→1,358→2,949 tokens/s; replicated 7B run 15→6 days. The improvement is bundled with other changes, is not caused by Ai2 openness, and is not later external-model absorption.
- **Governance rationale:** Meta Q1/Q4 2023 and Zuckerberg (2024); Widder et al. (2024) qualify that openness alone does not reduce concentration.
- **Observability:** FMTI 2025 measures transparency, not openness or absorption.

The documentary matrix is a **pilot**, not a representative corpus; company statements are strategic accounts and technical reports may report successes selectively.

## 4e. Case supplement

`case_supplement.csv` contains six post-freeze case events, not included in the 360 canonical records:

- **E040** PipelineRL adoption / Olmo 3 15→6-day RL run (bundled changes).
- **E041** first InstructLab community model Granite-3.0-8b-lab-community (community model, not IBM upstream).
- **E042** InstructLab modularization announcement (SDG Hub/Training Hub).
- **E043** IBM Granite Libraries / Project Granite Switch; vendor-reported IFEval 51→84%.
- **E044** Mistral Large 4 API preview (weights released later, E017).
- **E045** InstructLab governance transition: 17 automated PRs closed within ~14 minutes, restructuring announcement merged, community repository archived.

These events support the case narrative and Figure 3; they do not change the 360-record counts.

## 4f. R6 supplement

`r6_supplement.csv` contains four supplementary traces, not included in the 360 canonical records:

- **R6-01** Arcee AI / MergeKit acquisition and SuperNova-Medius integration (2024; case evidence, bundled gains).
- **R6-02** MOPD multi-teacher distillation (2026-06-29; controlled technical experiment).
- **R6-03** Open-MOPD capability recovery (2026-08-19; controlled technical benchmark).
- **R6-04** NVIDIA NeMo-RL / Nemotron diffusion (2026; method adoption, attribution unresolved).

They support the R6 mechanism at different evidence levels; they do not estimate eta or identify a causal feedback effect.

## 5. Lineage and external validation## 5. Lineage and external validation## 5. Lineage and external validation## 5. Lineage and external validation## 5. Lineage and external validation

- 8/8 seed models can be matched to a phylogeny node.
- Maximum difference: **4.03%** (Qwen2.5-7B: 2,010 vs 2,091).
- Smallest differences: DeepSeek-V2-Lite, Granite-3.0-8B and Jamba-v0.1 are exact.
- This validates the *declared-lineage counts*, not the return records.

Supplementary sources:

- **Software Heritage:** 12 targeted origins; 11 have visits; latest snapshots range 2024-05 to 2026-11.
- **ModelScope:** 8 seed models; metadata only; download counts not comparable to Hugging Face.
- **OpenAlex:** 10 core references confirmed; `Mahdad & Roshani` is online 2024 / print 2025; `West & Bogers` online 2013 / print 2014.
- **OpenWeights:** 334 catalog records; README says **AI-generated**; discovery only, not evidence.
- **FMTI:** 100 indicators × 13 providers; transparency, not openness.

## 6. Implications for the paper

1. **Use the cohort as a denominator, not as an outcome.** Report 60.6% provider/successor and 53.2% shared, and explicitly say the overall 53.7% is shared-dominated.
2. **Keep the model-layer claim narrow.** "Knowledge-based pathway documented; no publicly documented parametric/modular contribution-level return" is supported. "No model-layer absorption" is not.
3. **Do not call 360 records independent returns.** The 154 new records are heterogeneous; 15 knowledge edges are not 15 returns.
4. **Use affiliation conservatively.** 28 community = no public affiliation evidence. Do not describe them as verified independent contributors.
5. **Use the 63-PR result as a contribution-surface finding.** Only 2 of 63 open PRs merged by cutoff; 61 remained open. This is consistent with unresolved integration/validation, not proof of absorption failure.
6. **Add the data-availability statement.** The dataset is designed for separate publication; the paper should point to it rather than reproduce all tables.
7. **State the review-event limitation.** No review→merge probability; the cohort observes state only.

## 7. What not to claim

- No causal effect of openness on absorption.
- No strict recursive return.
- No merge probability from the 167 merged-PR screen (no denominator).
- No review→merge probability from this dataset.
- No "total downloads" by pooling ModelScope and Hugging Face.
- No use of OpenWeights as an authoritative census.
