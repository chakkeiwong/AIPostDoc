# D275 D139A Evidence Hygiene Reconciliation Record

Date: 2026-07-01

## Verdict

```text
D275_D139A_MACHINE_EVIDENCE_RECONCILED_PASS
```

The live D139A machine-readable result has been reconciled.  A fresh rerun
under the intended pydsge environment regenerated the same pass row reported by
the D139A phase result and the surviving TSV tables.

## What Went Wrong

The D139A result JSON had been overwritten by a later run under:

```text
/home/chakwong/miniconda3/envs/tfgpu/bin/python3
```

That environment did not contain `pydsge`, so the JSON reported:

```text
ModuleNotFoundError: No module named 'pydsge'
```

This was an environment/reproducibility hygiene failure, not evidence against
the D139A same-surface model bridge.

The overwritten wrong-environment JSON was preserved at:

```text
run/wrong_env_overwrite_d139a_result_2026_06_29.json
```

## Fresh Rerun

Command:

```text
MPLCONFIGDIR=/tmp/d139a-mpl NUMBA_CACHE_DIR=/tmp/d139a-numba XDG_CACHE_HOME=/tmp/d139a-cache /home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate.py
```

Fresh result:

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
```

Fresh result hash:

```text
6cd208dda7321cf6c2d9e1b59d02b3695bc1a6db6b0ad39559cdd57d9a7db3a1  d139a_same_surface_replication_gate_result.json
```

## Reconciled Pass Row

The reconciled pass row is `d139a_m`, the B16 raw/mode same-surface bridge:

| quantity | value |
| --- | ---: |
| pydsge raw `lprob` | -992.0206707582074 |
| pydsge likelihood | -952.7910998947327 |
| pydsge prior | -39.22957086347467 |
| Dynare objective | -993.8438 |
| Dynare prior | -40.9992138930474 |
| Dynare implied likelihood | -952.8445861069526 |
| likelihood residual | 0.05348621221992289 |
| prior-normalization residual | 1.7696430295727268 |
| classification | `D139A_SAME_SURFACE_OBJECTIVE_ACCOUNTING_NEAR_D76_BRIDGE_SCALE` |

This agrees with the historical D139A prose and TSV evidence.

## Remaining Limits

This reconciliation does not make D139A a final BGS replication.  It only
repairs the evidence trail for the restricted same-surface pydsge-Dynare bridge.

The stronger `d139a_b` backend-best transformed point remains nonpassing in
Dynare:

```text
D139A_OBJECTIVE_ACCOUNTING_BLOCKED_NONFINITE_COMPONENT
```

The following final-scientific blockers remain outside D275:

- exact OBC validation or an accepted approximation standard for the official
  policy masks;
- final full-BGS candidate-surface selection;
- matched pydsge/Dynare code for the selected final surface, if that surface is
  not the restricted `d139a_m` bridge surface;
- Appendix I--L same-object robustness replication, which is route-blocked
  pending variant/posterior artifacts;
- full-draw or coordinate-level identity for bounded figure diagnostics, if the
  final verdict requires it.

## Decision

D139A may again be cited as supporting evidence for a restricted same-surface
pydsge-Dynare bridge.  It must not be cited as proof of full-BGS truth,
published-result replication, active-liquidity correctness, OBC validation, or
Appendix I--L replication.
