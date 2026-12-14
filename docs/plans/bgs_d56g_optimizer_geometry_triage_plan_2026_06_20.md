# BGS D56G Optimizer Geometry And Identification Triage Plan

Date: 2026-06-20

Predecessor: `D56F_BRIDGE_SEMANTICS_REPAIRED_BUT_MODE_OPTIMIZATION_STILL_BLOCKED`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56g_optimizer_geometry_triage_2026_06_20/`

## Objective

Run the next legitimate debugging block after D56F: determine whether the
dynamic reduced BGS candidate surface is blocked because of the specific
`mode_compute=5` Newton/newrat route, or because the candidate model has a
deeper near-singular identification/curvature problem that prevents optimized
mode-file production under bounded Dynare runs.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can a geometry-changing, package-local optimizer/save route produce a completed optimized Dynare mode artifact for the reduced dynamic bridge surface after D56F? |
| baseline/comparator | D56F reduced dynamic warm-start mode5 and cova0 runs: both parser passed, timed out, repeated singular-matrix warnings, and wrote no `_mode.mat`. |
| primary pass criterion | A package-local reduced dynamic variant exits 0 and writes a completed `_mode.mat` with finite `xparam1`. If covariance is requested, finite positive-definite `hh` is additionally required. |
| partial pass criterion | A bounded alternative optimizer route changes the failure mode or reaches a finite saved no-covariance mode, thereby separating optimizer-route failure from covariance/Hessian failure. |
| veto diagnostics | Source model/data/YAML edits, branch deletion, unbounded posterior/MCMC, shock extraction/counterfactuals, final BGS truth claims, treating cova0 mode-save as covariance/posterior validity, or same-route mode5 repetition without new diagnostic value. |
| explanatory diagnostics | latest optimizer vector extraction, boundary/flat-direction log inventory, parser logs, Dynare stdout/stderr, mode-file inspection, route comparison table. |
| not concluded | final BGS model, posterior validity, convergence, pydsge-Dynare equivalence, parameter estimates, marginal data density, shock/counterfactual result, or QE/CBL headline. |
| artifact preserving result | D56G package ledger, variant manifest, logs, mode inspections, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Start from D56F reduced dynamic `freeze_both` warm surface | D56F result | Removes previously localized `rho_g`/`lamb_cbl` boundary rows and isolates optimizer geometry | Reduced surface may not represent full BGS target | label as reduced diagnostic only | reviewed diagnostic |
| Try mode-save before covariance | D56F cova0 diagnostic | D56F showed no saved mode even when covariance was skipped; mode-save remains the first gate | Saved mode without covariance could be overclaimed | mode inspection labels cova0 as non-covariance evidence | reviewed |
| Use a different Dynare optimizer route | Dynare own warning and D56F route failure | The failure may be route-specific to newrat mode5 | Alternative route may be slow or produce worse local point | short bounded parser/runtime; no posterior claims | hypothesis |
| Use latest D56F log vector as initialization when needed | D56F optimizer logs | Avoids repeating prior-mean warm start; tests completion near the best observed point | Partial vector is not an optimum | record vector provenance and no-claim status | hypothesis |

## Skeptical Plan Audit

| risk | result |
| --- | --- |
| wrong baseline | Baseline is D56F dynamic reduced warm-start failure, not D56E projected mode. |
| proxy promotion | Parser pass, cova0 save, or lower FVAL cannot certify covariance/posterior readiness. |
| same-route repetition | Forbidden unless the initialization or optimizer route changes the diagnostic question. |
| hidden assumption | A reduced-surface mode cannot certify full 52-parameter BGS readiness. |
| artifact mismatch | Required artifacts answer optimizer route/save-mode readiness, not broad model truth. |

Verdict: execute bounded D56G triage. Stop after one informative alternative
route and one optional follow-up if no saved mode appears.

## Execution Ladder

| step | task | pass condition | next |
| --- | --- | --- | --- |
| D56G-A | Build package-local reduced dynamic variants from D56F artifacts. | Manifest records source hashes and non-claim boundaries. | D56G-B |
| D56G-B | Run a short alternative optimizer/save route, starting with `mode_compute=4`, `cova_compute=0`, warm-start mode file. | Parser passes and runtime exits 0 or produces a precise timeout/failure. | D56G-C |
| D56G-C | Inspect any emitted `_mode.mat`. | finite `xparam1`; no covariance claim unless `hh` exists and passes finite/PD. | D56G-D or close |
| D56G-D | If a mode is saved, run a separate bounded covariance/full gate from that mode. | finite/PD `hh`, then tiny MH mechanics only. | close |
| D56G-E | If no mode is saved, write optimizer-geometry blocker result. | route comparison identifies what was learned and forbids same-route repeats. | close |

## Stop Conditions

```text
D56G_REDUCED_DYNAMIC_MODE_SAVED_WITH_LIMITS
D56G_REDUCED_DYNAMIC_MODE_COVARIANCE_PASSED_WITH_LIMITS
D56G_ALTERNATIVE_OPTIMIZER_ROUTE_BLOCKED
D56G_OPTIMIZER_GEOMETRY_BLOCKER_CONFIRMED
D56G_TRUE_HUMAN_DECISION_BOUNDARY
```
