# OBC-SG300-156: OBC Semantics Candidate Status V1

Selected node: `CH-OBC-RUNTIME-SEMANTICS-03`
Primary node: `OBC-SG300-C80`
Operation type: `candidate_model_documentation_operation`
Target chapter: Policy, QE, and OBC/runtime
Review target: `documented_candidate_model`

## Candidate Component

Candidate id: `DCM-OBC-C80-SEMANTICS-PORTFOLIO`

Scope:

- paper C.40/C.80 lower-bound max rule;
- YAML `rn` rule and constraint block;
- `x_bar` lower-bound parafunc;
- iteration-9 diagnostic OBC branches.

## Candidate Conditions

| Condition | Status |
| --- | --- |
| declared inventory | C.40/C.80, YAML policy/constraint, iter09 branches |
| assumptions | source-placeholder semantics with runtime evidence still blocked |
| no known internal contradiction | no contradiction if source, math, and runtime layers stay separate |
| source/witness map | OP-152 |
| competing worlds | placeholder-runtime, literal max, product-zero-plus-inequalities |
| rejected worlds | product-zero alone; placeholder as unconstrained policy |
| `.mod` disposition | diagnostic fixtures only; no runtime badge promotion |
| next tests | implemented OBC inspector, runtime fixture, solved branch badge |

## Status

`documented_candidate_model_pending_claude_review`.

This candidate is a semantics portfolio, not an implementation-ready lower-bound model and not
pydsge runtime validation.
