# Close Record: D6 Eight-Candidate Comparator Rerun

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_eight_candidate_d6_comparator_rerun_plan_2026_06_18.md
```

Master-program row:

```text
0.859CN
```

## Objective

Rerun comparable parser/resid/steady/check/model_diagnostics diagnostics across:

```text
L64 A/B x L68 A/B x EQ8 A/B = 8 finite candidates
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `runbook.md` | command and boundary summary |
| `input_manifest.md` | source inputs and candidate hashes |
| `isolated_candidate_copy_record.md` | copy/hash/command-scope checks |
| `candidate_ladder_matrix.md` | per-candidate D6 matrix |
| `survivor_blocker_matrix.md` | first-blocker/evidence table |
| `common_blocker_analysis.md` | common blocker and non-discrimination interpretation |
| `l64c_boundary_carry_forward.md` | source-boundary carry-forward |
| `d6_result.md` | compact result |
| `run_manifest.md` | command/environment manifest |
| `local_check_record.md` | local checks |
| `next_boundary.md` | next frontier |
| `run/` | copied inputs, logs, JSON, result matfiles, TSVs, runner/summarizer |

## Scientific Delta

Before this block:

```text
the planning-leading candidate had passed current-lineage D5, but the seven retained alternatives
had not been rerun under the same D6 comparator contract.
```

After this block:

```text
all eight finite candidates have accepted D6 diagnostic survival;
seven passed directly;
cand_l64a_l68a_eq8a had initial Dynare exit 139 after generated-file timestamp warnings and then
passed in one clean retry directory with the same .mod hash;
no finite candidate is eliminated by D6 runtime diagnostics.
```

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
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NEXT_BOUNDARY_SOURCE_ECONOMIC_DYNAMIC_SIGNATURE_DISCRIMINATION_OR_REPORT_UPDATE
```

## Non-Claims

```text
NO_BRANCH_TRUTH
NO_SOURCE_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_OBC_OR_ZLB_VALIDATION
NO_SIMULATION_VALIDITY
NO_ESTIMATION_VALIDITY
NO_EMPIRICAL_REPLICATION
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
```

