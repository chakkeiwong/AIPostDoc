# BGS D56-C Dynare Mode/Covariance/Prior Protocol Plan

Date: 2026-06-20

Master row: `0.859ET-C`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56c_dynare_mode_covariance_protocol_2026_06_20/`

## Objective

Continue after D56-B with the same supervised package-local mechanism:

```text
D56B short Dynare MCMC mechanics evidence
-> D56C real Dynare mode/covariance attempt on the D56-B-quarantined surface
-> if the generated mode/covariance passes gates, short real-mode MH confirmation
-> otherwise close a precise blocker and hand off to D57 honest boundary report
```

The endpoint is not a production posterior. The endpoint is to learn whether
Dynare can produce a real mode/covariance artifact for the planning-leading
bridge, replacing the synthetic D56-B start scaffold with a Dynare-generated
mode/Hessian object.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D56-B-quarantined package-local Dynare bridge produce a finite, usable real Dynare `_mode.mat` with `xparam1`, `parameter_names`, `fval`, and positive-definite `hh`? |
| baseline/comparator | Baseline is D56-B `d56b_mcmc.mod`, which ran 120 finite synthetic-scaffold MH draws but was vetoed for posterior interpretation because its start/covariance was synthetic. Comparator context is the D56-A likelihood smoke and D56-B mechanics rung; D56-C does not compare posterior estimates to pydsge. |
| primary criterion | PASS_WITH_LIMITS only if the D56-C `.mod` parses, the bounded mode/covariance command exits with a `_mode.mat`, `xparam1` length equals active estimated parameters, all `xparam1` and `hh` entries are finite, `hh` is square and positive definite by Cholesky, and no source YAML/data/model files are edited. |
| gated secondary criterion | Run a short confirmation MH only if the primary criterion passes. The confirmation passes mechanics-only if it uses the generated D56-C mode/covariance, exits 0 or writes interpretable chain artifacts, and preserves all non-claims. |
| veto diagnostics | Source YAML/data/model edits, parser failure, missing data columns, mode command timeout with no usable `_mode.mat`, nonfinite `xparam1`/`hh`, non-positive-definite `hh`, parameter-count mismatch, unclassified Dynare crash, branch/final-model overclaim, shock/counterfactual runtime, or production posterior/MCMC. |
| explanatory diagnostics | Dynare equation count, initial and final minus log posterior/likelihood text, optimizer warnings, parameter-at-bound messages, mode file variable inventory, Hessian shape/finite/Cholesky status, result `.mat` files, short-MH acceptance text if gated, and elapsed time. |
| not concluded | no posterior validity, convergence, parameter estimate, branch truth, final BGS model, pydsge-Dynare equivalence, shock extraction, counterfactual, QE/CBL headline, or production prior/mode policy. |
| preserving artifact | D56-C work order, package-local `.mod`/data, parser/runtime logs, mode/covariance inspection note, node cards if needed, supervisor review, close record, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | D56-C starts from the accepted D56-B package-local bridge and keeps the same `theta`/`pac` quarantine. It changes only the D56-C local copy from synthetic-start MH to Dynare-generated mode/covariance. |
| proxy promotion | A real `_mode.mat` is necessary evidence for serious posterior work but is not sufficient for posterior validity, convergence, parameter estimates, or final BGS truth. |
| missing stop condition | Stop or close blocker if parser fails, mode run times out without usable artifact, `hh` is nonfinite/non-PD, parameter names mismatch, or a fix would require source/model edits or a new scientific prior policy. |
| unfair comparison | Do not compare D56-C mode values or short-MH artifacts against pydsge as posterior equivalence. D56-C answers only the Dynare mode/covariance gate. |
| hidden assumptions | `mode_compute=5` is a Dynare optimizer route observed in local Dynare source; the command timeout, not unverified optimizer syntax, bounds runtime. Keeping `theta`/`pac` frozen is a bridge quarantine inherited from D56-B, not a production prior decision. |
| artifact mismatch | The artifact must answer whether a real mode/covariance object exists and is usable; a readable blocker is success-with-limits if it prevents fake posterior claims. |

Verdict: execute D56-C only as a bounded mode/covariance gate with a gated
short-MH confirmation if the real covariance passes.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| inherit D56-B `theta` freeze | D56-B close record and D56-A warning | Keeps known warning quarantine while isolating mode/covariance blocker | Real posterior surface may require a reviewed prior treatment for `theta` | grep active estimated block and runtime warnings | bridge quarantine hypothesis |
| inherit D56-B `pac` freeze | D56-B close record and D56-A warning | Keeps warning quarantine while avoiding a new prior-policy choice in D56-C | Real posterior surface may require different support/prior treatment for `pac` | grep active estimated block and runtime warnings | bridge quarantine hypothesis |
| `mode_compute=5` | Dynare source inspection: `mode_compute=5` uses `newrat` and saves `_mode.mat` with `hh` | A local Dynare route that can generate Hessian/covariance artifacts before MCMC | Optimizer may fail, stop at boundary, or produce non-PD Hessian | bounded runtime log and `_mode.mat` inspection | diagnostic optimizer choice |
| `cova_compute=1` | Dynare default/source inspection | Forces Hessian/covariance availability needed to replace D56-B synthetic scaffold | Non-PD Hessian blocks serious MCMC | Cholesky check on `hh` | required diagnostic choice |
| `mh_replic=0` for mode stage | D56-A smoke pattern and D56-C question | Prevents accidental posterior/MCMC run before mode/covariance gate | No chain evidence in mode stage | logs and absence/presence of Metropolis artifacts | boundary choice |
| `timeout 900` mode command | supervised runtime discipline | Bounded enough for local mode attempt while preventing unbounded optimizer run | Timeout may be too short for true mode search | timeout exit and partial logs | convenience/runtime guard |
| short confirmation `mh_replic=120` only after gate | D56-B mechanics scale | Confirms the real mode/covariance can initialize MH without production claims | Too short for convergence/posterior inference | finite chain/log-kernel inspection | mechanics-only confirmation |

## Required Artifacts

| artifact | role |
| --- | --- |
| `d56c_work_order.md` | supervised work order |
| `local_inputs/d56c_mode.mod` | package-local D56-C mode/covariance bridge |
| `local_inputs/BGS_est_data_d56c.csv` | package-local data copy inherited from D56-B |
| `d56c_preflight.md` | source-hash, prior-quarantine, and parser preflight |
| `run/logs/` | parser/runtime/inspection logs |
| `dynare_mode_covariance_result.md` | result note or blocker classification |
| `node_cards/` | node cards for fixable blockers or deferred discoveries |
| `supervisor_review.md` | supervisor review |
| `d56c_close_record.md` | close record |
| `senior_pi_readout_d56c.md` | senior-PI readout |

## Allowed Work

- Create package-local D56-C copies/variants only.
- Keep the D56-B `theta`/`pac` quarantine.
- Run parser/preprocessor checks.
- Run one bounded Dynare mode/covariance command with timeout.
- Inspect local logs and generated mode/result artifacts.
- If and only if `hh` is finite and positive definite, run one bounded short MH
  confirmation using the generated D56-C mode/covariance artifact.
- Record fixable blockers as node cards and repair only within the package-local
  D56-C evidence contract.

## Forbidden Work

- No source YAML/data/model edits.
- No long or production posterior/MCMC.
- No prior-policy change beyond the inherited D56-B quarantine unless a later
  plan authorizes it.
- No shock extraction, counterfactual, QE headline, or final-model runtime.
- No branch deletion/demotion or branch truth claim.
- No pydsge-Dynare equivalence claim.

## Execution Ladder

1. Patch master row `0.859ET-C` and create this plan.
2. Create D56-C package-local `.mod` and data copy from D56-B.
3. Patch D56-C `.mod` to remove synthetic `mode_file`, set
   `mode_compute=5`, `cova_compute=1`, and `mh_replic=0`.
4. Write work order and preflight.
5. Run parser/preprocessor.
6. Run bounded Dynare mode/covariance.
7. Inspect `_mode.mat`: names/counts, `xparam1`, `fval`, `hh`, finiteness,
   and Cholesky positive definiteness.
8. If gated, create a package-local confirmation `.mod` using the generated
   mode file and run one bounded short MH confirmation.
9. Inspect artifacts and close with a pass-with-limits or precise blocker.

## Stop Conditions

```text
D56C_MODE_COVARIANCE_PASS_WITH_LIMITS
D56C_MODE_FILE_MISSING_OR_INCOMPLETE
D56C_MODE_HESSIAN_NONFINITE_OR_NON_PD
D56C_MODE_PARAMETER_MISMATCH
D56C_PARSER_BLOCKED
D56C_SHORT_MH_CONFIRMATION_PASS_WITH_LIMITS
D56C_SHORT_MH_CONFIRMATION_BLOCKED_WITH_REAL_MODE
D56C_REQUIRES_REVIEWED_PRIOR_POLICY
D56C_RUNTIME_CRASH_UNCLASSIFIED
true_permission_runtime_model_authoring_boundary
```

## Non-Claims

D56-C is not posterior validity, convergence, parameter evidence, branch truth,
final-model certification, pydsge-Dynare equivalence, shock extraction,
counterfactual authorization, or QE headline validation.
