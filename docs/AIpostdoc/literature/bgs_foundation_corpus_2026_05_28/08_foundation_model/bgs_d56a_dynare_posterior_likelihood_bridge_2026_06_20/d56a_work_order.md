# D56-A Supervised Timed Worker Work Order

Date: 2026-06-20

Work order ID: `BGS-D56A-DYNARE-POSTERIOR-LIKELIHOOD-BRIDGE`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: safe staged execution; stop at the bridge verdict or true boundary.

## Objective

Construct and, if gated, smoke-test a package-local Dynare likelihood/posterior
surface for the planning-leading `cand_l64a_l68a_eq8a` candidate.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | final debugged candidate model or honest final-boundary report |
| current board state | D55 component alignment passed with limits; full pydsge-Dynare equivalence failed because Dynare lacks a likelihood/posterior surface. |
| winning line | D56-A either creates a comparable Dynare likelihood-smoke evidence surface, or gives D57 a precise reason why Dynare posterior evidence remains unavailable. |
| current move value | Converts a vague "run Dynare posterior" idea into a staged package-local bridge with stop conditions. |

## Allowed Work

- Generate package-local Dynare bridge `.mod` and comma-delimited data copy.
- Add observable variables, measurement equations, `varobs`, `shocks`,
  `estimated_params`, and `estimation(... mh_replic=0 ...)` to the local bridge.
- Run parser/preprocessor checks.
- Run one bounded `mh_replic=0` Dynare estimation smoke if preflight passes.
- Record node cards for fixable bridge blockers.

## Forbidden Work

- No source YAML/data/model edits.
- No full MCMC, no long posterior run, no shock extraction, no counterfactuals.
- No branch demotion or final model claim.
- No economic equation repairs outside a package-local bridge, and no silent
  repair of branch-defining rows.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Dynare be given a package-local likelihood/posterior surface comparable enough to pydsge D54-A for a first smoke test? |
| baseline/comparator | D54-A pydsge L68-A benchmark surface and D5 Dynare structural candidate. |
| primary criterion | Generated bridge parses, maps 11 observables to data, has shock variances and priors, and bounded `mh_replic=0` smoke exits with interpretable logs. |
| veto diagnostics | parser failure, missing data columns, invalid prior syntax, steady/check failure before estimation, estimation crash without interpretable bridge blocker, or any out-of-scope runtime. |
| explanatory diagnostics | data rows/missing counts, measurement equation count, prior translation counts, warnings, and first error anchors. |
| not concluded | no posterior validity, convergence, parameter estimates, final BGS model, pydsge-Dynare equivalence, shock/counterfactual, or QE headline. |
| preserving artifact | D56-A bridge package and close record. |

## Node Discovery Protocol

| class | definition |
| --- | --- |
| `EXPAND_NOW` | directly blocks or repairs the D56-A bridge inside the same evidence contract |
| `RECORD_AND_DEFER` | relevant but not needed for bridge smoke |
| `STOP_AND_ESCALATE` | source/model edit, branch choice, long posterior, or PI scientific-choice boundary |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | work order |
| generation | bridge `.mod`, data copy, manifest |
| preflight | `dynare_posterior_bridge_preflight.md` |
| runtime if gated | parser/runtime logs and smoke result |
| close | supervisor review, close record, senior-PI readout |

## Supervisor Review Requirements

Supervisor must review the generated bridge manifest and preflight before any
bounded Dynare smoke. If a bridge blocker is discovered, classify it as
`EXPAND_NOW`, `RECORD_AND_DEFER`, or `STOP_AND_ESCALATE`.

## Close Requirements

Close with artifact manifest, decision table, node disposition, evidence status,
non-claims, and exact next frontier.
