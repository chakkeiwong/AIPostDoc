# D17 One-Branch-Away OccBin Comparator Result

Date: 2026-06-18

## Summary

D17 executed the branch-preserving one-branch-away OccBin comparator authorized
by D16. It used isolated copies only, transferred the D9-D12 lower-bound
adapter mechanically, ran parser/full-preprocessor preflight, and then ran the
tiny declared D17 runtime set:

```text
candidates: lead plus EQ8, L68, L64 one-branch flips
shocks: m145 = -1.45, m175 = -1.75
horizon/check-ahead: 32/32
```

All eight isolated parser/preprocessor checks exited 0. All eight bounded
Dynare/OccBin runs exited 0.

## Main Tables

```text
run/command_results.tsv
run/path_signature_summary.tsv
run/lead_relative_branch_deltas.tsv
```

## Main Finding

D17 gives a useful branch signal without selecting a final BGS model.

| branch isolated | D17 diagnostic signature |
| --- | --- |
| EQ8 | `cand_l64a_l68a_eq8b` is numerically identical to the lead under `e_r`-only D17 diagnostics. This shock class does not discriminate EQ8-A from EQ8-B. |
| L68 | `cand_l64a_l68b_eq8a` has the same binding pattern but modestly larger macro/financial magnitudes. |
| L64 | `cand_l64b_l68a_eq8a` has the same binding pattern but a dramatically different financial signature: `mu/abs(shock)` jumps from about `75.59` to `197.52` at `m145` and from about `73.32` to `185.26` at `m175`, while `n/abs(shock)` falls from about `13.73` to `7.28` at `m145` and from about `13.25` to `7.00` at `m175`. |

All four candidates have the same binding counts:

```text
m145: 1 binding period
m175: 3 binding periods
```

Clamp errors remain numerical zero.

## Interpretation

D17 does not prune candidates, but it changes the debugging priority:

1. EQ8 is not tested by `e_r`-only D17 paths. A future EQ8 discriminator needs
   an investment-shock or capital-law-focused diagnostic, not another monetary
   shock.
2. L68 matters, but the first D17 signature is modest.
3. L64 is the live dynamic-signature hotspot. The printed-C.75 positive-sign
   branch produces much larger `mu` and different bank-net-worth scaling under
   the same shocks. This does not prove L64-A is correct, but it makes L64 the
   next branch to explain from source algebra and official-code timing.

## Decision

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

## Environment Notes

Dynare/Octave emitted the known environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception while preparing to exit
```

These are not treated as D17 blockers because every parser and Dynare command
exited 0 and saved result files were extracted successfully.
