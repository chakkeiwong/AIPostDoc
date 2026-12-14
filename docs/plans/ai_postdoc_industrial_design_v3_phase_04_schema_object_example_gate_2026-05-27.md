# V3 Phase 04: Schema / Object Example Gate

Output:

```text
product_design_package_2026_05_27/schema_pack.md
```

Contract: define core data/state objects with examples and invariants.

Required objects: ObjectiveContract, DefectResponse, SurfaceSpec, StepVerdict, ReviewEvent,
FrontierItem, MvpTicket, EvalFixture.

For each object include: fields, required/optional distinction, status enum where relevant,
invariants, valid example, invalid example, linked surfaces/APIs/tests.

Veto checks:

- any required object missing;
- fields but no examples;
- valid examples but no invalid examples;
- no status enum for stateful objects;
- no invariant;
- no link to surface/API/test;
- implementation readiness claimed.

Same-artifact repair: patch `schema_pack.md` until all vetoes clear and final verdict is `PASS`.
