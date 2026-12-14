# D39 Local Check Record

Date: 2026-06-18

## Commands

```text
timeout 900 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d39_tiny_pydsge_mcmc_entry_smoke_2026_06_18/run/d39_tiny_mcmc_entry_smoke.py
```

The command was run first with too few walkers and then after two recorded
fixable repairs:

- `nwalks=108`, because DIME/red-blue moves require at least twice the 54
  parameter dimensions;
- `debug=False`, because pydsge's `debug=True` sampler path does not attach the
  HDF backend.

## Artifacts

| artifact | purpose |
| --- | --- |
| `run/d39_tiny_mcmc_entry_smoke.py` | bounded one-step smoke executable |
| `run/d39_tiny_mcmc_entry_result.json` | result manifest |
| `run/d39_compatibility_shim_report.tsv` | compatibility adapter report |
| `run/output/d39_tiny_sampler.h5` | package-local one-step HDF backend |

## Checks

| check | verdict |
| --- | --- |
| one-step only | PASS |
| package-local backend | PASS |
| source YAML/data unchanged | PASS |
| DIME move constructed | PASS |
| prior starts generated | PASS |
| MCMC call returned | PASS |
| backend read | PASS |
| posterior/convergence/counterfactual avoided | PASS |
| all log probabilities finite | FAIL/DIAGNOSTIC: 107 of 108 finite |

