# Authoring Surface Veto Checklist

Date: 2026-06-12

## Purpose

This checklist must be applied inside the later comments-only authoring surface package. Passing
this docket does not waive these checks.

## Veto Checklist

| veto_id | veto condition | required result |
| --- | --- | --- |
| `VETO-001` | a `.mod`, `.yaml`, or `.yml` file is created | `BLOCK` |
| `VETO-002` | executable pseudo-code, solver syntax, calibration assignments, or model blocks appear | `BLOCK` |
| `VETO-003` | L64B or L64C disappears when L64A is selected | `BLOCK` |
| `VETO-004` | L68B or EQ8B comparator disappears | `BLOCK` |
| `VETO-005` | CBL/OBC/QE/YAML/runtime guards are hidden in prose-only non-claims | `BLOCK` |
| `VETO-006` | YAML is treated as conceptual baseline or oracle | `BLOCK` |
| `VETO-007` | any branch is labeled corrected, final, source-certified, or true without new evidence | `BLOCK` |
| `VETO-008` | runtime/model readiness is claimed from no-runtime evidence | `BLOCK` |
| `VETO-009` | thesis, product, funding, empirical, or implementation progress is claimed | `BLOCK` |
| `VETO-010` | same-artifact local review is missing | `BLOCK` |

## Failure Handling

If any veto fails, the next action is same-artifact repair or stop pending source/runtime/model-file
authorization. It is not runtime debugging or model authoring.

## Verdict

```text
AUTHORING_SURFACE_VETO_CHECKLIST_READY
LATER_SURFACE_FAILS_CLOSED_IF_VETO_ROWS_ARE_NOT_FILLED
```
