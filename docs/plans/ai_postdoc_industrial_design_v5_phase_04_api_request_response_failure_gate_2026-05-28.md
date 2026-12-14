# V5 Phase 04 API Request/Response/Failure Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/api_request_response_failure_pack.md
```

Unit contract:

Create exact request, success response, and failure response examples for the PATH-A API surface
used by `TRACE-V5-001`.

Required APIs:

- `admit_task`;
- `add_defect`;
- `evaluate_step`;
- `repair_defect`;
- `route_review`;
- `record_frontier`;
- `resume_frontier`.

Required per-API minima:

- request payload;
- success response;
- failure response;
- state object read/written;
- one veto or error code;
- trace linkage.
- `api_call_id`, `trace_id`, triggering `command_id`, emitted `event_id`, object IDs, and
  before/after versions.

Veto diagnostics:

- any API missing;
- any API lacks request payload;
- any API lacks success response;
- any API lacks failure response;
- no state object ownership;
- no trace linkage;
- API calls do not form one coherent sequence with stable IDs and version progression;
- API payloads cannot be resolved to transcript, state, and event-log rows;
- payloads are prose summaries instead of JSON-like examples;
- any thesis/snapshot/prose rewrite starts before this package is accepted;
- implementation readiness claimed.

Same-artifact repair rule:

Repair the missing API row in `api_request_response_failure_pack.md` before advancing.

Pass condition:

All seven APIs include exact request/success/failure examples bound to `TRACE-V5-001`.

Integration condition:

The thesis may quote API examples only after this pack passes.

Non-claims:

The API examples are design contracts, not implemented endpoints.
