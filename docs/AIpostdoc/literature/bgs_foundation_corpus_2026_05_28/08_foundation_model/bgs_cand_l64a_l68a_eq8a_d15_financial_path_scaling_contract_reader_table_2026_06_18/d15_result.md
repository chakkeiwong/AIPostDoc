# D15 Financial Path Scaling Contract And Reader Table Result

Date: 2026-06-18

## Summary

D15 completed the no-new-runtime scaling-contract step recommended by D14. It
used the saved D12-D14 evidence to produce a PI-readable D12 path table and a
contract for interpreting future financial-path diagnostics.

The D12 financial magnitude blocker is narrowed, not erased. The specific
large `mu`, `n`, and `lev` magnitudes in the D12 `e_r` paths are best read as
large diagnostic-shock responses of source-normalized financial variables. They
do not by themselves justify immediate NRP-011 repair, L64/L68 branch pruning,
or candidate-family pruning.

## Evidence

The D15 reader table is:

```text
run/d12_reader_scaled_path_table.tsv
```

Representative rows:

```text
m140: shock=-1.40, sigma multiple=4.6667, binding count=0,
      max_abs(mu)/abs(shock)=75.6319962956

m145: shock=-1.45, sigma multiple=4.8333, binding count=1,
      max_abs(mu)/abs(shock)=75.5916755260

m175: shock=-1.75, sigma multiple=5.8333, binding count=3,
      max_abs(mu)/abs(shock)=73.3150999342
```

D13 established that the NRP-011 denominator itself is not a large amplifier:

```text
LAMB_K/(LAMB_K-NU_K)=1.01213202621913
lamb_k=0 under e_r-only paths
```

D13 identified the real source-normalization amplifier in NRP-012:

```text
NU_K=0.0110799381576251
coefficient on current rd after division by NU_K is about -130.76
coefficient on future rk after division by NU_K is about 131.76
```

D14 established that nonbinding financial responses scale linearly with the
shock and taper smoothly when the lower bound binds.

## Decision

D15 passes with limits:

```text
CLOSED_PASS_WITH_LIMITS_D15_FINANCIAL_PATH_SCALING_CONTRACT_READER_TABLE
D15_SCALING_CONTRACT_INSTALLED
D15_D12_READER_TABLE_COMPLETED
D15_D12_FINANCIAL_MAGNITUDE_BLOCKER_NARROWED_TO_DIAGNOSTIC_SCALING_ISSUE
D15_NO_IMMEDIATE_MODEL_REPAIR_FROM_D12_FINANCIAL_MAGNITUDE
D15_NEXT_STEP_SCALED_PATH_PLAUSIBILITY_REREAD_OR_BRANCH_COMPARATOR_DECISION
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Boundary

The next debug boundary is:

```text
BGS_CAND_L64A_L68A_EQ8A_D16_SCALED_PATH_PLAUSIBILITY_REREAD_OR_BRANCH_COMPARATOR_DECISION
```

The D16 task should decide whether the scaled D12 path evidence is readable
enough to proceed to a branch-preserving comparator, or whether another
targeted no-new-runtime path reread is needed first.
