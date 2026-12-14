# AI-PostDoc Automatic Thesis-Generation Execution Subplan

Date: 2026-05-26
Status: installed after `ai_postdoc_automatic_execution_plan_review`

## Purpose

Convert the AI-PostDoc master program from a governance-ready controller into an execution-ready
controller. Once plan review accepts this subplan and consolidated controller installation review
accepts the installed controller, the agent continues through the safe BGS benchmark frontier
without asking the PI to restart the work.

This subplan does not authorize Snapshot 08 by itself. Snapshot 08 remains forbidden until
`snapshot08_authorization_gate.md` says `AUTHORIZED`.

## Execution Chain

```text
automatic execution plan accepted
-> install support templates and controller references
-> run ai_postdoc_consolidated_controller_installation_review
-> if ACCEPT, create BGS benchmark state directory
-> execute BGS micro-step contracts and artifacts
-> review/repair each micro-step within budget
-> create Snapshot 08 authorization gate
-> write Snapshot 08 only if AUTHORIZED
-> run Snapshot 08 review/repair loop if produced
-> write final benchmark status report
```

## Automatic Review Loops

All review loops in this subplan use:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Review loops are automatic when the prompt or governing artifact states the target class, artifacts
to inspect, maximum rounds, rejection conditions, invalid/no-verdict handling, and stop
certificates. No fresh PI approval is required for those pre-specified Claude review loops.

This review-loop authorization does not authorize commits, tags, pushes, installs, clones,
destructive commands, private or unusually large downloads, pydsge, MCMC/HMC/posterior/long
likelihood jobs, or explicit PI judgment gates.

## Consolidated Controller Review Loop

Target class:

```text
ai_postdoc_consolidated_controller_installation_review
```

Maximum rounds:

```text
5
```

Artifacts to inspect:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_subplan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/automatic_execution_state_template.md
docs/AIpostdoc/templates/consolidated_controller_acceptance_review_template.md
docs/AIpostdoc/templates/bgs_benchmark_micro_step_status_template.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/snapshot08_authorization_gate_template.md
docs/AIpostdoc/templates/unseen_paper_benchmark_verdict_template.md
docs/AIpostdoc/reviews/ai_postdoc_master_program_behavior_controller_2026_05_25/final_convergence_report.md
docs/AIpostdoc/reviews/ai_postdoc_unseen_paper_benchmark_closure_2026_05_25/final_convergence_report.md
docs/AIpostdoc/reviews/ai_postdoc_automatic_execution_2026_05_26/
```

The review must verify:

- the original controller rejection was narrowed to the unseen-paper loophole;
- the unseen-paper closure was accepted;
- controller installation acceptance remains distinct from product-capability acceptance;
- automatic execution mode is installed;
- Claude review loops are automatic under the repo rule;
- the BGS micro-step path is present but remains downstream of controller acceptance;
- Snapshot 08 remains gated.

Valid `REJECT` handling:

```text
Patch valid gaps and rerun within the five-round budget.
```

Invalid/no-verdict handling:

```text
Rerun, tighten prompt, or embed live inspection transcript within the five-round budget.
```

Stop certificates:

```text
claude_hard_veto_after_max_rounds
review_unavailable_no_independent_work
permission_blocker
safety_blocker
objective_conflict
```

## BGS Micro-Step Execution Loop

The BGS benchmark directory is created only after consolidated controller installation review
accepts.

Directory:

```text
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/
```

Each micro-step must:

- fill a micro-step contract;
- update `automatic_execution_state.md`;
- update `bgs_benchmark_micro_step_status.md`;
- create the step artifact;
- run the mapped diagnostic review;
- patch valid rejections and rerun within five rounds;
- continue to the next safe micro-step after acceptance.

The BGS path stops only for:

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

## Snapshot 08 Boundary

The BGS path may create `snapshot08_pre_authorization_gate.md` and later
`snapshot08_authorization_gate.md`. It may write or materially edit `thesis_snapshot_08.tex` only
if the authorization gate says:

```text
AUTHORIZED
```

Snapshot 08, if produced, is BGS benchmark evidence only. It is not reusable AI-PostDoc
product-capability acceptance without an actual unseen-paper benchmark execution package and
verdict.

## Invalid Stops

```text
ready_to_proceed
next_safe_frontier_named_only
governance_done_but_frontier_open
claude_review_needs_PI_permission
```

If a safe frontier remains and declared review budget remains, continue execution rather than
ending with a status summary.
