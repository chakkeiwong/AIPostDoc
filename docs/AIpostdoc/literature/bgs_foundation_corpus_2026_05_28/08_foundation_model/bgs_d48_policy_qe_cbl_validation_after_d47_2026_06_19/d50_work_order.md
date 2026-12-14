# D50 Supervised Work Order

Date: 2026-06-19

Work order ID: `BGS-D50-ACTIVATED-QE-PYDSGE-FOUR-LANE-20STEP`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: command-level `timeout 7200`, inside the already authorized
supervised BGS debugging run.

## Objective

Run a bounded 20-step four-lane pydsge mechanics continuation pilot for the
D49 package-local benchmark and activated L68-A/L68-B variants.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` or honest executable-family endpoint |
| current board state | D47 matched L68-A/L68-B 5-step mechanics passed; D48-B four-lane 5-step mechanics passed; D49 four-lane 10-step mechanics passed. |
| winning line | A 20-step pass closes the current short-runtime mechanics ladder and supports a separate posterior/counterfactual authorization packet if desired. |
| current move value | Tests whether the four-lane family remains mechanically stable at the next bounded stored-backend rung. |

## Allowed Work

- Reuse D48-B/D49 package-local YAML/data variant construction logic.
- Verify source hashes and declared local-variant diffs.
- Load all four pydsge lanes in `bgs-pydsge-py38`.
- Collect 108 starts finite across all four lanes, with at most 512 attempts.
- Run exactly 20 stored sampler steps for each lane if the common-start gate
  passes.
- Write result JSON, common-start/rejected-start tables, backend summary,
  close record, and senior-PI readout.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion or branch demotion.
- No external disclosure.
- No posterior, convergence, shock-extraction, counterfactual, or final-model
  claim.
- No benchmark endogenous-QE validation, QE-transmission, headline QE,
  pydsge-Dynare equivalence, branch truth, or final BGS model claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can all four D49 lanes survive exactly 20 stored pydsge mechanics steps? |
| baseline/comparator | D49 four-lane 10-step pass. |
| primary criterion | 108 common finite starts; four 20-step readable backends; shape `20 x 108 x 54`; all stored log probabilities finite; nonzero accepted moves in every lane; source hashes unchanged. |
| veto diagnostics | source edit, unexpected diff, setup mismatch, finite-start failure, backend unreadable, shape mismatch, nonfinite stored log probability, zero accepted moves, timeout, overclaiming. |
| explanatory diagnostics | common/rejected start tables, backend summaries, accepted-move counts, log-prob summaries, compatibility shim report. |
| not concluded | no posterior, convergence, counterfactual, shock extraction, benchmark endogenous-QE validation, QE transmission validation, pydsge-Dynare equivalence, branch truth, final BGS model, or headline QE claim. |
| preserving artifact | D48 package files under `run/d50_*`, plus `d50_close_record.md` and `senior_pi_readout.md` refresh. |

## Supervisor Review Requirements

Review the plan audit before launch, then inspect result JSON, backend summary,
source-hash status, common-start table, and non-claim boundary before accepting
a D50 verdict.

## Close Requirements

The close record must include an artifact manifest, decision table,
evidence-contract status, non-claims, and an explicit boundary: either
posterior/counterfactual authorization packet next, or executable-mechanics
synthesis next.
