# V6 Phase 09 Proposal Generation Gate

Output artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/panel_comprehension_package_2026_05_28/proposal_generation_readiness_gate.md
```

Unit contract:

Authorize proposal/PDF generation only after all Panel Reviewer Comprehension artifacts pass.

Required content:

- checklist of Phase 01 through Phase 08 artifacts and verdicts;
- confirmation that approval probability is at least 75 percent;
- confirmation that raw IDs are demoted from the main path;
- outline for a panel-readable proposal/PDF;
- source mapping from comprehension artifacts to proposal sections;
- no-appendix and non-claim checks;
- explicit authorization or block.

Veto diagnostics:

- any Phase 01 through Phase 08 artifact is missing or BLOCK;
- approval probability is below 75 percent;
- proposal outline starts with trace IDs, governance history, or BGS lineage;
- source mapping is absent;
- appendix returns;
- implementation readiness is claimed.

Same-artifact repair rule:

Repair only the readiness gate or the failing earlier artifact; do not generate proposal prose while
the gate blocks.

Pass condition:

The artifact explicitly authorizes proposal/PDF generation under v6.

Integration condition:

Only after this gate passes may `build_thesis_monograph.py` or a new product proposal file be
materially rewritten.

Non-claims:

Generation authorization is not panel approval.
