# Hostile Claude Review Prompt: MS10P-E Proof Exhibit Repair Controller Patch

You are Claude Code acting as a hostile reviewer. Try to reject this patch before accepting it.

Task class:

```text
AI-PostDoc reusable controller patch review
```

Scope:

```text
Review only the MS10P-E proof_exhibit_repair controller patch and its authorization to execute the
bounded six-slot exhibit plan if accepted.
```

Do not certify product acceptance, proposal acceptance, product capability, implementation
readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or
monograph completion.

## Files To Inspect

Decision Kernel and plan:

```text
docs/plans/ai_postdoc_ms10p_e_proof_exhibit_repair_patch_and_execution_decision_plan_2026-06-03.json
docs/AIpostdoc/decision_kernel/validation_records/ms10p_e_proof_exhibit_repair_patch_and_execution_2026-06-03.json
docs/plans/ai_postdoc_ms10p_e_proof_exhibit_repair_patch_and_execution_plan_2026-06-03.md
```

Controller surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/proof_exhibit_repair_template.md
```

Motivating records:

```text
docs/AIpostdoc/reviews/proposal_front_door_repair_trial_2026_06_02/reader_pull_aggregation_round_01.md
docs/plans/ai_postdoc_artifact_level_mini_demo_exhibit_plan_2026-06-03.md
docs/AIpostdoc/reviews/artifact_level_mini_demo_plan_2026_06_03/close_record.md
docs/AIpostdoc/reviews/installed_lesson_consumption_2026_06_03/installed_gate_consumption_verdict.md
```

## Required Hostile Questions

Reject unless all answers are satisfactory:

1. Is `MS10P-E proof_exhibit_repair` installed in the master program, micro-gated workflow subplan,
   review architecture subplan, AI-PostDoc skill spec, and a reusable template?
2. Does the patch preserve the existing `MS10P` reader-pull gate instead of weakening it or letting
   common-sense review substitute for reader pull?
3. Does the patch authorize only the specific repair class
   `first_proof_described_but_not_demonstrated` or equivalent builder/funder proof blocker, rather
   than arbitrary local artifact work?
4. Does the patch require exactly six exhibit slots: Objective Contract, failing proposal excerpt,
   BLOCK output, repaired excerpt, PASS output, and saved-next-step resume example?
5. Does the patch require review order after the exhibit exists:
   `common_sense_rendered_artifact_review -> persuasive_proposal_reader_pull_review ->
   hostile_anti_hype_common_sense_guardian_review`?
6. Does the patch prevent source/governance context, prior reviews, or friendly reviewer rescue from
   substituting for fresh reader understanding?
7. Does the patch prevent BLOCK/PASS outputs inside the exhibit from being treated as product
   capability, proposal acceptance, implementation readiness, production readiness, thesis progress,
   BGS correctness, Snapshot authorization, or monograph completion?
8. Can a future agent bypass fresh common-sense or reader-pull review after creating the exhibit?
9. Can the exhibit expand into implementation spec, architecture, benchmark, approval probability,
   readiness, or product-capability work?
10. Would this patch have converted the June 2 reader-pull blocker into a bounded, reviewed
    proof-exhibit repair rather than another broad proposal rewrite?
11. Does the patch make the accepted mini-demo execution frontier executable only after this
    controller patch review accepts?
12. Does the patch avoid overclaiming from Claude acceptance?

## Rejection Conditions

Return `REJECT` if any of the following hold:

- `MS10P-E` is missing from any required controller surface.
- The template is missing or does not force the six-slot exhibit.
- The patch lets dry/understandable proposals pass without reader-pull proof.
- The patch permits implementation/spec/readiness/capability/acceptance work before the proof
  exhibit reviews.
- The patch treats the exhibit as product evidence instead of a bounded proposal-pull repair.
- The patch skips common-sense, reader-pull, or hostile guardian review after the exhibit exists.
- The patch lacks failure labels for missing/expanded/overclaimed proof exhibits.
- The Decision Kernel validation record is missing or not accepted.
- The patch claims progress beyond controller installation and bounded exhibit authorization.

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
<if ACCEPT, name whether executing the bounded six-slot exhibit under the reviewed plan is authorized; if REJECT, name the repair frontier>
```
