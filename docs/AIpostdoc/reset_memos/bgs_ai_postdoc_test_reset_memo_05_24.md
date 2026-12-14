# BGS AI PostDoc Test Reset Memo 05-24

Date: 2026-05-24
Workspace: `/home/chakwong/python/DynareMCP`
Branch: `main`
Track: AI PostDoc / BGS thesis-governance and foundation-behavior test

## Shutdown State

This reset memo records the current BGS AI PostDoc state before shutdown. The session covered three
linked events:

1. Canonical foundation-layer governance repair.
2. A BGS foundation package plus Snapshot 07 rewrite experiment.
3. A failed anti-fake-work governance repair plan review.

The important conclusion is blunt:

```text
The foundation-autonomy governance improved, but the actual BGS foundation package failed
scholarly quality. The latest anti-fake-work repair did not execute because Claude rejected the
plan through the maximum five plan-review rounds.
```

## Durable Artifacts To Preserve

Canonical foundation-layer governance repair:

```text
docs/AIpostdoc/plans/canonical_foundation_layer_governance_plan_2026-05-23.md
docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/
docs/AIpostdoc/templates/foundation_package_template.md
docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md
docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md
docs/AIpostdoc/templates/foundation_coverage_gate_template.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md
```

BGS foundation and Snapshot 07 experiment:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/
```

Anti-fake-work control attempt:

```text
docs/AIpostdoc/plans/anti_fake_work_foundation_control_plan_2026-05-24.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/
```

Governance files touched in the foundation-autonomy repair:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
```

## Current Diagnosis

The earlier Snapshot 06 problem was:

```text
artifact_disposition_without_foundational_model_spine
```

Snapshot 06 improved artifact disposition, page count, equation count, proposition/table count, and
review status, but it still read like a logbook because it lacked a canonical model spine.

The later foundation package exposed a deeper failure:

```text
fake_work_with_governance_compliance
```

The package had the expected files, a compiled PDF, labels, gates, non-claims, and Claude
acceptance under a narrow target. But the foundation chapters were not serious scholarly
foundation chapters: no real citation discipline, no source-grounded equation inventory, no
mechanical derivation ledger, weak notation provenance, weak literature motivation, and generic
textbook-style prose.

## Negative Controls

Treat these as failed artifacts and regression fixtures for future anti-fake-work governance:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/final_foundation_report.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/final_dominance_verdict.md
```

A future reviewer should reject these as evidence of scholarly foundation success, even though they
are useful records of the failure.

## Anti-Fake-Work Plan Review Outcome

Plan file:

```text
docs/AIpostdoc/plans/anti_fake_work_foundation_control_plan_2026-05-24.md
```

Review directory:

```text
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/
```

Claude plan-review verdicts:

```text
round_01: REJECT
round_02: invalid_no_top_level_verdict
round_03: REJECT
round_04: REJECT
round_05: REJECT
```

Final status:

```text
plan_review_max_rounds_reached_without_acceptance
review_veto_blocker_frontier_open
```

No live anti-fake-work governance execution was performed after the plan failed acceptance. This is
intentional. The user task required execution only after Claude accepted the plan.

## What The Next Repair Must Add

Start from Claude Round 05 requirements. The next anti-fake-work repair must require:

- `scholarly_foundation_chapter_review` and `hostile_fresh_scholarly_review` to be invalid unless
  all referenced equation/notation/derivation/code IDs resolve to accepted substrate rows.
- Every nontrivial displayed equation to have both machine-readable TeX metadata and a
  reader-visible citation or source-equation reference.
- Review templates to include mandatory negative-control checklist rows for missing `\label`,
  visible citation, `foundation_equation_id`, `source_id`, `source_equation_id`, `notation_id`,
  `derivation_obligation_id`, `code_alignment_id` or certificate, accepted substrate review
  artifacts, and generic textbook paraphrase.
- The gold-standard comparator to be used as an active scoring instrument, not just a pre-prose
  file.
- Older foundation-readiness and thesis-readiness review targets to be non-authoritative unless
  they enforce the new substrate and equation-level schema.
- Simplified, stripped-down, didactic, or baseline equations to be forbidden unless recorded as
  transformations of a specific `source_equation_id`.
- 100 percent displayed-equation source-and-derivation linkage as a hard veto.
- The failed 2026-05-23 foundation and Snapshot 07 files to be mandatory regression fixtures in
  `AGENTS.md` and `CLAUDE.md`.

## Files To Avoid Staging In Future

Do not stage:

```text
.codex
*.aux
*.fdb_latexmk
*.fls
*.log
*.out
*.toc
__pycache__/
*.pyc
```

Durable PDFs, TeX files, Markdown ledgers/reviews, `.mod` files, build logs, plans, templates, and
reset memos are the intended artifacts.

## Recommended Next Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Continue the anti-fake-work foundation governance repair from:
docs/AIpostdoc/reset_memos/bgs_ai_postdoc_test_reset_memo_05_24.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/final_convergence_report.md

Do not rewrite BGS thesis chapters. Do not produce a new Snapshot. Do not run pydsge. Do not
clone/install packages. Do not run MCMC/HMC/posterior/long likelihood jobs. Use apply_patch for
edits. Preserve unrelated dirty work.

Start from Claude Round 05 requirements. Patch the anti-fake-work plan first. Do not execute live
governance patches until Claude accepts the plan, unless the PI explicitly overrides the
plan-review veto.
```

## Shutdown Checklist

- Reset memo written.
- Commit requested by PI.
- Push requested by PI.
- After commit and push, a fresh agent should run:

  ```text
  git pull
  git status --short
  git log --oneline -5
  ```

and then read this memo plus the anti-fake-work final convergence report.

---

# Reboot Addendum: 2026-05-26 Automatic Execution State

Date: 2026-05-26
Workspace: `/home/chakwong/python/DynareMCP`
Current branch: `main`
Reason for update: network outage / shutdown preparation during AI-PostDoc automatic-execution
repair.

## Most Important Current State

Do not resume by writing Snapshot 08. Snapshot 08 is still not authorized.

Current active task:

```text
AI-PostDoc master-program automatic execution repair and BGS benchmark execution task
```

Current active plan:

```text
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
```

Current review directory:

```text
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/
```

Current plan-review status:

```text
round_01 = INVALID_NO_TOP_LEVEL_VERDICT
round_02 = REJECT, valid gap: consolidated controller review loop not fully automatic
round_03 = REJECT, valid gap: BGS micro-step review loops not fully automatic
```

No consolidated controller acceptance review has been run yet. No BGS benchmark path artifacts have
been created yet. No Snapshot 08 authorization gate exists yet. No Snapshot 08 has been produced.

## What Happened Since The Original 05-24 Memo

Several later governance repairs succeeded:

1. v4 anti-fake-work delegated-authority closure was accepted.
2. BGS foundation v2 and Snapshot 07 v2 were produced, but the PI judged Snapshot 07 v2 still bad:
   it was audit-metadata-heavy and not a human-readable DSGE/macroeconomic monograph.
3. The work pivoted from "fix BGS" to "use BGS as a real-life regression fixture for building an
   AI-PostDoc application agent."
4. A master-program behavior controller was created:

   ```text
   docs/plans/ai_postdoc_master_program_behavior_controller_plan_2026-05-25.md
   docs/plans/ai_postdoc_master_program_2026-05-25.md
   docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
   docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
   docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
   docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
   docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
   docs/AIpostdoc/skills/ai_postdoc/SKILL.md
   ```

5. The first full controller execution review ended with:

   ```text
   docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
   Claude execution verdict = REJECT
   blocker = protocol_only_unseen_paper_benchmark_loophole
   ```

6. A narrow unseen-paper benchmark closure loop fixed that blocker:

   ```text
   docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md
   Claude plan verdict = ACCEPT, round 01
   Claude execution verdict = ACCEPT, round 02
   ```

   Key installed rule:

   ```text
   Product-capability acceptance requires an actual unseen-paper benchmark execution package and
   verdict. A bounded unseen-paper blocker is not an acceptance path; it denies product capability.
   ```

7. Repo-level autonomous Claude review behavior was installed:

   ```text
   AGENTS.md
   CLAUDE.md
   docs/plans/ai_postdoc_master_program_2026-05-25.md
   docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
   docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
   docs/AIpostdoc/skills/ai_postdoc/SKILL.md
   docs/AIpostdoc/templates/autonomous_review_loop_template.md
   ```

   Key installed rule:

   ```text
   Claude Code review is internal validation, not PI approval. If the task/plan specifies exact
   command, target class, max rounds, artifacts to inspect, rejection conditions, and stop
   conditions, the agent must run the review loop automatically.
   ```

   Failure label:

   ```text
   prompt_fatigue_due_to_redundant_review_permission_request
   ```

## Current Automatic Execution Plan Status

Plan file:

```text
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
```

The plan objective is correct: after controller acceptance, the AI-PostDoc master program should
automatically continue through:

```text
controller installation acceptance
-> BGS benchmark micro-gated path
-> Snapshot 08 authorization gate
-> Snapshot 08 generation if authorized
-> Snapshot 08 review/repair loop
-> final benchmark status report
```

Claude plan review history:

```text
round_01 = INVALID_NO_TOP_LEVEL_VERDICT
round_02 = REJECT
round_03 = REJECT
```

Round 02 rejection:

```text
The consolidated controller review was described but not fully installed as an automatic review
loop. It lacked max rounds, invalid/no-verdict handling, valid-rejection patch-and-rerun semantics,
and stop certificates.
```

Codex patched the plan to add a full automatic loop contract for:

```text
ai_postdoc_consolidated_controller_installation_review
```

Round 03 rejection:

```text
The plan still lacks a fully specified automatic BGS micro-step review loop contract comparable to
the consolidated controller loop. The plan says each BGS step must run diagnostic review, patch,
and rerun, but does not specify exact command/model, target mapping by step, max rounds,
invalid/no-verdict handling, valid rejection handling, stop certificates, no-PI-approval rule, and
automatic continuation after each micro-step.
```

This round 03 rejection is valid. Do not rebut it. Patch the plan.

## Immediate Next Patch After Reboot

Patch:

```text
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
```

Add a plan-level automatic BGS micro-step review loop contract parallel to the consolidated
controller review loop.

Minimum required section:

```text
## BGS Micro-Step Automatic Review Loop Contract
```

It must include:

1. Exact command/model:

   ```text
   claude -p --model claude-opus-4-7 --effort max '<review prompt>'
   ```

2. Target-class mapping by step:

   ```text
   source registry -> bgs_benchmark_micro_step_review
   code registry/certificate -> bgs_benchmark_micro_step_review
   primary foundation choice -> bgs_benchmark_micro_step_review
   equation inventory -> bgs_benchmark_micro_step_review or audit_grounding_review
   notation contract -> bgs_benchmark_micro_step_review or audit_grounding_review
   derivation ledger -> bgs_benchmark_micro_step_review or audit_grounding_review
   model reconstruction -> bgs_benchmark_micro_step_review
   human-readable foundation exposition -> scholarly_exposition_review and reader_facing_exposition_gate
   audit grounding -> audit_grounding_review
   regression fixture rejection -> ai_postdoc_regression_fixture_review
   Snapshot 08 authorization -> snapshot08_authorization_gate_review
   Snapshot 08 reviews, if produced -> thesis_trajectory_review, audit_grounding_review,
     scholarly_exposition_review, reader_facing_exposition_gate, ai_postdoc_regression_fixture_review
   ```

3. Maximum rounds:

   ```text
   max 5 rounds per micro-step review loop
   ```

4. Valid rejection handling:

   ```text
   patch the micro-step artifact and rerun within the declared budget
   ```

5. Invalid/no-verdict handling:

   ```text
   rerun, tighten prompt, or embed live inspection transcript within the declared budget
   ```

6. Stop certificates:

   ```text
   claude_hard_veto_after_max_rounds
   missing_source_access_precise_blocker
   missing_code_access_precise_blocker
   build_tooling_blocker_precise
   explicit_user_pause
   safety_blocker
   permission_blocker
   forbidden_compute_blocker
   snapshot08_authorization_denied
   review_unavailable_no_independent_work
   ```

7. No fresh PI approval:

   ```text
   no fresh PI approval is required for these Claude review loops because the task and plan specify
   the review contract
   ```

8. Continuation rule:

   ```text
   after one micro-step passes, the next safe micro-step starts automatically until true blocker,
   authorization denial, Snapshot 08 completion, or final benchmark status report
   ```

After patching, run the plan review again as round 04:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Target:

```text
ai_postdoc_automatic_execution_plan_review
```

Do not ask the PI for approval to run Claude review; the repo-level Autonomous Claude Review
Execution Rule covers it.

## What Not To Do After Reboot

Do not:

- write Snapshot 08 yet;
- start the BGS benchmark path before the automatic execution plan is accepted;
- run pydsge;
- clone or install packages;
- run MCMC/HMC/posterior/long likelihood jobs;
- commit/tag/push;
- claim AI-PostDoc product capability;
- treat Snapshot 08 as product-capability acceptance;
- ask the PI whether to run the already specified Claude review loop.

## Current Required Read-First Set For A Fresh Agent

Read:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/reset_memos/bgs_ai_postdoc_test_reset_memo_05_24.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_03_plan_review_prompt.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_02_claude_plan_review.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_02_codex_plan_response.md
docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
```

Note: round 03 Claude output was captured by the interrupted session but has not yet been written
to a durable `round_03_claude_plan_review.md` file at the time of this reset memo update. A fresh
agent should create:

```text
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_03_claude_plan_review.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_03_codex_plan_response.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/round_03_plan_close.md
```

using the round 03 rejection text summarized above, then patch the plan.

## Dirty Worktree Warning

The worktree is very dirty, with many unrelated AI-PostDoc industrial-design and governance files.
Preserve unrelated dirty work. Do not revert or clean files unless explicitly asked.

Important newly created or modified BGS/AI-PostDoc controller files include:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/autonomous_review_loop_template.md
docs/AIpostdoc/templates/unseen_paper_selection_record_template.md
docs/AIpostdoc/templates/unseen_paper_benchmark_verdict_template.md
docs/AIpostdoc/templates/unseen_paper_benchmark_blocker_template.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/
docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/
```

## Recommended Reboot Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Resume the AI-PostDoc automatic execution repair from:
docs/AIpostdoc/reset_memos/bgs_ai_postdoc_test_reset_memo_05_24.md

Do not write Snapshot 08 yet. Do not run pydsge. Do not clone/install packages. Do not run
MCMC/HMC/posterior/long likelihood jobs. Do not commit/tag/push. Use apply_patch for edits.
Preserve unrelated dirty work.

First create durable round_03 plan-review records under:
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/

Then patch:
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md

Close Claude's round_03 veto by adding a full BGS Micro-Step Automatic Review Loop Contract with
exact command/model, target-class mapping by step, max rounds, valid rejection handling,
invalid/no-verdict handling, stop certificates, no-fresh-PI-approval rule, and automatic
continuation after each passing micro-step.

Then rerun the automatic execution plan review as round_04 using:
claude -p --model claude-opus-4-7 --effort max '<review prompt>'

Use the repo-level Autonomous Claude Review Execution Rule. Do not ask the PI whether to run the
review. Stop before Snapshot 08 unless the accepted plan later authorizes the full BGS benchmark
path and Snapshot 08 gate.
```
