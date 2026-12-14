# V2 Phase 4: Surface To Architecture/Data/API

Review target: `surface_to_architecture_data_api_closed_loop_review`

## Objective

Map accepted surfaces to components, data objects, state transitions, and API/MCP boundaries.

## Contract

Each unit must contain:

```text
surface_id
component
responsibility
data object
state transition
API or MCP boundary
caller/input/output
diagnostic
repair action
```

## Closed-Loop Step

Map one surface-to-architecture unit at a time. Diagnose before advancing.

Veto diagnostics:

- component has no behavior;
- data object has fields but no state transition;
- API has no caller, input, or output;
- MCP boundary collapses all tools into generic evidence;
- architecture does not support the product surface.

Advancement condition: each major surface has a component, state object, API/MCP boundary, and
testable state transition.

Non-claims: this phase specifies architecture but does not implement services.
