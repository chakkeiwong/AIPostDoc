# Next Boundary

Date: 2026-06-18

## Current State

The current package produces a PI-readable PDF summarizing the finite BGS candidate family after
D5, D6, and post-D6 source/economic/dynamic-signature discrimination. The package is closed with
limits.

## Decision Boundary

The next boundary is not another generic diagnostic rerun. D6 already showed that the current basic
diagnostic layer does not prune the eight finite candidates.

The next decision is:

```text
ACCEPT_FINITE_FAMILY_ENDPOINT
```

or:

```text
AUTHORIZE_TARGETED_DEBUG_LADDER_FOR_CAND_L64A_L68A_EQ8A
```

## If The Endpoint Is Accepted

Use the updated report as the current honest BGS endpoint. The report should say the reconstruction
has a planning-leading candidate and a retained finite family, not a final debugged model.

## If Debugging Is Authorized

Create a separate targeted debug-ladder plan for `cand_l64a_l68a_eq8a`. That plan must inherit the
finite-family non-claims, carry the live comparator branches, preserve `L64-C` as a source boundary,
and state an evidence ladder before any runtime or model-file action.

The debug ladder should start from `cand_l64a_l68a_eq8a` because it is planning-leading, but it
must remain falsifiable and must not erase `L64-B`, `L68-B`, `EQ8-B`, or the guard boundaries.

## Stop Conditions

Stop rather than debug if the required authorization is absent, if the plan tries to hide model-file
editing inside a report update, if it treats D6 as branch truth, or if it claims final BGS
correctness before OBC/ZLB/QE/CBL/observable/full-system evidence exists.

## Recommended Next Plan Label

```text
BGS_TARGETED_DEBUG_LADDER_FOR_PLANNING_LEADING_CANDIDATE_WITH_FINITE_FAMILY_GUARDS
```
