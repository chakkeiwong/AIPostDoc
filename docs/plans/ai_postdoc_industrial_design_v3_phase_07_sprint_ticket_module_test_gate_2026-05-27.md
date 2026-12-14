# V3 Phase 07: Sprint / Ticket / Module / Test Gate

Output:

```text
product_design_package_2026_05_27/sprint_ticket_pack.md
```

Contract: convert the package into first-sprint planning artifacts.

For each first-sprint ticket include: ticket id, module/file path, owner component, input/output,
test file, acceptance criterion, linked EVAL fixture, non-MVP exclusions.

Veto checks:

- fewer than six first-sprint tickets;
- ticket lacks module/file path;
- ticket lacks owner component;
- ticket lacks input/output;
- ticket lacks test file;
- ticket lacks acceptance criterion;
- ticket lacks linked EVAL fixture;
- no non-MVP exclusions.

Same-artifact repair: patch `sprint_ticket_pack.md` until all vetoes clear and final verdict is
`PASS`.
