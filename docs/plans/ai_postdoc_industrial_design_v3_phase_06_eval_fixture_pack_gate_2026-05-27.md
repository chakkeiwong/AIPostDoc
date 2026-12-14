# V3 Phase 06: EVAL Fixture Pack Gate

Output:

```text
product_design_package_2026_05_27/eval_fixture_pack.md
```

Contract: define EVAL-01 through EVAL-07 as concrete fixture specifications.

For each fixture include: input, expected Workbench behavior, expected state delta, doc-generator
failure, owning component, linked API/test.

Veto checks:

- any EVAL-01 through EVAL-07 missing;
- fixture has no input;
- fixture has no expected behavior;
- fixture has no expected state delta;
- fixture has no doc-generator failure;
- fixture has no owning component;
- fixture claims code test has passed.

Same-artifact repair: patch `eval_fixture_pack.md` until all vetoes clear and final verdict is
`PASS`.
