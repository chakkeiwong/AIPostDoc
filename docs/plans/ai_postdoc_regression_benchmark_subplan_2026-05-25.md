# AI-PostDoc Regression Benchmark Subplan

Date: 2026-05-25

## Purpose

Turn BGS from a local rescue magnet into a benchmark fixture for reusable AI-PostDoc behavior.

## Benchmark Lanes

### Lane 1: BGS Failed Case

Mandatory bad fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

Expected failures:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
pdf_requires_governance_history_to_understand
persona_retell_failed
common_sense_veto
```

Automatic execution of the BGS Snapshot 08 benchmark lane is governed by:

```text
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_subplan_2026-05-26.md
docs/AIpostdoc/templates/automatic_execution_state_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
```

The BGS benchmark directory may be created only after consolidated controller installation review
accepts. BGS work remains benchmark evidence, not product-capability acceptance.

Common-sense rendered-artifact regression fixture:

```text
docs/AIpostdoc/regression_fixtures/common_sense_rendered_artifact_failures_2026-05-30.md
```

Experience-to-controller learning regression fixture:

```text
docs/AIpostdoc/regression_fixtures/experience_to_controller_learning_failures_2026-05-30.md
```

Proposal-persuasion reader-pull regression fixture:

```text
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

Any benchmark lane that produces a reader-facing rendered artifact must run the common-sense gate
before audit, exposition, final review, Snapshot authorization, or capability claims can count.
The BGS failed fixtures must be rejected not only for audit/exposition problems but also for common
sense when a fresh persona cannot retell the document or needs governance history to understand why
it exists.

Any benchmark lane that produces a proposal-class front-door artifact, such as a benchmark
proposal, thesis introduction, panel-facing product-design opening, or product proposal, must also
run the persuasive proposal / reader-pull gate after common-sense review. The May 31 dry
understandable Workbench opening must be rejected as proposal-ready even though it passed
common-sense retell/no-rescue review. A benchmark plan that lets implementation-spec scaling,
approval probability, proposal/product acceptance, thesis-introduction claims, readiness claims, or
capability claims run before reader-pull review fails closed.

After a proposal-class benchmark, product, panel, or thesis-introduction front door passes
reader-pull/proposal-proof review, the lane must run the post-proposal first-slice build/review
contract gate before direct implementation, implementation-spec scaling, approval probability,
acceptance, readiness, capability claims, or product-build expansion. The gate must be
fixture-bounded and must preserve the proposal/prototype/product evidence ladder. A benchmark plan
that treats a proposal pass as implementation authorization fails closed as:

```text
post_proposal_first_slice_contract_gate_missing
proposal_pass_used_as_direct_implementation_authorization
proposal_pass_used_as_implementation_readiness
implementation_spec_scaling_before_first_slice_contract_gate
first_slice_contract_expanded_into_product_build
```

After any benchmark-lane governance/controller patch whose purpose is to improve reader-facing
outputs, the lane must run the governance-to-reader-output pressure gate before another governance
patch is used as the default next move. The lane must name a rendered reader-facing artifact batch
and fresh common-sense review plan, or a precise blocker. PDF/page/review/gate/artifact counts do
not count as benchmark reader progress. A benchmark plan that substitutes governance residue or PDF
quantity for reader understanding fails closed as:

```text
governance_to_reader_output_pressure_gate_missing
governance_artifact_count_substituted_for_reader_progress
pdf_count_substituted_for_reader_progress
controller_patch_accepted_without_reader_facing_cashout
rendered_artifact_batch_without_fresh_reader_review
```

Any benchmark lane that produces a surprising success, a repeated failure, or a common-sense block
must also ask whether the event teaches a reusable AI-PostDoc controller lesson. If yes, the lane
must run `MSX controller-learning extraction` before another local artifact sprint. If no, the lane
must record a validated no-change learning verdict with evidence. BGS substrate work that correctly
blocks downstream prose but degenerates into table ritual still fails the learning fixture unless
it extracts a controller lesson about reader-understanding and anti-padding discipline.

After `MSX` captures a reusable lesson, the lane must run:

```text
MSX-I lesson_to_controller_installation_gate
```

before local artifact repair, mini-demo creation, proposal rewrite, implementation-spec scaling, or
execution of a close-record local frontier. The experience-to-controller learning fixture includes
the June 2 failure where a reusable lesson was captured but the agent recommended local mini-demo
work before checking installation in the master program. Any benchmark plan that repeats this
blocks as:

```text
local_repair_recommended_before_controller_lesson_installed
close_record_frontier_executed_without_installation_check
user_had_to_ask_is_this_in_master_program
```

### Lane 2: Clean Canonical DSGE/NK Paper

Purpose: establish that the workflow can reconstruct a standard model without BGS-specific
forensics. Acceptance requires a clean source registry, equation inventory, notation contract,
derivation ledger, model reconstruction, and a human-readable foundation exposition.

The specific paper/project may be selected later by the PI or by an approved benchmark-selection
micro-step.

### Lane 3: Unseen Paper/Project

Purpose: holdout test for generalization. This lane must not be tuned using the BGS fixtures. The
agent must use the same micro-gated workflow.

Protocol, gate, template, or future-work language is not enough for product-capability acceptance.
Before any artifact may claim reusable AI-PostDoc product capability, Lane 3 must produce an
execution package:

```text
unseen_paper_selection_record.md
unseen_paper_micro_step_contracts.md
unseen_paper_source_registry.md
unseen_paper_model_reconstruction_or_blocker.md
unseen_paper_reader_facing_exposition_sample.md
unseen_paper_audit_grounding_review.md
unseen_paper_scholarly_exposition_review.md
unseen_paper_mcp_usage_manifest.md
unseen_paper_benchmark_verdict.md
```

If that package cannot be produced, the only valid closure artifact is
`unseen_paper_benchmark_blocker.md`.
The blocker must identify the missing permission, source, tooling, or budget; explain why
protocol-only acceptance would be fake progress; and state that AI-PostDoc product-capability
acceptance is denied until the blocker is cleared. A blocker is a stop certificate for capability
claims, not a substitute for capability evidence.

## Benchmark Success Criteria

The controller is not product-accepted unless it:

- rejects all mandatory BGS bad fixtures for the intended reasons;
- completes or precisely blocks the clean canonical benchmark;
- completes the unseen-paper execution package;
- keeps audit metadata out of reader-facing prose;
- passes common-sense rendered-artifact review for any reader-facing rendered benchmark artifact;
- passes persuasive proposal / reader-pull review for any proposal-class benchmark, product, panel,
  or thesis-introduction artifact;
- runs the post-proposal first-slice build/review contract gate before relying on a proposal-class
  pass for any prototype/build/spec/readiness frontier;
- runs the governance-to-reader-output pressure gate after accepted governance/controller patches
  whose purpose is to improve human-facing benchmark artifacts;
- runs experience-to-controller learning extraction when local benchmark experience reveals a
  reusable process lesson;
- runs lesson-to-controller installation before local repair when that reusable lesson is not yet
  installed or explicitly declined;
- records MCP usage and review target classes.

Controller installation may pass before Lane 3 execution. AI-PostDoc product-capability acceptance
may not. A bounded blocker can close execution bookkeeping only as
`PRODUCT_CAPABILITY_DENIED_PENDING_UNSEEN_BENCHMARK`, never as product acceptance.
