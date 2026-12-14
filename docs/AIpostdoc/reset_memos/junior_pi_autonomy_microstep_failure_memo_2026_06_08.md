# Junior PI Autonomy Micro-Step Failure Memo

Date: 2026-06-08

Case:

```text
BGS historical predecessor baseline / candidate model spine reconstruction
```

## Failure

The agent executed a sequence of minute-scale artifacts and returned to the PI after each small
artifact even though the plan already contained enough material for a bundled two-to-three-hour
research block.

Observed failure labels:

```text
micro_step_completion_substituted_for_junior_pi_autonomy
safe_gates_converted_into_interrupt_points
plan_discipline_overcorrected_into_timidity
artifact_non_drift_rule_misread_as_single_artifact_stop_rule
```

## What Went Wrong

The safety and anti-fake-work rules were correctly preventing pydsge drift, YAML edits, and model
overclaiming. However, the controller behavior misused those rules. Instead of using gates as
bounded checkpoints inside a coherent research block, it treated each micro-step as a reason to stop
and ask the PI what to do next.

This is not good junior-PI behavior. A junior PI should:

```text
inspect the plan
identify the next linked sequence of work
execute the sequence until a real blocker or checkpoint
return with one substantive verdict
```

The agent instead did:

```text
inspect one step
write one small artifact
return immediately
```

## Why This Matters For AI Postdoc Design

The project is trying to build an AI Postdoc, not a cautious artifact clerk. A strong AI Postdoc
must preserve three properties simultaneously:

| property | bad failure mode | desired behavior |
| --- | --- | --- |
| scientific caution | overclaiming and runtime drift | honest non-claims and veto diagnostics |
| research momentum | stopping after every micro-artifact | bundled execution units with internal gates |
| PI attention economy | constant supervision requests | return only at substantive checkpoint, true blocker, or permission boundary |

The failure was not lack of source material. The BGS package already had enough material to bundle:

```text
liquidity cbl scaling note
-> row table update
-> model-file readiness gate
-> compact execution record
```

## Controller Patch Principle

For serious scholarly reconstruction, a "next action" should usually mean a junior-PI execution
unit, not a single file. A micro-step is allowed as an internal substep, but it should not trigger a
PI return unless it changes direction, hits a real blocker, requires permission, or reaches the
planned checkpoint.

Use:

```text
bundled_junior_pi_execution_unit
```

Required fields:

```text
objective
linked substeps
internal gates
stop conditions
final checkpoint artifact
non-claims
next blocker
```

## Immediate Repair For The BGS Lane

Patch the BGS plan so the next execution is not merely:

```text
LIQUIDITY_CBL_SCALING_SOURCE_STATIC_NOTE
```

but:

```text
JPI-BGS-2026-06-08-A
liquidity_cbl_scaling_source_static_note
-> row_table_liquidity_status_update
-> source_static_model_file_readiness_gate
-> bundled_execution_record
```

Stop only if:

```text
source contradiction requires PI judgment
new external source/download permission is needed
runtime/YAML edit is required to answer the question
the bundle reaches the readiness verdict
```

## Follow-On Bundled Execution Evidence

The repair was not only procedural. Two follow-on bundled units were executed without stopping at
single-file micro-steps:

| bundled unit | linked substeps | frontier change |
| --- | --- | --- |
| `JPI-BGS-2026-06-08-A` | liquidity scaling note -> row-table update -> source-static readiness gate -> execution record | liquidity `cbl` downgraded from source-static blocker to executable convention flag |
| `PATH_A_SOURCE_LINE64_LAYOUT_REINSPECTION` | PDF/text/code inspection -> page-layout evidence capture -> line-64 branch policy -> plan/gate patch -> execution record | line 64 upgraded from generic layout hazard to two-branch quarantine |

The second unit is a useful AI-Postdoc design example. It did not stop after reading the PDF page;
it converted the evidence into a durable plan change:

```text
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED
```

This is the intended junior-PI pattern: inspect, decide, patch the live plan, and return with a
substantive frontier change rather than asking the PI after each internal step.

## Non-Claims

This memo does not claim the BGS model is closer to executable readiness. It records a controller
behavior failure and the immediate plan repair required to produce better AI Postdoc behavior.
