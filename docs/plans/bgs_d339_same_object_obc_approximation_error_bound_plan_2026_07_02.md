# BGS D339 Same-Object OBC Approximation-Error Bound Plan

Date: 2026-07-02

## Phase Objective

D339 uses the D338-accepted same-object initial-state and shock-unit contract to
test whether the remaining full-path Dynare/OccBin route can be promoted as an
accepted approximation, or whether the exact-OBC / accepted-approximation gate
must remain blocked in the committee report.

This is the first post-D338 quantitative error-bound run. It is not a new broad
debugging branch and it does not alter source YAML, data, or model files.

## Entry Conditions

- D336 verdict:
  `D336_FULL_PATH_EXACT_OBC_ROUTE_BLOCKED_PREFIX_ALIGNMENT_ACCEPTED`.
- D338 verdict:
  `D338_SAME_OBJECT_MAPPING_UNIT_CONTRACT_ACCEPTED_NEXT_ERROR_BOUND_AUTHORIZED`.
- D333/D334/D335 supply the last standard h101 prefix and finite
  `periodic_solution=true` h102 and h185 diagnostic paths.

## Evidence Contract

Question: Conditional on D338 accepting the same initial-state and shock-unit
contract, is the h185 `periodic_solution=true` route close enough to pydsge to
serve as an accepted approximation for the committee report?

Baseline/comparator:

- pydsge D286 source-default active-lambda path;
- Dynare standard lag-aware h101 prefix;
- Dynare lag-aware `periodic_solution=true` h102 and h185 paths;
- D336 stronger pydsge exactness diagnostics.

Primary criteria:

- h101 prefix remains accepted if all common variables pass `1e-2`, headline
  variables pass `1e-3`, and no strict-exactness claim is made;
- h102 periodic-true diagnostic may be cited only as boundary-local evidence if
  it passes the same loose/headline thresholds and remains nonbinding;
- h185 accepted approximation requires all of:
  - max common-variable absolute difference <= `1e-2`;
  - max headline absolute difference <= `1e-3`;
  - no new binding spell after the standard solver has already failed;
  - no stronger pydsge exactness material fallback window overlapping the full
    h185 diagnostic;
  - headline error / headline path scale <= 5 percent.

Veto diagnostics:

- h185 max common-variable difference above `1e-2`;
- h185 headline difference above `1e-3`;
- h185 periodic-true binding spell after the h102 standard failure;
- D336 stronger exactness material fallback period exists on the same full-path
  window;
- missing D338 accepted gate.

Explanatory diagnostics:

- variable-level error table for h101, h102, and h185;
- headline error and scale ratios;
- boundary timeline with h101, h102, h185, binding start, and stronger pydsge
  flagged periods;
- final report wording and nonclaim boundary.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation unless all h185 gates pass;
- no promotion of `periodic_solution=true` as final implementation unless all
  h185 gates pass;
- no structural QE/CBL effect-size validation;
- no posterior/convergence claim;
- no published-paper error accusation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D339 requires D338 same-object authorization and uses D286/D333-D336 corrected artifacts. |
| proxy promotion | PASS: finite h185 runtime and h102 agreement cannot pass unless the predeclared full h185 error and boundary gates pass. |
| missing stop condition | PASS: close as accepted approximation, prefix-only boundary, or missing-input/runtime blocker. |
| unfair comparison | PASS: h101/h102 are separated from h185; boundary-local agreement cannot certify full path. |
| hidden assumption | PASS: denominator for the 5 percent ratio is the pydsge path scale on the same variables/horizon, and the report states this is a diagnostic bound, not a paper claim. |
| stale context | PASS: D336 stronger exactness and D338 object contract are explicit gates. |
| artifact irrelevance | PASS: outputs directly determine committee-report OBC wording. |

Audit verdict:

```text
D339_PLAN_AUDIT_PASS_SAME_OBJECT_APPROXIMATION_ERROR_BOUND
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| `1e-2` common-variable threshold | D334-D336 | accepted report-level prefix threshold | too weak for strict exactness | strict exactness nonclaim | reviewed diagnostic |
| `1e-3` headline threshold | D335-D336 | keeps headline report variables tighter than latent bank states | may still be too weak for exact proof | h185 veto and nonclaim | reviewed diagnostic |
| 5 percent headline path-scale ratio | D294 | conservative approximation-bound convention | denominator may be tiny or not economically meaningful | report denominator and variable-specific ratios | reviewed diagnostic |
| h185 periodic-true path | D333/D336 | only finite full Dynare/OccBin witness currently available | may be a different solver object | binding-spell and source-semantics veto | diagnostic target |
| pydsge source-default path | D286/D336 | author/package default route | stronger scan may reveal exactness failure | D336 stronger exactness veto | baseline with caveat |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d339_same_object_obc_approximation_error_bound_2026_07_02/run/d339_same_object_obc_approximation_error_bound.py
```

## Stop Conditions

- Stop if D338 did not authorize the same-object error-bound run.
- Stop if required D286/D333-D336/D338 artifacts are missing.
- Stop after variable error tables, headline ratios, gate classification, phase
  result, gap-ledger update, and senior-PI readout are written.
- Do not claim overall BGS project completion.
