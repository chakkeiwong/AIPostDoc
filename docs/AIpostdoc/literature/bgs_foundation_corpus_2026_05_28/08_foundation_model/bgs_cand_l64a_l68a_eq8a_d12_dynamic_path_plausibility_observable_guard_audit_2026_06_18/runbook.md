# D12 Runbook

Date: 2026-06-18

Plan:
`docs/plans/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_plan_2026_06_18.md`

## Objective

Audit representative dynamic paths after the D9-D11 OccBin/ZLB adapter checks passed.

## Representative Runs

| label | shock | horizon | role |
| --- | ---: | ---: | --- |
| `m140` | -1.40 | 32 | nonbinding edge |
| `m145` | -1.45 | 32 | first binding threshold |
| `m150` | -1.50 | 32 | binding near threshold |
| `m175` | -1.75 | 32 | stronger binding |

Each run uses the D9 two-period shock block and horizon/check-ahead 32.

## Outputs

```text
run/path_summary.tsv
run/path_values.tsv
```

## Non-Claims

D12 is a dynamic-path plausibility and guard audit only. It does not certify policy IRFs, QE
transmission, pydsge behavior, branch truth, BGS correctness, or final model status.

