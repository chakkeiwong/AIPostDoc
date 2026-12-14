# D56H Supervised Timed Worker Work Order

Date: 2026-06-21

Work order ID:

```text
D56H_PHI_Y_COVARIANCE_REPAIR_OR_NO_POSTERIOR_CERTIFICATE
```

Supervisor: Codex

Worker: Codex package-local diagnostic runner

Time box: approved 8-hour supervised debugging block

## Objective

Test whether the reduced dynamic Dynare covariance failure after D56G is fully
localized to `phi_y`, and produce either a finite/PD covariance successor gate
or a precise no-posterior blocker.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | final working package-local code/report if all gates pass; otherwise resolved-or-blocked senior-PI report |
| current board state | D56G mode exists; D56G covariance fails with nonfinite `phi_y` row/column and NaN standard errors. |
| winning line | closest-known SW/Pfeifer Taylor-rule analogue -> freeze only `phi_y` package-locally -> project mode vector -> bounded covariance gate -> inspect finite/PD result -> continue only if gate passes. |
| current move value | Determines whether `phi_y` is the current covariance blocker or whether more flat directions remain. |

## Allowed Work

- Package-local copies/variants only.
- Package-local scripts to project mode vectors and inspect mode artifacts.
- Bounded parser/Dynare covariance diagnostics.
- Tiny mechanics/matching diagnostics only if finite/PD covariance gate passes.
- Progress ledger, node cards, senior-PI readout, and close record.

## Forbidden Work

- Source YAML/data/model edits.
- Branch deletion, demotion, or final branch truth claims.
- Unbounded posterior/MCMC, shock extraction, or counterfactuals.
- External disclosure.
- Production prior-policy claim from freezing `phi_y`.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does package-local `phi_y` removal repair the reduced dynamic covariance/Hessian failure? |
| baseline/comparator | D56G `d56g_w50_m4cov_mode.mat`: finite `xparam1`, nonfinite `hh`, `phi_y` at lower bound. |
| primary criterion | Parser pass, Dynare exit 0, `_mode.mat`, finite active `xparam1`, finite/PD `hh`. |
| veto diagnostics | Source edits, parameter-count mismatch, missing mode, nonfinite/non-PD `hh`, posterior overclaim. |
| explanatory diagnostics | Logs, manifest, mode inspection, nonfinite row localization, comparison to D56G. |
| not concluded | No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence, shocks/counterfactuals. |
| preserving artifact | This D56H package. |

## Closest-Known-Answer Delta Check

Required record:

```text
closest_known_answer_delta_record.md
```

The worker must not expand to broad prior redesign, candidate rewriting, or new
branch creation before this record is complete or a no-close-analogue certificate
is written.

## Node Discovery Protocol

| class | definition |
| --- | --- |
| `EXPAND_NOW` | Directly blocks or materially repairs this covariance objective inside the same evidence contract. |
| `RECORD_AND_DEFER` | Relevant but not needed for this covariance objective. |
| `STOP_AND_ESCALATE` | Requires source edits, scientific prior-policy decision, posterior runtime, private/external action, or final truth claim. |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | `progress_ledger.md` start row |
| after variant build | manifest and projected mode inspection |
| after parser/runtime | stage summary and logs |
| after mode inspection | mode inspection JSON/TSV |
| close | close record and senior-PI readout |

## Supervisor Review Requirements

Supervisor must inspect the manifest, projected parameter counts, logs, mode
inspection, and claim boundaries before any successor gate.

## Close Requirements

Final close must include artifact manifest, decision table, node disposition,
evidence-contract status, non-claims, next frontier, and senior-PI readout.
