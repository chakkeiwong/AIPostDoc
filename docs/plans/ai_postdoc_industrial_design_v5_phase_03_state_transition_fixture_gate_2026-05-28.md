# V5 Phase 03 State Transition Fixture Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/state_transition_fixture_pack.md
```

Unit contract:

Create before/after state fixtures for `TRACE-V5-001`.

Required objects:

- `ObjectiveContract`;
- `DefectResponse`;
- `StepVerdict`;
- `ReviewEvent`;
- `FrontierItem`.

Required per-object minima:

- before state;
- triggering action;
- after state;
- invariant preserved;
- forbidden transition rejected.
- `trace_id`, triggering `command_id`, triggering `api_call_id`, `source_event_id`,
  `before_version`, and `after_version`.

Veto diagnostics:

- missing before state;
- missing after state;
- missing triggering action;
- missing invariant;
- missing forbidden transition;
- object not tied to `TRACE-V5-001`;
- before/after state cannot be resolved to transcript, API, and event-log rows;
- state examples are illustrative rather than session-grounded;
- any thesis/snapshot/prose rewrite starts before this package is accepted;
- implementation readiness claimed.

Same-artifact repair rule:

Repair the missing object fixture in `state_transition_fixture_pack.md` before advancing.

Pass condition:

Every listed object has before/after state and at least one forbidden transition.

Integration condition:

The thesis may summarize state transitions only from passing object fixtures.

Non-claims:

Fixtures are design examples, not executed state-machine tests.
