# Phase 02 Subplan: Same-Surface Repair

Date: 2026-06-12

## Phase Objective

Repair the existing surface V1 in place so it becomes useful as a senior-PI-inspectable control
artifact, not only a metadata table.

## Entry Conditions

| condition | status |
| --- | --- |
| phase 01 review completed | `PASS_SURFACE_V1_REVIEW_WITH_REPAIR_LIST` |
| repairable gaps identified | PI-usefulness gaps: missing summary, consequence map, next-gate recommendation |
| no runtime/model/YAML boundary crossed | `PASS` |

## Required Repair

```text
add one-screen decision summary
add branch/guard consequence map
add prioritized next-gate recommendation
retain all branch/guard/row metadata
```

## Next-Phase Handoff

Phase 03 may start only if:

```text
PASS_SURFACE_V1_REPAIRED_IN_PLACE
```
