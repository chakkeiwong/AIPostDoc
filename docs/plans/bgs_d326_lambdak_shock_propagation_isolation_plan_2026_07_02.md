# BGS D326 Lambda-K Shock Propagation Isolation Plan

Date: 2026-07-02

## Phase Objective

Isolate the dominant D325 coefficient mismatch: the propagation of the
`e_lk` shock through `lamb_k`, `mu`, `nu_b`, and `nu_k`. D326 tests whether the
gap is caused by a timing/scaling convention for the `lamb_k` process, an
auxiliary-column mapping problem, or a material difference in the linearized
financial block.

This is a package-local diagnostic only. It does not edit source YAML, `.mod`,
data, or pydsge source code.

## Entry Conditions

- D324 found no first-step alignment under simple state/shock/timing transforms.
- D325 found material coefficient-row differences; the largest common-column
  difference is `e_lk` in the `mu`, `nu_b`, and `nu_k` rows.
- The local YAML and Dynare `.mod` both visibly contain
  `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk`.

## Evidence Contract

Question: Is the first-step mismatch dominated by the `lamb_k` shock process
being treated differently in pydsge and Dynare, and if so which precise
coefficient path is responsible?

Baseline/comparator:

- D325 row-coefficient alignment tables;
- pydsge `(l,k)=(0,0)` transition matrices for rows `lamb_k`, `mu`, `nu_b`,
  `nu_k`, `q`, `rk`;
- Dynare D319 exact-name and lag-aware `ghx/ghu` rows for the same variables;
- source lines in YAML and generated `.mod` for the bank and `lamb_k` equations.

Primary criterion:

- write a propagation table with direct coefficients from `e_lk` and `lamb_k`
  into `lamb_k`, `mu`, `nu_b`, `nu_k`, `q`, and `rk`;
- compute whether Dynare's large `e_lk` coefficient can be explained by
  multiplying a `lamb_k`-column coefficient by the `10` in the `lamb_k` law of
  motion;
- classify each row as direct-match, timing/scaling-explained, generated-state
  mapping-blocked, or material financial-block difference.

Veto diagnostics:

- pydsge/Dynare coefficient rows cannot be read;
- required source equation anchors are missing;
- classification ignores a nonzero `lamb_k` or `e_lk` coefficient.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no paper-error claim;
- no source-code edit;
- no structural effect-size validation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D326 starts from D325 coefficient tables and source-equation anchors. |
| proxy promotion | PASS: resolving `e_lk` propagation would only nominate the next same-object alignment check. |
| hidden assumption | PASS: the `10*e_lk` hypothesis is tested quantitatively rather than assumed. |
| stale context | PASS: D324/D325 were run in the active pydsge environment on 2026-07-02. |
| artifact irrelevance | PASS: output is a row-level propagation table plus source anchor ledger. |
| stop condition | PASS: close with a precise propagation classification and next node. |

Audit verdict:

```text
D326_PLAN_AUDIT_PASS_LAMBDAK_PROPAGATION
```

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d326_lambdak_shock_propagation_isolation_2026_07_02/run/d326_lambdak_shock_propagation_isolation.py
```

