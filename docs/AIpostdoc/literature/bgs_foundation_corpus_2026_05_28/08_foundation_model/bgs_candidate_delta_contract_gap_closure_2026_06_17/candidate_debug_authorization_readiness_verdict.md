# Candidate Debug Authorization Readiness Verdict

Date: 2026-06-17

## Decision Question

After the source-surpassing derivation chapter, Round 9 YAML witness audit, finite-family report,
and this candidate-delta contract, are we ready to start runtime/model debugging?

## Verdict

```text
NOT_AUTHORIZED_TO_START_RUNTIME_OR_MODEL_DEBUGGING_IN_THIS BLOCK
CONDITIONALLY_READY_TO_DRAFT_A_SEPARATE_DEBUG_CONTRACT
BGS_CANDIDATE_DELTA_CONTRACT_CREATED_WITH_LIMITS
```

## Why Not Immediate Debugging

Immediate debugging would still be scientifically unsafe because it would blur three different
things:

1. a planning-leading candidate;
2. a full-system source/debug contract;
3. runtime evidence.

The planning-leading candidate is useful, but it is not the final model. Runtime evidence is useful
only if the debug contract first says what the candidate includes, what it excludes, and what failure
would mean.

## What Is Now Ready

It is now reasonable to draft a separate debug contract for:

```text
BGS_PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT_FOR_CAND_L64A_L68A_EQ8A
```

That debug contract must:

| required section | content |
| --- | --- |
| branch portfolio | all eight candidates plus `L64-C` source boundary |
| first target | `cand_l64a_l68a_eq8a`, explicitly as planning-leading |
| fallback rules | when to inspect `L64-B`, `L68-B`, `EQ8-B`, or stop as source-boundary |
| post-C.96 obligations | flex block, helpers, OBC surface, observables, parafuncs, YAML witness-not-oracle |
| CBL/liquidity convention | level/GDP/log boundary and diagnostic |
| OBC/ZLB method | constrained-rate semantics and solver/method evidence contract |
| evidence ladder | smallest diagnostic first, with veto and non-claim rows |
| forbidden actions | no YAML edits, no ad hoc branch rewrites, no empirical claims without contract |

## What Remains Blocked

```text
FINAL_DEBUGGED_BGS_MODEL
SINGLETON_CORRECTED_MODEL
BRANCH_TRUTH_CLAIM
YAML_ORACLE_CLAIM
EXECUTABLE_READINESS_CLAIM
RUNTIME_READINESS_CLAIM
SIMULATION_OR_ESTIMATION_CLAIM
```

## Safe Next Step

The safe next BGS step is:

```text
DRAFT_SEPARATE_PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT
```

This should be a plan/contract first. Runtime commands should start only after that contract is
reviewed and explicitly authorized.

## Readiness Verdict

```text
CONTRACT_BRIDGE_COMPLETE
DEBUG_CONTRACT_DRAFTING_READY_WITH_LIMITS
RUNTIME_DEBUGGING_NOT_STARTED
RUNTIME_DEBUGGING_REQUIRES_SEPARATE_AUTHORIZATION
```

