# D23 Policy-Binding/OBC Ladder With One-Branch Comparators Result

Date: 2026-06-18

## Summary

D23 executed the D22-selected constrained-rate/OBC diagnostic ladder on:

```text
cand_l64a_l68a_eq8a
cand_l64b_l68a_eq8a
cand_l64a_l68b_eq8a
cand_l64a_l68a_eq8b
```

The ladder used six monetary policy shocks:

```text
m130 = -1.30
m140 = -1.40
m145 = -1.45
m150 = -1.50
m175 = -1.75
m200 = -2.00
```

All 24 parser preflights exited 0. All 24 Dynare/OccBin runs exited 0. All
24 saved results extracted from `oo_.occbin.simul.piecewise` with
`EXTRACT_OK`.

## Main Tables

```text
run/command_results.tsv
run/path_signature_summary.tsv
run/lead_relative_branch_deltas.tsv
run/binding_transition_summary.tsv
```

## Main Finding

D23 shows that the constrained-rate binding transition is invariant across the
selected one-branch comparators for this diagnostic ladder:

| shock | binding-count pattern | first binding period | interpretation |
| --- | --- | --- | --- |
| `m130` | all 0 | NA | nonbinding |
| `m140` | all 0 | NA | near-threshold nonbinding |
| `m145` | all 1 | 2 | first-binding one-period case |
| `m150` | all 1 | 2 | near-threshold binding robustness |
| `m175` | all 3 | 1 | multi-period binding |
| `m200` | all 3 | 1 | stronger multi-period binding |

Clamp errors are negligible, with maximum clamp error about
`4.22e-15`.

The branch-sensitive part is not the binding count. It is the financial path:

| comparator | max financial delta vs lead | max macro delta vs lead | max capital/investment delta vs lead | max `mu_p1` delta vs lead | max `n_p1` delta vs lead |
| --- | ---: | ---: | ---: | ---: | ---: |
| `cand_l64b_l68a_eq8a` | 200.264461652 | 0.38616151641 | 2.4881103799 | 481.241989306 | 14.8578708104 |
| `cand_l64a_l68b_eq8a` | 6.266250071 | 0.02380661756 | 0.1869866727 | 6.26625007075 | 0.287893772459 |
| `cand_l64a_l68a_eq8b` | 0 | 0 | 0 | roundoff only | roundoff only |

Representative binding rows:

| shock | lead binding | L64-B binding | L68-B binding | EQ8-B binding | lead financial max | L64-B financial max |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `m140` | 0 | 0 | 0 | 0 | 105.884794814 | 277.518843856 |
| `m145` | 1 | 1 | 1 | 1 | 109.607929513 | 286.408157792 |
| `m175` | 3 | 3 | 3 | 3 | 128.301424885 | 324.198112424 |
| `m200` | 3 | 3 | 3 | 3 | 140.488763827 | 340.753225479 |

## Interpretation

D23 makes the OBC picture clearer:

- the diagnostic lower-bound adapter produces the expected threshold ladder;
- branch choices do not change the binding count or first binding period for
  the selected one-branch comparators;
- L64-B remains a major financial stress branch even when the policy constraint
  binds;
- L68-B remains a modest but real comparator;
- EQ8-B is silent under monetary policy binding shocks, consistent with D20/D21
  showing EQ8 is investment-shock specific in these diagnostics.

This is useful OBC-path evidence, but it is still diagnostic. It does not
validate policy IRFs, QE/CBL transmission, the full BGS model, or branch truth.

## Decision

```text
CLOSED_PASS_WITH_LIMITS_D23_POLICY_BINDING_OBC_LADDER_ONE_BRANCH_COMPARATORS
D23_ALL_24_PARSER_PREFLIGHTS_EXIT_0
D23_ALL_24_DYNARE_OCCBIN_RUNS_EXIT_0
D23_ALL_24_EXTRACTIONS_EXIT_OK
D23_BINDING_TRANSITION_BRANCH_INVARIANT_IN_SELECTED_SET
D23_THRESHOLD_PATTERN_NONBINDING_ONE_PERIOD_THREE_PERIOD_IDENTIFIED
D23_L64B_FINANCIAL_STRESS_PERSISTS_UNDER_BINDING_POLICY_LADDER
D23_L68B_MODEST_FINANCIAL_COMPARATOR_PERSISTS
D23_EQ8B_SILENT_UNDER_POLICY_BINDING_LADDER
D23_NEXT_BOUNDARY_COMBINED_CORNER_OBLIGATION_OR_DEBUG_REPORT_UPDATE
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Environment Notes

The usual Dynare/Octave warnings appear in `.dynare.err` logs:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception while preparing to exit
```

They are not D23 blockers because all command exits were 0 and saved-result
extraction succeeded for all 24 rows.
