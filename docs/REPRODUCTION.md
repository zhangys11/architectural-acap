# Reproduction

## Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Model illustration

From the repository root:

```bash
python3 code/model_two_layer.py
```

The script writes `results_two_layer.json` in the working directory. The
parameters are illustrative, not calibrated to firms.

## Data checks

```python
import pandas as pd
r = pd.read_csv('data/tables/evidence_records.csv')
c = pd.read_csv('data/tables/pr_full_status.csv')
assert len(r) == 360
assert len(c) == 93613
assert int(c.cohort_eligible.sum()) == 93585
```

The analysis tables in `data/analysis/` were generated from the frozen data
version. The extended numerical model and the 36-page working draft are not
included in this repository.
