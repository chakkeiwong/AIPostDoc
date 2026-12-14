# Review Prompt: Safe Persistent Execution Controller Repair

You are Claude acting as a read-only reviewer for Codex. Do not edit files. Return a concise
verdict and actionable defects only.

## Files To Review

```text
docs/plans/fixable_blockers/ai_postdoc_safe_persistent_execution_blocker_repair_plan_2026_06_12.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/bgs_l64a_sdf_dependency_persistent_execution_plan_2026_06_12.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_v2_surface_reader_audit_branch_decision_2026_06_11/close_record.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_v2_surface_reader_audit_branch_decision_2026_06_11/next_research_frontier.md
```

## Review Question

Is the repair a valid use of the fixable-plan-blocker routine for the repeated AI-PostDoc
"10-minute step collapse", and does the new Safe Persistent Execution Protocol plus the concrete BGS
L64A dependency block create a safe persistent execution path without authorizing runtime/model-file
work or overclaiming BGS/product/thesis progress?

## Required Checks

1. Is the blocker correctly classified as `major_or_repeated` rather than a minor navigation fix?
2. Does the master-program patch add a real continuation contract, not just ceremonial prose?
3. Does the concrete BGS plan define one package-level objective with an evidence contract,
   linked safe substeps, hard stops, review handling, and package-level verdicts?
4. Does the plan prevent artifact checkpoints, review acceptance, or a named safe next frontier
   from becoming stop conditions?
5. Does the plan preserve the hard boundaries: no `.mod` authoring, no YAML edits, no
   pydsge/Dynare runtime, no singleton/corrected BGS model, no branch-truth claim, no thesis or
   product-capability claim?
6. Are there defects that would make the next L64A package unsafe, too broad, too narrow, or still
   likely to collapse into a micro-step?

## Verdict Format

Return exactly one of:

```text
ACCEPT
ACCEPT_WITH_LIMITS
REJECT
```

Then:

```text
Main defects:
- ...

Required fixes:
- ...

Residual risks:
- ...
```

If rejecting, focus on patchable defects in the controller repair or BGS persistent plan. Do not
request runtime tests, model authoring, YAML edits, package installation, or empirical validation.
