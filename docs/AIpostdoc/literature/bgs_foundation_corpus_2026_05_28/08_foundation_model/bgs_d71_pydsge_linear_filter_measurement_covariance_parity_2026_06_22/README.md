# BGS D71 Pydsge Linear-Filter And Measurement-Covariance Parity

This package tests whether the remaining D63/D64 pydsge-Dynare log-kernel gap
after D70 is driven by filter and measurement-covariance semantics.

D71 is a bounded no-MCMC diagnostic. It does not claim posterior validity,
convergence, pydsge-Dynare equivalence, final BGS truth, shock extraction, or
counterfactual readiness.

Key artifacts:

| artifact | purpose |
| --- | --- |
| `run/d71_filter_covariance_parity.py` | bounded diagnostic harness |
| `run/d71_component_by_filter_covariance.tsv` | pydsge components by filter and covariance variant |
| `run/d71_dynare_measurement_audit.tsv` | Dynare `varobs`, shock-prior, and measurement-error audit |
| `run/d71_measurement_covariance_diag.tsv` | pydsge measurement covariance diagonals |
| `run/d71_source_covariance_evidence.tsv` | author-script covariance evidence |
| `run/d71_filter_covariance_parity_result.json` | machine-readable result |
| `d71_phase_result.md` | phase close record |
| `d71_gap_ledger.md` | remaining blocker ledger |
| `senior_pi_readout_d71.md` | concise senior-PI readout |
