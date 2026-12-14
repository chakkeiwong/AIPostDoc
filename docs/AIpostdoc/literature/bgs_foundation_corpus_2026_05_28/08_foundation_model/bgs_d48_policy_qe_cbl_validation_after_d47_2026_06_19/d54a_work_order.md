# D54-A Work Order

Date: 2026-06-19

Work order ID: `BGS-D54A-DUAL-OUTPUT-4H-POSTERIOR-LADDER`

Supervisor: Codex

Worker: Codex local bounded worker

Plan:
`docs/plans/bgs_d54a_dual_output_4h_posterior_ladder_and_final_report_gap_execution_plan_2026_06_19.md`

## Objective

Run the D54-A dual-output block:

1. execute a two-lane benchmark 100-step pydsge posterior/convergence ladder
   rung for L68-B official YAML comparator and L68-A planning-leading branch;
2. produce a final-report task/blocker matrix for D55-D57 regardless of pass,
   fail, or timeout.

## Allowed Work

- Use package-local YAML/data copies only.
- Use benchmark lanes `l68b_benchmark` and `l68a_benchmark` only.
- Collect 108 common finite starts.
- Run exactly 100 stored pydsge steps per lane under the D54-A runner.
- Write package-local HDF backends, JSON/TSV diagnostics, progress ledger, close
  record, and final-report gap matrix.

## Forbidden Work

- No source YAML/data/model edits.
- No activated-lane benchmark evidence.
- No branch deletion or demotion.
- No shock extraction or counterfactual runtime.
- No production posterior, convergence, parameter-estimate, QE headline,
  pydsge-Dynare equivalence, branch truth, or final BGS-model claim.

## Evidence Contract

Primary runtime question: Can both benchmark lanes produce readable 100-step
stored backends with finite log-probabilities and nonpathological movement?

Primary decision-output question: What remaining D55-D57 tasks and blockers are
implied by the observed D54-A outcome?

## Exact Command

```bash
timeout 14400 conda run -n bgs-pydsge-py38 python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d48_policy_qe_cbl_validation_after_d47_2026_06_19/run/d54a_dual_output_100step_posterior_ladder.py
```

## Required Artifacts

```text
run/d54a_dual_output_100step_result.json
run/d54a_progress_ledger.md
run/d54a_common_finite_start_table.tsv
run/d54a_rejected_start_table.tsv
run/d54a_branch_backend_summary.tsv
run/d54a_posterior_ladder_diagnostics.tsv
run/output/d54a_l68b_benchmark_100step_sampler.h5
run/output/d54a_l68a_benchmark_100step_sampler.h5
d54a_source_copy_hash_audit.tsv
d54a_declared_variant_diffs.md
d54a_final_report_gap_matrix.md
d54a_result.md
d54a_close_record.md
senior_pi_readout_d54a.md
```

## Stop Conditions

Stop and close if a veto fires, if the timeout fires, if source hashes change,
if the runner cannot preserve package-local-only scope, or if both outputs are
written.
