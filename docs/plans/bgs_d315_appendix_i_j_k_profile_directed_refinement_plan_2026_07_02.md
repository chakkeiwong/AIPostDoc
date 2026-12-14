# BGS D315 Appendix I/J/K Profile-Directed Refinement Plan

Date: 2026-07-02

## Objective

Respond to D314's corrected classification that all four Appendix I/J/K warm
starts remain candidate-repair insufficient. D315 will make one bounded,
auditable refinement pass along the D314 top one-dimensional climb directions,
then rerun the deterministic cloud screen. The goal is to determine whether a
profile-directed warm-start repair can materially reduce the pre-sampler
stationarity warning, or whether the Appendix I/J/K route remains blocked
pending a more formal bounded mode-construction protocol.

Endpoint:

```text
D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_PASS
D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_PARTIAL
D315_APPENDIX_I_J_K_PROFILE_DIRECTED_REFINEMENT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the D314 top profile-climb evidence produce better Appendix I/J/K warm starts without crossing into unbounded optimization or sampler work? |
| baseline/comparator | D313 repaired candidate vectors, D313 post-repair cloud table, and D314 profile direction table/classifier summary. |
| primary criterion | For each seed, setup succeeds, D313 center is finite, the D314-directed bounded refinement increases or preserves the posterior kernel, and the post-refinement deterministic cloud has finite rate at least 95 percent and improvement rate below 20 percent. |
| diagnostics that can veto | Missing D313/D314 artifacts, source YAML/data/model edits, parameter-name mismatch, nonfinite center/refined candidate, evaluation cap violation, unbounded optimizer/MCMC/sampler launch, or describing a refined candidate as a certified mode/posterior object. |
| explanatory diagnostics | Accepted moves, lprob gain, profile-direction gains used, post-refinement cloud finite/improving rate, best remaining cloud gain, top moved parameters, and whether D314's candidate-repair insufficiency is reduced or persists. |
| not concluded | No certified posterior mode, no Hessian/covariance matrix, no MCMC, no sampler convergence, no Appendix table/figure/counterfactual replication, no exact OBC validation, no final full-BGS truth claim, and no paper-error claim. |
| artifact | D315 package with refinement script, refined candidate JSON/NPZ files, repair trace, post-refinement cloud table, seed summary, route matrix, result JSON, phase result, node card, senior-PI readout, and manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Use D313 repaired candidates as centers | D314 classified those centers as repair-insufficient | This is the live pre-sampler blocker | If centers are far away, one pass may still not reach a local mode | Preserve post-refinement warning and nonclaim | live warm-start baseline |
| Use D314 top full-profile directions | D314 directly identifies outer-grid climbing directions | Avoids blind optimizer branching | May miss joint or curved mode paths | Record accepted moves and remaining cloud warning | bounded repair heuristic |
| Try step multipliers 2.0, 1.0, 0.5 in the D314 improving direction | D314 best gains were at multiplier 2.0 for every top direction | Allows a larger but still bounded local move and backs off if needed | Can overshoot or compound coordinate interactions | Accept only finite lprob-improving moves | conservative bounded heuristic |
| Three sweeps and top 12 profile rows per seed | Need more repair than D313 but still bounded | Targets strongest unresolved directions without unbounded optimization | May remain insufficient | Record exact blocker and next frontier | fixed runtime default |
| Reuse D313/D314 cloud scale for post-refinement screen | Same diagnostic family | Maintains comparability to D312-D314 | Scale may become stale after movement | Preserve scale-source rows and cloud warning | diagnostic default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D314 explicitly says D313 warm starts remain candidate-repair insufficient. |
| proxy promotion | PASS: D315 can only nominate or block a later bounded mode/sampler frontier; it cannot certify posterior mode or replication. |
| missing stop conditions | PASS: fixed top-direction count, fixed multiplier ladder, fixed sweeps, hard evaluation cap, no optimizer, no MCMC. |
| hidden assumptions | PASS: direction source, multiplier ladder, sweep count, acceptance rule, and cloud screen are recorded. |
| artifact relevance | PASS: the run directly tests the next action implied by D314 and preserves whether candidate-repair insufficiency remains. |

Audit verdict:

```text
D315_PLAN_AUDIT_PASS_BOUNDED_PROFILE_DIRECTED_REFINEMENT
```

## Execution Steps

1. Verify D313 and D314 artifacts exist and D314 classifies all four seeds.
2. Load D309 setup/evaluation helpers, D313 repaired vectors, and D314
   profile-direction rows.
3. For each seed, run bounded profile-directed repair sweeps using only D314
   top climbing directions.
4. Save refined candidate vector and trace.
5. Rerun deterministic post-refinement cloud using the D313 scale layer.
6. Classify pass/partial/blocker and write result artifacts.
7. Patch D293/report only if D315 materially changes the Appendix I--L route.

## Allowed

- Package-local D315 scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- Random posterior sampling, MCMC, pydsge `pmdm`, `cmaes`, unbounded optimizer,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, sampler convergence,
  appendix table, appendix figure, structural effect-size validation, final
  full-BGS replication, or paper error.
