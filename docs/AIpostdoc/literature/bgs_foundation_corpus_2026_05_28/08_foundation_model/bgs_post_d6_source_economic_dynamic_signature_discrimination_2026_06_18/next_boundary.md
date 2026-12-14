# Next Boundary

Date: 2026-06-18

## Preferred Boundary

```text
BGS_FINITE_FAMILY_REPORT_UPDATE_AFTER_D6_AND_POST_D6_DISCRIMINATION
```

Purpose:

```text
write a PI-readable report that makes the finite-family endpoint intelligible:
one planning-leading candidate, seven retained finite comparators, L64-C as a source boundary,
and named guard blockers for final/runtime/empirical claims.
```

This is preferred because the current bottleneck is not another generic runtime diagnostic. The
current bottleneck is reader-facing explanation and endpoint decision clarity.

## Alternative Boundary

```text
BGS_PLANNING_LEADING_CANDIDATE_D7_DEBUG_LADDER_AUTHORIZATION
```

Only valid with a separate plan and authorization. It must preserve all eight finite candidates as
fallback/comparator routes and must not treat the planning-leading candidate as branch truth.

## Later Boundary

```text
BGS_OBC_ZLB_METHOD_PLAN
```

Only valid after OBC/ZLB method semantics, constrained object, bind/relax conventions, and solver
evidence contract are explicitly planned.

## Do Not Do Next

```text
ANOTHER_GENERIC_D6_STYLE_RUNTIME_RERUN
```

Reason:

```text
D6 already retained all eight finite candidates. Another generic rerun would not answer the
source/economic discrimination problem.
```

## Boundary Verdict

```text
NEXT_BOUNDARY_FINITE_FAMILY_REPORT_UPDATE_PREFERRED
TARGETED_DEBUG_LADDER_REQUIRES_SEPARATE_AUTHORIZATION
OBC_ZLB_METHOD_REQUIRES_SEPARATE_METHOD_PLAN
NO_FINAL_BGS_MODEL_YET
```

