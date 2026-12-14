# D123 Phase Close Record

Date: 2026-06-27

## Verdict

```text
D123_RUNTIME_PERFORMANCE_REPAIR_NOMINATES_CLEAN_ENV_D122_MECHANISM
```

D123 closes a runtime-performance repair phase. It does not close the overall
BGS project and does not certify posterior validity.

## Decision Table

| decision | status | evidence |
| --- | --- | --- |
| D122 slowdown source | environment/target-evaluation cost | inherited shell had `CONDA_PREFIX=/home/chakwong/miniconda3/envs/tfgpu` while using the BGS Python. |
| target evaluation under inherited env | too slow | D123-A1b measured `15.12`, `15.26`, and `9.88` seconds per target evaluation. |
| target evaluation under clean env | materially faster | clean-env D123-A1b measured `3.21`, `3.42`, and `2.52` seconds per target evaluation. |
| setup time | still nontrivial | setup was `143.89` seconds inherited-env and `111.63` seconds clean-env. |
| HDF/progress as primary culprit | not primary | target-eval cost alone explains D122's ~10-20 second per-step behavior. |
| source/model change | rejected | no source-equation evidence justifies model edits. |
| next long-runtime mechanism | nominated | launch D122 with scrubbed `bgs-pydsge-py38` environment and writable cache variables. |

## Artifacts

| artifact | role |
| --- | --- |
| `run/d123_a1b_incremental_runtime_probe.py` | incremental timing probe that writes rows immediately |
| `run/d123_a1b_incremental_runtime_probe.tsv` | inherited-env and clean-env timing rows |
| `run/d123_a1b_incremental_runtime_probe_result.json` | clean-env final probe result |
| `../bgs_d122.../run/d122_supervised_long_runtime_protocol.py` | patched to launch child runs under a clean environment |

## Interpretation

D123 explains why D122 was not viable interactively. The restricted posterior
problem has not become a model-mathematics issue; it is a runtime environment
issue. The BGS Python was being invoked from a shell whose active conda
environment was `tfgpu`, and the inherited environment made target evaluations
roughly 3-4 times slower. Running with a scrubbed environment is now the
source-backed runtime repair.

Even with the clean env, a `64 x 8192` run remains a serious long job. D122
should be relaunched only through the patched supervised worker and classified
from completed result JSON or HDF iteration-aware partial status.

## Next Frontier

```text
D122_CLEAN_ENV_DEDICATED_RESTRICTED_POSTERIOR_LONG_RUNTIME_RELAUNCH
```

## Nonclaims

```text
No posterior convergence or validity.
No final debugged BGS code.
No final BGS document.
No active lamb_cbl repair.
No full 54-parameter BGS model.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth.
No source YAML/data/model edit.
No overall project completion claim.
```
