# D56D-D57 Supervised Timed Worker Work Order

Date: 2026-06-20

Work order ID: `BGS-D56D-D57-SUPERVISED-PRIOR-IDENTIFICATION-MATCHING-REPORT`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: authorized 8 hours; individual runtime commands must be bounded with
`timeout` or a documented equivalent.

## Objective

Advance the final debugged-candidate-model board state after D56-C by building a
package-local Dynare-pydsge matching harness, testing reviewed boundary repair
diagnostics for the D56-C real-mode Hessian failure, and closing with a final
resolved-or-blocked report.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` or `honest_non_identifiability_report` |
| current board state | D56-C produced a real Dynare mode with finite `xparam1` but nonfinite `hh`; D55 aligned pydsge and Dynare only at component level. |
| winning line | Keep the pydsge and Dynare evidence classes separate, repair or localize the Dynare covariance blocker, and state exactly what remains before shock/counterfactual/final claims. |
| current move value | This move determines whether the BGS package can move from mechanics-only evidence to a credible matched diagnostic report, or must close as blocked with named prior/identification gaps. |

## Allowed Work

- Create package-local copies, variants, scripts, and reports only.
- Inspect D55, D54-A, D56-A/B/C artifacts and local `.mod`/YAML/data files.
- Build and run a package-local matching harness for parameters, observables,
  data columns, prior supports, mode bounds, and evidence-class mismatches.
- Create node cards for `rho_g`, `lamb_cbl`, and any directly blocking
  matching/identification node.
- Run bounded Dynare parser/mode/likelihood diagnostics for reviewed
  package-local variants.
- Run bounded pydsge setup/loglike matching diagnostics if the local environment
  is available and the command remains inside the evidence contract.
- Continue across subgates while safe next phases remain inside the authorized
  objective.
- Request or use bounded read-only Claude review if useful.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion/demotion or branch truth claim.
- No unbounded posterior/MCMC, production MCMC, shock extraction, or
  counterfactual runtime.
- No external disclosure unless separately approved through a bounded
  read-only review prompt.
- No final BGS truth, QE/CBL headline, posterior validity, convergence, or
  pydsge-Dynare equivalence claim unless a later stronger gate passes.
- No silent conversion of diagnostic prior/identification variants into
  production priors.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can D56-C's real-mode covariance failure be repaired or localized by package-local prior/identification diagnostics, and can a concrete Dynare-pydsge matching harness support the final report? |
| baseline/comparator | Baseline is D56-C. Comparators are D55 component-alignment outputs, D54-A pydsge L68-A/L68-B mechanics, and D56-C Dynare bridge artifacts. |
| primary criterion | Harness and diagnostics must classify parameter/data/observable/prior boundary matches and either produce a finite usable repaired mode/covariance or an exact blocker. |
| veto diagnostics | Source edits, unbounded runtime, branch demotion, external disclosure, missing hashes, unclassified parser/runtime failure, nonfinite `xparam1`/`hh`, non-PD covariance, parameter-count mismatch, or overclaim. |
| explanatory diagnostics | Source hashes, parameter/prior support table, observable/data table, mode-to-bound table, Hessian nonfinite localization, parser/runtime logs, pydsge setup/loglike status, and mismatch ledger. |
| not concluded | no final BGS model, branch truth, posterior validity, convergence, parameter estimates, shock extraction, counterfactual, QE/CBL headline, or pydsge-Dynare equivalence. |
| preserving artifact | This work order, progress ledger, harness outputs, logs, node cards, supervisor review, close record, and senior-PI readout. |

## Node Discovery Protocol

The worker may create node proposal cards only. Expansion requires supervisor
classification as `EXPAND_NOW`, `RECORD_AND_DEFER`, or `STOP_AND_ESCALATE`.

| class | definition |
| --- | --- |
| `EXPAND_NOW` | Directly blocks or materially repairs the D56D-D57 objective inside this evidence contract. |
| `RECORD_AND_DEFER` | Relevant to later BGS work but not needed for current D56D-D57 endpoint. |
| `STOP_AND_ESCALATE` | Crosses source edits, external disclosure, long posterior, shock/counterfactual, branch truth, irreversible state, or PI scientific-choice boundary. |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | `progress_ledger.md` row and source inventory |
| every phase or 30-60 minutes | progress ledger row and phase artifact update |
| node found | node proposal card |
| runtime attempted | command/log row and bounded diagnostic note |
| end | supervisor review, close record, senior-PI readout |

## Supervisor Review Requirements

Before continuing or closing, the supervisor must inspect artifact existence,
hash/provenance rows, node cards, parser/runtime exits, boundary checks, and
non-claims. Any node expanded inside the run must have a visible supervisor
disposition.

## Close Requirements

The final close must include an artifact manifest, decision table, node-card
disposition, evidence-contract status, non-claims, exact next frontier, and
senior-PI readout.
