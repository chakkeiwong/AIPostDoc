# BGS D312 Appendix I/J/K Bounded Proposal-Cloud Preflight Plan

Date: 2026-07-02

## Objective

Use D310 candidate vectors and D311 diagonal curvature diagnostics to construct
bounded package-local proposal-scale artifacts for Appendix I, strict Appendix
J, and Appendix K, then test a small deterministic proposal cloud around each
candidate. This is a pre-sampler mechanical diagnostic. It is not a posterior
mode, covariance, or convergence certificate.

Endpoint:

```text
D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_PASS
D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_PARTIAL
D312_APPENDIX_I_J_K_PROPOSAL_CLOUD_PREFLIGHT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Given D310 candidates and D311 diagonal curvature, can we create finite bounded proposal-scale artifacts whose deterministic local proposal cloud remains mostly finite and mostly does not dominate the candidate center? |
| baseline/comparator | D310 candidate vector and D311 diagonal curvature table for each Appendix I/J/K seed. |
| primary criterion | For each seed, D310/D311 artifacts exist, setup succeeds under D309/D91 shims, candidate base lprob is finite and matches D310, proposal scale vector is finite and positive, at least 95 percent of deterministic cloud points are finite, and fewer than 20 percent of finite cloud points improve on the center by more than `1e-4`. |
| diagnostics that can veto | Missing D310/D311 artifacts, nonfinite candidate base, nonpositive proposal scale, source YAML/data/model edits, stochastic sampler/MCMC, unbounded optimizer, failure to enforce fixed cloud size, or describing the artifact as a posterior/covariance certificate. |
| explanatory diagnostics | Proposal-scale range, finite cloud fraction, improvement fraction, best cloud improvement, worst cloud loss, dimensions producing improvements, and saved proposal-scale JSON/NPZ. |
| not concluded | No certified posterior mode, no full Hessian, no covariance matrix, no positive-definite proposal matrix, no posterior sampler, no convergence, no Appendix I/J/K table/figure/counterfactual replication, no OBC validation, no final full-BGS claim, and no paper-error claim. |
| artifact | D312 package with proposal-scale artifacts, deterministic cloud table, seed summary, route matrix, result JSON, phase result, node card, senior-PI readout, and artifact manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Diagonal proposal scales from negative D311 curvature | D311 curvature table | Converts local curvature evidence into a bounded pre-sampler artifact without full Hessian work | Positive-curvature dimensions cannot be interpreted as local Gaussian curvature | Use conservative fallback scale for nonnegative curvature; record fallback count | diagnostic artifact |
| Conservative scale cap `0.02 * max(abs(value), 1)` | D309/D310 local-step discipline | Keeps cloud local around candidate and avoids claiming global exploration | Too small may hide nonstationarity or proposal pathologies | Record best improvement and improvement fraction; no promotion to posterior | bounded default |
| Deterministic plus/minus one-scale cloud, not random draws | Pre-sampler audit needs reproducible small diagnostic | Exact artifact can be rerun and read by committee | Does not test high-dimensional random proposal behavior | Label as proposal-cloud preflight only | reproducibility default |
| Improvement fraction threshold below 20 percent | Candidate should not be obviously dominated in many local directions if sampler starts there | Screens for stationarity before expensive sampler work | A nonstationary but useful warm start may fail | Classify as preflight blocker or partial, not model failure | hypothesis screen |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: each cloud is centered on its own D310 candidate and checked against the D310/D311 records. |
| proxy promotion | PASS: proposal-cloud survival cannot certify mode, covariance, convergence, or appendix replication. |
| missing stop conditions | PASS: exactly two one-dimensional cloud points per parameter plus the center; no stochastic sampler, no optimizer, no MCMC. |
| hidden assumption | PASS: diagonal-only proposal, fallback scales, caps, and stationarity threshold are recorded. |
| stale context | PASS: D311 explicitly nominated a later covariance/posterior frontier but did not produce proposal artifacts. |
| artifact relevance | PASS: a saved, finite proposal-scale layer is the immediate artifact needed before any bounded sampler smoke test. |

Audit verdict:

```text
D312_PLAN_AUDIT_PASS_BOUNDED_PROPOSAL_CLOUD_PREFLIGHT
```

## Execution Steps

1. Verify D310 and D311 passed and load their candidate and curvature tables.
2. Build conservative per-parameter proposal scales from D311 negative
   curvature, with explicit fallback for positive, nonfinite, or near-flat
   dimensions.
3. Save proposal-scale artifacts for each Appendix I/J/K seed.
4. Evaluate a deterministic plus/minus one-scale proposal cloud around each
   candidate under the D309 pydsge setup path.
5. Classify each seed and write phase result, route matrix, result JSON, node
   card, senior-PI readout, and artifact manifest.
6. Patch D293/report only if D312 materially changes the Appendix I--L route
   status.

## Allowed

- Package-local D312 scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- Random posterior sampling, MCMC, pydsge `pmdm`, `cmaes`, unbounded optimizer,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, sampler convergence,
  appendix table, appendix figure, structural effect-size validation, final
  full-BGS replication, or paper error.
