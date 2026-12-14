# V5 Phase 02 CLI/UI Transcript Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/cli_ui_transcript_pack.md
```

Unit contract:

Create a command/output transcript for `TRACE-V5-001`.

Required hard minima:

- at least eight commands;
- each command has exact command text;
- each command has output;
- each command has visible state;
- each command has next allowed action;
- each command has blocked action.
- each command has `trace_id`, `command_id`, `api_call_id`, `event_id`, affected object IDs, and
  object versions that resolve in the other packs.

Required actions:

- start task;
- add defect;
- show board;
- evaluate step;
- repair defect;
- rerun diagnostic;
- route review;
- record frontier or resume frontier.

Veto diagnostics:

- fewer than eight commands;
- any command lacks output;
- any command lacks visible state;
- any command lacks next allowed action;
- any command lacks blocked action;
- transcript is descriptive instead of command/output;
- transcript does not bind to `TRACE-V5-001`;
- command rows do not resolve to API, state, and event rows;
- output is a narrative summary rather than terminal-style evidence;
- any thesis/snapshot/prose rewrite starts before this package is accepted;
- implementation readiness claimed.

Same-artifact repair rule:

Repair `cli_ui_transcript_pack.md` command rows until every row has the five required fields.

Pass condition:

The transcript lets a reader imagine operating the Workbench without inferring hidden state.

Integration condition:

Thesis may quote the transcript only after all row diagnostics pass.

Non-claims:

Commands are proposed PATH-A UX fixtures, not evidence that a CLI exists.
