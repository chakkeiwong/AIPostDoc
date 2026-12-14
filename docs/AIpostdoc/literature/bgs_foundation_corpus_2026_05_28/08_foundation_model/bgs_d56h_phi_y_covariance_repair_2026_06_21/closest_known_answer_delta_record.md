# D56H Closest Known-Answer Delta Debugging Record

Artifact class:

```text
closest_known_answer_delta_debugging_record
```

## Trigger

Failure/blocker ID: `D56G_REDUCED_DYNAMIC_COVARIANCE_FAILED_NONFINITE_HH`

Date: 2026-06-21

Localized object:

```text
parameter + mode/covariance
```

Exact local evidence:

- D56G covariance artifact has `xparam1=50/50` finite.
- D56G `hh=2401/2500` finite with `99` nonfinite entries.
- The nonfinite pattern is one full row/column.
- Runtime mode table reports `phi_y` mode `0.0010`, exactly the lower bound.
- `phi_y` is in the BGS notional monetary policy rule:
  `rn = rho*rn(-1) + (1-rho)*(phi_pi*Pi + phi_y*y_gap + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1))) + eps_r`.

Current endpoint: final working package-local BGS code/report if gates pass;
otherwise resolved-or-blocked senior-PI report.

Current board state: D56G repaired mode-save route with limits, but covariance
remains blocked.

## Closest Known Answers Inspected

| candidate analogue | source/code path or citation | why close | equation/parameter/runtime mapping | important mismatch | local status |
| --- | --- | --- | --- | --- | --- |
| SW/Pfeifer Dynare `cry` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod` | Same medium-scale NK/SW Taylor-rule output-gap response family and same lower-bound/prior shape. | SW `cry*(1-crr)*(y-yf)` maps to BGS `phi_y*y_gap`; SW `crdy` maps to BGS `phi_dy`. | SW uses trusted `usmodel_mode` and data/mode files; it does not certify BGS covariance or posterior. | inspected |
| BGS YAML prior/source witness | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | Target code witness directly defines `phi_y` calibration/prior and policy row. | YAML `phi_y: 0.125`; prior `[normal,0.125,0.05]`; policy row line 139. | pydsge prior transform and Dynare translation differ; YAML is witness, not oracle. | inspected |
| D56G runtime artifact | D56G `d56g_w50_m4cov_mode.mat` and log | Immediate failing known surface. | `phi_y` at lower bound; covariance row nonfinite. | Reduced 50-parameter surface already freezes earlier blockers; not full BGS target. | inspected |

Minimum required search ladder:

| rung | required action | result |
| --- | --- | --- |
| local repository | Search existing plans, source corpus, `.mod`, YAML, scripts, and prior result notes. | Found SW/Pfeifer, BGS YAML, D56G result. |
| canonical executable witness | Inspect closest official/author/Dynare implementation when available. | SW/Pfeifer Dynare witness inspected. |
| paper/textbook source | Inspect source-equation notes for the same block. | Existing foundation inventory maps SW/BGS Taylor-rule rows; no new source needed for this narrow runtime step. |
| public web/source search | Use only if local corpus lacks the analogue and search is authorized. | Not needed; local analogue exists. |
| colleague/Claude review | Use for material scientific or controller decisions when available. | Optional; not required before the first package-local localization diagnostic. |

## Delta Choice

Closest-known-answer lesson:

The output-gap Taylor-rule coefficient is a standard SW-family object, but
estimation/covariance around explicit lower bounds can be numerically fragile.
Known-answer Dynare practice uses trusted mode files and treats bounds/modes as
estimation-surface details. The smallest BGS move is therefore to remove only the
bad boundary coefficient from the active covariance surface and see whether the
Hessian becomes finite.

Smallest legitimate delta move:

```text
freeze_boundary_parameter
```

Why this is the smallest move:

Only one nonfinite row/column was localized, and it corresponds to `phi_y`.
Freezing that one parameter tests localization without changing other priors,
data, equations, candidates, or source files.

What would be a larger or less justified move:

Broad prior redesign, removing explicit bounds for all policy parameters,
rewriting the policy equation, changing data/observables, expanding candidate
branches, or running posterior/MCMC before finite covariance.

## Evidence Contract For The Delta

| field | value |
| --- | --- |
| question | Does freezing only `phi_y` repair the reduced dynamic covariance gate? |
| baseline/comparator | D56G reduced covariance failure with `phi_y` row/column nonfinite. |
| primary pass/fail criterion | Finite/PD `hh` in a package-local 49-parameter mode file. |
| veto diagnostics | Source edits, parameter-count mismatch, missing mode, nonfinite or non-PD `hh`, posterior overclaim. |
| explanatory diagnostics | Mode inspection, row/column localization, logs, comparison to D56G. |
| artifact preserving result | D56H package. |
| not concluded even if pass | Posterior validity, final BGS model, pydsge-Dynare equivalence, shock/counterfactual validity. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Freeze `phi_y` at inherited calibration/mode value | D56G lower-bound localization and SW/Pfeifer analogue | Isolates the bad covariance row | Could mask deeper policy-rule/data identification failure | finite/PD check and next-row localization | diagnostic hypothesis |
| Project D56G mode from 50 to 49 active parameters | Dynare mode-file dimension contract | Prevents mechanical mismatch | Dropping wrong parameter | manifest records dropped name/index and active names | required mechanics |
| Use `mode_compute=4, cova_compute=1` | D56G route that saved mode and `hh` | Reuses informative route | Route-specific behavior | logs and no-claim boundary | diagnostic route |

## Decision

Chosen action:

```text
PROCEED_WITH_CLOSEST_DELTA
```

Boundary check:

```text
package_local_only
```

Next command/artifact:

Build D56H package-local `d56h_w49_freeze_phi_y_m4cov.mod` and projected
`d56h_w49_freeze_phi_y_start_mode.mat`; run parser and bounded Dynare covariance
gate.

## Non-Claims

This record does not certify:

- final model correctness;
- posterior validity or convergence;
- source-paper truth;
- target-code correctness;
- pydsge/Dynare equivalence;
- shock extraction or counterfactual validity;
- thesis or product progress.
