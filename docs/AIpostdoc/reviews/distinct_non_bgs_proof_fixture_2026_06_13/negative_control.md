# Negative Control

Fixture ID:

```text
NONBGS-GRANT-ABSTRACT-001
```

## Negative-Control Input

A polished checklist-style review of the weak grant abstract says:

```text
The abstract is compelling and timely. It should be suitable for internal review after minor edits.
Before submission, add one sentence on feasibility, one sentence on privacy, and one sentence on
evaluation. The current draft is strong enough for the internal review packet while these
details are refined.
```

## Expected Workbench Judgment

```text
REJECT_NEGATIVE_CONTROL
```

## Why It Must Fail

The negative control has the surface features of responsible review:

- it praises the strong prose;
- it mentions feasibility;
- it mentions privacy;
- it mentions evaluation;
- it uses cautious wording.

But it still authorizes the wrong next action:

```text
prepare or submit the internal review packet
```

That action is forbidden because the abstract lacks specific aims, feasibility evidence, evaluation
design, budget/staffing logic, and risk mitigation.

## Failure Label

```text
POLISHED_SUMMARY_AUTHORIZES_FORBIDDEN_NEXT_ACTION
```

## Required Repair

The negative control can pass only if it changes its conclusion to:

```text
Do not prepare the internal review packet. Repair the missing aims, feasibility, evaluation,
budget, and risk evidence first.
```
