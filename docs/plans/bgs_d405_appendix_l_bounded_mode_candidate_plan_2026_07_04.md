# BGS D405 Appendix L Bounded Mode-Candidate Plan

Date: 2026-07-04 HKT

## Objective

Continue from D404 without treating D404 as overall BGS completion. D404 showed
that the source-preferred Appendix L candidate `d401_v2_forward_rp_qp` is a
bounded mode-frontier candidate around the prior-mean vector:

```text
base_lprob = -31145.325070330906
finite_probe_count = 111/112
dimension_with_finite_side = 56/56
appendix_l_finite_probe_count = 4/4
```

D405 produces a concrete bounded mode-candidate artifact by running a transparent
coordinate search from the D404 prior-mean vector. The output is a candidate
vector and trace, not a posterior mode or sampler result.

## Evidence Contract

Question: Starting from the D404 finite prior-mean vector, can a bounded
coordinate-search diagnostic find a finite improved posterior-kernel candidate
for the source-preferred Appendix L object?

Baseline/comparator:

- D404 base prior-mean posterior-kernel components.
- D404 full local perturbation table.

Primary criterion:

- setup succeeds under the same pydsge compatibility shims;
- base kernel is finite;
- search terminates within fixed sweep/evaluation caps;
- final candidate has finite `lprior`, `llike`, and `lprob`;
- final candidate is weakly no worse than D404 base `lprob`;
- the candidate vector and full trace are saved package-locally.

Improvement criterion:

```text
improved_candidate if final_lprob - base_lprob > 1e-6
finite_no_improvement if finite but not improved
blocked otherwise
```

Veto diagnostics:

- D404 selected YAML/data/result missing;
- D404 did not pass the mode-readiness frontier;
- source YAML/data/model edits occur;
- hard evaluation cap is not enforced;
- optimizer, MCMC, posterior sampler, Hessian promotion, or counterfactual code
  is invoked;
- the candidate is described as posterior convergence, a publication-grade mode,
  Table L.8 replication, Figure L.16--L.17 replication, exact author code, paper
  error, or final BGS completion.

Explanatory diagnostics: candidate `lprior`, `llike`, `lprob`, lprob gain,
accepted step count, evaluation count, moved parameters, top moved parameters,
and search trace rows. The nonfinite D404 `theta` plus side remains explanatory
and must not be hidden.

Nonclaims: D405 cannot establish posterior convergence, a true posterior mode,
Hessian/covariance validity, MCMC readiness, Table L.8 replication, Figure
L.16--L.17 replication, paper error, exact author code, or final BGS committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Coordinate search | D310 bounded candidate precedent | transparent bounded continuation after D404 local geometry | may miss joint directions and true mode | trace every proposal and label as candidate only | diagnostic |
| Start at D404 prior mean | D404 verified finite local geometry | smallest safe continuation | may be far from actual mode | record base vs final gain and nonclaims | baseline |
| Two sweeps and fixed eval cap | D310 precedent | prevents runaway optimizer-like behavior | may stop short of a better candidate | report hit_eval_cap and next frontier | reviewed |
| Avoid optimizer/MCMC | authorization boundary | D405 is candidate construction only | no convergence certificate | nominate D406 only after candidate exists | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D404 selected source-preferred Appendix L object is the comparator. |
| proxy promotion | PASS: lprob improvement creates a candidate only, not a mode or replication claim. |
| missing stop conditions | PASS: fixed sweeps, fixed eval cap, no optimizer/MCMC/posterior. |
| hidden assumptions | PASS: coordinate search and prior-mean start are labeled diagnostic choices. |
| artifact irrelevance | PASS: a concrete candidate vector is the needed next artifact before curvature/proposal work. |
| stale context | PASS: D405 starts from the just-executed D404 result and stop audit. |

Audit verdict:

```text
D405_PLAN_AUDIT_PASS_APPENDIX_L_BOUNDED_MODE_CANDIDATE
```

## Work Order

1. Load D404 utility/setup functions and verify D404 verdict.
2. Build the D404 prior-mean vector for `d401_v2_forward_rp_qp`.
3. Run bounded coordinate search with fixed sweeps/evaluation cap.
4. Save candidate vector JSON/NPZ, trace table, summary, stop audit, phase
   result, and senior-PI readout.
5. Apply the no phase-final stop audit. If D406 is named and no true blocker
   exists, continue rather than stopping.

## Allowed

- Package-local scripts and artifacts.
- Bounded pydsge probability diagnostics.
- Candidate vector files under the D405 package.
- Next-subplan patch if D405 names a safe frontier.

## Forbidden

- Source YAML/data/model edits.
- pydsge `pmdm`, `cmaes`, MCMC, posterior sampling, Hessian/covariance
  promotion, counterfactuals, shock extraction, branch deletion, or destructive
  cleanup.
- Appendix L posterior mode, posterior sampler, Table L.8, Figure L.16--L.17,
  exact author-code, paper-error, or final BGS completion claims.
