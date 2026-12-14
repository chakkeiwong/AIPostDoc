# D41 Local Check Record

Date: 2026-06-18

## Command

```text
timeout 900 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d41_finite_start_filtered_short_mcmc_pilot_2026_06_18/run/d41_finite_start_short_mcmc.py
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `run/d41_finite_start_short_mcmc.py` | bounded 3-step pilot executable |
| `run/d41_short_mcmc_result.json` | result manifest |
| `run/d41_rejected_start_table.tsv` | finite-start rejected draw |
| `run/d41_compatibility_shim_report.tsv` | compatibility adapter record |
| `run/output/d41_short_sampler.h5` | 3-step package-local backend |

## Checks

| check | verdict |
| --- | --- |
| finite-start filtering | PASS |
| rejected starts preserved | PASS |
| exactly 3 MCMC steps | PASS |
| package-local backend | PASS |
| backend read | PASS |
| all backend log probabilities finite | PASS |
| posterior/convergence claims avoided | PASS |

