# D48-B Supervised Work Order

Date: 2026-06-19

Work order ID: `BGS-D48B-ACTIVATED-QE-PYDSGE-BOUNDED-RUNTIME`

Supervisor: Codex

Worker: Codex local bounded worker

Time box: command-level `timeout 3600`, inside the already authorized
7-hour supervised BGS debugging run.

## Objective

Run a bounded four-lane pydsge mechanics pilot for the D48-A package-local
benchmark and activated L68-A/L68-B variants, using a common finite-start set
and stored backend checks.

## Endpoint And Winning Line

| field | value |
| --- | --- |
| endpoint advanced | `final_debugged_candidate_model` or honest executable-family endpoint |
| current board state | D47 matched L68-A/L68-B pydsge mechanics passed; D48-A four-lane activated-QE setup/loglike preflight passed. |
| winning line | If activated lanes also pass bounded stored runtime mechanics, the next frontier can compare executable policy/QE semantics without being blocked by pydsge backend viability. |
| current move value | Turns D48-A from no-MCMC smoke evidence into bounded sampler-backend evidence while preserving all non-claims. |

## Allowed Work

- Read and reuse D48-A package-local YAML/data copies.
- Verify source hashes and declared local-variant diffs.
- Load all four pydsge lanes in `bgs-pydsge-py38`.
- Collect up to 108 common finite starts across all four lanes, with at most
  512 attempts.
- Run exactly 5 stored sampler steps for each lane if the common-start gate
  passes.
- Write result JSON, common-start/rejected-start tables, backend summary,
  progress ledger, close record, and senior-PI readout.
- Create a node card only if a fixable blocker directly affects this work
  order.

## Forbidden Work

- No source YAML/data/model edits.
- No branch deletion or branch demotion.
- No external disclosure.
- No long posterior/MCMC/counterfactual/shock extraction.
- No benchmark endogenous-QE validation, QE-transmission validation, pydsge-Dynare
  equivalence, branch truth, final BGS model, or headline QE claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can all four D48-A lanes survive a fair bounded stored pydsge mechanics pilot? |
| baseline/comparator | D47 two-lane 5-step mechanics pilot; D48-A four-lane setup/loglike preflight. |
| primary criterion | 108 common finite starts; four 5-step readable backends; shape `5 x 108 x 54`; all stored log probabilities finite; nonzero accepted moves in every lane; source hashes unchanged. |
| veto diagnostics | source edit, unexpected diff, setup mismatch, finite-start failure, backend unreadable, shape mismatch, nonfinite stored log probability, zero accepted moves, overclaiming. |
| explanatory diagnostics | common/rejected start tables, backend summaries, accepted-move counts, log-prob summaries, compatibility shim report. |
| not concluded | no posterior, convergence, counterfactual, benchmark endogenous-QE validation, QE transmission validation, pydsge-Dynare equivalence, branch truth, final BGS model, or headline QE claim. |
| preserving artifact | D48 package files under `run/d48b_*`, plus `d48b_close_record.md` and `senior_pi_readout.md` refresh. |

## Checkpoint Cadence

| checkpoint | worker artifact |
| --- | --- |
| start | `d48b_work_order.md`; plan `bgs_d48b_activated_qe_pydsge_bounded_runtime_protocol_2026_06_19.md` |
| runtime | `run/d48b_activated_qe_pydsge_bounded_runtime_result.json`; progress ledger rows after inspection |
| end | `d48b_close_record.md`; refreshed `senior_pi_readout.md`; master row update |

## Supervisor Review Requirements

Review the plan audit before launch, then inspect the result JSON, backend
summary, source-hash status, common-start table, and non-claim boundary before
accepting a D48-B verdict or moving to a successor frontier.

## Close Requirements

The close record must include an artifact manifest, decision table,
evidence-contract status, node-card dispositions if any, non-claims, next
frontier, and senior-PI readout.
