# D56-B Supervised Timed Worker Work Order

Date: 2026-06-20

Work order ID: `BGS-D56B-SHORT-DYNARE-MCMC-MECHANICS`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: bounded single-turn execution with hard runtime timeout for the Dynare command

## Objective

Quarantine the two D56-A prior warnings and test whether the package-local
Dynare bridge can run a short MCMC mechanics rung with readable artifacts.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `honest_final_bgs_report_evidence_ladder` |
| current board state | D56-A has a package-local Dynare likelihood smoke but no Dynare MCMC mechanics evidence. |
| winning line | D56-B either produces a bounded Dynare MCMC mechanics pass-with-limits or a precise blocker explaining why serious Dynare posterior work needs a different mode/covariance/prior protocol. |
| current move value | Closes the immediate question of whether Dynare can move beyond `mh_replic=0` for the planning-leading candidate. |

## Allowed Work

- Package-local D56-B `.mod` and data copies.
- Static preflight and parser/preprocessor checks.
- One bounded Dynare MCMC mechanics command.
- Log/artifact inspection and closeout.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion, branch demotion, or branch truth claim.
- No long/production posterior, convergence, parameter estimate, shock extraction,
  counterfactual, QE headline, or final BGS model claim.
- No external disclosure.
- No mode-search or tuned covariance protocol in this work order.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D56-A Dynare estimation bridge start and persist bounded short MCMC mechanics after quarantining `theta` and `pac`? |
| baseline/comparator | D56-A `mh_replic=0` bridge and D54-A pydsge mechanics context. |
| primary criterion | Parser pass; no D56-A `theta`/`pac` prior warnings; bounded MCMC exits 0 or writes interpretable chain artifacts with a classified post-sampler blocker. |
| veto diagnostics | Parser failure, source edit, warning quarantine failure, timeout with no artifacts, unclassified crash, branch/final-model overclaim. |
| explanatory diagnostics | Equation count, initial log posterior/likelihood, warnings, Metropolis files, acceptance text, result files, elapsed time. |
| not concluded | No posterior validity, convergence, parameter estimate, final model, shock/counterfactual, QE headline, or pydsge-Dynare equivalence. |
| preserving artifact | D56-B package, logs, result note, supervisor review, close record, senior-PI readout. |

## Node Discovery Protocol

| class | definition |
| --- | --- |
| `EXPAND_NOW` | directly repairs the D56-B mechanics objective without changing source files or crossing a new runtime class |
| `RECORD_AND_DEFER` | relevant to future serious posterior work but not needed for D56-B mechanics |
| `STOP_AND_ESCALATE` | crosses source/model edits, external disclosure, long posterior, shock/counterfactual, final-model, or PI judgment boundary |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | this work order |
| preflight | `d56b_prior_warning_and_mcmc_preflight.md` |
| parser | parser logs |
| runtime | Dynare runtime logs and generated artifacts |
| end | result note, supervisor review, close record |

## Supervisor Review Requirements

Before closing, the supervisor must verify that D56-B did not edit source files,
that `theta` and `pac` are absent from the D56-B `estimated_params` active rows,
that logs are inspected for continued prior warnings, and that no posterior
validity or final-model claim is made.

## Close Requirements

The close must include an artifact manifest, decision table, evidence-contract
status, non-claims, next frontier, and senior-PI readout.

