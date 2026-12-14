# V5 Phase 01 Worked Product Trace Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/worked_product_trace.md
```

Unit contract:

Create one continuous end-to-end Workbench session under stable ID `TRACE-V5-001`.

Required content:

- user starts task;
- exact `ObjectiveContract` JSON;
- exact `DefectResponse` row before repair;
- diagnostic `BLOCK_WITH_SAME_ARTIFACT_REPAIR`;
- same-artifact repair patch;
- diagnostic `PASS`;
- `ReviewEvent`;
- `FrontierItem`;
- persisted file/event paths;
- EVAL result tied to the trace.
- row-level lineage using `trace_id=TRACE-V5-001`, command IDs, API call IDs, event IDs, object IDs,
  and object versions.

Veto diagnostics:

- no stable trace ID;
- sequence is not continuous;
- no exact JSON/object examples;
- no BLOCK before repair;
- repair target is not the same artifact;
- no PASS after repair;
- no review event or frontier item;
- no persisted path/event evidence;
- no EVAL result;
- any row lacks trace ID, object ID/version, or event ID;
- examples are illustrative rather than part of the same lineage chain;
- any thesis/snapshot/prose rewrite starts before this package is accepted;
- implementation readiness claimed.

Same-artifact repair rule:

Repair `worked_product_trace.md` until the exact scenario is complete. Do not move to transcript
pack while any veto remains.

Pass condition:

The artifact shows the full scenario in executable-looking form and ends with final verdict `PASS`.

Integration condition:

All later packs must reference `TRACE-V5-001`.

Non-claims:

The trace is a design fixture, not proof that code exists or tests have run.
