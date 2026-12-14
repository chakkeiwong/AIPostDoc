# BGS D305 Appendix I Endogenous-QE Source-Seed Preflight Plan

Date: 2026-07-02

## Objective

Begin closing the D293 Appendix I--L same-object blocker by testing the
Appendix I endogenous-QE route at the smallest legitimate runtime frontier:
package-local YAML construction and bounded parse/setup/finite-likelihood
diagnostics for Appendix I.

D305 is not a posterior run. It does not try to reproduce Tables I.2--I.3 or
Figures I.9--I.10. It asks whether a same-object Appendix I model seed can be
constructed from the captured public exogenous-QE YAML and the official
appendix equations.

Endpoint:

```text
D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_PASS
D305_APPENDIX_I_REPAIRED_SURFACE_SEED_ONLY
D305_APPENDIX_I_SOURCE_SEED_PREFLIGHT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Appendix I be advanced from route-blocked to a package-local parse/setup/finite-likelihood seed, without pretending to have the same-variant posterior/output objects? |
| baseline/comparator | Captured public `bgs_rnk_exo.yaml`, captured `BGS_est_data.csv`, official appendix equations I.1--I.2 and Tables I.2--I.3, D304 constructibility matrix. |
| primary criterion | A package-local Appendix I YAML adds priors for `phi_qeb` and `phi_qek`, preserves the captured endogenous-QE equations, parses in pydsge, loads the benchmark data window, prepares estimation routines, and returns finite prior/likelihood/probability at a source-compatible test vector. |
| fallback criterion | If the raw source-seed fails parse/setup for known current-repo runtime reasons, a separate repaired report-surface seed may be tested and must be labeled as `repaired_surface_seed_only`, not same-object Appendix I replication. |
| veto diagnostics | Baseline sampler treated as Appendix I posterior; phi priors added without source table support; repaired surface promoted as original source object; finite mode test promoted to posterior/table/figure replication; source YAML/data/model edited in place. |
| explanatory diagnostics | YAML diff summary, prior count, `phi_qeb`/`phi_qek` prior presence, parse/setup exceptions, data-window rows, finite lprior/llike/lprob at declared test vector, and exact remaining posterior/output blockers. |
| not concluded | No Appendix I posterior, no Table I.2--I.3 replication, no Figure I.9--I.10 replication, no OBC validation, no structural QE effect-size validation, no paper-error claim. |
| artifact | D305 package with local YAML/data copies, preflight script, route matrix, result JSON, phase result, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Start from captured public `bgs_rnk_exo.yaml` | D304 and public author-code witness | Appendix I says it nests the benchmark for `phi_k = phi_b = 0`; captured YAML already contains the feedback equations | Raw public YAML may not be the repaired runnable report surface | Run source-seed parse/setup first and label any failure exactly | baseline |
| Add beta priors for `phi_qeb` and `phi_qek` with mean 0.9 and std 0.05 | Official Appendix I Tables I.2--I.3 prior rows | Tables I.2--I.3 show beta priors with mean 0.900 and std 0.050 for both feedback parameters | Prior syntax or support may be incompatible with pydsge; values near one may be numerically fragile | Parse/setup and finite lprob at 0.9-centered test vector | reviewed source default |
| Use main benchmark sample/data for Appendix I preflight | Appendix I describes changing QE rules, not sample; captured estimation script starts at 1998Q1 | Smallest source-consistent preflight before posterior work | If Appendix I used a hidden different sample, preflight is only a route seed | Record data window and nonclaim | reviewed assumption |
| No MCMC/posterior in D305 | D293/D304 gate status | Same-object posterior is a later, costlier frontier after seed passes | False success if setup pass is called replication | Explicit nonclaims and gate update | reviewed stop condition |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: source-seed raw captured YAML is tested before any repaired surface. |
| proxy promotion | PASS: parse/setup/finite likelihood is only a route seed, not posterior or published-output replication. |
| hidden assumptions | PASS: prior source, data-window assumption, and fallback surface are labeled. |
| unfair comparison | PASS: no baseline sampler or active-lambda posterior can stand in for Appendix I posterior. |
| stale context | PASS: starts from D304 constructibility result and D293 live gate matrix. |
| artifact irrelevance | PASS: output directly targets the Appendix I same-object route blocker. |
| stop condition | PASS: stop after source-seed pass, repaired-surface-only pass, or exact blocker with next diagnostic. |

Audit verdict:

```text
D305_PLAN_AUDIT_PASS_APPENDIX_I_SOURCE_SEED_PREFLIGHT
```

## Work Order

1. Create package-local D305 local inputs from captured source YAML/data.
2. Patch only the package-local YAML to add `phi_qeb` and `phi_qek` priors.
3. Run bounded pydsge parse/setup/data-window/finite-lprob diagnostics on the source seed.
4. If source seed blocks, run a labeled repaired-surface seed diagnostic only if it answers the same next-route question.
5. Write result JSON, route matrix, phase result, and senior-PI readout.
6. Patch D293/monograph only if the Appendix I gate language materially changes.

## Allowed

- Package-local copies/variants/scripts.
- Bounded pydsge parse/setup/finite-likelihood diagnostics.
- Source/code inspection.
- Report/gate patches if material.

## Forbidden

- Source YAML/data/model edits.
- MCMC, posterior sampling, or unbounded optimization.
- Treating setup success as Appendix I posterior/table/figure replication.
- Final BGS truth claims, paper-error claims, or structural QE effect-size claims.
