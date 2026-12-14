# OBC/ZLB Method Semantics Contract

Date: 2026-06-12

## Current Status

```text
OBC_ZLB_NO_RUN_GUARD = active
```

The constrained-rate/ZLB layer is method and runtime dependent. It cannot be certified by a
comments-only surface or source-static branch table.

## Future Entry Requirement

A future model-file entry gate must include:

| field | required content |
| --- | --- |
| constrained object | which rate or policy object is constrained |
| bind/relax semantics | what will count as binding or relaxing in a later runtime contract |
| method source | whether the intended later method is OccBin, pydsge/OBC machinery, or another named method |
| separation | which parts are source-static model equations and which parts are method/runtime instructions |
| runtime evidence contract | exact future command class, pass/fail criterion, and veto diagnostics, without running now |
| non-claim | no OBC/ZLB runtime validation or solved model feature |

## Fail-Closed Rule

If constrained-rate semantics are treated as solved because a row exists, the future gate fails as:

```text
obc_method_semantics_missing
obc_guard_promoted_to_solved_model_feature
```
