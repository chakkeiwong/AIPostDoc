# DATA-SG300-148: OBC Runtime Badge Contract

Selected node: `CH-OBC-INSPECTOR-01`
Primary node: `DATA-OBC-SG300`
Operation type: `mod_badge_operation`
Target chapter: OBC/runtime and diagnostic `.mod` portfolio
Review target: `mod_candidate_promotion`

## Research Question

What badge evidence is required before an OBC or lower-bound candidate can be promoted beyond
diagnostic documentation?

## Local Source

YAML has:

```text
constraint:
  ~ r = rn
```

and policy/QE rules where `r-rn` feeds QE feedback terms. Prior OBC packets established that the
paper lower-bound object is not equivalent to an unconstrained smooth Taylor rule without runtime
semantics.

## Badge Contract

| Badge | Required evidence | Current status |
| --- | --- | --- |
| OBC_parse | parser identifies the constraint block and constrained variable | `not_attempted_here` |
| OBC_semantics | max/complementarity/placeholder semantics declared | `blocked` |
| OBC_runtime | pydsge/runtime expansion or safe inspector output | `blocked_by_forbidden_scope` |
| policy_feedback_bridge | relation between `r`, `rn`, and QE feedback equations | `documented_target` |
| branch_claim_limit | diagnostic placeholder does not imply no lower bound | `admitted` |

## Claim Delta

The OBC branch gains a badge contract but no badge is promoted in this run. The contract prevents a
future artifact from treating YAML `r=rn` as final lower-bound semantics without runtime evidence.
