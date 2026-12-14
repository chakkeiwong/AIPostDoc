# BGS D331 Same-Surface Prefix And Pre-Solver Audit Plan

Date: 2026-07-02

## Phase Objective

Continue from D330 without repeating the same failed full-path OccBin run.
D330 proved that all 66 D286 pydsge active-lambda primitive parameters can be
patched into the Dynare adapter and that the Dynare preprocessor accepts the
same-parameter `.mod`, but the bounded 185-period OccBin simulation terminates
with a periodic-solution nonconvergence. D331 must separate two hypotheses:

1. the same-parameter Dynare linear/decision-rule object already differs from
   pydsge before OccBin regime iteration; or
2. the active-parameter linear object is constructible, but the D286 full shock
   path creates an OccBin regime-path convergence problem.

This phase remains package-local and diagnostic only.

## Entry Conditions

- D330 primitive assignment patch covered all 66 pydsge primitive parameters.
- D330 Dynare preprocessor passed.
- D330 zero, exact-name, and lag-aware full 185-period OccBin runs all failed
  with `Occbin: Simulation terminated with periodic solution (no convergence)`.

## Evidence Contract

Question: On the D286 active-lambda parameter surface, can we obtain a
same-surface Dynare pre-solver/short-prefix witness that allows parameter and
decision-rule comparison, and can we localize the OccBin nonconvergence to a
path-length/regime issue?

Baseline/comparator:

- D330 generated same-parameter `.mod` and generated driver;
- D286 pydsge active-lambda object after `mod.set_par`;
- D330 exact-name/lag-aware initial-state mappings.

Primary criteria:

- create a D331 pre-solver Dynare driver that saves `M_`, `oo_`, `options_`
  after `steady` and before `occbin.solver`;
- audit generated Dynare primitive and derived parameters against pydsge;
- if pre-solver parameters match, compare available first-order decision-rule
  rows or record precisely why Dynare has no usable `ghx/ghu` at that point;
- run a bounded prefix ladder, at least periods 1, 2, 4, 8, 16, 32, 64, 96,
  128, and 185 for zero-init and one nonzero mapping branch, stopping only
  after all configured prefixes are classified or a true tool blocker appears;
- preserve the earliest failing prefix, last passing prefix, error class, and
  whether nonzero initialization affects the boundary.

Veto diagnostics:

- D330 same-parameter `.mod` or D286 pydsge object is unavailable;
- pre-solver save cannot be inserted before `occbin.solver`;
- generated pre-solver Dynare `M_.params` mismatches pydsge active primitives
  or selected derived bank constants;
- prefix ladder artifacts cannot be attributed to exact horizon and branch.

Explanatory diagnostics:

- pre-solver parameter comparison tables;
- pre-solver decision-rule availability table;
- prefix ladder run summary;
- first pass/fail boundary;
- phase result and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no published-paper error accusation;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no proof that pydsge and Dynare implement identical OBC algorithms.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D331 inherits D330's same-parameter generated `.mod` and does not compare against stale D319 artifacts. |
| proxy promotion | PASS: prefix convergence and pre-solver parameter match are diagnostic only; they do not certify final replication. |
| hidden assumption | PASS: D331 explicitly checks whether `ghx/ghu` are usable before the OccBin solver instead of assuming they exist. |
| stale context | PASS: D331 follows the concrete D330 error message, not older D325/D329 classifications. |
| unfair comparison | PASS: parameter matching must pass before row comparison. |
| artifact irrelevance | PASS: the prefix ladder directly answers whether the full-path failure is path-length/regime related. |
| stop condition | PASS: close as same-surface pre-solver mismatch, no pre-solver decision-rule witness, prefix-localized OccBin blocker, or prefix convergence reopened. |

Audit verdict:

```text
D331_PLAN_AUDIT_PASS_PREFIX_PRE_SOLVER_LOCALIZATION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D330 generated `.mod` | D330 | carries all D286 pydsge primitive overwrites | may still fail derived recomputation | D331 parameter audit | baseline |
| pre-solver save before OccBin | D330 runtime failure location | preserves object before periodic failure | `oo_.dr` may be incomplete | decision-rule availability table | hypothesis |
| prefix horizons | OccBin localization practice | smallest bounded ladder to locate path-length boundary | prefix success may not extrapolate | nonclaims and full-path blocker retained | diagnostic baseline |
| branches zero plus lag-aware | D319/D330 | zero tests regime path only; lag-aware tests selected nonzero init hypothesis | exact-name branch may differ | branch-specific summaries | hypothesis |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d331_same_surface_prefix_and_pre_solver_audit_2026_07_02/run/d331_same_surface_prefix_and_pre_solver_audit.py
```

## Stop Conditions

- Stop if the pre-solver driver cannot be constructed or saved.
- Stop if same-surface parameter audit fails.
- If pre-solver decision-rule rows are unavailable, record this and use prefix
  runtime localization as the main diagnostic.
- Close with exact next action, not final project completion.
