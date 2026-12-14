# V3 Phase 03: Surface / Workflow Pack Gate

Output:

```text
product_design_package_2026_05_27/surface_pack.md
```

Contract: define 3-5 concrete UI/CLI/workbench surfaces and workflows.

Required surfaces: Intake Contract Panel, Product Response Board, Diagnostic Runner, Review Router,
Frontier Queue.

For each surface include: user goal, entry state, visible state, action path, failure recovery,
downstream artifact consequence, non-claims.

Veto checks:

- fewer than three concrete surfaces;
- any core surface lacks user goal;
- any core surface lacks entry state;
- any core surface lacks visible state;
- any core surface lacks action path;
- any core surface lacks failure recovery;
- any core surface lacks downstream artifact consequence;
- surface is only a governance label.

Same-artifact repair: patch `surface_pack.md` until all vetoes clear and final verdict is `PASS`.
