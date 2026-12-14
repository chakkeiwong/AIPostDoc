# BGS D341 Appendix I/J/K Honest-Budget Mode Continuation Plan

Date: 2026-07-02

## Objective

Continue the Appendix I/J/K same-object mode-construction frontier after D316
using an honest total-evaluation budget. D316 improved all four candidate
centers, but the local clouds still had large improving directions. D316 also
under-counted cloud evaluations in its displayed `eval_count`: the scientific
state is still usable, but D341 must count base checks, every deterministic
cloud point, and every trial move before using the result as evidence.

Endpoint:

```text
D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_PASS
D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_PARTIAL
D341_APPENDIX_I_J_K_HONEST_BUDGET_MODE_CONTINUATION_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the D316 finite Appendix I/J/K warm starts be pushed to locally stationary deterministic mode candidates under a stricter bounded protocol that counts every likelihood/kernel evaluation? |
| baseline/comparator | D316 final candidate vectors, D316 final cloud table, and D316 partial verdict. |
| primary criterion | For each seed: setup succeeds, the D316 candidate recomputes exactly, the honest total-evaluation cap is respected, the final candidate is finite and improves weakly over D316, and the final deterministic cloud has finite rate at least 95 percent, improvement rate below 20 percent, and best remaining cloud gain below 1 log posterior-kernel unit. |
| diagnostics that can veto | Missing D316 artifacts, parameter-name mismatch, nonfinite base or final center, recomputation residual above tolerance, source YAML/data/model edit, honest evaluation cap violation, unbounded optimizer/MCMC/sampler launch, or calling a deterministic candidate a certified posterior mode. |
| explanatory diagnostics | Honest evaluation count by base/cloud/trial category, round-by-round cloud rates, accepted moves, lprob gains, top remaining local directions, parameter-bound contacts, final candidate JSON/NPZ, route matrix, and exact next action. |
| not concluded | No certified posterior mode, no Hessian/covariance certificate, no MCMC, no posterior convergence, no Appendix I/J/K table, figure, historical decomposition, or counterfactual replication, no OBC validation, no final full-BGS replication, and no paper-error claim. |
| artifact | D341 package with script, final candidates, honest-evaluation trace, round table, final cloud table, route matrix, result JSON, phase result, node card, senior-PI readout, and manifest. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Start from D316 candidate vectors | D316 is the current best finite deterministic mode-construction layer | Directly targets the live I/J/K pre-sampler blocker | If D316 is still far from a local mode, continuation may spend budget without clearing stationarity | Recompute D316 base lprob and residual | live warm-start baseline |
| Count every evaluation | D316 displayed eval counts omitted cloud calls | Prevents false claims about boundedness and makes result reproducible | Runtime may be shorter but more honest; old and new counts are not directly comparable | Record base/cloud/trial counts separately | repaired evidence accounting |
| Top 24 improving directions per round | D316 repeatedly found about half the cloud improving | More complete than D316 top-16 while still bounded | Still coordinate-local and may miss joint curvature | Record top remaining directions and nonclaim | bounded continuation heuristic |
| Step multipliers 1.0, 0.5, 0.25, 0.125, 0.0625 | D316 used the first four | Adds one finer backtracking step without becoming an optimizer | May keep accepting tiny local moves without reaching a mode | Stop on honest cap and round cap | fixed runtime default |
| 16 rounds and 4,000 total evaluations per seed | D316 stopped by round cap, not finite failure; honest cloud counts are 90--112 per cloud | Tests whether the same warning decays under more bounded work | Could still be insufficient for a true mode | Final cloud criteria decide pass/partial | bounded budget |
| Same pass thresholds as D316 | D316 declared these criteria before runtime | Keeps evidence comparable and prevents moving the goalposts | Strict thresholds may preserve partial state | Report exact gap to threshold | reviewed pass criterion |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D341 starts from D316 final candidates and requires exact recomputation against D316 recorded lprob. |
| proxy promotion | PASS: a deterministic cloud pass can only nominate a later sampler/covariance plan; it cannot certify a posterior mode or appendix replication. |
| missing stop conditions | PASS: fixed round cap, top-direction cap, step ladder, honest total-evaluation cap, no optimizer, no MCMC. |
| hidden assumptions | PASS: all thresholds, caps, start artifacts, and nonclaims are explicit. |
| artifact relevance | PASS: D341 directly addresses the live Appendix I/J/K same-object pre-sampler blocker in the committee gate matrix. |
| stale context | PASS: D338-D340 closed the OBC input-object ambiguity but did not change Appendix I/J/K; D316 remains the immediate input. |
| unfair comparison | PASS: D341 compares only to D316 candidates for the same variant/sample objects. |

Audit verdict:

```text
D341_PLAN_AUDIT_PASS_HONEST_BUDGET_MODE_CONTINUATION
```

## Execution Steps

1. Verify D316 result, candidates, final cloud table, D309 helper script, and
   this plan exist.
2. Load D316 candidate vectors and recompute their posterior kernels under the
   D309 setup path.
3. For each seed, run honest-budget deterministic continuation:
   - compute a fresh local cloud and count every cloud evaluation;
   - select top finite improving directions;
   - try bounded backtracking moves and count every trial evaluation;
   - accept only finite posterior-kernel-improving moves;
   - stop early if cloud pass criteria are met, no accepted moves remain, or
     the honest evaluation cap is reached.
4. Save final candidate vectors and all diagnostic tables.
5. Classify pass/partial/blocker and write phase result and route matrix.
6. Patch the committee report only if D341 materially changes the Appendix
   I--L route.

## Allowed

- Package-local D341 scripts and artifacts.
- Bounded deterministic pydsge posterior-kernel evaluations.
- Committee report patch and PDF rebuild if D341 materially changes the route.

## Forbidden

- Source YAML/data/model edits.
- Random posterior sampling, MCMC, pydsge `pmdm`, `cmaes`, unbounded optimizer,
  counterfactuals, shock extraction, branch deletion, or source tree edits.
- Claims of certified posterior mode, Hessian, covariance, sampler convergence,
  appendix table, appendix figure, structural effect-size validation, exact OBC
  validation, final full-BGS replication, or paper error.
