# V5 Phase 05 Persisted Event Log/File Layout Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/persisted_event_log_and_file_layout.md
```

Unit contract:

Specify repository-local persistence for `TRACE-V5-001`.

Required content:

- JSON file layout;
- IDs;
- version fields;
- append-only `event_log.jsonl`;
- object file paths;
- linkage across `ObjectiveContract`, `DefectResponse`, `StepVerdict`, `ReviewEvent`, and
  `FrontierItem`;
- resume behavior after outage.
- event rows that link command ID, API call ID, object ID, object version, and previous event ID.

Veto diagnostics:

- no file layout;
- no event examples;
- no IDs or version fields;
- no append-only behavior;
- no object linkage;
- no resume behavior;
- no tie to `TRACE-V5-001`;
- event rows cannot be resolved to transcript/API/state/EVAL/builder rows;
- event sequence is not append-only or not ordered by previous event ID;
- any thesis/snapshot/prose rewrite starts before this package is accepted;
- implementation readiness claimed.

Same-artifact repair rule:

Repair the persistence layout or event examples in the same artifact before advancing.

Pass condition:

A reader can see exactly which files/events would preserve and resume the trace.

Integration condition:

The thesis may mention persistence only with the passing layout and event examples.

Non-claims:

The layout is a design target, not an existing persistence implementation.
