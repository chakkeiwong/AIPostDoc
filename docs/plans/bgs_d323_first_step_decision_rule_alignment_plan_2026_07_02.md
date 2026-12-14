# BGS D323 First-Step Decision-Rule Alignment Plan

Date: 2026-07-02

## Phase Objective

Determine whether the remaining pydsge-Dynare mismatch appears already in the
first transition step, and whether the D319 Dynare path is internally consistent
with its own linear decision rule and injected initial/shock vector.

This is a first-step alignment diagnostic, not a final replication claim.

## Entry Conditions

- D321 accepted alias coverage but found material raw path mismatch.
- D322 used pydsge `o_func` and still found material observable mismatch.
- D319 Dynare `.mat` files contain `oo_.dr`, `oo_.occbin.simul.linear`, and
  branch-specific `options_.occbin.simul.endo_init` evidence.

## Evidence Contract

Question: Does the pydsge-Dynare mismatch arise immediately at the first step
under the same nominal state/shock inputs, and is Dynare's first row internally
consistent with `occbin.get_pq` semantics?

Baseline/comparator:

- D286 pydsge `init[0]` and `resid[0,0]`;
- D319 nonzero exact-name and lag-aware Dynare branches;
- Dynare first linear/piecewise row in the `.mat` files.

Primary pass criterion:

- reconstruct Dynare first linear row from `dr.ghx`, `dr.ghu`,
  `dr.order_var`, `dr.state_var`, and `dr.inv_order_var`;
- compare reconstruction to saved Dynare first linear row;
- compare saved Dynare first row to pydsge first transition on common raw
  variables and observables;
- classify the mismatch as Dynare internal reconstruction issue, pydsge-Dynare
  first-step object mismatch, or later-horizon accumulation issue.

Veto diagnostics:

- required `.mat` or D286 NPZ cannot be read;
- pydsge first step fails or is nonfinite;
- Dynare reconstruction cannot be computed.

Nonclaims:

- no final BGS replication;
- no paper-error claim;
- no structural QE/CBL effect-size validation;
- no posterior/convergence claim.

## Skeptical Plan Audit

Wrong-baseline risk: first-step agreement would not prove full-horizon OccBin
equivalence. Repair: D323 classifies only the first transition.

Proxy-metric risk: Dynare internal reconstruction pass does not imply pydsge
match. Repair: separate internal Dynare consistency from cross-engine matching.

Hidden assumption: scipy-loaded Dynare arrays use one-based indices from MATLAB.
Repair: subtract one from index vectors before reconstructing and record the
formula.

Audit verdict: passed. This is the smallest direct test after D322.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d323_first_step_decision_rule_alignment_2026_07_02/run/d323_first_step_decision_rule_alignment.py
```
