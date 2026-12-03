# Architectural ACAP: evidence and code for foundation-model ecosystems

**Repository:** https://github.com/zhangys11/architectural-acap  
**Version:** v1.0.0

This repository contains the data and code accompanying:

> **Opening the Core, Governing the Layers: Absorptive Capacity and the Reconfiguration of Foundation-Model Innovation Ecosystems**

The package studies **architectural absorptive capacity**: how the representation, interdependence and interfaces of technological artifacts shape a provider's capacity to evaluate, integrate and develop external innovations. It contains a curated archival evidence set, a PR cohort, documentary source cards, case supplements, an R6 mechanism supplement, and the numerical model used in the paper.

## What is here

```text
data/
  tables/            canonical evidence, PR cohort, lineage, review and supplement tables
  analysis/          derived tables, analysis memo and figures
  manifest.csv       table-level manifest
  checksums.sha256   SHA-256 checksums
  CODEBOOK.md        variable definitions and coding rules
  DATASET_CARD.md    scope, limitations and provenance
code/
  model_two_layer.py two-layer illustrative model and numerical example
docs/
  REPRODUCTION.md    environment, commands and data checks
results/
  results_two_layer.json  numerical output used in the paper
CITATION.cff
LICENSE-DATA
LICENSE-CODE
```

## Headline structure

- **360 canonical evidence records** from six source families.
- **93,613 PRs** in the all-state cohort across **41 repositories**; **93,585** enter the comparison after excluding 28 PRs from archived InstructLab repositories and OpenStack's GitHub mirror.
- **830 PRs** in the exploratory integration models.
- **16 documentary source cards** plus separate **case** and **R6** supplements. Supplements are not added to the 360-record denominator.
- Tables have different units. Do not sum evidence records as independent return events or use descendant counts as an absorption rate.

## Quick start

```python
import pandas as pd
r = pd.read_csv('data/tables/evidence_records.csv')
c = pd.read_csv('data/tables/pr_full_status.csv')
print(r.shape, c.shape)
```

Run the model illustration:

```bash
python3 code/model_two_layer.py
```

See `docs/REPRODUCTION.md` for the environment and commands; `data/README.md` is the detailed table guide.

## Data and code availability

The dataset is versioned as `Technovation_Architectural_ACAP_Dataset_v1.0` (2026-12-02). Source metadata remain subject to their upstream terms; the compilation and original coding are released under CC BY 4.0. Code is released under the MIT license. See `LICENSE-DATA` and `LICENSE-CODE`.

## Citation

Use `CITATION.cff`. For the manuscript, cite the paper and the dataset version. A DOI will be added after archival deposition.

## Scope notes

- Public GitHub/Hugging Face records are observational. They document public traces, not private attempts or the full population of absorption events.
- The two-layer model is illustrative and not calibrated to firms.
- The 36-page extended working draft is not part of this repository.
