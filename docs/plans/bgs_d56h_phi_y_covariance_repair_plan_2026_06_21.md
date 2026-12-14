# BGS D56H Phi-Y Covariance Repair Or No-Posterior Certificate Plan

Date: 2026-06-21

Protocol:

```text
SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL
CLOSEST_KNOWN_ANSWER_DELTA_DEBUGGING_PROTOCOL
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56h_phi_y_covariance_repair_2026_06_21/
```

## Objective

Run the next legitimate D56G successor: test whether the reduced dynamic Dynare
covariance failure is fully localized to `phi_y`, the Taylor-rule output-gap
response coefficient, or whether removing `phi_y` exposes additional nonfinite
Hessian/covariance directions.

The endpoint is a final working package-local code/report only if the covariance,
short-mechanics, and matching gates pass. Otherwise the endpoint is a precise
resolved-or-blocked senior-PI report.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` if gates pass; otherwise `honest_resolved_or_blocked_report` |
| current board state | D56G saved a reduced 50-parameter dynamic mode with finite `xparam1`, but covariance `hh` has one nonfinite full row/column localized to `phi_y` at lower bound `0.001`. |
| winning line | D56G `phi_y` Hessian blocker -> closest-known SW/Dynare Taylor-rule analogue -> package-local `phi_y` freeze/projection -> bounded covariance gate -> if finite/PD, tiny mechanics and matching diagnostics -> final report; if not, next blocker localization. |
| current move value | Shrinks the blocker from “covariance broken” to either “`phi_y` explains covariance failure” or “additional flat directions remain.” |

## Closest-Known-Answer Delta Record

The closest known answer is the local SW/Pfeifer Dynare witness:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod
```

Its Taylor-rule output-gap coefficient `cry` uses the same prior family and
lower bound shape as BGS `phi_y`, but the SW implementation relies on a trusted
mode file and warns about mode/prior/source details. This supports a narrow
diagnostic freeze/localization move, not a posterior or truth claim.

The filled record for this run must live at:

```text
closest_known_answer_delta_record.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does freezing/removing only `phi_y` from the reduced dynamic estimated parameter surface repair the nonfinite Hessian/covariance gate, or does another blocker remain? |
| baseline/comparator | D56G reduced dynamic `mode_compute=4, cova_compute=1` artifact: `xparam1=50/50` finite, `hh=2401/2500` finite, `99` nonfinite entries, `phi_y=0.001` lower bound. |
| primary criterion | PASS_WITH_LIMITS only if the package-local `phi_y`-freeze variant parses, Dynare exits 0 under bounded runtime, writes `_mode.mat`, `xparam1` length matches active parameters, all `xparam1` and `hh` entries are finite, and `hh` passes Cholesky. |
| veto diagnostics | Source YAML/data/model edits, branch deletion/demotion, unbounded posterior/MCMC, shock extraction/counterfactuals, treating a freeze as a production prior decision, parameter-count mismatch, missing `_mode.mat`, nonfinite `hh`, non-PD `hh`, or final BGS truth claims. |
| explanatory diagnostics | Parser logs, Dynare stdout/stderr, mode-file inventory, `xparam1`/`hh` finiteness, Cholesky status, localized nonfinite rows/columns if any, comparison to D56G `phi_y` row. |
| not concluded | No posterior validity, convergence, parameter estimate, pydsge-Dynare equivalence, final BGS model, shock extraction, counterfactual, QE/CBL headline, or production prior policy. |
| preserving artifact | D56H package with plan, work order, closest-delta record, variants, logs, mode inspections, progress ledger, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Freeze `phi_y` at D56G mode/lower-bound value | D56G Hessian localization and SW/Pfeifer analogue | Smallest diagnostic that removes the single bad Hessian row/column without changing other priors | Could hide a genuine identification failure or source/data mismatch | If `hh` passes, label as localization only; if it fails, localize next row | diagnostic hypothesis |
| Project D56G 50-vector start mode to 49 active parameters | Dynare requires mode-file dimension to match active `estimated_params` | Avoids a mechanical parameter-count failure after removing `phi_y` | Incorrect name parsing could drop the wrong entry | Manifest must list dropped parameter index/name and counts | required mechanical step |
| Use `mode_compute=4, cova_compute=1` | D56G showed this route saves mode and computes `hh` quickly | Tests only the previously informative optimizer route | Route-specific success/failure may not generalize | Record route and no-claim boundary | diagnostic route |
| Run tiny mechanics only if finite/PD covariance passes | D56C-D56G evidence contract | Prevents MCMC from using broken covariance | Could stop before posterior insight | Gate result explains non-claim boundary | reviewed stop condition |

## Skeptical Plan Audit

| risk | result |
| --- | --- |
| wrong baseline | PASS: baseline is D56G covariance artifact, not D56E projected synthetic covariance. |
| proxy promotion | PASS: finite/PD covariance is a gate to next diagnostics, not posterior validity. |
| missing stop condition | PASS: stop if parser, mode, finiteness, or Cholesky fails. |
| unfair comparison | PASS: SW/Pfeifer analogue only nominates the smallest move; it does not certify BGS. |
| hidden assumptions | PASS: freezing `phi_y` is diagnostic and must be labeled non-production. |
| environment mismatch | PASS: package-local Dynare only; no source edits or external disclosure. |
| artifact mismatch | PASS: artifacts answer covariance localization, not final scientific truth. |

Verdict:

```text
PASS_TO_EXECUTE_D56H
```

## Execution Ladder

| step | task | pass condition | next |
| --- | --- | --- | --- |
| D56H-A | Write work order, closest-known-answer record, and progress ledger. | Required artifacts exist and name non-claim boundaries. | D56H-B |
| D56H-B | Build package-local `d56h_w49_freeze_phi_y_m4cov.mod`, copied data, and projected 49-parameter start mode from D56G. | Manifest records source hashes, dropped parameter, counts, and non-claims. | D56H-C |
| D56H-C | Parser preflight. | Dynare preprocessor exits 0. | D56H-D |
| D56H-D | Bounded Dynare covariance run. | Dynare exits 0 and writes `_mode.mat`, or fails with logs. | D56H-E |
| D56H-E | Inspect `_mode.mat`. | finite `xparam1`; finite/PD `hh` for pass. | D56H-F or close blocked |
| D56H-F | If finite/PD, run only a tiny mechanics/matching diagnostic under a new bounded gate. | Mechanics logs exist; no posterior claim. | close/report |
| D56H-G | If blocked, localize nonfinite row/column and write no-posterior/current-candidate blocker. | Senior-PI blocked report names exact next task. | close |

## Live D56H Successor Patch After W48 Covariance Pass

The `d56h_w48_freeze_phi_y_lev_m4cov` successor passed the declared finite/PD
covariance gate:

```text
xparam1 = 48/48 finite
hh = 2304/2304 finite
hh_cholesky = pass
```

This unlocks only the D56H-F successor gate. The authorized next diagnostics are:

1. package-local `mh40` mechanics confirmation that consumes the finite/PD
   D56H mode file with `mode_compute=0`, `mh_replic=40`, and no posterior
   validity claim;
2. D57 matching/non-certificate refresh against the reduced 48-parameter Dynare
   surface, preserving the pydsge-Dynare non-equivalence boundary.

The `phi_y` and `LEV` freezes remain diagnostic localization moves. They are not
production priors, a final BGS model, or posterior estimates.

## Stop Conditions

```text
D56H_PHI_Y_FREEZE_COVARIANCE_PASSED_WITH_LIMITS
D56H_PHI_Y_LOCALIZATION_CONFIRMED_NEXT_GATE_READY
D56H_COVARIANCE_STILL_BLOCKED_WITH_NEXT_ROW_LOCALIZED
D56H_MECHANICAL_PARAMETER_PROJECTION_FAILED
D56H_TRUE_HUMAN_DECISION_BOUNDARY
```

## Forbidden Claims And Actions

- No source YAML/data/model edits.
- No branch deletion or demotion.
- No unbounded posterior, MCMC, shock extraction, or counterfactuals.
- No final BGS truth claim unless all declared matching/report gates pass.
- No production prior-policy claim from freezing `phi_y`.
