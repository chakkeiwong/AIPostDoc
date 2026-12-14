# Close Record: BGS cand_l64a_l68a_eq8a D3-D4 Residual-Only Package

Date: 2026-06-17/18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_plan_2026_06_17.md
```

Master-program row:

```text
0.859CJ
```

## Objective

Execute only:

```text
D3 static residual at declared zero init
D4 same-candidate artificial residual probes
```

for planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `runbook.md` | command classes and boundaries |
| `input_manifest.md` | source hash and embedded-command hazard |
| `residual_only_transform_record.md` | isolated transform and safety scans |
| `probe_contract.md` | artificial probe interpretation contract |
| `d3_zero_residual_result.md` | zero-init residual evidence |
| `d4_probe_residual_result.md` | D4 residual-probe classification |
| `residual_signature_matrix.md` | compact reader-facing signature matrix |
| `run_manifest.md` | command/environment/hash manifest |
| `local_check_record.md` | local verification checks |
| `next_boundary.md` | D5/D6 boundaries |
| `run/` | generated residual-only files, logs, raw residual TSVs, and Dynare byproducts |

## Scientific Delta

Before this block:

```text
0.859CI showed the candidate parsed, but no residual runtime command had been executed in the current D0-D2 lineage.
```

After this block:

```text
the source embedded-command hazard was handled by isolated residual-only copies
all five parser checks exited 0
all five residual-only Octave/Dynare runs exited 0
D3 zero-init residuals are all zero across 75 printed tagged rows
D4 same-candidate artificial probes produced classified residual signatures in expected row families
steady/check/model_diagnostics were not run
```

## Result Summary

```text
zero:       0 nonzero rows, max abs residual 0
probe_l64: 10 nonzero rows, max abs residual 0.015165
probe_l68: 5 nonzero rows, max abs residual 0.02
probe_eq8: 5 nonzero rows, max abs residual 0.01
probe_guard: 8 nonzero rows, max abs residual 0.1001
```

## Verdict

```text
BGS_CAND_L64A_L68A_EQ8A_D3_D4_RESIDUAL_ONLY_COMPLETE_WITH_LIMITS
D3_ZERO_INIT_RESIDUAL_ENTRY_PASS_WITH_ENVIRONMENT_WARNINGS
ALL_75_PRINTED_TAGGED_RESIDUALS_ZERO_AT_ZERO_INIT
D4_SAME_CANDIDATE_ARTIFICIAL_RESIDUAL_PROBES_CLASSIFIED_WITH_ENVIRONMENT_WARNINGS
L64_PROBE_LIGHTS_L64_RATE_BANKER_ROWS
L68_PROBE_LIGHTS_MARKET_CLEARING_AND_CONNECTED_CAPITAL_BOND_ROWS
EQ8_PROBE_LIGHTS_INVESTMENT_CAPITAL_LAW_ROWS
GUARD_PROBE_LIGHTS_CBL_QE_GUARD_ROWS
NO_STEADY_CHECK_MODEL_DIAGNOSTICS_RUN
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NEXT_BOUNDARY_D5_OR_D6_REQUIRES_SEPARATE_AUTHORIZATION
```

## Warnings And Limits

The residual runs emit Octave/Dynare environment warnings:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception& while preparing to exit
```

One Dynare log also prints a malformed computing-time line:

```text
Total computing time : -1h-1m-1s
```

Because all command exits are 0 and residual tables are complete, these are recorded as environment
or log-format warnings, not model blockers. They should still be carried into any future D5 plan.

## Non-Claims

```text
NO_STEADY_STATE_VALIDITY
NO_DETERMINACY_CLAIM
NO_MODEL_DIAGNOSTICS_CLAIM
NO_DYNAMIC_CORRECTNESS_CLAIM
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_FULL_EIGHT_CANDIDATE_COMPARATOR_CLAIM
NO_OBC_OR_ZLB_VALIDATION
NO_SIMULATION_VALIDITY
NO_ESTIMATION_VALIDITY
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
```

