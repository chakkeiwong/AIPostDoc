# BGS D313 Appendix I/J/K Bounded Stationarity-Repair Plan

Date: 2026-07-02

## Objective

Use the D312 deterministic proposal-cloud warning table to run a bounded,
auditable stationarity-repair pass for Appendix I, strict Appendix J, and
Appendix K candidates. The goal is to move the D310 warm-start vectors along
the named D312 improving directions until the deterministic proposal-cloud
warning is reduced, or to preserve an exact blocker if it is not reduced.

Endpoint:

```text
D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_PASS
D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_PARTIAL
D313_APPENDIX_I_J_K_STATIONARITY_REPAIR_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can bounded, D312-evidence-directed local candidate repair reduce the local proposal-cloud improvement rate enough that I/J/K candidates become better posed for a later sampler-smoke or posterior frontier? |
| baseline/comparator | D312 proposal-cloud summary and D310 candidate vector for each Appendix I/J/K seed. |
| primary criterion | For each seed, setup succeeds, the D310 candidate base is finite, the bounded repair respects the declared evaluation cap, the repaired candidate is finite and has no lower lprob than D310, and the post-repair deterministic cloud has finite rate at least 95 percent and improvement rate below 20 percent. |
| diagnostics that can veto | Missing D310/D312 artifacts, source YAML/data/model edits, unbounded optimizer/MCMC, evaluation cap not enforced, nonfinite repaired candidate, or describing a repaired candidate as a certified mode/posterior object. |
| explanatory diagnostics | Lprob gain, accepted repair count, evaluation count, pre/post improvement rates, pre/post best cloud gains, top repaired parameters, and repaired candidate JSON/NPZ. |
| not concluded | No certified posterior mode, no Hessian/covariance matrix, no sampler, no convergence, no Appendix I/J/K table/figure/counterfactual replication, no OBC validation, no final full-BGS claim, and no paper-error claim. |
| artifact | D313 package with bounded repair script, repaired candidate artifacts, repair trace, post-repair cloud table, summary, route matrix, result JSON, phase result, node card, senior-PI readout, and manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Use only D312 improving directions | D312 named local proposal improvements | Avoids blind optimizer branching and keeps each move evidence-backed | May miss joint directions or untested stationarity problems | Record remaining post-repair cloud warnings | bounded repair heuristic |
| Three repair sweeps, top 20 improving cloud rows per sweep | Need useful movement without unbounded optimization | Enough to act on major warnings while preserving cap | May underfit stationarity; may still leave warnings | Compare pre/post improvement fraction and best gain | fixed runtime default |
| Accept only finite lprob-improving moves | Posterior-kernel warm-start repair | Prevents degrading candidates | Can get stuck on ridges or require joint moves | Preserve trace and classify partial/blocker | conservative rule |
| Reuse D312 scale construction for post-repair cloud | Same diagnostic comparator | Makes pre/post warning comparable | Scale may be too conservative after movement | Record scale sources and cloud table | reviewed diagnostic default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D312 warning is the reason for D313; D310 candidate remains the center comparator. |
| proxy promotion | PASS: a reduced stationarity warning can nominate a later sampler-smoke plan only; it cannot certify posterior mode or replication. |
| missing stop conditions | PASS: fixed sweep count, fixed candidate directions per sweep, hard evaluation cap, no MCMC, no unbounded optimizer. |
| hidden assumptions | PASS: direction source, sweep count, cap, and acceptance rule are recorded. |
| artifact relevance | PASS: D312 explicitly blocks sampler launch until stationarity improves or is recorded as a blocker. |

Audit verdict:

```text
D313_PLAN_AUDIT_PASS_BOUNDED_STATIONARITY_REPAIR
```

## Execution Steps

1. Verify D310 and D312 artifacts exist and D312 is partial with stationarity
   warnings.
2. Load D309 setup/evaluation helpers, D310 candidate vectors, and D312 cloud
   rows.
3. For each seed, run bounded repair sweeps using only D312 finite improving
   directions and D312 proposal scales.
4. Save the repaired candidate vector and full repair trace.
5. Recompute deterministic proposal-cloud diagnostics around the repaired
   candidate.
6. Classify pass/partial/blocker and write result artifacts.
7. Patch D293/report only if D313 materially changes the Appendix I--L route.

## Allowed

- Package-local D313 scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- Random posterior sampling, MCMC, pydsge `pmdm`, `cmaes`, unbounded optimizer,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, sampler convergence,
  appendix table, appendix figure, structural effect-size validation, final
  full-BGS replication, or paper error.
