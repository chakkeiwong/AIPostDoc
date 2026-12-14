# Parser-Entry Evidence Contract

Date: 2026-06-13

## Proposed Next Gate

```text
BGS_PARSER_PREPROCESSOR_ENTRY_GATE
```

## Entry Condition

The PI separately authorizes a parser/preprocessor gate after reading the static validation package.

## Evidence Contract

| field | required later content |
| --- | --- |
| exact candidate artifact | `bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod` plus sidecars |
| runtime environment | exact Dynare/pydsge/Matlab/Octave/Python environment, if any |
| command class | parser/preprocessor only unless separately expanded; no residual/steady/solver/likelihood/posterior |
| baseline/comparator | parser result for the active L64A/L68A/EQ8A first draft compared to static audit expectations |
| primary pass/fail criterion | parser/preprocessor completes or emits actionable syntax/declaration diagnostics without hidden branch/guard deletion |
| veto diagnostics | parser silently alters branch/guard semantics; undeclared symbols; equation/variable mismatch; syntax errors that require source/branch changes; any runtime/residual/steady/likelihood/posterior action |
| explanatory diagnostics | warnings, unused variables/parameters, macro/preprocessor messages, parser limitations |
| artifact preserving result | parser-entry result package under the BGS foundation corpus |
| what will not be concluded | no BGS correctness, branch truth, steady-state/residual validity, OBC/ZLB method validity, QE measurement validity, runtime readiness, empirical replication |

## Parser Gate Non-Claims

Even if the next gate passes:

```text
NO_BGS_CORRECTNESS_CLAIM
NO_STEADY_STATE_OR_RESIDUAL_VALIDATION
NO_SOLVER_VALIDATION
NO_BRANCH_TRUTH_CERTIFIED
NO_OBC_ZLB_METHOD_VALIDATION
NO_QE_MEASUREMENT_VALIDATION
NO_EMPIRICAL_REPLICATION
```

## Later Gate Ladder

```text
BGS_PARSER_PREPROCESSOR_ENTRY_GATE
-> BGS_RESIDUAL_STEADY_STATE_GATE
-> BGS_BRANCH_STRESS_GATE
-> BGS_OBC_QE_MEASUREMENT_GATE
-> BGS_EMPIRICAL_REPLICATION_GATE
```
