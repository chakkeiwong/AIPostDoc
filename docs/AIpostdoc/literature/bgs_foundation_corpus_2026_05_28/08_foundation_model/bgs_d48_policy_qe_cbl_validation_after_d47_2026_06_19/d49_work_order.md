# D49 Supervised Work Order

Date: 2026-06-19

Work order ID: `BGS-D49-ACTIVATED-QE-PYDSGE-FOUR-LANE-10STEP`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: command-level `timeout 7200`, inside the already authorized
supervised BGS debugging run.

## Objective

Run a bounded 10-step four-lane pydsge mechanics continuation pilot for the
D48-B package-local benchmark and activated L68-A/L68-B variants.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` or honest executable-family endpoint |
| current board state | D47 matched L68-A/L68-B 5-step mechanics passed; D48-A setup/loglike passed; D48-B four-lane 5-step mechanics passed. |
| winning line | A 10-step pass would show that all four benchmark/activated lanes survive the next short-runtime mechanics rung before any posterior/counterfactual authorization packet. |
| current move value | Converts D48-B from a 5-step backend pass into a stronger short-runtime mechanics pass while preserving all non-claims. |

## Allowed Work

- Reuse D48-B package-local YAML/data variant construction logic.
- Verify source hashes and declared local-variant diffs.
- Load all four pydsge lanes in `bgs-pydsge-py38`.
- Collect 108 starts finite across all four lanes, with at most 512 attempts.
- Run exactly 10 stored sampler steps for each lane if the common-start gate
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
| question | Can all four D48-B lanes survive exactly 10 stored pydsge mechanics steps? |
| baseline/comparator | D48-B four-lane 5-step pass and D43 official-YAML 10-step pass. |
| primary criterion | 108 common finite starts; four 10-step readable backends; shape `10 x 108 x 54`; all stored log probabilities finite; nonzero accepted moves in every lane; source hashes unchanged. |
| veto diagnostics | source edit, unexpected diff, setup mismatch, finite-start failure, backend unreadable, shape mismatch, nonfinite stored log probability, zero accepted moves, timeout, overclaiming. |
| explanatory diagnostics | common/rejected start tables, backend summaries, accepted-move counts, log-prob summaries, compatibility shim report. |
| not concluded | no posterior, convergence, counterfactual, shock extraction, benchmark endogenous-QE validation, QE transmission validation, pydsge-Dynare equivalence, branch truth, final BGS model, or headline QE claim. |
| preserving artifact | D48 package files under `run/d49_*`, plus `d49_close_record.md` and `senior_pi_readout.md` refresh. |

## Supervisor Review Requirements

Review the plan audit before launch, then inspect result JSON, backend summary,
source-hash status, common-start table, and non-claim boundary before accepting
a D49 verdict or selecting a successor frontier.

## Close Requirements

The close record must include an artifact manifest, decision table,
evidence-contract status, non-claims, next frontier, and senior-PI readout.
