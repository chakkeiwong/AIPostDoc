# Hostile Claude Review Prompt Round 04: Embedded Evidence

You must output a verdict now. Do not say you will inspect later. Use the embedded line-grounded
evidence below plus the review criteria.

Start with exactly:

```text
VERDICT: ACCEPT
```

or:

```text
VERDICT: REJECT
```

Review scope: proposal proof evidence ladder controller patch only.

Reject if the embedded evidence fails to show:

- evidence ladder in master program, micro workflow, review architecture, skill, reader-pull gate
  template, persona prompt template, aggregation template, proof-exhibit template, and regression
  fixture;
- distinction among proposal proof, prototype proof, and product-capability proof;
- concrete inspectable proposal proof remains required;
- live prototype/product trace is not mandatory for proposal-class pass;
- proposal proof cannot certify implementation readiness, product capability, proposal acceptance,
  or product acceptance;
- June 3 over-demanded live-trace category error is captured and corrected;
- non-claims are preserved.

## Embedded Evidence

Controller surfaces:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md:351:Evidence ladder:
docs/plans/ai_postdoc_master_program_2026-05-25.md:357:| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |
docs/plans/ai_postdoc_master_program_2026-05-25.md:362:A proposal may be blocked for lacking a concrete first-build proof plan. It must not be blocked
docs/plans/ai_postdoc_master_program_2026-05-25.md:403:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/plans/ai_postdoc_master_program_2026-05-25.md:404:proposal_gate_confused_with_prototype_gate
docs/plans/ai_postdoc_master_program_2026-05-25.md:405:live_trace_required_for_proposal_class_pass
docs/plans/ai_postdoc_master_program_2026-05-25.md:407:proposal_proof_plan_accepted_as_product_capability
docs/plans/ai_postdoc_master_program_2026-05-25.md:408:vague_proposal_proof_plan_allowed_to_pass
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:421:- evidence-ladder classification: proposal proof, prototype proof, or product-capability proof;
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:433:| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:434:| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:435:| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:442:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md:451:proposal_proof_plan_accepted_as_product_capability
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:120:Artifact-class evidence ladder:
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:124:| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:125:| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:126:| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:142:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md:151:proposal_proof_plan_accepted_as_product_capability
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:496:Artifact-class evidence ladder:
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:500:| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:501:| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:502:| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:505:reviewer must not block merely because the product has not already been built. A live trace or
docs/AIpostdoc/skills/ai_postdoc/SKILL.md:535:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
```

Templates:

```text
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:57:| proposal proof not confused with prototype/product proof |  |  |
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:75:| proposal proof not overclaimed as product capability |  |  |
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:91:Artifact-class evidence ladder:
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:95:| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:96:| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:97:| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:99:A proposal may block for lacking a concrete first-build proof plan. It must not block merely because
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md:185:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:50:Artifact-class evidence ladder:
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:54:| proposal proof | concrete worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit showing expected inputs/outputs | already-built live product, executable prototype, repeated benchmarks |
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:55:| prototype proof | rendered/live interaction, executable trace, smoke output, or local run evidence for the claimed prototype behavior | production hardening or repeated product-capability benchmarks |
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:56:| product-capability proof | repeated benchmark/use-case evidence, robustness checks, comparison evidence, and failure analysis | proposal-only mock evidence |
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:60:from the reason to care. You must not block merely because the product is not already built. A live
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:72:   Is it proposal proof, prototype proof, or product-capability proof?
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:128:the artifact claims prototype/product capability using only proposal proof
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md:134:a proposal-class artifact lacks a live rendered interaction
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md:54:| proposal proof not confused with prototype/product proof |  |  |
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md:76:| proposal proof not overclaimed as product capability |  |  |
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md:96:| vague proposal proof plan allowed to pass |  |  |
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md:128:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/AIpostdoc/templates/proof_exhibit_repair_template.md:41:proposal proof
docs/AIpostdoc/templates/proof_exhibit_repair_template.md:95:| proposal proof standard applied, not prototype/product proof standard |  |  |
docs/AIpostdoc/templates/proof_exhibit_repair_template.md:117:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/AIpostdoc/templates/proof_exhibit_repair_template.md:120:proposal_proof_plan_accepted_as_product_capability
```

Regression and live evidence:

```text
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:162:## Fixture 5: Proposal Gate Confused With Prototype Gate
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:180:-> reviewer asks for a real rendered interaction or live prototype trace
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:188:| proposal proof, prototype proof, and product-capability proof are distinguished | PASS |
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:189:| proposal proof may be a worked fixture, mock trace, storyboard, acceptance test, first-build contract, or proof exhibit | PASS |
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:190:| vague or non-inspectable proposal proof still blocks | PASS |
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:192:| proposal proof does not certify implementation readiness or product capability | PASS |
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md:199:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
docs/AIpostdoc/reviews/proposal_proof_evidence_ladder_2026_06_03/june3_exhibit_evidence_ladder_rerun_review.md:4:artifact_class_applied: proposal proof
docs/AIpostdoc/reviews/proposal_proof_evidence_ladder_2026_06_03/june3_exhibit_evidence_ladder_rerun_review.md:16:belongs to prototype-proof or product-capability proof, not proposal proof.
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/close_record.md:179:The live rendered interaction / live prototype trace demand is invalid as a mandatory
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/close_record.md:180:proposal-class pass condition. It applies to prototype proof or product-capability proof, not to
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/close_record.md:181:proposal proof. Under the installed evidence ladder, the same exhibit was rerun as proposal proof
docs/AIpostdoc/reviews/ms10p_e_proof_exhibit_repair_2026_06_03/close_record.md:189:reader_pull_review_overdemanded_implementation_evidence_for_proposal_class_artifact
```

Validation evidence:

```text
Decision Kernel validation: accepted
tests/test_decision_kernel.py: 12 passed
```

After the verdict, include:

```text
## Findings
## Required Repairs
## Non-Claims Check
## Exact Next Frontier
```
