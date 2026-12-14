# Closest Known-Answer Delta Debugging Template

Artifact class:

```text
closest_known_answer_delta_debugging_record
```

Use this before expanding a debugging hypothesis when a failure localizes to a
named equation, parameter, prior, optimizer route, solver setting, data/observable
surface, or runtime artifact.

## Trigger

Failure/blocker ID:

Date:

Localized object:

```text
equation | parameter | prior | optimizer | solver | data | observable | mode/covariance | runtime artifact | other
```

Exact local evidence:

Current endpoint:

Current board state:

## Closest Known Answers Inspected

| candidate analogue | source/code path or citation | why close | equation/parameter/runtime mapping | important mismatch | local status |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Minimum required search ladder:

| rung | required action | result |
| --- | --- | --- |
| local repository | Search existing plans, source corpus, `.mod`, YAML, scripts, and prior result notes. | |
| canonical executable witness | Inspect closest official/author/Dynare implementation when available. | |
| paper/textbook source | Inspect source equations or derivation notes for the same block. | |
| public web/source search | Use only if local corpus lacks the analogue and search is authorized. | |
| colleague/Claude review | Use for material scientific or controller decisions when available. | |

## Delta Choice

Closest-known-answer lesson:

Smallest legitimate delta move:

```text
freeze_boundary_parameter | remove_explicit_bound_diagnostic | use_trusted_mode_file | switch_optimizer_route | isolate_parameter_subset | map_to_code_witness | return_to_derivation | no_close_analogue_certificate | other
```

Why this is the smallest move:

What would be a larger or less justified move:

## Evidence Contract For The Delta

| field | value |
| --- | --- |
| question | |
| baseline/comparator | |
| primary pass/fail criterion | |
| veto diagnostics | |
| explanatory diagnostics | |
| artifact preserving result | |
| not concluded even if pass | |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## Decision

Chosen action:

```text
PROCEED_WITH_CLOSEST_DELTA | RECORD_AND_DEFER | STOP_FOR_SOURCE_DERIVATION | STOP_FOR_HUMAN_BOUNDARY | NO_CLOSE_ANALOGUE_FOUND
```

Boundary check:

```text
package_local_only | source_edit_required | prior_policy_change_required | posterior_runtime_required | external_disclosure_required | human_PI_decision_required
```

Next command/artifact:

## Non-Claims

This record does not certify:

- final model correctness;
- posterior validity or convergence;
- source-paper truth;
- target-code correctness;
- pydsge/Dynare equivalence;
- shock extraction or counterfactual validity;
- thesis or product progress.
