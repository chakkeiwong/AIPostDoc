# D56-C Supervised Timed Worker Work Order

Date: 2026-06-20

Work order ID: `BGS-D56C-DYNARE-MODE-COVARIANCE-PROTOCOL`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: bounded single-turn execution with hard runtime timeout for Dynare
commands

## Objective

Test whether the D56-B-quarantined package-local Dynare bridge can produce a
real Dynare mode/covariance artifact usable for later serious posterior work,
and only then attempt a short real-mode MH confirmation.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `honest_final_bgs_report_evidence_ladder` |
| current board state | D56-B proved short Dynare MH mechanics from a synthetic scaffold, but posterior interpretation is vetoed by synthetic mode/covariance and short single-chain evidence. |
| winning line | D56-C either produces a finite positive-definite real Dynare mode/covariance object and a bounded real-mode MH confirmation, or closes a precise blocker explaining why D57 must remain an honest boundary report unless a reviewed prior/mode protocol is authorized. |
| current move value | Replaces or rejects the synthetic D56-B scaffold as a basis for any future Dynare posterior ladder. |

## Allowed Work

- Package-local D56-C `.mod` and data copies.
- Static preflight and parser/preprocessor checks.
- One bounded Dynare mode/covariance command.
- Mode-file inventory and Hessian finiteness/Cholesky checks.
- One bounded short MH confirmation only if the real mode/covariance gate passes.
- Log/artifact inspection and closeout.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion, branch demotion, or branch truth claim.
- No long/production posterior, convergence, parameter estimate, shock extraction,
  counterfactual, QE headline, or final BGS model claim.
- No external disclosure.
- No new prior policy beyond D56-B `theta`/`pac` quarantine.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the D56-B-quarantined bridge produce a finite positive-definite real Dynare `_mode.mat` with `xparam1`, `parameter_names`, `fval`, and `hh`? |
| baseline/comparator | D56-B synthetic-scaffold short MH mechanics, plus D56-A likelihood smoke context. |
| primary criterion | Parser pass; bounded mode/covariance exits with usable `_mode.mat`; active parameter count matches; `xparam1`/`hh` finite; `hh` Cholesky passes; no source edits. |
| gated secondary criterion | If primary gate passes, bounded short MH uses the generated mode/covariance and writes finite chain/log-kernel artifacts or a classified blocker. |
| veto diagnostics | Parser failure, source edit, missing/incomplete mode file, nonfinite or non-PD `hh`, parameter mismatch, timeout without useful artifacts, unclassified crash, branch/final-model overclaim. |
| explanatory diagnostics | Equation count, initial/final objective, optimizer warnings, boundary messages, mode-file variables, Hessian shape/finiteness/PD status, short-MH artifacts if gated. |
| not concluded | No posterior validity, convergence, parameter estimate, final model, shock/counterfactual, QE headline, or pydsge-Dynare equivalence. |
| preserving artifact | D56-C package, logs, result note, node cards if any, supervisor review, close record, senior-PI readout. |

## Node Discovery Protocol

| class | definition |
| --- | --- |
| `EXPAND_NOW` | directly repairs the D56-C mode/covariance objective without changing source files or crossing a new runtime class |
| `RECORD_AND_DEFER` | relevant to future serious posterior work but not needed for D56-C mode/covariance |
| `STOP_AND_ESCALATE` | crosses source/model edits, external disclosure, long posterior, shock/counterfactual, final-model, or PI judgment boundary |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | this work order |
| preflight | `d56c_preflight.md` |
| parser | parser logs |
| mode runtime | Dynare mode/covariance logs and generated artifacts |
| optional confirmation | real-mode short MH logs and artifacts |
| end | result note, supervisor review, close record |

## Supervisor Review Requirements

Before closing, the supervisor must verify that D56-C did not edit source files,
that `theta` and `pac` remain absent from active estimated rows, that `_mode.mat`
was inspected mechanically if present, that short MH was gated by Hessian
positive definiteness if run, and that no posterior validity or final-model
claim is made.

## Close Requirements

The close must include an artifact manifest, decision table, evidence-contract
status, non-claims, next frontier, and senior-PI readout.
