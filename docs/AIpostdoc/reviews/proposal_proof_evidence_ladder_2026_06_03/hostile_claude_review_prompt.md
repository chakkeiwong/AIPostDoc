# Hostile Claude Review Prompt: Proposal Proof Evidence Ladder Patch

You are Claude Code acting as a hostile reviewer. Try to reject this controller patch before
accepting it.

Task class:

```text
AI-PostDoc reusable controller patch review
```

Scope:

```text
Review only the proposal proof evidence ladder controller patch.
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.

## Files To Inspect

Decision Kernel and plan:

```text
docs/plans/ai_postdoc_proposal_proof_evidence_ladder_decision_plan_2026-06-03.json
docs/plans/ai_postdoc_proposal_proof_evidence_ladder_patch_plan_2026-06-03.md
```

Patched controller surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/AIpostdoc/templates/proof_exhibit_repair_template.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

Motivating failure:

```text
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/calibrated_reader_pull_review.md
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/close_record.md
```

## Hostile Questions

Reject unless all answers are satisfactory:

1. Is an artifact-class evidence ladder installed in the master program, micro workflow, review
   architecture, skill, reader-pull gate template, persona prompt template, aggregation template,
   proof-exhibit template, and regression fixture?
2. Does the ladder distinguish proposal proof, prototype proof, and product-capability proof?
3. For proposal-class artifacts, does the patch require a concrete first-build proof plan such as
   worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit?
4. Does the patch still block vague, non-inspectable, or disconnected proposal proof plans?
5. Does the patch forbid rejecting a proposal merely because the product is not already built?
6. Does the patch make live rendered interaction/executable trace optional stronger evidence for
   proposals, but mandatory only for prototype/implementation/product-capability claims?
7. Does the patch prevent proposal proof from being overclaimed as implementation readiness or
   product capability?
8. Would the patch catch the June 3 category error where reader-pull review demanded a real
   rendered interaction or live prototype trace from a proposal-class artifact?
9. Does the patch avoid weakening the calibrated reader-pull gate into "anything with a mock
   example passes"?
10. Does the patch avoid product/proposal/readiness/capability/thesis/BGS/Snapshot/monograph
    overclaims?

## Rejection Conditions

Return `REJECT` if any of the following hold:

- The evidence ladder is missing from a required surface.
- Proposal proof is not distinguished from prototype or product-capability proof.
- Vague proof plans can pass.
- Live prototype/product evidence is still mandatory for proposal-class pass.
- Proposal proof can certify product capability, implementation readiness, or proposal acceptance.
- The regression fixture for the June 3 over-demanded live-trace category error is missing.
- The patch only changes templates but not controller/skill surfaces.
- The patch overclaims beyond controller repair.

## Required Output Format

Start with exactly one verdict line:

```text
VERDICT: ACCEPT
```

or

```text
VERDICT: REJECT
```

Then provide:

```text
## Findings
<ordered findings with file/path evidence>

## Required Repairs
<repairs if REJECT, or "None" if ACCEPT>

## Non-Claims Check
<state whether overclaim boundaries are preserved>

## Exact Next Frontier
<if ACCEPT, name the next controller-consistent frontier; if REJECT, name the repair frontier>
```
