# Planning-Leading Candidate Debug Contract

Date: 2026-06-17

Target:

```text
cand_l64a_l68a_eq8a
```

## Plain-English Contract

The first candidate to debug should be `cand_l64a_l68a_eq8a`, but only because it is the best
planning target, not because it is the final BGS model.

In human terms, this candidate uses:

```text
L64-A: official-code/Euler negative lagged deposit-return banker SDF branch
L68-A: source-favored bank-held new-bank asset base
EQ8-A: BGS/YAML capital-law investment-shock factor branch
```

The debug contract must protect the scientific interpretation of any future runtime evidence. A
solver pass cannot mean "BGS is recovered" unless the candidate includes the full system, carries
the right branch metadata, and states in advance what success or failure would imply.

## Candidate Portfolio

The future debug package may start with `cand_l64a_l68a_eq8a`, but it must preserve the full board:

| candidate | role in future debug package |
| --- | --- |
| `cand_l64a_l68a_eq8a` | first target and planning-leading candidate |
| `cand_l64a_l68a_eq8b` | EQ8 no-factor fallback/comparator |
| `cand_l64a_l68b_eq8a` | L68 total-asset fallback/comparator |
| `cand_l64a_l68b_eq8b` | L68+EQ8 combined comparator |
| `cand_l64b_l68a_eq8a` | L64 printed-source stress fallback/comparator |
| `cand_l64b_l68a_eq8b` | L64+EQ8 combined comparator |
| `cand_l64b_l68b_eq8a` | L64+L68 combined comparator |
| `cand_l64b_l68b_eq8b` | all-comparator survivor |

The source-boundary item is:

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
```

It remains a report/debug boundary, not a `.mod` candidate, unless a precise source equation or an
explicitly authorized parameterized branch-family contract is produced.

## Required Contract Header For Any Future Runtime Run

Any future run note must state:

| field | required value |
| --- | --- |
| first target | `cand_l64a_l68a_eq8a` |
| target status | planning-leading only |
| retained alternatives | all seven other A/B candidates |
| source boundary | `L64-C` non-executable |
| post-C.96 status | flex, helpers, OBC constraint surface, observables, and parafuncs carried or explicitly transformed |
| YAML authority | target/code witness, not oracle |
| OBC/ZLB status | constrained-rate method semantics stated before interpreting policy/ZLB result |
| CBL/liquidity status | level/GDP/log convention stated before interpreting bank/liquidity result |
| non-claims | no branch truth, singleton model, BGS correctness, executable readiness, runtime readiness, simulation, estimation, or empirical replication from a single debug pass |

## Candidate-Specific Debug Questions

| branch | question a future run may help answer | what a run cannot decide alone |
| --- | --- | --- |
| L64-A | Does the official-code/Euler branch behave coherently in the full system and under branch-stress probes? | It cannot erase printed C.75 ambiguity or `L64-C` without source/economic evidence. |
| L68-A | Does bank-held asset-base treatment avoid inconsistencies with market clearing and QE holdings? | It cannot prove YAML line 68 is wrong. |
| EQ8-A | Does the BGS/YAML factor branch align with capital-return and bank-shadow-value dynamics? | It cannot prove SW/Pfeifer no-factor comparator is invalid. |
| post-C.96 obligations | Does the candidate include the full BGS target witness rather than Appendix C alone? | It cannot make YAML a mathematical oracle. |
| OBC/ZLB | Does the constrained-rate implementation match stated method semantics? | It cannot prove policy results without method-specific runtime evidence. |

## Future Debug Entry Conditions

Before any runtime command is authorized, the future debug package must have:

1. the exact file or isolated runtime copy path to be used;
2. branch metadata visible in the candidate header;
3. post-C.96 checklist passed or explicit scoped block;
4. guard/convention checklist passed or explicit scoped block;
5. evidence ladder with pass/fail/veto criteria;
6. fallback policy for branch-specific failures;
7. no YAML or source edits unless separately authorized;
8. run manifest template with command, environment, seed/shock/init policy, output paths, and non-claims.

## Contract Verdict

```text
PLANNING_LEADING_CANDIDATE_DEBUG_CONTRACT_DRAFTED
CAND_L64A_L68A_EQ8A_FIRST_TARGET_WITH_LIMITS
EIGHT_CANDIDATE_FAMILY_RETAINED
L64C_SOURCE_BOUNDARY_RETAINED
RUNTIME_NOT_STARTED
DEBUG_EXECUTION_NOT_AUTHORIZED_BY_THIS_CONTRACT
```

