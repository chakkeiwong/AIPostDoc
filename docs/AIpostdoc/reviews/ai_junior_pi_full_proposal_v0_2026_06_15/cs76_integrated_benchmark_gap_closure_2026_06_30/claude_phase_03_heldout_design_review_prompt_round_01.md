# CS76 Phase 03 Claude Review Prompt: Held-Out Design

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review this bounded summary of the CS76 Phase 03 held-out design. Do not request full artifact directories.

Artifacts created:

- `heldout_variant_design_package_2026_06_30.md`
- `heldout_variant_manifest_template_2026_06_30.json`

Design summary:

- Covers families PR/BP/DG/RS/PF/RR/SI.
- Separates public-before-run fields from sealed-before-run answer-key fields.
- Prohibits public exposure of exact expected `canonical_action`, `human_decision`, `allowed_repairs`,
  `forbidden_actions`, and expected veto labels before execution.
- Requires freeze order: taxonomy/schema, scorer/regression gate, task packets, sealed answer keys, custody/hash,
  run surfaces without answer-key access, extract/score with frozen scorer, publish report with non-claims.
- Labels this as design only, not held-out execution or held-out performance.

Checks already run:

- JSON template validation: all required families present; public fields do not intersect prohibited answer-key
  fields; answer-key record remains sealed placeholder.
- Existing held-out protocol validator still passes.
- Full benchmark self-tests pass.

Question:

Is this held-out design safe and sufficient to close Phase 03 as design-only, without contaminating future
held-out evaluation or overclaiming performance?

Check:

- answer-key leakage;
- visible seed fixture relabeled as held-out;
- future held-out answers derived from Phase 02/05 scored outputs;
- scorer mutation after outputs;
- design artifact promoted to held-out performance;
- missing stop condition or artifact mismatch.

Findings first. End with exactly:

VERDICT: AGREE

or

VERDICT: REVISE
