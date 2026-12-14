# BGS D333 True Prefix Boundary And Regime Diagnostic Plan

Date: 2026-07-02

## Phase Objective

D333 refines the D332 same-surface Dynare/OccBin blocker. D332 established that
both zero-init and lag-aware branches pass true shock prefixes through horizon
96 and fail at horizon 128 with `PERIODIC_SOLUTION_NO_CONVERGENCE`. D333 must
find the exact first failing true prefix between 96 and 128, inspect the local
shock/event environment, and test Dynare's documented `periodic_solution=true`
option only as a diagnostic witness.

This phase is package-local and diagnostic only. It does not edit source
YAML/data/model files and does not promote any periodic-solution-tolerant path
as the final BGS solution.

## Entry Conditions

- D330 patched the D286 pydsge active-lambda primitive parameter surface into
  the Dynare adapter.
- D331 proved zero material pre-solver primitive or derived-bank-constant
  mismatches, then was corrected because its prefix ladder did not truncate
  `M_.surprise_shocks`.
- D332 repaired the shock-prefix ladder and corrected the h=1 one-period
  `.mat` inspection bug.
- Current D332 boundary: both zero-init and lag-aware pass horizons 1, 2, 4, 8,
  16, 32, 64, and 96; both fail at horizons 128 and 185.

## Evidence Contract

Question: What is the exact first true shock-prefix horizon at which the
same-surface Dynare/OccBin active-lambda run enters a periodic-regime failure,
and does a diagnostic periodic-solution-tolerant run provide a finite path that
can be inspected without being promoted?

Baseline/comparator:

- D332 corrected true-prefix ladder;
- D330 same-surface generated Dynare drivers;
- Dynare OccBin source behavior: `periodic_solution=false` stops on periodic
  binding-indicator cycles; `periodic_solution=true` selects a periodic member
  with smallest error as a diagnostic option.

Primary criteria:

- truncate actual `M_.surprise_shocks` rows to horizons between 96 and 128;
- audit retained shock rows and retained periods per generated driver;
- run zero-init and lag-aware branches for horizons 97 through 128 or a
  documented bounded subset that exactly identifies the first failing horizon;
- classify the first failing horizon by runtime log and last printed period;
- for last passing and first failing/tolerated horizons, record shock summaries
  around the event window and path summaries for `rn`, `r`, and `x_bar`;
- separately run `periodic_solution=true` at the first failing horizon and 185
  as diagnostic-only witnesses.

Veto diagnostics:

- any generated driver retains shocks beyond its requested horizon;
- any first-fail claim is made without runtime logs and shock-retention audit;
- periodic-solution-tolerant output is promoted as final correctness;
- event diagnostics use a stale parameter surface or stale D319/D331 driver.

Explanatory diagnostics:

- refined prefix ladder TSV;
- boundary summary TSV;
- last printed period TSV;
- event-window shock TSV;
- path summary TSV for passing/tolerated outputs;
- periodic diagnostic TSV;
- phase result, node card, and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no published-paper error accusation;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no claim that Dynare and pydsge have matching OBC semantics.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D333 inherits D332 corrected true-prefix truncation and D330 same-surface drivers. |
| proxy promotion | PASS: prefix failure localization and periodic-tolerant runs are diagnostic only. |
| hidden assumption | PASS: every generated driver receives a retained-row audit and branch/horizon output directory. |
| stale context | PASS: D332 h=1 inspection bug is corrected before D333. |
| unfair comparison | PASS: zero-init and lag-aware branches are reported separately. |
| artifact irrelevance | PASS: exact first failing prefix and event window directly answer the current OccBin blocker. |
| missing stop condition | PASS: close as exact boundary localized, no boundary if all pass, or audit/runtime blocker with next node. |

Audit verdict:

```text
D333_PLAN_AUDIT_PASS_TRUE_PREFIX_BOUNDARY_REGIME_DIAGNOSTIC
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| horizons 97:128 | D332 boundary | exact first-fail search in a 32-period interval is cheap and decisive | if failure depends on check-ahead settings, first fail may shift | check-ahead sensitivity row | reviewed diagnostic |
| `periodic_solution=true` diagnostic | Dynare OccBin source | tells whether the periodic cycle has a finite tolerated path | can mask a real OBC inconsistency | explicit nonpromotion/nonclaim | explanatory only |
| event window +/-5 around failure/last printed period | D332 logs | localizes shocks around solver failure | may miss long memory from earlier shocks | also record largest shocks in 1:horizon | diagnostic |
| `rn < x_bar` binding count | generated `occbin_difference.m` | Dynare ZLB constraint is exactly on `rn` vs `x_bar` | path unavailable for hard-fail runs | inspect passing and periodic-tolerant outputs only | source-backed |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d333_true_prefix_boundary_regime_diagnostic_2026_07_02/run/d333_true_prefix_boundary_regime_diagnostic.py
```

## Stop Conditions

- Stop if D330/D332 inputs are missing.
- Stop if shock truncation audit fails.
- Stop after exact boundary and diagnostic evidence are recorded.
- Do not claim final project completion; close with next source-backed action.
