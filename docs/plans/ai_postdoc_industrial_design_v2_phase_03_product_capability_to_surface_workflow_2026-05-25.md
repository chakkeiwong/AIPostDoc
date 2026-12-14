# V2 Phase 3: Product Capability To Surface/Workflow

Review target: `product_surface_workflow_closed_loop_review`

## Objective

Give each major capability a concrete user-facing or operator-facing product surface and workflow.

## Contract

Each unit must contain:

```text
capability_id
surface name
primary user action
system response
state shown or changed
failure/recovery path
diagnostic
repair action
```

## Closed-Loop Step

Design one surface/workflow unit at a time, diagnose, repair, and only then integrate.

Veto diagnostics:

- surface is only a document section;
- workflow has no user action;
- system response is generic prose;
- no state is shown or changed;
- no failure/recovery behavior is visible;
- a builder cannot sketch the surface from the unit.

Advancement condition: the Product Concept Package contains 3-5 surfaces/workflows that a human
can understand without reading the old appendix.

Non-claims: this phase does not require UI implementation or production design.
