# BGS D338 Same-Object OBC Initial-State And Shock-Unit Audit Plan

Date: 2026-07-02

## Phase Objective

D338 decides whether the next exact-OBC frontier may legitimately run a
same-object pydsge-Dynare approximation-error bound after D336.

D336 accepted only the last standard non-periodic prefix alignment. The full
h185 route remained blocked because Dynare's finite route used
`periodic_solution=true`, differed materially from pydsge, and overlapped a
window where stronger pydsge exactness diagnostics found fallback events. The
next possible route is narrower: prove that the nonzero initial state and
residual shocks used by pydsge have a defensible Dynare counterpart before any
new error-bound run.

This phase is package-local and diagnostic only. It does not run a new full
OccBin path unless the mapping/unit contract passes.

## Entry Conditions

- D330 exported pydsge state order, Dynare endogenous order, lag-aware
  initial-state mapping, and generated package-local Dynare drivers.
- D333-D336 established that standard Dynare/OccBin aligns through h101 and
  then fails at h102; `periodic_solution=true` is diagnostic only.
- D336 verdict:
  `D336_FULL_PATH_EXACT_OBC_ROUTE_BLOCKED_PREFIX_ALIGNMENT_ACCEPTED`.
- D336 next frontier: map the D286 pydsge nonzero initial state into Dynare
  declaration order and audit pydsge residual units against Dynare surprise
  shocks.

## Evidence Contract

Question: Are the D330/D333 lag-aware initial-state and shock-path objects
legitimate enough to authorize the next same-object pydsge-Dynare
approximation-error-bound run?

Baseline/comparator:

- pydsge D286 active-lambda initial state and residual shocks;
- D330 pydsge state order, Dynare endogenous order, and lag-aware mapping;
- generated D330/D333 Dynare drivers and D336 OBC boundary evidence.

Primary pass criteria:

- every non-negligible pydsge initial-state entry is either exact-name mapped,
  source/driver-backed lag or generated-auxiliary mapped, or explicitly
  classified as safe-to-leave-unmapped because it is a pure bookkeeping state
  whose parent current state is already mapped;
- the lag-aware mapping covers at least 99.9 percent of the pydsge initial
  vector L2 norm, excluding only documented bookkeeping lag states;
- generated Dynare initial vector length equals the Dynare endogenous
  declaration count and is injected into `options_.occbin.simul.endo_init`
  before `occbin.solver`;
- pydsge shock names and residual columns match the generated Dynare
  exogenous declaration order exactly;
- the generated Dynare surprise-shock block carries the pydsge residuals
  period-by-period without extra standard-deviation scaling, or any scaling is
  explicitly documented as a remaining blocker.

Veto diagnostics:

- lag-aware mapping leaves material pydsge states unmapped without a
  bookkeeping explanation;
- driver injection happens after `occbin.solver` or is absent;
- pydsge and Dynare shock orders differ;
- source/driver inspection shows residuals are innovations in one system but
  standard-deviation-scaled shocks in the other;
- required D286/D330/D333/D336 artifacts are missing.

Explanatory diagnostics:

- exact-name, lag, generated-auxiliary, Dynare-only, and pydsge-only mapping
  counts;
- total and unmapped initial-state L2/max norms;
- table of all unmapped or special mapped states with reasons;
- pydsge shock order, Dynare shock order, residual moments, and surprise-shock
  block moments;
- source lines for pydsge residual replay and Dynare surprise-shock handling;
- gate decision stating whether a same-object error-bound run is legitimate
  next.

Nonclaims:

- no final BGS replication;
- no exact full-path OBC validation;
- no acceptance of `periodic_solution=true` as final implementation;
- no structural QE/CBL effect-size validation;
- no publication-grade posterior/convergence claim;
- no published-paper error accusation.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D338 uses the corrected D286/D330/D333/D336 lineage, not stale D318 zero-init paths. |
| proxy promotion | PASS: mapping and shock-unit passage only authorizes an error-bound run; it does not certify exact OBC validity. |
| hidden assumption | PASS: lag/auxiliary mappings are inspected as hypotheses with explicit unresolved-state reasons. |
| stale context | PASS: D336's full-path blocker and prefix-only acceptance are entry conditions. |
| unfair comparison | PASS: the audit compares pydsge residual columns to Dynare surprise-shock declarations before any solver-output comparison. |
| artifact irrelevance | PASS: outputs directly decide whether the next same-object error-bound diagnostic is legitimate. |
| missing stop condition | PASS: stop as either `AUTHORIZED_NEXT_ERROR_BOUND_RUN` or an exact mapping/unit blocker. |

Audit verdict:

```text
D338_PLAN_AUDIT_PASS_SAME_OBJECT_MAPPING_UNIT_CONTRACT
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| lag-aware mapping | D330 mapping table and generated drivers | closest known way to inject pydsge nonzero state into Dynare declaration order | could conflate pydsge explicit lags with Dynare generated auxiliaries | special-state classification table | hypothesis under audit |
| 99.9 percent L2 coverage | same-object preflight need | allows only negligible or documented bookkeeping omissions | could hide a large omitted lag state | unmapped L2/max norm and named rows | reviewed diagnostic |
| residuals as Dynare surprise-shock values | D330 shock block generator | D330 writes residual columns directly to `shocks(surprise)` | units may be sigma-normalized in pydsge but raw in Dynare | source and driver moment audit | hypothesis under audit |
| no new full OccBin run | D336 blocker | avoids treating runtime success as proof before the object contract is checked | may delay useful evidence | gate explicitly authorizes next run if passed | reviewed boundary |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d338_same_object_obc_initial_state_and_shock_unit_audit_2026_07_02/run/d338_same_object_obc_initial_state_and_shock_unit_audit.py
```

## Stop Conditions

- Stop if required D286/D330/D333/D336 artifacts are missing.
- Stop if pydsge/Dynare shock order differs.
- Stop if lag-aware mapping leaves material unexplained states.
- Stop if shock-unit semantics remain unresolved.
- If mapping and unit gates pass, write the next authorized phase target:
  same-object pydsge-Dynare approximation-error-bound run.
