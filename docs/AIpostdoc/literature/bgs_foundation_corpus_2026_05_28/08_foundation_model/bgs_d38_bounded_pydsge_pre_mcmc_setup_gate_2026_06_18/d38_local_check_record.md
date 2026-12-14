# D38 Local Check Record

Date: 2026-06-18

## Command

```text
timeout 900 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d38_bounded_pydsge_pre_mcmc_setup_gate_2026_06_18/run/d38_pydsge_pre_mcmc_setup.py
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `run/d38_pydsge_pre_mcmc_setup.py` | bounded setup executable |
| `run/d38_pre_mcmc_setup_result.json` | main result manifest |
| `run/d38_import_version_report.tsv` | environment/package report |
| `run/d38_compatibility_shim_report.tsv` | in-process compatibility adapter report |
| `run/d38_observation_covariance_diag.tsv` | observation covariance before/after FFR adjustment |

## Checks

| check | verdict |
| --- | --- |
| source YAML/data unchanged | PASS |
| isolated env used | PASS |
| parse and data load | PASS |
| author-script unsupported keyword recorded | PASS |
| fresh compatibility retry | PASS |
| `prep_estim` setup | PASS |
| likelihood smoke | PASS |
| observation covariance and FFR adjustment | PASS |
| tiny prior draw through exposed API | PASS |
| MCMC/posterior/counterfactual avoided | PASS |

