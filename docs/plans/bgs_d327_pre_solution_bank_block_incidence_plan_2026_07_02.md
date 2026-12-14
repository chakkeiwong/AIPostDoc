# BGS D327 Pre-Solution Bank-Block Incidence Plan

Date: 2026-07-02

## Phase Objective

Determine whether the D325-D326 pydsge-vs-Dynare financial-block coefficient
mismatch is already present before solution, through equation parsing,
lead-lag incidence, or auxiliary timing, or whether the visible bank-block
equations have the same pre-solution dependency structure and the mismatch
therefore belongs to the solution/linearization stage.

This is a package-local diagnostic only. It does not edit source YAML, source
Dynare `.mod`, data, or pydsge package code.

## Entry Conditions

- D324 rejected simple first-step state/shock/timing transforms.
- D325 found material transition-row coefficient differences, dominated by
  `e_lk` propagation through `mu`, `nu_b`, and `nu_k`.
- D326 confirmed the visible pydsge YAML and generated Dynare `.mod` both
  contain `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk`, but the solved transition
  rows still differ materially.

## Evidence Contract

Question: Is the financial-block mismatch caused by a pre-solution
equation/incidence difference between pydsge and Dynare, or by later solution
semantics after equivalent visible equations?

Baseline/comparator:

- pydsge D286 active-lambda model symbolic equations and structural derivative
  matrices `AA`, `BB`, `CC`, `PSI` evaluated at the D286 active-lambda
  parameter point from `d286_active_lambda_mode_fresh_active_lambda_epsd.npz`;
- Dynare D319 exact-name and lag-aware `.mat` objects with `M_.lead_lag_incidence`,
  `M_.mapping`, `M_.equations_tags`, endogenous names, exogenous names, and
  auxiliary-variable records;
- D325-D326 transition coefficient evidence for the same bank variables.

Primary criterion:

- compare bank-equation source anchors and timing/dependency classifications
  for `mu`, `nu_b`, `nu_k`, `nu_n`, `omeg`, `lamb_k`, `rk`, `rb`, `rd`, `q`,
  `kb`, `bb`, `qb`, `n`, and `nn`;
- identify whether `lamb_k` and `e_lk` enter the same source equations with the
  same lag/current/lead roles before solution;
- report whether Dynare auxiliary variables or pydsge generated states create a
  material pre-solution mapping blocker for the bank block.

Veto diagnostics:

- pydsge structural matrices or symbolic equations cannot be read;
- Dynare lead-lag incidence, mapping, tags, or auxiliary records cannot be read;
- the diagnostic fails to include `lamb_k`, `e_lk`, `mu`, `nu_b`, and `nu_k`;
- pydsge and Dynare equation numbering cannot be crosswalked for the bank block.

Explanatory diagnostics:

- pydsge nonzero structural derivative rows for bank equations;
- Dynare lead-lag incidence rows for bank variables;
- Dynare variable-to-equation mapping rows for bank variables;
- source anchor ledger for YAML and generated `.mod` bank equations;
- auxiliary-variable and generated-state ledger.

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
| wrong baseline | PASS: D327 starts from D324-D326, not older broad OBC failures. |
| proxy promotion | PASS: incidence agreement can only move the blocker to solution semantics; it cannot certify pydsge-Dynare equivalence. |
| hidden assumption | PASS: pydsge `AA/BB/CC/PSI` are explicitly identified from installed `pydsge/gensys.py` as forward/current/backward/shock structural derivatives, and the runner must call `mod.set_par` with the D286 active-lambda vector before reading them. |
| stale context | PASS: D326 was run on 2026-07-02 and names this exact next node. |
| unfair comparison | PASS: exact-name and lag-aware Dynare branches are both inspected; source anchors are checked against both YAML and generated `.mod`. |
| artifact irrelevance | PASS: outputs are incidence, mapping, structural derivative, auxiliary, and source-anchor tables that directly answer pre-solution versus solution-stage. |
| stop condition | PASS: close with `D327_PRE_SOLUTION_BANK_BLOCK_MISMATCH`, `D327_LEAD_LAG_MAPPING_BLOCKER`, or `D327_SOLUTION_STAGE_MISMATCH_AFTER_MATCHED_PRE_SOLUTION`. |

Audit verdict:

```text
D327_PLAN_AUDIT_PASS_PRE_SOLUTION_BANK_BLOCK
```

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d327_pre_solution_bank_block_incidence_2026_07_02/run/d327_pre_solution_bank_block_incidence.py
```
