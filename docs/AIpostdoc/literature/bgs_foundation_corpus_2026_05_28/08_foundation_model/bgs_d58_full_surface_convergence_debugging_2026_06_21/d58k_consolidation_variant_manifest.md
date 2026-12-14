# D58-K Consolidation Variant Manifest

Date: 2026-06-21

## Purpose

D58-K tests whether the two independently passing reduced financial repairs
are compatible on one W48 surface and whether that consolidated surface unlocks
active restoration of either financial missing dimension.

## Variants

| variant | source | assignment changes | active restoration | rationale |
| --- | --- | --- | --- | --- |
| `d58k_w48_lcbl_low_pac050_m4cov` | `d58i_w48_pac_fixed050_m4cov` | {'lamb_cbl': {'value': 0.10000000471505609, 'note': 'D58-K consolidation: lamb_cbl low fixed value from D58 finite/PD ablation'}} | [] | Combines the two independently passing reduced financial repairs: fixed pac=0.50 and fixed low lamb_cbl. |
| `d58k_w49_lcbl_active_pac050_m4cov` | `d58k_w48_lcbl_low_pac050_m4cov` | {} | ['lamb_cbl'] | Retests active lamb_cbl on the consolidated fixed-pac surface to see whether the reduced repairs unlock this missing dimension. |
| `d58k_w49_lcbl_low_pac_active_m4cov` | `d58k_w48_lcbl_low_pac050_m4cov` | {} | ['pac'] | Retests active pac on the consolidated low-lamb_cbl surface to see whether the reduced repairs unlock this missing dimension. |

## Non-Claims

These are package-local diagnostics only. They do not certify posterior
validity, convergence, final BGS truth, pydsge-Dynare equivalence, shock
extraction, or counterfactual readiness.
