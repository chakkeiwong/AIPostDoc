# BGS D311 Appendix I/J/K Bounded Curvature Feasibility Plan

Date: 2026-07-02

## Objective

Use the D310 bounded improved candidate vectors for Appendix I, strict Appendix
J, and Appendix K to run a bounded local curvature feasibility diagnostic. The
question is not whether D310 found certified posterior modes. The question is
whether each candidate has finite, locally mode-like one-dimensional curvature
and whether a later covariance/posterior frontier is mechanically justified.

Endpoint:

```text
D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_PASS
D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_PARTIAL
D311_APPENDIX_I_J_K_CURVATURE_FEASIBILITY_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Around the D310 candidate vectors, are the pydsge posterior-kernel evaluations finite under bounded symmetric finite differences, and is the local diagonal curvature negative enough to nominate a later covariance/posterior attempt? |
| baseline/comparator | D310 candidate vectors and D310 candidate lprob for each Appendix I/J/K seed. |
| primary criterion | For each seed, setup succeeds under D91/D309 shims, the D310 candidate vector reloads exactly enough to evaluate, base candidate lprob is finite, symmetric finite-difference evaluations remain finite for at least 95 percent of tested dimensions, and at least 80 percent of tested dimensions have strictly negative diagonal curvature at the declared step size. |
| diagnostics that can veto | Missing D310 result or candidate files, nonfinite candidate base, source YAML/data/model edits, unbounded optimizer/MCMC, evaluation caps not enforced, or any wording that describes the result as a posterior mode/covariance certificate. |
| explanatory diagnostics | Per-seed finite-difference count, negative/positive/near-flat diagonal curvature counts, worst offending dimensions, step sizes, boundary clipping flags, candidate-vs-recorded lprob residual, and a low-rank signed curvature summary. |
| not concluded | No certified posterior mode, no Hessian/covariance matrix, no positive-definite covariance proposal, no posterior convergence, no Appendix I/J/K table/figure/counterfactual replication, no OBC validation, no final full-BGS surface, and no paper-error claim. |
| artifact | D311 package with bounded curvature script, per-dimension curvature table, seed summary, route matrix, result JSON, phase result, node card, senior-PI readout, and artifact manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Use D310 candidates as centers | D310 produced finite improved vectors for all four seeds | Smallest legitimate continuation after candidate artifact creation | Candidate may not be a stationary point, making curvature positive in many dimensions | Record positive and near-flat curvature rates; classify as not covariance-ready rather than failed model | diagnostic center |
| Diagonal finite differences only | Bounded runtime and covariance-feasibility frontier | Identifies obvious non-mode-like or numerically blocked dimensions before expensive Hessian work | Misses off-diagonal indefiniteness and joint ridges | Explicitly forbid covariance/Hessian certificate claim | bounded diagnostic |
| Step size inherited from D309 local-step scaled down to one quarter | D309 local probe geometry and D310 coordinate-search scale | Keeps perturbations local around improved candidates | Too large can measure nonlinear slope; too small can amplify numerical noise | Record step sizes and near-flat threshold; preserve per-dimension rows | reviewed diagnostic default |
| Negative-curvature share threshold 80 percent | Local diagonal mode-likeness heuristic, not statistical proof | Useful screening before a covariance/posterior run | Could pass while full Hessian is indefinite or fail at a non-stationary but improvable candidate | Nonclaim and route status separate feasibility from certification | hypothesis screen |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the comparator is explicitly the D310 candidate vector and recorded lprob, not the D309 prior-mean seed or older restricted surface. |
| proxy promotion | PASS: diagonal curvature can only nominate a later frontier; it cannot certify a posterior mode, covariance, table, figure, or final replication. |
| missing stop conditions | PASS: no optimizer, no MCMC, two symmetric evaluations per dimension plus base only, and a fixed table-writing script. |
| unfair comparison | PASS: each seed is compared only to its own D310 candidate record under the same D309 setup path. |
| hidden assumptions | PASS: center choice, diagonal-only scope, step scale, thresholds, and failure modes are recorded as assumptions. |
| stale context | PASS: D310 is the just-closed artifact layer and D293 still blocks Appendix I--L same-object replication. |
| artifact irrelevance | PASS: curvature feasibility is the next mechanical barrier before any posterior/covariance/table attempt from D310 candidates. |

Audit verdict:

```text
D311_PLAN_AUDIT_PASS_BOUNDED_CURVATURE_FEASIBILITY
```

## Execution Steps

1. Verify D310 passed and the four candidate JSON/NPZ files exist.
2. Load D309 setup/evaluation helpers and D310 candidate records.
3. For each candidate, rebuild the seed model, evaluate the candidate vector,
   and compare the lprob to the D310 recorded value.
4. Run symmetric finite-difference curvature checks dimension by dimension
   with bounded step sizes and clipping checks.
5. Write the seed summary, per-dimension curvature table, route matrix, result
   JSON, phase result, node card, and senior-PI readout.
6. Patch D293/report only if D311 materially changes the Appendix I--L route
   status.

## Allowed

- Package-local D311 scripts and artifacts.
- Bounded pydsge posterior-kernel evaluations using existing D309/D310
  package-local inputs.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- Unbounded optimizer, pydsge `pmdm`, `cmaes`, MCMC, posterior sampling,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, appendix table,
  appendix figure, structural effect-size validation, final full-BGS
  replication, or paper error.
