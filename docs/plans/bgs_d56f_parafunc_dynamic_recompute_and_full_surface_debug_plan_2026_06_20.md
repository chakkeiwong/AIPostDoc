# BGS D56F Parafunc Dynamic Recompute And Full-Surface Debug Plan

Date: 2026-06-20

Master row: `0.859ET-F`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56f_parafunc_dynamic_bridge_2026_06_20/`

## Objective

Execute a supervised five-hour BGS debugging block whose goal is to get as close
as safely possible to a final fully working Dynare/pydsge-aligned candidate
model for the document.

The concrete technical target is the D56F blocker:

```text
parafunc_dynamic_recomputation_bridge
-> full-surface mode/covariance gate
-> short mechanics confirmation only if covariance passes
-> resolved-or-blocked report for the final document
```

## Current State

| predecessor | relevant state |
| --- | --- |
| D56-C | Full 52-parameter Dynare mode exists, but `hh` has only `2500/2704` finite entries; nonfinite rows/columns localize to `rho_g` and `lamb_cbl`. |
| D56-D | Freezing `rho_g`/`lamb_cbl` variants reached finite objective text but timed out with no completed `_mode.mat`; D56-D identified likely pydsge `parafunc` versus Dynare fixed-derived-parameter mismatch. |
| D56-E | Produced a usable reduced 50-parameter projected mode artifact, but not a full 52-parameter posterior-ready mode. |

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can a package-local Dynare bridge recompute pydsge-style derived calibration quantities during estimation well enough to repair or precisely reclassify the full-surface covariance blocker and move toward a final working candidate model for the document? |
| baseline/comparator | Baseline is D56-C `d56c_mode.mod` and its full 52-parameter real mode with nonfinite `hh`; reduced-surface D56-E mode is a diagnostic comparator only. |
| primary pass criterion | `FULL_WORKING_WITH_LIMITS` only if a package-local full-surface bridge parser-passes, bounded Dynare mode/covariance exits 0, writes `_mode.mat` with finite `xparam1`, finite positive-definite `hh`, and a short mechanics confirmation consumes it with finite chain/log posterior values. |
| partial pass criterion | `BRIDGE_SEMANTICS_REPAIRED_BUT_COVARIANCE_BLOCKED` if dynamic recomputation is demonstrably implemented/parser-clean but full covariance still fails or times out with a more precise blocker. |
| veto diagnostics | source YAML/data/model edits, branch deletion/demotion, external disclosure, unbounded posterior/MCMC, shock extraction/counterfactuals, final BGS truth claim, treating reduced-surface success as full-surface success, or treating parser success as posterior validity. |
| explanatory diagnostics | variant diffs, parser logs, Dynare stdout/stderr, mode-file finite/PD inspection, derived-parameter dependency map, estimated-parameter dependency coverage, objective text, boundary rows, and matching report updates. |
| not concluded unless primary criterion passes | final BGS model, posterior validity, convergence, parameter estimates, shock extraction, counterfactuals, QE/CBL headline, pydsge-Dynare equivalence, or document-ready singleton truth. |
| artifact preserving result | D56F package close record, run manifests, node cards for legitimate blockers, and master-program status row. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Use package-local `.mod` copies | D56A-E practice and user authorization | Preserves source files while allowing bridge diagnostics | Variant drift could detach from baseline | hash/diff manifest versus D56-C/D56-D | required boundary |
| Treat derived calibration assignments as dynamic `parafunc` candidates | D56D node 002 | pydsge YAML has `parafunc`; D56-C assigns derived terms before `model` | Dynare may already recompute some parameters differently than assumed, or model-local conversion may not cover all dependencies | dependency map and parser check | repair hypothesis |
| Prefer model-local `#` definitions when feasible | Dynare syntax for dynamic model-local expressions | Makes derived quantities recompute as functions of current estimated parameters during model evaluation | Some derived quantities may be needed outside `model`, e.g. steady-state params, priors, observables, or generated reports | create small parser/probe variant before long mode run | hypothesis |
| Use bounded mode/covariance before MCMC | D56C gate | Full posterior work requires a usable real covariance first | Optimizer may time out and not save mode | timeout logs and mode-file inspection | reviewed default |
| Continue debugging legitimate blockers inside five-hour envelope | user request and supervised protocol | Avoids tiny-stop behavior when fixes are safe and package-local | Could drift into unauthorized scientific/model edits | stop conditions and node cards | authorized envelope |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | Baseline is D56-C full 52-parameter real-mode failure, not D56-E reduced mode. |
| proxy promotion | Parser success, finite objective text, or reduced-surface mode does not certify full model. |
| hidden assumption | Dynamic recomputation may be necessary but not sufficient; boundary prior/identification may remain a separate blocker. |
| stale context | D56C-D56E close records and D56D node card 002 are direct predecessors. |
| environment mismatch | Dynare 5.0 via Octave `/usr/lib/dynare/matlab` is the accepted local route. |
| artifact mismatch | Required outputs directly answer bridge semantics and full-surface covariance, not just documentation. |
| stop conditions | Stop only at primary pass, true boundary, or precise blocked report after safe repairs are exhausted or time budget expires. |

Verdict: execute D56F as a package-local supervised debugging block.

## Allowed Work

- Create package-local `.mod`, data, helper scripts, manifests, logs, and node
  cards under the D56F package.
- Transform package-local Dynare bridge variants to test dynamic recomputation
  of pydsge-derived calibration quantities.
- Run bounded parser, likelihood, mode/covariance, and short mechanics
  diagnostics.
- Inspect `.mat` artifacts and logs.
- Repair package-local syntax, bridge-semantics, data-label, covariance, and
  legitimate optimizer/start blockers.
- Use Claude as read-only reviewer if useful.

## Forbidden Work

- No source YAML/data/model edits outside package-local copies.
- No branch deletion/demotion.
- No external disclosure.
- No unbounded posterior/MCMC.
- No shock extraction or counterfactuals.
- No final BGS truth, parameter estimate, posterior validity, convergence,
  pydsge-Dynare equivalence, QE/CBL headline, or document-ready singleton claim
  unless the declared gates pass.

## Execution Ladder

| step | task | pass condition | next |
| --- | --- | --- | --- |
| D56F-A | Build dependency map for derived calibration quantities and estimated inputs. | Map identifies derived quantities that depend on estimated parameters and their current D56-C assignment locations. | D56F-B |
| D56F-B | Generate package-local dynamic-recompute bridge variant. | Parser passes; variant diff is limited and documented. | D56F-C |
| D56F-C | Run cheap likelihood/import/probe diagnostics. | Runtime exits 0 or yields precise fixable blocker. | D56F-D or repair node |
| D56F-D | Run bounded full-surface mode/covariance gate. | `_mode.mat` exists; inspect finite/PD status. | D56F-E or repair node |
| D56F-E | If full covariance passes, run short mechanics confirmation. | finite chain/log posterior mechanics; no posterior-validity claim. | close |
| D56F-F | If blocked, run legitimate same-package repairs until the time envelope or true boundary. | Each repair has node card, bounded check, and updated blocker. | close |
| D56F-G | If a bounded optimizer timeout occurs after real objective progress, extract the latest optimizer vector from stdout and use it only as a package-local warm start for another bounded mode/covariance gate. | Start vector is parsed, named, finite, within prior bounds, and preserved with provenance; any synthetic diagonal `hh` is initialization-only and cannot certify covariance. | D56F-D or close |

## D56F-F/D56F-G Repair Scope Added During Execution

After the dynamic full-surface and dynamic `freeze_both` mode-5 runs both timed
out while still reporting finite objective improvements, the next legitimate
repair is not another blind restart from prior means. Dynare supports
`mode_file` with `mode_compute>0`, and in that case the mode file is used as an
initialization vector while the optimizer still has to recompute the mode and
the covariance gate still has to pass.

The repair is allowed only under these limits:

- the start file must be package-local and generated from captured D56F logs;
- every parameter in the start vector must be named, finite, and inside the
  active variant's declared prior bounds;
- missing log values may fall back to the active estimated-parameter initial
  value, but that fallback must be counted in the manifest;
- the diagonal `hh` saved in the start file is initialization scaffolding only;
- a run using the start file must still write a completed Dynare `_mode.mat`
  with finite positive-definite `hh` before any full-covariance or document
  candidate claim is allowed.

Skeptical audit for this repair: it directly addresses the observed timeout
failure mode, does not alter the source model/data/YAML, and does not promote a
proxy metric. It would be misleading only if the generated start file were
treated as a final posterior mode, which is explicitly forbidden here.

## Stop Conditions

```text
D56F_FULL_WORKING_WITH_LIMITS_FOR_DOCUMENT_CANDIDATE
D56F_BRIDGE_SEMANTICS_REPAIRED_BUT_FULL_COVARIANCE_BLOCKED
D56F_DYNAMIC_RECOMPUTE_VARIANT_PARSER_BLOCKED
D56F_FULL_SURFACE_COVARIANCE_STILL_BLOCKED_AFTER_LEGITIMATE_REPAIRS
D56F_TRUE_HUMAN_DECISION_BOUNDARY
D56F_TIMEBOX_CLOSE_WITH_RESOLVED_OR_BLOCKED_REPORT
```

## Five-Hour Protocol

The user authorized a five-hour debugging effort. The controller may continue
through safe linked D56F substeps without returning for each minor checkpoint.
Progress should be recorded in the package ledger after material substeps. A
final response should report the strongest achieved state and the exact
remaining blockers.
