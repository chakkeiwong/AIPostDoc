# D19 All-Eight OccBin Interaction Ladder With L64 Hotspot Result

Date: 2026-06-18

## Summary

D19 ran the bounded all-eight OccBin interaction ladder recommended by D18.
It used isolated package copies of the D6 candidate files, the D17 adapter
pattern, and the D15 scaling contract.

All 16 parser/preprocessor checks exited 0. All 16 bounded Dynare/OccBin runs
exited 0.

## Main Tables

```text
run/command_results.tsv
run/path_signature_summary.tsv
run/l64_group_signature_summary.tsv
run/interaction_delta_summary.tsv
```

## Main Finding

The D17 L64 hotspot persists across all L68/EQ8 corners.

Average group signatures:

| shock | L64 group | mean `mu/abs(shock)` | mean `n/abs(shock)` | mean financial max | binding counts |
| --- | --- | ---: | ---: | ---: | --- |
| `m145` | L64-A | 77.2505473287 | 13.8037752535 | 112.013293627 | 1 |
| `m145` | L64-B | 199.861988989 | 7.5000635140 | 289.799884034 | 1 |
| `m175` | L64-A | 74.9470325814 | 13.3211659896 | 131.157307017 | 3 |
| `m175` | L64-B | 187.602251899 | 7.2114228669 | 328.303940824 | 3 |

For every fixed L68/EQ8 corner and shock:

```text
binding_count_delta_b_minus_a = 0
mu_per_abs_shock_delta_b_minus_a > 0
n_per_abs_shock_delta_b_minus_a < 0
```

The L64-B `mu/abs(shock)` increase is about `111.94` to `123.29` depending on
shock and L68/EQ8 stratum. The `n/abs(shock)` change is about `-5.97` to
`-6.45`.

## Interpretation

D19 strengthens the D18 conclusion: the L64-B printed-positive branch is a
dynamic financial stress branch, not an innocuous notation variant. The effect
is robust to the L68 and EQ8 finite corners under the monetary-shock OccBin
diagnostic.

This still does not prove L64-A as source truth. It says the final report and
next debugging frontier should treat L64 as the dominant dynamic ambiguity:

- L64-A remains planning-leading but not source-certified.
- L64-B remains retained as printed-source stress branch.
- L64-C remains a source-boundary fallback.
- EQ8 remains poorly tested by `e_r`-only shocks.

## Decision

```text
CLOSED_PASS_WITH_LIMITS_D19_ALL_EIGHT_OCCBIN_INTERACTION_LADDER_L64_HOTSPOT
D19_ALL_16_PARSER_PREFLIGHTS_EXIT_0
D19_ALL_16_DYNARE_OCCBIN_RUNS_EXIT_0
D19_L64_HOTSPOT_PERSISTS_ACROSS_L68_EQ8_CORNERS
D19_L64B_LARGER_MU_SMALLER_N_BINDING_UNCHANGED
D19_EQ8_STILL_NOT_DISCRIMINATED_BY_E_R_ONLY_DIAGNOSTIC
D19_NEXT_BOUNDARY_DEBUG_REPORT_UPDATE_OR_EQ8_TARGETED_SHOCK_DISCRIMINATOR
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Environment Notes

The usual Dynare/Octave warnings appear in logs:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception while preparing to exit
```

They are not D19 blockers because command exits were 0 and saved-result
extraction succeeded.
