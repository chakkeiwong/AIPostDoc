# D47 Supervised Timed Worker Work Order

Work order ID: `BGS-D47-L68A-L68B-EXECUTABLE-BRANCH-SYNTHESIS`

Date: 2026-06-19

Supervisor: Codex

Worker: Codex local bounded worker

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Authorized Scope

Run D47 as the successor to D46. The worker may create package-local
L68-A/L68-B YAML/data copies, run bounded pydsge setup/loglike/5-step mechanics
diagnostics, write progress evidence, write node cards, and close with a
supervisor readout.

## Objective

Determine whether D46 L68-A executable evidence and D43 official L68-B
executable evidence are comparable enough to support a final-candidate gate, or
whether the honest endpoint remains a finite executable L68 family with named
blockers.

## Hard Boundaries

- No source YAML/data/model edits.
- No branch deletion.
- No external disclosure.
- No unbounded posterior/MCMC.
- No final BGS truth, pydsge-Dynare equivalence, posterior, convergence,
  counterfactual, shock-extraction, or headline QE claim.

## Required Artifacts

- `run/d47_matched_l68_comparator.py`
- `run/d47_matched_l68_comparator_result.json`
- `run/d47_common_start_logprob_table.tsv`
- `run/d47_branch_backend_summary.tsv`
- `l68a_variant_diff.md`
- `source_copy_hash_audit.tsv`
- `branch_synthesis.md`
- `supervisor_review.md`
- `senior_pi_readout.md`
- `close_record.md`
