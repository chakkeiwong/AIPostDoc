# D36 Executable Surface Inventory

Date: 2026-06-18

## Local Replication Assets

| asset | path | status |
| --- | --- | --- |
| BGS YAML | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml` | present |
| estimation script witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py` | present, contains placeholder paths |
| replication README | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_qe_bgs_readme.md` | present |
| estimation data | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/BGS_est_data.csv` | present |
| fixture pydsge script | `examples/replication_triage_fixture/code/estimation_current_pydsge.py` | present but points to author local paths |
| fixture minimal YAML | `examples/replication_triage_fixture/code/bgs_like.yaml` | present but only a small fixture |

## Environment Findings

| package | active Python import status |
| --- | --- |
| `pydsge` | missing |
| `grgrlib` | missing |
| `econsieve` | missing |
| `emcwrap` | missing |
| `yaml` | present |
| `pandas` | present |
| `numpy` | present |

The active conda environment is `tfgpu`. No existing local `pydsge` install was
found in the checked conda/project paths.

## YAML/Data Findings

Generic PyYAML does not parse the BGS YAML because pydsge uses model-file syntax
inside YAML fields. This is not a model failure; it is a parser mismatch.

The BGS estimation data file is readable with `pandas` using semicolon
separation:

| field | value |
| --- | --- |
| rows | `187` |
| columns | `17` |
| first date | `1-apr-73` |
| last date | `01-Oct-2019` |
| missing values | `0` |

## Interpretation

The next executable bottleneck is not local Dynare/OccBin sign behavior. It is
pydsge parser/environment/data binding and eventually posterior/counterfactual
replication. The first block must be an isolated pydsge preflight, not long
MCMC.

