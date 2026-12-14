# Hostile Claude Review Prompt Round 02

You must output a verdict now. Do not say you will inspect later. Do not provide preamble.

Start with exactly:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

Review scope: proposal proof evidence ladder controller patch only.

Inspect these files:

```text
docs/plans/ai_postdoc_proposal_proof_evidence_ladder_decision_plan_2026-06-03.json
docs/plans/ai_postdoc_proposal_proof_evidence_ladder_patch_plan_2026-06-03.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/AIpostdoc/templates/proof_exhibit_repair_template.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/calibrated_reader_pull_review.md
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/close_record.md
```

Reject if:

- the evidence ladder is missing from master program, micro workflow, review architecture, skill,
  reader-pull gate template, persona prompt template, aggregation template, proof-exhibit template,
  or regression fixture;
- proposal proof, prototype proof, and product-capability proof are not distinguished;
- proposal-class artifacts no longer require concrete proof plans;
- vague/non-inspectable proof plans can pass;
- live prototype/product evidence is still mandatory for proposal-class pass;
- proposal proof can certify implementation readiness, product capability, proposal acceptance, or
  product acceptance;
- the June 3 over-demanded live-trace category error is not captured as a regression fixture;
- the patch overclaims.

Accept only if the patch:

- requires concrete proposal proof plans such as worked fixture, mock trace, storyboard,
  acceptance test, first-build contract, or proof exhibit;
- forbids blocking proposals merely because the product is not already built;
- treats live traces as optional stronger proposal evidence and mandatory only for prototype,
  implementation-readiness, or product-capability claims;
- preserves calibrated reader-pull and anti-hype standards;
- keeps all non-claims intact.

After the verdict, include:

```text
## Findings
## Required Repairs
## Non-Claims Check
## Exact Next Frontier
```
