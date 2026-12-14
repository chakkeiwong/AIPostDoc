# D24 Combined-Corner Policy-Binding Obligation Check Result

Date: 2026-06-18

## Summary

D24 ran the D23-recommended obligation check on the four reserve combined
corners:

```text
cand_l64b_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8b
```

It used the three-shock subset needed to test the D23 binding transition:

```text
m140 = -1.40  nonbinding reference
m145 = -1.45  first-binding reference
m175 = -1.75  multi-period binding reference
```

All 12 parser preflights exited 0. All 12 Dynare/OccBin runs exited 0. All
12 saved results extracted from `oo_.occbin.simul.piecewise` with
`EXTRACT_OK`.

## Main Tables

```text
run/command_results.tsv
run/path_signature_summary.tsv
run/d23_reference_comparison.tsv
run/binding_transition_summary.tsv
```

## Main Finding

All four reserve combined corners match the D23 selected-set binding transition
for the three reference shocks:

| shock | D24 binding-count pattern | D24 first-binding pattern | D23 selected-set match |
| --- | --- | --- | --- |
| `m140` | all 0 | NA | yes |
| `m145` | all 1 | period 2 | yes |
| `m175` | all 3 | period 1 | yes |

The maximum clamp error is negligible:

```text
m145 max clamp error: 5.77e-15
m175 max clamp error: 6.44e-15
```

Representative combined-corner financial maxima:

| candidate | `m140` financial max | `m145` financial max | `m175` financial max |
| --- | ---: | ---: | ---: |
| `cand_l64b_l68b_eq8a` | 283.881514477 | 293.191610277 | 332.409769224 |
| `cand_l64a_l68b_eq8b` | 110.502587255 | 114.418657741 | 134.013189150 |
| `cand_l64b_l68a_eq8b` | 277.518843856 | 286.408157792 | 324.198112424 |
| `cand_l64b_l68b_eq8b` | 283.881514477 | 293.191610277 | 332.409769224 |

## Interpretation

D24 closes the remaining D23 combined-corner obligation. Across the full eight
finite candidate family, the current policy-binding diagnostic evidence now
supports the same threshold pattern:

```text
m140: nonbinding
m145: one-period binding at period 2
m175: three-period binding starting period 1
```

This strengthens the finite-family runtime map. It does not validate policy
IRFs or prove a final BGS model. The branch-sensitive differences remain in
financial/intermediary magnitudes, especially the L64-B stress branch, not in
the basic OBC binding count under this diagnostic adapter.

## Decision

```text
CLOSED_PASS_WITH_LIMITS_D24_COMBINED_CORNER_POLICY_BINDING_OBLIGATION_CHECK
D24_ALL_12_PARSER_PREFLIGHTS_EXIT_0
D24_ALL_12_DYNARE_OCCBIN_RUNS_EXIT_0
D24_ALL_12_EXTRACTIONS_EXIT_OK
D24_COMBINED_CORNERS_MATCH_D23_BINDING_TRANSITION
D24_NO_COMBINED_CORNER_POLICY_BINDING_INTERACTION_EXCEPTION_FOUND
D24_ALL_EIGHT_FINITE_FAMILY_POLICY_BINDING_PATTERN_COVERED_WITH_LIMITS
D24_NEXT_BOUNDARY_FINITE_FAMILY_DEBUG_REPORT_UPDATE_D17_D24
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

The usual Dynare/Octave warnings appear in `.dynare.err` logs. They are not
D24 blockers because all command exits were 0 and saved-result extraction
succeeded for all 12 rows.
