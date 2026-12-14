# BGS D328 Solution State-Partition Semantics Plan

Date: 2026-07-02

## Phase Objective

Continue after D327 by comparing the pydsge solution state partition against
Dynare's decision-rule state vector. D328 asks whether the D325-D326 financial
coefficient mismatch can be explained by pydsge's `gen_sys` conversion to
one-sided `p/q` state space, shock augmentation, and generated lag states, as
opposed to a remaining source-equation mismatch.

This is a package-local diagnostic only. It does not edit source YAML, source
Dynare `.mod`, data, or pydsge package code.

## Entry Conditions

- D327 found no surface-level pydsge/Dynare bank-block incidence mismatch for
  the dominant `lamb_k`/`e_lk` path.
- D320 already showed some pydsge generated lag states require a deeper
  state-space matching harness.
- D325-D326 still show material solved transition coefficient differences for
  `mu`, `nu_b`, and `nu_k`.

## Evidence Contract

Question: Does pydsge's solution-stage state partition differ from Dynare's
decision-rule state construction in a way that can explain the financial-block
coefficient gap?

Baseline/comparator:

- pydsge D286 active-lambda model with structural matrices `AA`, `BB`, `CC`,
  `PSI`, generated `cvv`, `svv`, `precalc_mat`, `sys`, and `hx`, after
  calling `mod.set_par` with the D286 active-lambda parameter vector from
  `d286_active_lambda_mode_fresh_active_lambda_epsd.npz`;
- Dynare D319 exact-name and lag-aware branches with `state_var`, `order_var`,
  `ghx`, `ghu`, lead-lag incidence, and auxiliary-variable records;
- D325 top coefficient differences.

Primary criterion:

- reconstruct pydsge's `gen_sys` partition masks (`inq`, `inp`) from evaluated
  structural matrices and compare them to the final `svv`/`cvv`;
- compare pydsge transition-input columns (`svv` plus shocks) with Dynare
  `state_var` plus shocks for the exact-name and lag-aware branches;
- classify missing or extra state columns as benign generated-memory, Dynare
  auxiliary equivalent, or material solution-state mismatch;
- report the overlap and non-overlap for the financial-block columns that drove
  D325 (`lamb_k`, `e_lk`, `eps_p`, `e_p_VAR`, `eps_qe_k_GDP`,
  `AUX_ENDO_LAG_54_1`, `Pi_lag`).

Veto diagnostics:

- pydsge structural matrices, `precalc_mat`, or partition names cannot be read;
- Dynare branch state vectors cannot be read;
- D325 top coefficient table cannot be read;
- reconstruction of pydsge partition masks disagrees with `mod.cvv`/`mod.svv`
  without an explicit failure classification.

Explanatory diagnostics:

- pydsge partition reconstruction table;
- Dynare state-vector table;
- pydsge-vs-Dynare transition-input coverage table;
- D325 top-driver coverage table;
- solution object summary for `sys`, `hx`, and `precalc_mat` shapes.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no paper-error claim;
- no source-code edit;
- no structural QE/CBL effect-size validation;
- no posterior/convergence claim.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D328 starts from D327's matched pre-solution result and D325's solved-row gap. |
| proxy promotion | PASS: state-partition alignment can only nominate or reject a solution-stage repair path; it cannot certify final equivalence. |
| hidden assumption | PASS: the pydsge partition reconstruction follows installed `pydsge/gensys.py`, applies the D286 active-lambda parameter vector first, and is checked against the live `mod.cvv`/`mod.svv`. |
| stale context | PASS: D327 was run on 2026-07-02 and names solution-stage semantics as the next action. |
| unfair comparison | PASS: exact-name and lag-aware Dynare branches are both compared to the same pydsge object. |
| artifact irrelevance | PASS: outputs directly target the transition-input columns that drive D325's coefficient mismatch. |
| stop condition | PASS: close with state-partition blocker, generated-state-equivalence blocker, or next solution-matrix comparison node. |

Audit verdict:

```text
D328_PLAN_AUDIT_PASS_SOLUTION_STATE_PARTITION
```

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d328_solution_state_partition_semantics_2026_07_02/run/d328_solution_state_partition_semantics.py
```
