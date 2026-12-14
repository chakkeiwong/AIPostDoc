# D6 Result

Date: 2026-06-18

## Verdict

```text
BGS_EIGHT_CANDIDATE_D6_COMPARATOR_RERUN_COMPLETE_WITH_LIMITS
D6_ALL_EIGHT_FINITE_CANDIDATES_ACCEPTED_AFTER_ONE_CLEAN_RETRY
D6_SEVEN_DIRECT_DYNARE_EXIT_0
D6_ONE_INITIAL_RUNTIME_PACKAGING_CRASH_EXIT_139_REPAIRED_BY_CLEAN_RETRY
D6_ALL_ACCEPTED_RUNS_PARSER_EXIT_0
D6_ALL_ACCEPTED_RUNS_DYNARE_EXIT_0
D6_ALL_ACCEPTED_RUNS_RESIDUALS_ZERO
D6_ALL_ACCEPTED_RUNS_STEADY_OUTPUT_PRESENT
D6_ALL_ACCEPTED_RUNS_RANK_CONDITION_VERIFIED
D6_ALL_ACCEPTED_RUNS_MODEL_DIAGNOSTICS_NO_OBVIOUS_PROBLEMS
NO_CANDIDATE_ELIMINATED_BY_D6_RUNTIME_DIAGNOSTICS
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```

## Summary

| result | count |
| --- | --- |
| finite candidates tested | 8 |
| direct Dynare exit 0 | 7 |
| clean retry accepted after initial exit 139 | 1 |
| accepted parser pre/post exits 0 | 8 |
| accepted Dynare exits 0 | 8 |
| accepted runs with 79 Dynare equations | 8 |
| accepted runs with 75 printed tagged residual rows all zero | 8 |
| accepted runs with 12 unstable eigenvalues for 12 forward-looking variables | 8 |
| accepted runs with verified rank condition | 8 |
| accepted runs with no-obvious-problems model diagnostics | 8 |

## Interpretation

D6 does not prune the finite candidate family. It confirms that the D6 diagnostic ladder cannot
choose among the eight retained authorable branch combinations.

The next scientific move should be source/economic/dynamic-signature discrimination or an honest
finite-family report update. D6 alone is not a reason to declare a unique corrected BGS model.

