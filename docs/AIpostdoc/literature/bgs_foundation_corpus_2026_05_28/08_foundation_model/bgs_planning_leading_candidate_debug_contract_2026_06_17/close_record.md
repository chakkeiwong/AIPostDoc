# Close Record: BGS Planning-Leading Candidate Debug Contract

Date: 2026-06-17

Plan:

```text
docs/plans/bgs_planning_leading_candidate_debug_contract_plan_2026_06_17.md
```

Master-program row:

```text
0.859CG
```

## Objective

Draft, but do not execute, the separate debug contract for:

```text
cand_l64a_l68a_eq8a
```

as the planning-leading BGS candidate.

## Artifacts Created

| artifact | purpose |
| --- | --- |
| `planning_leading_candidate_debug_contract.md` | main contract naming first target, retained candidates, `L64-C`, post-C.96 obligations, and entry conditions |
| `runtime_evidence_ladder_contract.md` | future runtime ladder D0-D8 with pass/veto/non-claim boundaries |
| `fallback_and_veto_policy.md` | branch-specific fallback and hard veto policy |
| `post_c96_inclusion_checklist.md` | preflight checklist for full-system YAML witness obligations |
| `guard_and_convention_checklist.md` | non-branch guards and convention risks |
| `authorization_boundary.md` | explicit separation between contract draft and runtime authorization |
| `local_contract_review.md` | local common-sense/contract review |
| `local_check_record.md` | focused local checks for file presence, candidate coverage, ladder coverage, guard coverage, and non-claims |

## Scientific Delta

Before this block:

```text
0.859CE said a separate debug contract should be drafted before runtime.
```

After this block:

```text
the separate debug contract exists
the first target is cand_l64a_l68a_eq8a
all eight candidates and L64-C remain visible
future runtime evidence ladder and vetoes are predeclared
post-C.96 and guard checklists are explicit
runtime is still not authorized
```

## Verdict

```text
BGS_PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT_DRAFTED_WITH_LIMITS
CAND_L64A_L68A_EQ8A_FIRST_TARGET_WITH_LIMITS
EIGHT_CANDIDATE_FAMILY_RETAINED
L64C_SOURCE_BOUNDARY_RETAINED
FUTURE_RUNTIME_EVIDENCE_LADDER_PREDECLARED
FALLBACK_AND_VETO_POLICY_PREDECLARED
POST_C96_AND_GUARD_CHECKLISTS_CREATED
RUNTIME_NOT_STARTED
DEBUG_EXECUTION_NOT_AUTHORIZED_BY_THIS_CONTRACT
```

Local check:

```text
LOCAL_CHECK_PASS_WITH_LIMITS
```

## Next Frontier

The next BGS action, if the PI wants to move toward the final debugged candidate, is a separate
runtime authorization plan for the smallest future ladder:

```text
BGS_CAND_L64A_L68A_EQ8A_D0_D2_RUNTIME_PREFLIGHT_AND_PARSER_PLAN
```

This should authorize only:

```text
D0 contract preflight
D1 isolated file integrity/hash check
D2 parser/preprocessor check
```

It should not automatically authorize residual, steady, check, OBC/ZLB, simulation, estimation, or
YAML/model edits.

## Non-Claims

```text
NO_RUNTIME
NO_DYNARE_OR_PYDSGE_RUN
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_DEBUG_EXECUTION_AUTHORIZATION_CLAIM
NO_THESIS_PROGRESS_CLAIM
```
