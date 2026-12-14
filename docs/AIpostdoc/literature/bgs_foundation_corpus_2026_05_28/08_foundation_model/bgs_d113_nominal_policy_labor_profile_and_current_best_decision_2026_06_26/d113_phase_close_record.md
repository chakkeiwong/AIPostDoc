# BGS D113 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D113_NO_SINGLE_SCALAR_REPAIR_CURRENT_BEST_REPORT_GATE
```

D113 continued after D112 and tested the remaining D110 nominal-policy,
price-markup, and labor-preference residual block with deterministic
one-dimensional pydsge log-kernel profiles. The profiled dimensions were
`rho_r`, `rho_p`, `rho`, `phi_pi`, and `sig_l`.

## Evidence

| item | value |
| --- | --- |
| baseline log probability | `-1073.940336411267` |
| baseline likelihood | `-1034.7107655477923` |
| baseline prior | `-39.22957086347467` |
| active dimensions | `45` |
| projected mode complete | `true` |
| D110 max smoke R-hat | `1.3999056134183565` |
| D112 verdict | `D112_MEAN_L_ACTIVE_VALUE_SOURCE_REQUIRED_NO_FREEZE` |

Best deterministic profile deltas:

| parameter | best profile point | best delta vs mode |
| --- | --- | --- |
| `rho_r` | mode `0.3511749767915141` | `0.0` |
| `rho_p` | mode `0.9671083866643949` | `0.0` |
| `rho` | mode `0.7379396622168786` | `0.0` |
| `phi_pi` | mode `1.4770320679022462` | `0.0` |
| `sig_l` | mode `0.6619429604586082` | `0.0` |

Every tested source/prior/local scalar anchor worsened or failed to improve the
deterministic log kernel relative to the projected mode. The remaining residual
block is therefore not explained by a cheap one-parameter source/prior anchor
move.

## Interpretation

D113 does not show that the current model is final. It shows a narrower and
useful negative result: after D112 rejects a blind `mean_l=0` freeze, the
remaining top nominal-policy/labor scalars do not have an obvious
source-backed one-dimensional repair. The next useful step is not another blind
sampler rung or scalar freeze. It is a current-best code/doc consolidation with
an explicit blocker table and next-node map.

## Environment Note

The command used the explicit Python executable:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
```

The inherited `CONDA_PREFIX` environment variable still pointed at `tfgpu`.
For this run, `sys.prefix` and `python_executable` are the authoritative
environment evidence.

## Non-Claims

```text
no sampler runtime in D113
no source YAML/data/model edit
no posterior convergence
no posterior validity
no final BGS truth
no final code/doc gate pass
no shock extraction or counterfactual readiness
```

## Next Frontier

```text
D114_CURRENT_BEST_CODE_DOC_CONSOLIDATION_WITH_BLOCKER_TABLE
```

D114 should assemble a senior-PI-readable current-best report containing:
current package-local code/data/mode/HDF artifact paths, the accepted
source/code deltas through D113, remaining blockers, exact nonclaims, and the
next source-backed nodes if further debugging is authorized.
