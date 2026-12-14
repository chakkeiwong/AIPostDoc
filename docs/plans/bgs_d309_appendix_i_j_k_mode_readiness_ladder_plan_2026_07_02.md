# BGS D309 Appendix I/J/K Bounded Mode-Readiness Ladder Plan

Date: 2026-07-02

## Objective

Move the locally constructible Appendix I, strict Appendix J, and Appendix K
routes one step beyond finite seed checks without crossing into posterior or
published-output replication. D305, D306, and D308 showed that these source
variants can parse, load data, and evaluate a finite probability kernel at a
declared prior-mean vector. D309 asks whether each route has enough local
objective regularity to justify a later bounded mode or posterior frontier.

Endpoint:

```text
D309_APPENDIX_I_J_K_MODE_READINESS_PASS
D309_APPENDIX_I_J_K_MODE_READINESS_PARTIAL
D309_APPENDIX_I_J_K_MODE_READINESS_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | For Appendix I, strict Appendix J, and Appendix K source-backed variants, does the pydsge posterior kernel remain finite under bounded one-dimensional neighborhoods around the prior-mean seed, and does a tiny optimizer-style probe look mechanically justified? |
| baseline/comparator | D305 Appendix I finite source seed, D308 strict Appendix J finite seeds, and D306 Appendix K finite seed. |
| primary criterion | Each seed must set up under the known D91 compatibility shims, evaluate finite base `lprior`, `llike`, and `lprob`, and have at least 95 percent finite local-neighborhood probes with no hard setup/data/observable failure. |
| mode-readiness criterion | A seed is `mode_ready_candidate` only if the primary criterion passes and all dimensions have at least one finite positive or negative bounded perturbation. |
| tiny optimizer probe | Optional and diagnostic only. It may run only after finite-neighborhood pass, with a tiny call/evaluation cap. It cannot establish a posterior mode, convergence, or table/figure replication. |
| veto diagnostics | Unshimmed pydsge import failure treated as model evidence; source YAML/data edited in place; any MCMC/posterior sampling; unbounded mode search; finite seed promoted to Appendix output replication; neighborhood failures hidden by aggregate rates. |
| explanatory diagnostics | Base kernel components, prior names, observable list, data window, probe count, finite-probe rate, first failing dimensions, best bounded-neighborhood direction, shim report, and exact nonclaims. |
| not concluded | No Appendix I/J/K posterior, no Tables I/J/K replication, no Figures I/J/K replication, no publication-grade mode, no MCMC convergence, no OBC validation, no structural QE/CBL effect-size validation, and no paper-error claim. |
| artifact | D309 package with script, local input references, finite-neighborhood table, seed summary, route matrix, result JSON, phase result, senior-PI readout, and D293/report update only if a blocker changes. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Use D91 compatibility shims | D305/D306/D308 and historical pydsge compatibility failures | Direct unshimmed import can fail on numba cache locator, which is an environment issue rather than model evidence | Misclassifying environment import failure as BGS model failure | Record shim report and avoid unshimmed import as model gate | reviewed runtime default |
| Prior-mean vector as center | D305/D306/D308 seed checks and pydsge `prep_estim` convention | It is the smallest shared point already shown finite for the seed routes | Local neighborhood around prior means may be far from mode | Label as seed-center diagnostic only, not mode or posterior | baseline seed |
| One-dimensional bounded perturbations | Scientific debugging discipline after finite seed pass | Cheaper and safer than optimizer/MCMC; exposes immediate nonfinite geometry dimensions | May miss joint ridges or interactions | Record finite rates and first failing dimensions; do not promote to posterior readiness | diagnostic |
| 95 percent finite-probe threshold | Conservative engineering heuristic | A route with many local nonfinite directions is not ready for mode search | Threshold arbitrary; can be too strict or too loose | Also require per-dimension finite side and list failures | hypothesis threshold |
| No sampler/MCMC | D293/D309 scope | The current question is mechanical mode-readiness, not posterior inference | False sense of replication if sampler is started opportunistically | Script has no sampler entry point and result nonclaims | reviewed stop condition |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D305/D308/D306 exact package-local seed artifacts instead of older broad candidate surfaces. |
| proxy metric as promotion | PASS: finite-neighborhood regularity can only justify a later mode/posterior frontier, not posterior or replication claims. |
| missing stop conditions | PASS: stop after seed summaries, finite-neighborhood table, route matrix, and report/D293 patch if material. |
| unfair comparison | PASS: no cross-appendix ranking is used for scientific superiority; all routes are checked under the same bounded local diagnostic. |
| hidden assumption | PASS: prior-mean center and 95 percent threshold are recorded as diagnostic assumptions, not truth criteria. |
| stale context | PASS: runs after D307/D308 and preserves the D308 strict-J caveat repair. |
| artifact irrelevance | PASS: directly addresses the D293 Appendix I--L and posterior/mode-readiness blocker frontier. |

Audit verdict:

```text
D309_PLAN_AUDIT_PASS_BOUNDED_MODE_READINESS_LADDER
```

## Execution Steps

1. Reference D305 Appendix I source seed, D308 strict-J Q2 and Q3 seeds, and D306 Appendix K seed.
2. Use the same package-local YAML/data files and D91 compatibility shims used by the seed preflights.
3. For each seed, set up the pydsge model, record observables, priors, data window, base kernel components, and seed-center vector.
4. Run bounded one-dimensional local probes around the prior-mean vector with prior-bound clipping.
5. Classify each seed as `mode_ready_candidate`, `local_geometry_partial`, or `blocked` with first failing dimensions.
6. Write D309 result artifacts.
7. Patch D293/report only if D309 materially changes the Appendix I/J/K blocker statement.

## Allowed

- Package-local scripts and result artifacts.
- Read-only use of D305/D306/D308 local YAML/data copies.
- Bounded pydsge setup and probability diagnostics.
- Tiny optimizer-style probes only if finite-neighborhood gates pass and only as diagnostic nonclaims.
- D293/report patch if D309 changes the committee readout.

## Forbidden

- Source YAML/data/model edits.
- MCMC, posterior sampling, unbounded optimization, counterfactuals, shock extraction, branch deletion.
- Appendix I/J/K posterior/table/figure claims.
- Final full-BGS truth claims, paper-error claims, OBC validation claims, or structural effect-size validation claims.
