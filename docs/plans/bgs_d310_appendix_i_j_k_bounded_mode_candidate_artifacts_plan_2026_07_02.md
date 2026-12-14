# BGS D310 Appendix I/J/K Bounded Mode-Candidate Artifacts Plan

Date: 2026-07-02

## Objective

Use the D309 mode-ready Appendix I, strict Appendix J, and Appendix K seeds to
produce bounded package-local mode-candidate artifacts. The point is not to
declare a posterior mode or replicate appendix tables. The point is to replace
the current "mode-ready candidate" statement with concrete candidate vectors,
objective improvements, and exact remaining blockers before any appendix
posterior/table frontier.

Endpoint:

```text
D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PASS
D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_PARTIAL
D310_APPENDIX_I_J_K_BOUNDED_MODE_CANDIDATES_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Starting from D309 prior-mean seeds, can a bounded coordinate-search diagnostic find finite improved posterior-kernel candidates for Appendix I, strict Appendix J, and Appendix K without unbounded optimizer or MCMC? |
| baseline/comparator | D309 base prior-mean lprob for each Appendix I/J/K seed. |
| primary criterion | For each seed, setup succeeds under D91 shims, base kernel is finite, bounded coordinate search terminates within the declared evaluation cap, and final candidate lprob is finite and at least weakly no worse than the D309 base value. |
| improvement criterion | `improved_candidate` if final lprob exceeds base by at least `1e-6`; `finite_no_improvement` if finite but not improved; `blocked` if setup/base/search fails. |
| diagnostics that can veto | Missing D309 result, source YAML/data edits, nonfinite final candidate, evaluation cap not enforced, optimizer/MCMC used, candidate described as posterior mode or appendix replication. |
| explanatory diagnostics | Candidate lprior/llike/lprob, lprob gain, accepted step count, evaluation count, top moved parameters, final vector artifact path, and search trace. |
| not concluded | No publication-grade posterior mode, no Hessian/covariance certificate, no posterior convergence, no Appendix I/J/K table/figure/counterfactual replication, no OBC or structural effect-size validation, and no paper-error claim. |
| artifact | D310 package with bounded search script, candidate vector JSON/NPZ, summary table, trace table, route matrix, result JSON, phase result, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Coordinate search instead of pydsge `pmdm`/`cmaes` | pydsge mode-search code is unmaintained/long-running risk; D309 local probes already finite | Keeps runtime bounded and transparent; every accepted move is auditable | May miss joint directions and true posterior mode | Label as bounded candidate only; preserve trace and nonclaims | diagnostic method |
| Start at D309 prior-mean seed | D309 verified finite base kernels | Smallest safe continuation from mode-readiness | Starting point may be far from actual mode | Record base vs final and avoid mode claim | baseline seed |
| Two coordinate sweeps with per-dimension clipped steps | D309 probe geometry | Enough to create candidate artifacts without runaway search | May stop early with only local improvement | Evaluation count and accepted-step count are explanatory only | bounded hypothesis |
| No Hessian/covariance | Current frontier is candidate creation, not publication-grade mode | Hessian can become another lengthy blocker before candidates exist | Candidate may be unsuitable for posterior proposal | Explicit next-action ledger after D310 | reviewed stop condition |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D309 base lprob and seed artifacts are the comparator, not an older candidate surface. |
| proxy promotion | PASS: candidate lprob improvement cannot certify posterior mode or replication. |
| missing stop conditions | PASS: hard evaluation cap, fixed sweep count, no MCMC, no unbounded optimizer. |
| hidden assumptions | PASS: coordinate search and prior-mean start are recorded as diagnostic choices. |
| artifact irrelevance | PASS: candidate vectors are the needed next artifact before any appendix posterior/table attempt. |
| stale context | PASS: starts from the just-executed D309 result and D293 live blocked gate. |

Audit verdict:

```text
D310_PLAN_AUDIT_PASS_BOUNDED_MODE_CANDIDATES
```

## Execution Steps

1. Load D309 as the setup/probe utility module and verify D309 passed.
2. For each D309 seed, set up pydsge with D91 shims and build the prior-mean vector.
3. Run bounded coordinate search with at most two sweeps and a hard per-seed evaluation cap.
4. Save candidate vectors and search traces under the D310 package.
5. Classify each seed and write a phase result.
6. Patch D293/report only if D310 materially changes the appendix route statement.

## Allowed

- Package-local scripts and artifacts.
- Bounded pydsge probability diagnostics.
- Candidate vector files under the D310 package.
- D293/report patch if material.

## Forbidden

- Source YAML/data/model edits.
- pydsge `pmdm`, `cmaes`, MCMC, posterior sampling, Hessian/covariance promotion, counterfactuals, shock extraction, or branch deletion.
- Appendix I/J/K posterior mode, posterior sampler, table, figure, or paper-error claims.
