# BGS D56-A Dynare Posterior/Likelihood Bridge Plan

Date: 2026-06-20

Master row: `0.859ET-A`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56a_dynare_posterior_likelihood_bridge_2026_06_20/`

## Objective

Patch the post-D55 path so the next safe action is not immediate shock or
counterfactual work, but a staged Dynare posterior/likelihood bridge:

```text
D56A_BRIDGE_DESIGN
-> package-local Dynare estimation surface
-> data/observable/prior preflight
-> bounded Dynare likelihood/estimation smoke with mh_replic=0 if gates pass
-> D56 authorization or blocker handoff
```

## Why This Patch Is Needed

D55 found component-level alignment between the pydsge L68-A benchmark lane and
the Dynare D5 planning-leading candidate, but failed full equivalence because D5
has no likelihood/data/posterior backend and no executable measurement bridge.

Therefore the right next posterior question is not whether pydsge and Dynare
MCMC mechanisms disagree. It is whether a package-local Dynare estimation
surface can be constructed and smoke-tested for the same planning-leading
candidate.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we construct and smoke-test a package-local Dynare likelihood/posterior surface for `cand_l64a_l68a_eq8a` that is comparable in evidence class to the pydsge D54-A backend? |
| baseline/comparator | Baseline pydsge posterior surface: D54-A L68-A benchmark YAML/data/backend; baseline Dynare structure: D5 `cand_l64a_l68a_eq8a_d5.mod`; comparator style: SW2007/Pfeifer Dynare estimation surface. |
| primary criterion | A D56-A bridge passes only if the generated package-local Dynare estimation `.mod` parses, declares observable variables and `varobs`, maps data columns, declares shock variances and priors, and a bounded `mh_replic=0` likelihood/estimation smoke exits with interpretable logs. |
| veto diagnostics | Missing or duplicate observables, missing data columns, invalid prior translation, non-finite steady/check, Dynare parser failure, Dynare estimation failure before likelihood evaluation, source/model/data edits outside the package, or any attempt to run MCMC before smoke pass. |
| explanatory diagnostics | Dynare warnings, first parser errors, data missing-value counts, parameter/prior coverage, measurement row count, and whether the smoke reaches likelihood evaluation. |
| not concluded | no posterior validity, convergence, parameter estimates, pydsge-Dynare equivalence, final BGS model, branch truth, shock extraction, counterfactual, QE headline, or OBC/ZLB equivalence. |
| preserving artifact | `dynare_posterior_bridge_preflight.md`, generated package-local `.mod`/data, runtime logs if executed, and D56-A close record. |

## Skeptical Plan Audit

| risk | mitigation |
| --- | --- |
| wrong baseline | Use D55 result: bridge D54-A L68-A pydsge benchmark to D5 `cand_l64a_l68a_eq8a_d5.mod`; keep L68-B as comparator, not demoted. |
| proxy promotion | `mh_replic=0` is only a likelihood/estimation smoke, not posterior validity or convergence. |
| missing stop condition | Stop if package-local Dynare estimation surface cannot parse or if data/prior mapping is incoherent. |
| unfair comparison | Compare evidence surfaces only after adding observable/data/prior surface to Dynare; do not compare pydsge posterior to Dynare structural diagnostics. |
| hidden assumptions | Prior translation from pydsge YAML to Dynare syntax is a bridge hypothesis; record every translation and bound/default. |
| artifact mismatch | Required artifact is a bridge preflight and, if gated, smoke result, not a final BGS report. |

Verdict: execute D56-A only as a staged bridge. Full MCMC is explicitly outside
this plan.

## Required Artifacts

| artifact | role |
| --- | --- |
| `d56a_work_order.md` | supervised work order |
| `run/d56a_bridge_generator.py` | read/build script for package-local bridge |
| `local_inputs/cand_l64a_l68a_eq8a_d56a_estimation_bridge.mod` | package-local Dynare estimation bridge |
| `local_inputs/BGS_est_data_d56a.csv` | package-local comma-delimited data copy |
| `run/d56a_bridge_manifest.json` | generated manifest |
| `dynare_posterior_bridge_preflight.md` | static/data/prior/observable gate |
| `run/logs/` | parser/runtime logs if commands run |
| `dynare_likelihood_smoke_result.md` | smoke result or blocked reason |
| `supervisor_review.md` | supervisor review |
| `d56a_close_record.md` | close record |
| `senior_pi_readout_d56a.md` | senior-PI readout |

## Allowed Work

- Create package-local copies/derived files only.
- Add observable variables and measurement equations to the package-local Dynare
  bridge `.mod`.
- Translate pydsge YAML priors into Dynare `estimated_params` syntax with a
  recorded translation table.
- Run parser/preprocessor checks.
- Run one bounded `mh_replic=0` Dynare estimation/likelihood smoke only if
  preflight gates pass.

## Forbidden Work

- No source YAML/data/model edits.
- No full MCMC/posterior sampling, no long runtime, no shock extraction, no
  counterfactuals, no QE headline run.
- No branch demotion or branch truth claim.
- No final BGS model or pydsge-Dynare equivalence claim.
- No hidden repair of economic equations; any needed model repair becomes a node
  card or blocker.

## Exact Execution Ladder

1. Patch master program with D56-A row.
2. Generate package-local Dynare estimation bridge and data copy.
3. Inspect generated manifest and write preflight.
4. Run parser/preprocessor.
5. If parser/data/prior/observable gates pass, run bounded `mh_replic=0`
   estimation smoke.
6. Close D56-A with pass, blocked bridge, or handoff to D56.

## Stop Conditions

```text
D56A_BRIDGE_PREFLIGHT_BLOCKED
D56A_DYNARE_LIKELIHOOD_SMOKE_PASS_WITH_LIMITS
D56A_DYNARE_LIKELIHOOD_SMOKE_FAILS_WITH_INTERPRETABLE_BLOCKER
true_permission_runtime_model_authoring_boundary
```

## Non-Claims

D56-A is a bridge construction and smoke-test gate. It is not a posterior,
convergence, counterfactual, shock-extraction, QE-headline, final-model, or
cross-platform-equivalence result.
