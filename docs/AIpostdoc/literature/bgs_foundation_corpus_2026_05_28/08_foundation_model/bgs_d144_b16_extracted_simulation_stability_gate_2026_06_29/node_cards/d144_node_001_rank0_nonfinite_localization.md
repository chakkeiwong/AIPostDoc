# D144 Node 001: Rank-0 Nonfinite Localization

Verdict:
`D144_B16_EXTRACTED_BASELINE_SIMULATION_BLOCKED_WITH_FIRST_NONFINITE_LOCATION`.

The top B16 posterior draw extracts finite `pars/init/resid`, but baseline
simulation first becomes nonfinite at time index `141`, state
`excess_return_b`. The next node should inspect the one-step financial
transition from time `140` to `141`.

