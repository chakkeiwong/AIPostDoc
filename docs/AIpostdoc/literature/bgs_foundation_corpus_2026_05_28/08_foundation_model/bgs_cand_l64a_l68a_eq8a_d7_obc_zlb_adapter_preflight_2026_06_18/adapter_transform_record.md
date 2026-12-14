# Adapter Transform Record

Date: 2026-06-18

Source file:

```text
../bgs_eight_candidate_d6_comparator_rerun_2026_06_18/run/cand_l64a_l68a_eq8a.mod
```

Isolated adapter:

```text
run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod
```

## Transform

| transform | status |
| --- | --- |
| copied D6 planning-leading candidate into isolated D7 package | done |
| preserved L64-A/L68-A/EQ8-A candidate body outside OBC adapter row | done |
| replaced single constrained-rate placeholder row with slack/binding tagged rows | done |
| added `occbin_constraints` block naming `ZLB` | done |
| commented out active `resid`, `steady`, `check`, and `model_diagnostics` commands | done |
| left YAML and source D6 candidate untouched | done |

## Edited Surface

The only intended executable-equation semantic edit is the D7 OBC/ZLB adapter around NRP-028:

```text
relax ZLB: r = rn
bind  ZLB: r = x_bar
constraint inequalities: bind rn < x_bar; relax rn >= x_bar
```

## Guard Carry-Forward

All eight finite candidates remain retained from D6. `L64-C` remains a source boundary, not an
authored candidate. The adapter does not demote `L64-B`, `L68-B`, or `EQ8-B`.

## Non-Claims

```text
NO_OCCBIN_SOLVER_RUN
NO_PYDSGE_RUN
NO_OBC_ZLB_VALIDATION
NO_POLICY_SIMULATION
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

