# BGS D335 Prefix Strict Residual Localizer Plan

Date: 2026-07-02

## Phase Objective

D335 localizes the small residual that remains after D334. D334 established
that the D286 pydsge path and the D333 same-surface lag-aware Dynare/OccBin
path agree on all 75 common variables within `1e-2` on the last standard
non-periodic prefix h101, but fail strict `1e-6` exactness with maximum
absolute difference about `9.24e-4`. D335 must determine whether this residual
is a small numerical propagation/tolerance discrepancy or a structured model
semantic mismatch that requires another repair before the report can claim
numerical alignment.

This phase is package-local and diagnostic only.

## Entry Conditions

- D333: lag-aware standard Dynare branch passes h101 and first fails h102.
- D334: lag-aware h101 has 75 common variables, all loose `1e-2` matches, 30
  strict `1e-6` matches, maximum residual `0.0009238124602788389`.
- D334 zero-init mismatch is classified as initial-condition contrast only.
- D334 full-path `periodic_solution=true` comparison is diagnostic only and is
  not promoted.

## Evidence Contract

Question: Is the D334 h101 strict residual small, localized, and consistent
with numerical propagation/tolerance, or does it reveal a structured semantic
misalignment?

Baseline/comparator:

- D334 lag-aware h101 pydsge-vs-Dynare comparison;
- D333 lag-aware h101 `.mat`;
- D286 pydsge active-lambda simulation.

Primary criteria:

- compute per-variable residual time series on the primary lag-aware h101
  branch;
- record the top variable/time residuals and the first period where each
  variable exceeds `1e-6`, `1e-5`, and `1e-4`;
- classify variables into economic families: financial/bank, household/real,
  nominal/policy, QE/CBL, and auxiliary/free variables;
- test whether residuals are monotone drift, terminal-only, or sparse spikes;
- pass an accepted numerical-alignment-for-report gate only if:
  - all common variables pass `1e-2`;
  - headline macro/policy variables pass `1e-3`;
  - max residual remains below `1e-3`;
  - no variable exceeds `1e-4` before period 20;
  - the largest residuals are concentrated in derived financial/bank state
    variables and not observables or core policy equations.

Veto diagnostics:

- residual > `1e-2` on the primary h101 branch;
- headline macro/policy residual > `1e-3`;
- early residual > `1e-4` before period 20;
- top residuals point to shock scaling or initial-condition mismatch;
- missing pydsge or D333 artifacts.

Explanatory diagnostics:

- residual time-series summary TSV;
- top residual events TSV;
- threshold crossing TSV;
- family summary TSV;
- gate classification TSV;
- phase result and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation;
- no published-paper error accusation;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no strict exactness claim unless the strict gate passes.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D334/D333/D286 same-surface artifacts, not stale D319. |
| proxy promotion | PASS: numerical-alignment-for-report is separate from strict exactness and final replication. |
| hidden assumption | PASS: thresholds are stated before execution and include veto conditions. |
| stale context | PASS: starts from corrected D334 approximate-consistency verdict. |
| unfair comparison | PASS: only primary lag-aware h101 is used for this gate. |
| artifact irrelevance | PASS: top residuals and threshold crossings directly explain the remaining strict residual. |
| missing stop condition | PASS: close as numerical alignment accepted-for-report, semantic mismatch, or missing input. |

Audit verdict:

```text
D335_PLAN_AUDIT_PASS_PREFIX_STRICT_RESIDUAL_LOCALIZER
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| h101 primary path | D333/D334 | last standard non-periodic lag-aware branch | does not cover full h185 | explicit nonclaim | reviewed baseline |
| `1e-3` max residual report gate | D334 max about `9.24e-4` | allows small numerical residual while rejecting material mismatch | too lenient for strict exactness | strict exactness remains nonclaim | reviewed diagnostic |
| no early >`1e-4` before period 20 | drift check | distinguishes tiny accumulated propagation from immediate semantic mismatch | late spikes could still matter | top residual event table | reviewed veto |
| family concentration check | D334 top residuals appeared in bank/financial states | if core observables/policy dominate, not acceptable | family TSV and headline veto | hypothesis |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d335_prefix_strict_residual_localizer_2026_07_02/run/d335_prefix_strict_residual_localizer.py
```

## Stop Conditions

- Stop if required D286/D333/D334 artifacts are missing.
- Stop after residual localization and gate classification are written.
- Do not claim final project completion.
