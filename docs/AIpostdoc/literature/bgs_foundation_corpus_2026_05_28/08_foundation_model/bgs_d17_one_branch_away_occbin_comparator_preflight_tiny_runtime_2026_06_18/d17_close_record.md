# D17 Close Record

Date: 2026-06-18

## Verdict

```text
CLOSED_PASS_WITH_LIMITS_D17_ONE_BRANCH_AWAY_OCCBIN_COMPARATOR
D17_ALL_EIGHT_PARSER_PREFLIGHTS_EXIT_0
D17_ALL_EIGHT_DYNARE_OCCBIN_RUNS_EXIT_0
D17_BINDING_COUNTS_MATCH_ACROSS_ONE_BRANCH_COMPARATORS
D17_EQ8_NOT_DISCRIMINATED_BY_E_R_ONLY_DIAGNOSTIC
D17_L68_MODEST_DYNAMIC_SIGNATURE_SHIFT
D17_L64_MAJOR_FINANCIAL_SIGNATURE_SHIFT
D17_NEXT_BOUNDARY_L64_SOURCE_TIMING_AND_FINANCIAL_SIGNATURE_EXPLANATION
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Close Summary

D17 moved the debug effort from isolated planning-leading candidate checks to
a real branch comparison. The one-branch-away comparator did not change ZLB
binding counts, but it did isolate dynamic branch pressure:

- EQ8 is silent under these `e_r`-only diagnostics;
- L68 moves magnitudes modestly;
- L64 produces a major financial signature shift.

The next justified step is not candidate pruning. It is a source-and-dynamic
explanation of the L64 signature: why the printed positive-sign branch creates
much larger `mu` and lower `n` ratios, and whether source/code/timing evidence
favors treating that as a stress comparator rather than the planning lead.

Next boundary:

```text
BGS_D18_L64_SOURCE_TIMING_AND_FINANCIAL_SIGNATURE_EXPLANATION
```

## Non-Claims

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
