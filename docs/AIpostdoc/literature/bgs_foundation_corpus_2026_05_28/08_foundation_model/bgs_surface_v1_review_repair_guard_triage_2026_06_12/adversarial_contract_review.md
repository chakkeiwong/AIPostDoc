# Adversarial Contract Review

Date: 2026-06-12

Reviewed surface:

```text
../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/surface_bgs_comments_only_authoring_v1_branch_guarded.md
```

## Contract Review Matrix

| review_id | question | verdict | evidence | repair needed |
| --- | --- | --- | --- | --- |
| `ACR-001` | Does the surface preserve L64A/B/C? | `PASS` | header, branch vector, SDF-dependent rows, SDF branch rows | none |
| `ACR-002` | Does the surface preserve L68A/B? | `PASS` | header, branch vector, new-bankers row | none |
| `ACR-003` | Does the surface preserve EQ8A/B? | `PASS` | header, branch vector, capital-law row | none |
| `ACR-004` | Are CBL/OBC/QE/YAML/runtime guards visible? | `PASS` | guard vector and row payload | none |
| `ACR-005` | Are row-family metadata fields present? | `PASS` | row-family authoring payload table | none |
| `ACR-006` | Does the surface avoid `.mod`, YAML, runtime, executable pseudo-code, calibration, and solver syntax? | `PASS` | Markdown prose/tables only | none |
| `ACR-007` | Does the surface avoid branch truth/corrected model claims? | `PASS` | L64A planning-only; alternatives retained; non-claims | none |
| `ACR-008` | Can a senior PI quickly see the decision logic? | `BLOCK_REPAIRABLE` | current surface moves from header to interpretation to large tables; it does not have a one-screen decision summary | add one-screen decision summary before metadata tables |
| `ACR-009` | Does the surface explain why each branch/guard matters? | `BLOCK_REPAIRABLE` | row table says what is retained but not the consequence of losing it | add consequence map for branch/guard deletion |
| `ACR-010` | Does the surface recommend a next gate? | `BLOCK_REPAIRABLE` | later diagnostic map lists possible diagnostics but no prioritized next gate | add next-gate recommendation and non-authorization boundary |

## Adversarial Findings

The surface is mechanically compliant but not yet strong enough as a senior-PI meeting object.
It is table-first and control-metadata-heavy. A PI can verify that branches and guards are present,
but the surface does not immediately answer:

```text
What is selected for planning?
What uncertainty remains live?
Which unresolved issue most deserves the next gate?
What would be dangerous to do next?
```

These are same-surface repair issues. They do not require model authoring, runtime, YAML edits, or
new source evidence.

## Review Verdict

```text
PASS_SURFACE_V1_MECHANICAL_CONTRACTS
BLOCK_REPAIRABLE_SURFACE_V1_PI_USEFULNESS_GAP
REPAIR_SAME_SURFACE_BEFORE_GUARD_TRIAGE
```
