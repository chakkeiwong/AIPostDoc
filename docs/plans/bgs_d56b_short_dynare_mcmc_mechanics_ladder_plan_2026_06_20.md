# BGS D56-B Short Dynare MCMC Mechanics Ladder Plan

Date: 2026-06-20

Master row: `0.859ET-B`

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

Package:
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d56b_short_dynare_mcmc_mechanics_ladder_2026_06_20/`

## Objective

After D56-A created a package-local Dynare likelihood surface, run the next
bounded Dynare rung:

```text
D56A likelihood smoke
-> D56B prior-warning quarantine
-> package-local short Dynare MCMC mechanics rung
-> close with evidence and non-claims
```

The endpoint is not a posterior estimate. The endpoint is to learn whether the
Dynare bridge can start a short MCMC, write readable mechanics artifacts, and
expose the next blocker before shock or counterfactual work.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D56-A Dynare estimation bridge start and persist a bounded short MCMC mechanics run after quarantining the two known prior warnings? |
| baseline/comparator | Baseline is D56-A `d56a_est.mod` and `BGS_est_data_d56a.csv`, which parsed and produced initial log posterior/likelihood `-75647.9258` with warnings for `theta` and `pac`. Comparator context is D54-A pydsge 100-step mechanics, but D56-B is not a posterior-quality comparison. |
| primary criterion | PASS only if a package-local D56-B `.mod` parses, no `theta`/`pac` unbounded-prior warning remains, the bounded Dynare MCMC command exits 0 or writes interpretable chain artifacts with a classified post-sampler blocker, and all outputs preserve source hashes/non-claims. |
| veto diagnostics | Source YAML/data/model edits, parser failure, missing data columns, continued `theta`/`pac` unbounded-prior warnings after quarantine, MCMC command that exceeds timeout without useful artifacts, Dynare crash with no classified blocker, branch demotion/truth claim, or shock/counterfactual runtime. |
| explanatory diagnostics | Dynare equation count, initial log posterior/likelihood, Metropolis folder contents, result `.mat` files, acceptance text if present, warnings, post-sampler summary behavior, and elapsed time. |
| not concluded | no posterior validity, convergence, parameter estimate, branch truth, final BGS model, pydsge-Dynare equivalence, shock extraction, counterfactual, QE/CBL headline, or production prior/mode policy. |
| preserving artifact | D56-B work order, package-local `.mod`/data, parser/runtime logs, preflight, mechanics result note, supervisor review, close record, and senior-PI readout. |

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | D56-B starts from the accepted D56-A bridge and records byte-identical parent hashes before package-local modification. |
| proxy promotion | A short chain, prior-variance proposal, and `mode_compute=0` are mechanics evidence only; they cannot promote posterior validity or convergence. |
| missing stop condition | Stop if parser fails, prior-warning quarantine fails, command times out without chain artifacts, or Dynare requires a serious mode/covariance protocol. |
| unfair comparison | Do not compare D56-B chain statistics to pydsge D54-A as posterior evidence; only compare evidence-class coverage. |
| hidden assumptions | Freezing `theta` and `pac` is a bridge hypothesis to remove known prior warnings. `MCMC_jumping_covariance=prior_variance` is a convenience mechanics proposal, not a tuned posterior setting. |
| artifact mismatch | The artifact must answer MCMC mechanics readiness, not final report or shock/counterfactual readiness. |

Verdict: execute D56-B only as a bounded mechanics rung.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| freeze `theta` | D56-A warning and YAML calibration `theta=0.95` | Removes known unbounded-prior warning before MCMC mechanics | Changes estimated-parameter surface versus D56-A | grep estimated block and runtime warnings | mechanics quarantine hypothesis |
| freeze `pac` | D56-A warning and YAML calibration `pac=1` | Removes known unbounded-prior warning before MCMC mechanics | Changes estimated-parameter surface versus D56-A; YAML prior mean was 2.0 | grep estimated block and runtime warnings | mechanics quarantine hypothesis |
| `mh_replic=120` | bounded mechanics rung chosen after Dynare source inspection | Enough draws to avoid obviously tiny post-summary matrices while staying short | Still far too short for convergence or posterior inference | timeout and chain-file inspection | convenience choice |
| `mh_nblocks=1` | short mechanics rung | Avoids multi-chain overhead for startup artifact test | No between-chain diagnostic possible | logs and Metropolis files | convenience choice |
| `MCMC_jumping_covariance=prior_variance` | Dynare source supports non-Hessian proposal route | Avoids requiring a mode-file/Hessian protocol in this mechanics rung | Untuned proposal can mix poorly or fail; not a serious posterior setting | parser/runtime logs | mechanics-only bridge hypothesis |
| `mh_drop=0`, `sub_draws=0`, `nodiagnostic`, `nograph` | mechanics rung | Preserve short-run artifacts and avoid posterior computations/graphics not needed for the question | Can hide diagnostics needed for inference | non-claims and result note | convenience choice |

## Required Artifacts

| artifact | role |
| --- | --- |
| `d56b_work_order.md` | supervised work order |
| `local_inputs/d56b_mcmc.mod` | package-local D56-B Dynare MCMC mechanics bridge |
| `local_inputs/BGS_est_data_d56b.csv` | package-local data copy inherited from D56-A |
| `d56b_prior_warning_and_mcmc_preflight.md` | prior-warning quarantine and static preflight |
| `run/logs/` | parser/runtime logs |
| `dynare_short_mcmc_mechanics_result.md` | result note or blocker classification |
| `supervisor_review.md` | supervisor review |
| `d56b_close_record.md` | close record |
| `senior_pi_readout_d56b.md` | senior-PI readout |

## Allowed Work

- Create package-local D56-B copies/variants only.
- Freeze `theta` and `pac` in the D56-B estimated-parameter block after recording
  the warning rationale.
- Run parser/preprocessor checks.
- Run one bounded Dynare short MCMC mechanics command with timeout.
- Inspect local logs and generated artifacts.

## Forbidden Work

- No source YAML/data/model edits.
- No long or production posterior/MCMC.
- No mode-search or tuned posterior protocol unless a later plan authorizes it.
- No shock extraction, counterfactual, QE headline, or final-model runtime.
- No branch deletion/demotion or branch truth claim.
- No pydsge-Dynare equivalence claim.

## Execution Ladder

1. Patch master row `0.859ET-B` and create this plan.
2. Create D56-B package-local `.mod` and data copy from D56-A.
3. Patch D56-B `.mod` for warning quarantine and short MCMC mechanics options.
4. Write preflight and work order.
5. Run parser/preprocessor.
6. If parser and prior-warning quarantine pass, run bounded Dynare MCMC mechanics.
7. Inspect logs/artifacts and close.

## Stop Conditions

```text
D56B_PRIOR_WARNING_QUARANTINE_BLOCKED
D56B_PARSER_BLOCKED
D56B_MCMC_MECHANICS_PASS_WITH_LIMITS
D56B_MCMC_SAMPLER_STARTED_BUT_POST_SUMMARY_BLOCKED
D56B_MCMC_REQUIRES_MODE_COVARIANCE_PROTOCOL
D56B_RUNTIME_CRASH_UNCLASSIFIED
true_permission_runtime_model_authoring_boundary
```

## Non-Claims

D56-B is not posterior validity, convergence, parameter evidence, branch truth,
final-model certification, pydsge-Dynare equivalence, shock extraction,
counterfactual authorization, or QE headline validation.
