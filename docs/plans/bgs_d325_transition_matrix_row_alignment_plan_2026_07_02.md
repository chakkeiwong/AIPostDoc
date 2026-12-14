# BGS D325 Transition-Matrix Row Alignment Plan

Date: 2026-07-02

## Phase Objective

Continue the D324 first-step blocker by comparing the generated pydsge
transition coefficients against Dynare's `ghx/ghu` decision-rule rows for the
top mismatching variables. The goal is to distinguish a row/order/mapping
problem from a genuine model-equation difference.

This is a coefficient-level debugging node. It cannot certify exact OBC or
structural QE/CBL effect sizes by itself.

## Entry Conditions

- D323 localized the pydsge-Dynare mismatch to the first transition.
- D324 tested simple level/deviation, timing, linear/nonlinear, and shock-unit
  transforms and found no first-step alignment candidate.
- D324's best tested transform still had observable residual about `1.63` and
  raw-state residual about `209.54`.

## Evidence Contract

Question: Do pydsge and Dynare disagree at the first step because their
linear transition coefficient rows differ for the same named variables, or
because the pydsge full-state order/state-tail object has been mapped
incorrectly into Dynare's decision-rule state object?

Baseline/comparator:

- pydsge `precalc_mat` at `(l,k)=(0,0)` and `mod.vv`, `mod.svv`, shocks;
- Dynare exact-name and lag-aware branches from D319 with `ghx`, `ghu`,
  `state_var`, `order_var`, `inv_order_var`, `endo_names`, `exo_names`;
- D324 top raw and observable residuals.

Primary criterion:

- build row-level coefficient comparisons for top variables (`mu`, `nu_b`,
  `nu_k`, `q`, `rk`, `i`, `di`, `Inv`, `Wage`, `Cons`, `GDP`, `FFR`);
- compare pydsge p/q rows, mapped by variable name, against Dynare rows on
  common state and shock names;
- identify whether coefficient differences are small, row-order-only,
  state-tail mapping-only, or material equation/linearization differences.

Veto diagnostics:

- required pydsge or Dynare matrix artifacts cannot be read;
- matrix dimensions cannot be reconciled with documented pydsge transition
  semantics;
- comparison silently ignores missing high-impact state or shock columns.

Explanatory diagnostics:

- row norms and max absolute coefficient residuals;
- top differing columns per target row;
- missing pydsge/Dynare columns and whether they are lag/generated states;
- first-step value decomposition for target rows.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no paper-error claim;
- no posterior/convergence claim;
- no structural effect-size validation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D325 uses D324 as entry, not the older broad OBC route. |
| proxy promotion | PASS: coefficient closeness can nominate a repair but cannot certify OBC or full-path equivalence. |
| hidden assumption | PASS: pydsge `t_func` semantics are read from installed `pydsge/tools.py`: output is `hstack((pobs, q))`, input is the state tail plus shocks. |
| missing columns | PASS: missing columns are explicit rows; high-impact missing columns veto row-identity claims. |
| unfair comparison | PASS: both exact-name and lag-aware Dynare branches are compared. |
| stop condition | PASS: close with row-level repair candidate or exact remaining coefficient/mapping blocker. |

Audit verdict:

```text
D325_PLAN_AUDIT_PASS_TRANSITION_ROW_ALIGNMENT
```

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d325_transition_matrix_row_alignment_2026_07_02/run/d325_transition_matrix_row_alignment.py
```

