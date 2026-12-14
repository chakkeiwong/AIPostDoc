# D37 Local Check Record

Date: 2026-06-18

## Commands

```text
conda run -n bgs-pydsge-py38 python -m pip install git+https://github.com/gboehl/pydsge.git@bgs_version git+https://github.com/gboehl/grgrlib.git@bgs_version git+https://github.com/gboehl/econsieve.git@bgs_version emcwrap pathos emcee pyaml tqdm cloudpickle numba
conda run -n bgs-pydsge-preflight python .../run/d37_pydsge_preflight.py --tag py310
conda run -n bgs-pydsge-py38 python .../run/d37_pydsge_preflight.py --tag py38
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `run/d37_pydsge_preflight.py` | import/parse/data/load-data preflight script with in-process compatibility adapters |
| `run/py310_pydsge_parse_data_preflight.json` | modern-env parser failure and corrected data-read evidence |
| `run/py38_pydsge_parse_data_preflight.json` | historical-env parser/data/load-data success evidence |
| `run/py310_import_version_report.tsv` | Python 3.10 package/environment report |
| `run/py38_import_version_report.tsv` | Python 3.8 package/environment report |
| `run/py310_compatibility_shim_report.tsv` | Python 3.10 compatibility adapter record |
| `run/py38_compatibility_shim_report.tsv` | Python 3.8 compatibility adapter record |
| `run/py38_observable_contract.tsv` | pydsge observable-to-data-column check |

## Check Verdicts

| check | verdict |
| --- | --- |
| isolated env used, not `tfgpu` | PASS |
| source YAML/data unchanged | PASS |
| package versions recorded | PASS |
| BGS YAML parse under Python 3.8 | PASS |
| BGS YAML parse under Python 3.10 | FAIL with compatibility-sensitive `e_p(True)` error |
| BGS data date span corrected to 1973-2019 | PASS |
| BGS observable columns present | PASS |
| FFR ELB adjustment inspected | PASS |
| `mod.load_data` preflight under Python 3.8 | PASS |
| posterior/MCMC/counterfactual avoided | PASS |

