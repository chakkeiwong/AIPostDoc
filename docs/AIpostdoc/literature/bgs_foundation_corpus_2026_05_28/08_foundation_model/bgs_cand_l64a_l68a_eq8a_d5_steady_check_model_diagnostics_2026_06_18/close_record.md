# Close Record: BGS cand_l64a_l68a_eq8a D5 Diagnostics

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_plan_2026_06_18.md
```

Master-program row:

```text
0.859CL
```

## Objective

Execute the same-candidate D5 diagnostic layer for:

```text
cand_l64a_l68a_eq8a
```

Allowed commands:

```text
resid(1);
steady;
check;
model_diagnostics;
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `runbook.md` | command and boundary summary |
| `input_manifest.md` | source inputs and hashes |
| `isolated_d5_copy_record.md` | copy/hash/active-command proof |
| `d5_steady_check_model_diagnostics_result.md` | diagnostic result |
| `run_manifest.md` | command/environment/hash manifest |
| `local_check_record.md` | local verification checks |
| `next_boundary.md` | next authorized frontier boundary |
| `run/` | `.mod`, logs, generated files, parser JSON, result matfile, and TSVs |

## Scientific Delta

Before this block:

```text
D0-D2 showed parser/preflight survival and D3-D4 showed residual-only zero/probe survival, but
steady/check/model_diagnostics had not been executed in the current D0-D4 lineage.
```

After this block:

```text
the D0-D2 isolated candidate copy was rerun through parser plus Dynare D5 diagnostics;
parser exited 0;
Dynare exited 0;
75 printed original tagged residual rows were all zero;
steady output was present;
check reported 12 unstable eigenvalues for 12 forward-looking variables and verified the rank condition;
model_diagnostics reported no obvious problems.
```

## Verdict

```text
BGS_CAND_L64A_L68A_EQ8A_D5_STEADY_CHECK_MODEL_DIAGNOSTICS_COMPLETE_WITH_LIMITS
D5_PARSER_EXIT_0
D5_DYNARE_EXIT_0_WITH_ENVIRONMENT_WARNINGS
D5_RESIDUALS_ALL_75_PRINTED_TAGGED_ROWS_ZERO
D5_STEADY_OUTPUT_PRESENT
D5_RANK_CONDITION_VERIFIED
D5_MODEL_DIAGNOSTICS_NO_OBVIOUS_PROBLEMS_REPORTED
NO_SIMULATION_ESTIMATION_OBC_RUN
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NEXT_BOUNDARY_D6_OR_SOURCE_ECONOMIC_SANITY_GATE_REQUIRES_SEPARATE_PLAN
```

## Warnings And Limits

The stderr warnings match prior environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception& while preparing to exit
```

They are not treated as D5 model blockers because command exits were 0 and the expected D5 evidence
is present.

This D5 pass is a diagnostic-survival result. It does not choose the true branch, repair paper
ambiguities, validate the OBC/ZLB mechanism, validate QE measurement, or prove that the candidate is
the final BGS model.

## Non-Claims

```text
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_FULL_EIGHT_CANDIDATE_COMPARATOR_CLAIM
NO_SOURCE_TRUTH_CLAIM
NO_OBC_OR_ZLB_VALIDATION
NO_SIMULATION_VALIDITY
NO_ESTIMATION_VALIDITY
NO_EMPIRICAL_REPLICATION
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
```

