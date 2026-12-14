# Problem-Solving Web + Claude Escalation Patch Closeout

Date: 2026-06-11

Status:

```text
CLOSED_PATCH_INSTALLED_LOCAL_REVIEW
```

## Installed Behavior

AI-Postdoc agents should not stop after a short local step when they encounter a material ambiguity,
failed check, stale plan, source/code mismatch, unknown error, or fixable blocker. The installed
routine is:

```text
problem_observed
-> local_evidence_inspection
-> classify_blocker_and_decision_boundary
-> bounded_public_web_or_source_search_when_material
-> durable_capture_or_access_blocker_rows
-> Claude_or_colleague_review_when_trusted_approved_and_available
-> repair_rerun_or_branch_update
-> true_blocker_or_declared_budget_frontier_only_if_still_blocked
```

## Patched Files

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/templates/fixable_plan_blocker_repair_plan_template.md
```

## Permission And Privacy Boundary

The patch does not authorize external disclosure of private workspace content. Claude review or
co-reasoning is required only when trusted, approved, and available. If blocked by auth, network,
sandbox, or external-disclosure policy, the agent must record the state and continue independent
safe work with `review_pending` when possible.

## Failure Labels Installed

```text
material_problem_stopped_before_web_or_review_escalation
web_search_skipped_for_publicly_checkable_blocker
claude_review_skipped_for_material_fixable_blocker
external_disclosure_blocker_unrecorded
web_or_claude_treated_as_oracle
problem_solving_escalation_used_to_bypass_permission_boundary
review_pending_but_independent_safe_work_not_continued
```

## Non-Claims

```text
NO_CLAUDE_OR_WEB_AS_ORACLE
NO_PRIVATE_DISCLOSURE_AUTHORIZATION
NO_RUNTIME_OR_INSTALL_AUTHORIZATION
NO_PRODUCT_CAPABILITY_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
```
