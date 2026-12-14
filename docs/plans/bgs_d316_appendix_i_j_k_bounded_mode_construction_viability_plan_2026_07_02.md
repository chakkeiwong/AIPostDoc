# BGS D316 Appendix I/J/K Bounded Mode-Construction Viability Plan

Date: 2026-07-02

## Objective

Run a bounded deterministic mode-construction viability ladder for the Appendix
I/J/K same-object route. D315 showed that one profile-directed refinement
improves all four warm starts but still leaves the post-refinement
stationarity cloud warning. D316 asks the discriminating question: can a
formal bounded mode-building ladder clear the local cloud screen enough to
nominate a later sampler-smoke plan, or should Appendix I/J/K be closed as a
pre-sampler blocker for this committee report?

Endpoint:

```text
D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PASS
D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_PARTIAL
D316_APPENDIX_I_J_K_MODE_CONSTRUCTION_VIABILITY_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the D315 refined Appendix I/J/K warm starts be converted into locally stationary deterministic mode candidates under a bounded, auditable protocol? |
| baseline/comparator | D315 refined candidate vectors and D315 post-refinement cloud table, compared to D313-D315 stationarity warning history. |
| primary criterion | For each seed, setup succeeds, the D315 refined center is finite, the bounded ladder respects evaluation caps, the final candidate is finite and no worse than D315, and the final deterministic cloud has finite rate at least 95 percent, improvement rate below 20 percent, and best remaining cloud gain below 1 log posterior-kernel unit. |
| diagnostics that can veto | Missing D315 artifacts, source YAML/data/model edits, parameter-name mismatch, nonfinite final candidate, evaluation cap violation, unbounded optimizer/MCMC/sampler launch, or describing a ladder candidate as a certified posterior mode/table/figure. |
| explanatory diagnostics | Round-by-round lprob gain, accepted moves, post-round cloud improvement rate, best remaining cloud gain, active directions, stalled directions, final candidate JSON/NPZ, and exact next frontier. |
| not concluded | No certified posterior mode, no Hessian/covariance matrix, no MCMC, no sampler convergence, no Appendix table/figure/counterfactual replication, no exact OBC validation, no final full-BGS truth claim, and no paper-error claim. |
| artifact | D316 package with ladder script, candidate JSON/NPZ files, round trace, final cloud table, seed summary, route matrix, result JSON, phase result, node card, senior-PI readout, and manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Start from D315 refined candidates | D315 is the current best finite profile-directed warm-start layer | Directly addresses the live pre-sampler blocker | If D315 is far from a local mode, ladder may still not clear cloud | Preserve final warning and lprob path | live warm-start baseline |
| Recompute the cloud after each round | D315 showed stale one-pass repairs did not clear stationarity | Allows the ladder to follow the current local objective geometry while remaining bounded | Can still chase coordinate slopes without reaching a true mode | Record post-round improvement rate and best gain | bounded mode-building heuristic |
| Use top 16 finite improving cloud directions per round | Post-refinement cloud identifies current active slopes | More systematic than one fixed profile pass, still bounded | May miss non-coordinate curvature or require joint moves | Record remaining top directions and nonclaim | bounded diagnostic default |
| Step ladder 1.0, 0.5, 0.25, 0.125 times cloud scale | Conservative mode-building backtracking | Avoids overshooting and keeps moves within existing scale contract | May be too slow or too local | Stop on fixed round/eval cap and record blocker | fixed runtime default |
| Six rounds and 500 evaluations per seed | Enough to test whether the same warning can be cleared without an unbounded optimizer | Larger than D315 but still bounded | May remain partial despite real mode path | Record as bounded viability, not final impossibility proof | bounded budget |
| Best remaining cloud gain below 1.0 required for pass | D315 residual best gains were 15--31 log units | Prevents calling a center stationary when large local gains remain | Strict threshold may keep borderline candidates partial | Report exact best gain and next action | reviewed pass criterion |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D315 explicitly leaves all I/J/K seeds as partial warnings and provides refined finite vectors. |
| proxy promotion | PASS: D316 can nominate a later sampler-smoke plan only; it cannot certify a posterior mode or replication. |
| missing stop conditions | PASS: fixed rounds, fixed top-direction count, fixed step ladder, hard evaluation cap, no optimizer, no MCMC. |
| hidden assumptions | PASS: step ladder, round count, improvement threshold, and pass/fail criteria are explicit. |
| artifact relevance | PASS: D316 directly tests whether Appendix I/J/K can advance past the pre-sampler stationarity blocker. |
| stale context | PASS: required inputs are D315 artifacts and the D309 compatibility path from the current worktree. |

Audit verdict:

```text
D316_PLAN_AUDIT_PASS_BOUNDED_MODE_CONSTRUCTION_VIABILITY
```

## Execution Steps

1. Verify D315 result, refined candidate JSON files, and post-refinement cloud
   table exist.
2. Load D309 setup/evaluation helpers and D315 refined vectors.
3. For each seed, run bounded mode-construction rounds:
   - compute deterministic cloud around the current center;
   - select top finite improving directions;
   - try a backtracking step ladder for each direction;
   - accept only finite lprob-improving moves;
   - stop early if the pass cloud criteria are met.
4. Save final candidate vector and full round trace.
5. Classify pass/partial/blocker and write result artifacts.
6. Patch D293/report only if D316 materially changes the Appendix I--L route.

## Allowed

- Package-local D316 scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- Random posterior sampling, MCMC, pydsge `pmdm`, `cmaes`, unbounded optimizer,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, sampler convergence,
  appendix table, appendix figure, structural effect-size validation, final
  full-BGS replication, or paper error.
