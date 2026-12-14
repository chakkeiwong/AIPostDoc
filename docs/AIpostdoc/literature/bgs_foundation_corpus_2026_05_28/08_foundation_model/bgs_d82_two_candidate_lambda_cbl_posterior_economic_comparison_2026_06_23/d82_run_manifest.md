# D82 Run Manifest

Date: 2026-06-23

Objective: execute a bounded symmetric diagnostic comparison between
`lambda_CBL=0` and `lambda_CBL=0.149` restricted BGS candidates.

Plan:

`docs/plans/bgs_d82_two_candidate_lambda_cbl_posterior_economic_comparison_plan_2026_06_23.md`

Runtime policy:

- package-local copies and variants only;
- bounded Dynare/pydsge diagnostics only;
- no source YAML/data/model edits;
- no unbounded posterior/MCMC;
- no shock/counterfactual runtime before posterior gates pass.

Comparator:

- Candidate A: `lambda_CBL=0`, current-code mechanical zero.
- Candidate B: `lambda_CBL=0.149`, paper-posterior low positive anchor used by
  D75-D.

Artifacts to be written:

- `run/d82_two_candidate_build_and_diagnostics.py`
- `run/d82_two_candidate_summary.tsv`
- `run/d82_two_candidate_build_and_diagnostics_result.json`
- `d82_phase_result.md`
- `d82_gap_ledger.md`
- `senior_pi_readout_d82.md`
- `final_report_d82.md`
