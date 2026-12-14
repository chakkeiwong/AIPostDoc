# V2 Phase 8: Full Thesis-Level Industrial Product Review

Review target: `thesis_level_industrial_project_proposal_review`

## Objective

Ask whether the rewritten thesis reads as a real thesis-level industrial project proposal.

## Required Review Questions

- What is the AI Postdoc product?
- Who uses it?
- What problem/pain does it solve?
- What is the MVP?
- What are the product surfaces/workflows?
- What are the components?
- What is the data/state model?
- What is the control loop?
- What are the APIs/MCP boundaries?
- What are 2-3 possible build paths?
- What should be built first, and why?
- How would we test that the system is actually an AI Postdoc rather than a doc generator with rules?
- Did the appendix get removed or externalized?
- Does each major case-study defect receive a product response?

## Veto Diagnostics

- product concept remains governance commentary;
- surfaces/workflows are absent or generic;
- appendix remains;
- case defects are not answered by product behavior;
- MVP tickets are not builder-actionable;
- review accepts row presence rather than thesis-level product quality.

If review blocks, write a repair memo and preserve the next executable frontier.

If review accepts with named weaknesses, do not treat ACCEPT as terminal until each weakness is
classified:

```text
thesis-blocking
product-spec-blocking
implementation-spec-frontier
polish-only
out-of-scope
```

Any `product-spec-blocking` or `implementation-spec-frontier` item becomes mandatory Phase 9 work
unless the user explicitly pauses. A final report may not call that frontier optional.

Non-claims: this review does not certify Phase 7 unless explicitly asked and accepted under that
target.
