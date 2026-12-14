# Next Decision Record

Date: 2026-06-14

## Decision Needed

Choose the next scientific path:

```text
Path A: BGS_PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT
Path B: BGS_FINITE_FAMILY_NON_IDENTIFIABILITY_REPORT
```

## Recommendation

Default recommendation:

```text
Path B: BGS_FINITE_FAMILY_NON_IDENTIFIABILITY_REPORT
```

Reason: the current board is already senior-readable and honest. A report that says "we have one
planning-leading candidate, all eight finite candidates execute through the first ladder, and L64
plus guard semantics block singleton truth" would be a useful scientific deliverable.

Path A is useful only if the next objective is more runtime/debugging before a report. It should
not start unless it has a separate evidence contract and explicit promotion/veto criteria.

## Why This Is Endpoint-Backward

Path B moves directly toward:

```text
honest_non_identifiability_report_with_finite_candidate_family
```

Path A moves toward:

```text
final_debugged_candidate_model
```

but only if the planning-leading candidate can survive a stronger debug contract.

