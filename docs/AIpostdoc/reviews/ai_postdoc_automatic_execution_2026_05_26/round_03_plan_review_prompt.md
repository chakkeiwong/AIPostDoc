Target class: ai_postdoc_automatic_execution_plan_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Inspect the actual patched plan:
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md

Also inspect:
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md

Reject if the plan:
- treats BGS repair as the master objective;
- allows Snapshot 08 before authorization;
- allows stopping after governance when safe frontier remains;
- lacks consolidated controller acceptance;
- lacks a fully automatic loop contract for consolidated controller review, including max rounds,
  invalid/no-verdict handling, valid rejection patch-and-rerun, and stop certificates;
- lacks automatic execution mode;
- lacks the BGS micro-step path;
- conflates Snapshot 08 with product-capability acceptance;
- requires PI approval for Claude review loops already specified by the task.

If accepting, state what the plan certifies and what it does not certify. If rejecting, identify
the exact loopholes and required patch. Do not require BGS thesis writing during this plan review.
