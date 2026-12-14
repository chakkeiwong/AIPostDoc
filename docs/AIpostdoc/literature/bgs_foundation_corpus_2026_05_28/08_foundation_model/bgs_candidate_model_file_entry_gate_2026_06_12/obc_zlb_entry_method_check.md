# OBC/ZLB Entry Method Check

Date: 2026-06-12

## Constrained Object

The source/code witness layer identifies the constrained policy object as the policy-rate object
`r`, with `rn` as the notional-rate witness in the static BGS/YAML alignment.

This is not a runtime claim.

## Bind/Relax Semantics For Future Runtime Contract

A later runtime contract must define binding and relaxing before any command is run:

| item | future required meaning |
| --- | --- |
| constrained object | the constrained policy rate object under the chosen OBC/ZLB method |
| notional object | the notional Taylor-rule object before the constraint |
| binding state | the lower-bound or occasionally binding regime is active under the named method |
| relaxing state | the model follows the unconstrained/notional regime under the named method |
| transition rule | the method-specific rule that switches or solves across regimes |

## Method Source Boundary

The later method source must be named before runtime. Acceptable future categories include:

```text
pydsge/OBC machinery
OccBin-style comparator logic
another named and cited OBC/ZLB method
```

This gate does not choose among them for execution.

## Separation

| layer | current entry status |
| --- | --- |
| source-static model rows | may be carried as rows with `OBC_ZLB_NO_RUN_GUARD` |
| method semantics | documented here as a required future contract |
| parser/solver implementation | not authorized |
| runtime evidence | not authorized |
| empirical/posterior use | not authorized |

## Future Runtime Evidence Contract

Before runtime, a later plan must state:

```text
scientific_or_engineering_question
exact_candidate_artifact_under_test
baseline_or_comparator
primary_pass_fail_criterion
veto_diagnostics
explanatory_diagnostics
environment_and_command_class
artifact_preserving_result
what_will_not_be_concluded
```

## Entry Verdict

```text
FEG-004_PASS_WITH_NO_RUN_GUARD_OBC_ZLB_METHOD_SEMANTICS_STATED
OBC_ZLB_NO_RUN_GUARD_RETAINS_FORCE
NO_OBC_RUNTIME_VALIDATION
```

