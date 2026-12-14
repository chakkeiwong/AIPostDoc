# BGS D70 Data-Window And Filter Alignment Repair

This package diagnoses the pydsge/Dynare effective-sample mismatch left open by
D69 for the D63 and D64 finite-family candidates.

D70 is a bounded no-MCMC diagnostic. It does not claim posterior validity,
convergence, pydsge-Dynare equivalence, final BGS truth, shock extraction, or
counterfactual readiness.

Key artifacts:

| artifact | purpose |
| --- | --- |
| `run/d70_data_window_filter_alignment.py` | bounded diagnostic harness |
| `run/d70_pydsge_window_sweep.tsv` | pydsge/pandas date-window sweep |
| `run/d70_component_by_window.tsv` | pydsge components under author and repaired windows |
| `run/d70_filter_contract.tsv` | pydsge filter/data-shape contract against Dynare options |
| `run/d70_data_window_filter_alignment_result.json` | machine-readable result |
| `d70_phase_result.md` | phase close record |
| `d70_gap_ledger.md` | remaining blocker ledger |
| `senior_pi_readout_d70.md` | concise senior-PI readout |
