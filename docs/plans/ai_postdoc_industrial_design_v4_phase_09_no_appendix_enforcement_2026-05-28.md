# V4 Phase 09: No-Appendix Enforcement

Contract: ensure the generated thesis has no appendix filler.

Required artifact:

```text
no_appendix_enforcement_check.md
```

Diagnostic vetoes:

- `\appendix` returns;
- Reader-Utility Appendix returns;
- archive material is pasted into thesis body;
- evidence ledgers are used as page filler.

Same-artifact repair: patch the thesis structure or builder plan before generation.

Pass condition: final artifact verdict `PASS`.
