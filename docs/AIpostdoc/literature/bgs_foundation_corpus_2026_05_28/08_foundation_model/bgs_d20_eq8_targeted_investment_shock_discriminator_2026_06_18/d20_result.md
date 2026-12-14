# D20 EQ8 Targeted Investment-Shock Discriminator Result

Date: 2026-06-18

## Summary

D20 ran the bounded EQ8-targeted OccBin diagnostic recommended after D19.
It used isolated package copies of the D19 base candidate files, the same
OccBin adapter pattern, and two small investment shocks:

```text
p025: e_i = 0.25
m025: e_i = -0.25
```

All 16 parser/preprocessor checks exited 0. All 16 bounded Dynare/OccBin runs
exited 0. The first extraction attempt used the wrong Dynare field
(`oo_.endo_simul`) and produced no scientific table; the same-artifact repair
uses the correct OccBin field `oo_.occbin.simul.piecewise`.

## Main Tables

```text
run/command_results.tsv
run/path_signature_summary.tsv
run/eq8_pair_delta_summary.tsv
run/eq8_group_signature_summary.tsv
```

## Main Finding

EQ8 is no longer silent when the diagnostic directly excites `eps_i`.
For every fixed L64/L68 corner and both signs of the investment shock:

```text
binding_count_delta_b_minus_a = 0
capital_investment_max_delta_b_minus_a > 0
flex_max_delta_b_minus_a > 0
financial_max_delta_b_minus_a < 0
```

The small `e_i` ladder is nonbinding for all candidates (`binding_count = 0`),
so D20 is not a ZLB policy diagnostic. It is a clean EQ8 observability
diagnostic.

Representative pair deltas:

| L64 | L68 | shock | `k_p1` delta B-A | `kf_p1` delta B-A | `mu_p1` delta B-A | financial-max delta B-A |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| A | A | `p025` | -0.0423827359 | -0.0433468688 | 0.5876252612 | -1.2413413835 |
| A | B | `p025` | -0.0423747660 | -0.0433468688 | 0.7010833202 | -1.1977495728 |
| B | A | `p025` | -0.0414654671 | -0.0433468688 | 0.0474755655 | -1.6291420178 |
| B | B | `p025` | -0.0414507808 | -0.0433468688 | 0.1050833658 | -1.5869807562 |

The `m025` rows are sign-symmetric in first-period responses.

Group averages:

| shock | EQ8 group | mean capital/investment max | mean flex max | mean financial max | binding counts |
| --- | --- | ---: | ---: | ---: | --- |
| `p025` | EQ8-A | 0.695913790353 | 0.843644736875 | 4.35317206246 | 0 |
| `p025` | EQ8-B | 0.802744257481 | 0.856408560723 | 2.93936862990 | 0 |
| `m025` | EQ8-A | 0.695913790353 | 0.843644736875 | 4.35317206246 | 0 |
| `m025` | EQ8-B | 0.802744257481 | 0.856408560723 | 2.93936862990 | 0 |

## Interpretation

D17/D19 showed that `e_r`-only monetary shocks cannot discriminate EQ8. D20
shows that this was a shock-design limitation, not evidence that EQ8 is
runtime-irrelevant. Because EQ8 changes the coefficient on `eps_i` in capital
accumulation and flex capital, an investment shock makes the branch visible.

The result preserves the source-witness hierarchy:

- EQ8-A remains BGS/YAML source-favored for planning.
- EQ8-B remains a SW/Pfeifer executable-comparator branch.
- All eight finite candidates remain live.
- No branch is pruned or certified by D20.

## Decision

```text
CLOSED_PASS_WITH_LIMITS_D20_EQ8_TARGETED_INVESTMENT_SHOCK_DISCRIMINATOR
D20_ALL_16_PARSER_PREFLIGHTS_EXIT_0
D20_ALL_16_DYNARE_OCCBIN_RUNS_EXIT_0
D20_EXTRACTION_REPAIRED_TO_OCCBIN_PIECEWISE_FIELD
D20_EQ8_OBSERVABLE_UNDER_E_I_SHOCK
D20_E_R_SILENCE_CLASSIFIED_AS_SHOCK_DESIGN_LIMITATION
D20_SMALL_E_I_LADDER_NONBINDING_FOR_ALL_CANDIDATES
D20_EQ8B_LARGER_CAPITAL_INVESTMENT_MAX_SMALLER_FINANCIAL_MAX
D20_NEXT_BOUNDARY_COMBINED_L64_EQ8_REPORT_UPDATE_OR_TARGETED_LAMBDAK_QE_CBL_DIAGNOSTIC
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

They are not D20 blockers because command exits were 0 and saved-result
extraction from `oo_.occbin.simul.piecewise` succeeded.
