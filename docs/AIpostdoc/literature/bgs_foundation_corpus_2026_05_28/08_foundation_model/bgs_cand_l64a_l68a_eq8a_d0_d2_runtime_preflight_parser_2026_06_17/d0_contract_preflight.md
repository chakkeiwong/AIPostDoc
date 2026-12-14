# D0 Contract Preflight

Date: 2026-06-17

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_plan_2026_06_17.md
```

## Question

Does the 0.859CG debug contract allow the next block to run only D0-D2 for:

```text
cand_l64a_l68a_eq8a
```

without collapsing the finite candidate family or claiming BGS correctness?

## Preflight Checks

| check | result | evidence |
| --- | --- | --- |
| first target named | PASS | `planning_leading_candidate_debug_contract.md` names `cand_l64a_l68a_eq8a` as first target. |
| target status bounded | PASS | target status is `planning-leading only`. |
| all alternatives retained | PASS | all seven other A/B candidates are listed as retained alternatives/comparators. |
| `L64-C` boundary retained | PASS | `L64-C_C75_IDENTITY_TIMING_HAZARD` remains non-executable source boundary. |
| D0-D2 ladder exists | PASS | runtime ladder includes D0 contract preflight, D1 isolated file integrity, and D2 parser/preprocessor. |
| post-C.96 checklist exists | PASS | flex/output-gap, helpers, constraint surface, observables, parafuncs, and priors are named. |
| guard checklist exists | PASS | YAML authority, `L64-C`, CBL, OBC/ZLB, observables, parafuncs, C62, effective capital, bond coefficient, risk-premium scaling, and runtime scope are named. |
| fallback policy exists | PASS | branch-specific fallback table and hard veto list exist. |
| D0-D2 authorization boundary | PASS WITH LIMITS | 0.859CG did not authorize runtime; the current 0.859CI plan is the separate D0-D2 authorization and explicitly stops before D3. |
| no correctness promotion | PASS | contracts forbid branch truth, singleton model, BGS correctness, executable readiness, runtime readiness, simulation, estimation, and empirical replication from this pass. |

## D0 Verdict

```text
CONTRACT_PREFLIGHT_PASS
CAND_L64A_L68A_EQ8A_PLANNING_LEADING_ONLY
EIGHT_CANDIDATE_FAMILY_RETAINED
L64C_SOURCE_BOUNDARY_RETAINED
D0_D2_SCOPE_CONFIRMED
D3_D8_NOT_AUTHORIZED
NO_BGS_CORRECTNESS_CLAIM
```

