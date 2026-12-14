# V3 Phase 05: API / Payload / Failure-Case Gate

Output:

```text
product_design_package_2026_05_27/api_pack.md
```

Contract: define product API/CLI/MCP boundaries with payloads, results, and failure cases.

Required calls: admit_task, add_defect, evaluate_step, repair_defect, route_review,
record_frontier, resume_frontier, export_design_doc_basis.

For each call include: signature, passing payload, passing result, failing payload, error/result
shape, state transition, owning component.

Veto checks:

- any required call missing;
- signature without payload;
- passing payload without result;
- no failing payload;
- no explicit error/result shape;
- no state transition;
- no owning component;
- API implies live implementation.

Same-artifact repair: patch `api_pack.md` until all vetoes clear and final verdict is `PASS`.
