# D40 Local Check Record

Date: 2026-06-18

## Command

```text
timeout 900 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d40_prior_start_and_loglike_failure_mode_diagnostic_2026_06_18/run/d40_prior_loglike_diagnostic.py
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `run/d40_prior_loglike_diagnostic.py` | bounded no-MCMC diagnostic executable |
| `run/d40_prior_loglike_diagnostic_result.json` | summary result |
| `run/d40_prior_start_logprob_table.tsv` | all 216 start rows |
| `run/d40_nonfinite_start_summary.tsv` | nonfinite start row |
| `run/d40_compatibility_shim_report.tsv` | compatibility adapter record |

## Checks

| check | verdict |
| --- | --- |
| no MCMC | PASS |
| source YAML/data unchanged | PASS |
| finite-start fraction measured | PASS |
| nonfinite starts preserved | PASS |
| likelihood exceptions absent | PASS |
| posterior/convergence claims avoided | PASS |

