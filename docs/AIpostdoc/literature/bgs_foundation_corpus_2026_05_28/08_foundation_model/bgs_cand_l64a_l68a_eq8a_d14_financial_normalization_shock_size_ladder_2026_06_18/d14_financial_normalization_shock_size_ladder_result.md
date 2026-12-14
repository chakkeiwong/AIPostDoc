# D14 Financial Normalization And Shock-Size Ladder Result

Date: 2026-06-18

## Summary

D14 used existing D10 and D11 saved Dynare OccBin results. It did not run new
solvers and did not edit YAML, source `.mod`, or candidate-family files.

The D14 extraction confirms that the D12 financial magnitudes are dominated by
diagnostic shock size plus source-normalized financial shadow values. In the
nonbinding region, `mu`, `nu_k`, bank net worth `n`, and leverage `lev` scale
linearly with the shock. Around and beyond the lower-bound threshold, the
responses remain monotone but per-shock ratios taper because the actual policy
rate is clamped.

## Main Evidence

Full tables:

```text
run/d10_financial_normalization_ladder.tsv
run/d11_h32_financial_normalization_ladder.tsv
```

D10 nonbinding `mu` ratio:

```text
shock -0.25 through -1.25:
max_abs(mu)/abs(shock) = 75.6319962956
binding_count = 0
```

D10 binding-region `mu` ratio:

```text
shock -1.50: max_abs(mu)/abs(shock) = 75.2728055795
shock -1.75: max_abs(mu)/abs(shock) = 73.3150999342
shock -2.00: max_abs(mu)/abs(shock) = 70.2443819137
```

D11 horizon-32 near-threshold check:

```text
shock -1.25, -1.30, -1.35, -1.40:
max_abs(mu)/abs(shock) = 75.6319962956
binding_count = 0

shock -1.45:
max_abs(mu)/abs(shock) = 75.591675526
binding_count = 1
```

## Classification

```text
CLOSED_PASS_WITH_LIMITS_D14_FINANCIAL_NORMALIZATION_SHOCK_SIZE_LADDER
D14_SAVED_RESULT_EXTRACTION_PASS
D14_NO_NEW_RUNTIME_NEEDED
D14_NONBINDING_FINANCIAL_RESPONSES_SCALE_LINEARLY_WITH_SHOCK
D14_ZLB_BINDING_REGION_MONOTONE_WITH_EXPECTED_RATIO_TAPER
D14_SCALING_CONTRACT_RECOMMENDED_BEFORE_POLICY_INTERPRETATION
D14_NO_IMMEDIATE_L64_L68_BRANCH_COMPARATOR_REQUIRED_BY_MAGNITUDE_LADDER
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Decision

D14 does not nominate immediate L64/L68 comparator runtime. The next justified
step is to write a financial-path scaling contract and diagnostic-reader table
format, then rerun a limited path-plausibility read using that contract.

This is still not policy interpretation. The shocks used to force the lower
bound are large relative to YAML `sig_r=0.3`:

```text
-0.25 shock = 0.833 sigma
-1.25 shock = 4.167 sigma
-1.45 shock = 4.833 sigma
-2.00 shock = 6.667 sigma
```

## Next Boundary

```text
BGS_CAND_L64A_L68A_EQ8A_D15_FINANCIAL_PATH_SCALING_CONTRACT_AND_READER_TABLE
```

Purpose: convert D13/D14 into a reusable path-reporting contract so future
debug steps do not rediscover the same normalization issue or accidentally
treat diagnostic lower-bound shocks as economic IRFs.

