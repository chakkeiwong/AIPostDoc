# D56-A Dynare Posterior Bridge Preflight

Date: 2026-06-20

Work order ID: `BGS-D56A-DYNARE-POSTERIOR-LIKELIHOOD-BRIDGE`

## Preflight Verdict Before Dynare Commands

```text
D56A_STATIC_BRIDGE_PREFLIGHT_PASS_TO_PARSER
```

The package-local bridge generator produced a Dynare estimation bridge `.mod`
and comma-delimited data copy. This permits a bounded parser/preprocessor check.
It does not yet permit full MCMC or any posterior-validity claim.

## Generated Artifacts

| artifact | status |
| --- | --- |
| `run/d56a_bridge_generator.py` | generated and syntax-checked |
| `local_inputs/cand_l64a_l68a_eq8a_d56a_estimation_bridge.mod` | present |
| `local_inputs/BGS_est_data_d56a.csv` | present |
| `run/d56a_bridge_manifest.json` | present and JSON-parseable |

## Static Gate

| gate | result | evidence |
| --- | --- | --- |
| source `.mod` preserved | PASS | source hash recorded in manifest |
| source YAML preserved | PASS | source hash recorded in manifest |
| source data preserved | PASS | source hash recorded in manifest |
| package-local bridge only | PASS | bridge files under D56-A package |
| observable variables added | PASS | 11 observable names added to `var` |
| measurement equations added | PASS | 11 `D56A measurement ...` rows |
| `varobs` added | PASS | 11 pydsge/BGS observables |
| data columns matched | PASS | no missing required observables in source data |
| data missing counts | PASS | zero missing values for required columns |
| prior rows translated | PASS_WITH_LIMITS | 54 pydsge YAML priors translated into Dynare syntax hypothesis |
| shock stderr rows | PASS_WITH_LIMITS | 11 shock stderr rows translated from YAML shock priors |
| old D5 no-estimation header repaired | PASS | D56-A header now states package-local `mh_replic=0` smoke boundary |

## Known Bridge Risks

| risk | status |
| --- | --- |
| Dynare prior syntax for all translated distributions may still fail | parser/smoke will test |
| Dynare data date-column parsing may fail | smoke will test; package-local data uses CSV comma delimiters |
| Measurement equations make observables endogenous and increase model size | intentional bridge choice, but parser/check may reveal rank/measurement issues |
| `mh_replic=0` may still require mode/likelihood machinery not configured for this model | smoke result will classify |
| OBC/ZLB semantics still absent | not part of D56-A smoke |

## Authorized Next Command Class

```text
DYNARE_PREPROCESSOR_ONLYJSON_FOR_D56A_BRIDGE
```

If parser passes, a bounded Dynare `mh_replic=0` smoke may be attempted under
the work order.

## Non-Claims

No posterior validity, convergence, parameter estimate, final BGS model,
branch truth, pydsge-Dynare equivalence, shock extraction, counterfactual, or
QE headline is claimed.
