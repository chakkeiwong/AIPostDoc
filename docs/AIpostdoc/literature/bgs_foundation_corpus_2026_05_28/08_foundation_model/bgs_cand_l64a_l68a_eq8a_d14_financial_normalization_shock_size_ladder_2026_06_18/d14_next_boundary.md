# D14 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D15_FINANCIAL_PATH_SCALING_CONTRACT_AND_READER_TABLE
```

Purpose:

```text
D14 shows that the large financial responses scale linearly in the nonbinding
shock ladder and taper smoothly in the binding region. Before any further
dynamic path plausibility or policy interpretation, write a scaling contract
and PI-readable diagnostic table format for financial paths.
```

Required D15 checks:

```text
define raw financial variable units and normalization warnings
include shock multiple relative to sig_r=0.3 in every path table
include binding classification and actual/notional policy-rate distinction
include per-abs-shock financial ratios
state when a table is diagnostic rather than policy IRF evidence
rerun or reread D12 path plausibility through the scaling contract
```

Forbidden D15 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
```

