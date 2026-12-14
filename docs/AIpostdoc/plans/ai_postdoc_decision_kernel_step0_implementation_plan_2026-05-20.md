# AI-PostDoc Decision Kernel Step 0 Implementation Plan

Date: 2026-05-20
Project root: `/home/chakwong/python/DynareMCP`
Target class: `ai_postdoc_decision_kernel_step0_plan`

## Real Objective

Build Step 0 of the AI-PostDoc system as a minimal enforceable decision kernel:
policy, schema/model, validator, replay fixtures, and tests. The kernel must
force serious AI-PostDoc, research, thesis, monograph, industrial-design, or
scientific-claim tasks to use goal-first game-tree planning unless a valid
clear-blocker certificate exists.

This plan supersedes the older immediate Stage 0 interpretation that began with
objective-stack, review-router, stop-certificate, claim-registry, review
availability, and requirement-extractor schemas. Those remain later governance
kernel work. The current Step 0 repairs the more fundamental decision failure:
the agent can choose the wrong next artifact while satisfying governance
checklists.

## Quality Standard

A successful implementation makes the old thin-design failure difficult to
repeat. It must not merely add a policy paragraph. It must provide:

- a structured decision plan object;
- a clear-blocker escape hatch with narrow validity rules;
- validation that rejects fake or under-branched serious-task planning;
- branch scoring, pruning, and selected-action linkage;
- replay fixtures for known false-promotion failures;
- tests proving bad fixtures fail and a positive fixture passes;
- a project-local policy hook so future agents know when the kernel applies.

## Anti-Success Modes

- `thin_pdf_checklist_convergence`: matrices, reviews, and a compiled PDF pass
  while the reader-facing artifact lacks serious substance.
- `blocked_dossier_false_finish`: a blocked dossier is accepted as thesis or
  chapter progress.
- `review_target_transfer`: acceptance under one target class is reused for a
  stronger target class.
- `implementation_rush_before_control_repair`: code is written before the
  decision/control failure is understood.
- `policy_only_theater`: `AGENTS.md` sounds better but no validator or replay
  fixture changes behavior.
- `fake_tree_linear_plan`: a one-path outline is presented as game-tree
  reasoning.
- `clear_blocker_abuse`: uncertainty or difficulty is mislabeled as a blocker
  to avoid branching.

## Evidence And Assumption Audit

Material assumptions:

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Decision kernel precedes broader Stage 0 schemas | User discussion and `ai_postdoc_game_tree_planning_mode_analysis_2026-05-20.md` | The failed PDF was a next-action decision failure before it was a schema failure. | Could delay useful governance work. | Replay must show the old plan is blocked by decision validation. | reviewed default |
| Pure Python validator returning dicts/errors | Existing `src/dynaremcp/*` style and dependency-free `pyproject.toml` | Keeps implementation small and testable without new packages. | May validate structure more than judgment. | Tests include semantic false-promotion checks. | reviewed default |
| Fixtures as JSON files under `docs/AIpostdoc/decision_kernel/replay_fixtures/` | Existing durable docs artifacts and replay requirement | Makes known failures auditable and reusable. | Fixtures may become static documents. | Tests load fixtures and assert pass/fail verdicts. | hypothesis |
| `AGENTS.md` hook rather than large policy rewrite | Current project-local instructions are short and authoritative. | Enforces mode trigger without burying agents in prose. | Hook may be too terse. | Claude plan/code review must inspect enforceability. | hypothesis |

## Two-Level Game-Tree Comparison

### Path P1: Policy-Only Patch

Issue P1.I1: The agent can recite policy and still act linearly.

- Solution P1.I1.S1: Add detailed examples.
  - Issue: examples can become decorative.
    - Remedy: require replay tests to exercise examples.
    - Remedy: require examples to name blocked old steps.
    - Remedy: keep examples in fixtures, not only prose.
- Solution P1.I1.S2: Add mandatory planning language to `AGENTS.md`.
  - Issue: mandatory language is not executable.
    - Remedy: add validator and tests.
    - Remedy: require final reports to cite validation.
    - Remedy: block serious tasks without validation or clear blocker.
- Solution P1.I1.S3: Add invalid-success labels.
  - Issue: labels diagnose after failure.
    - Remedy: require pre-execution anti-success modes.
    - Remedy: validator checks likely false-success modes.
    - Remedy: use labels in replay fixtures.

Conclusion: P1 is necessary but insufficient.

### Path P2: Full Autonomous Orchestrator

Issue P2.I1: A full orchestrator is too large and may encode immature policy.

- Solution P2.I1.S1: Implement frontier controller, objectives, reviews, claims,
  and stop certificates together.
  - Issue: high blast radius.
    - Remedy: defer broad orchestration.
    - Remedy: implement only decision validation first.
    - Remedy: replay-test before expanding.
- Solution P2.I1.S2: Reuse the industrial-design component list.
  - Issue: that list came from the thin-design checkpoint and may carry the
    old shallow control law.
    - Remedy: reinterpret Stage 0 as behavior kernel first.
    - Remedy: add decision-tree fields before other schemas.
    - Remedy: require old-plan rejection.
- Solution P2.I1.S3: Build CLI/tool integration immediately.
  - Issue: user-visible tools may imply readiness.
    - Remedy: keep API internal in Step 0.
    - Remedy: expose only tests/fixtures now.
    - Remedy: add CLI later after validator stabilizes.

Conclusion: P2 is dominated for Step 0.

### Path P3: Decision Kernel Schema + Validator + Replay Fixtures

Issue P3.I1: Structural validation may not prove good judgment.

- Solution P3.I1.S1: Validate required branching shape.
  - Issue: agents may fill branches mechanically.
    - Remedy: require anti-success modes and branch rationales.
    - Remedy: require selected action to cite surviving branch.
    - Remedy: require pruning reasons for tempting alternatives.
- Solution P3.I1.S2: Add false-promotion semantic checks.
  - Issue: semantics may be incomplete.
    - Remedy: start with known failures.
    - Remedy: make failure labels extensible.
    - Remedy: require new fixture after future checkpoint failures.
- Solution P3.I1.S3: Add clear-blocker certificate validation.
  - Issue: blockers may be abused.
    - Remedy: require objective-blocking, factual/procedural blocker type,
      alternatives checked, minimal unblocker, and false-progress risk.
    - Remedy: reject uncertainty/difficulty as blocker types.
    - Remedy: require serious-task tree when certificate is invalid.

Conclusion: P3 best matches the objective with narrow scope.

## Selected Path

Implement P3, with a small P1 policy hook. Do not implement P2/full
orchestration in this task.

## Clear-Blocker Rule

A clear blocker is valid only when all are true:

1. it blocks all meaningful progress on the active objective, not just one
   preferred route;
2. it is factual or procedural, not a general uncertainty or difficulty;
3. it names a specific missing permission, credential, artifact, objective
   choice, safety boundary, write access, external dependency, or required
   independent review;
4. safe local alternatives were checked and do not advance the real objective;
5. the minimal unblocker is known;
6. continuing would create false progress.

If a serious task lacks a valid clear-blocker certificate, it must provide a
valid game-tree plan.

## Files To Create Or Modify

Plan/review artifacts:

- create this plan:
  `docs/AIpostdoc/plans/ai_postdoc_decision_kernel_step0_implementation_plan_2026-05-20.md`
- create plan review records under:
  `docs/AIpostdoc/reviews/decision_kernel_step0/`
- create code review records under:
  `docs/AIpostdoc/reviews/decision_kernel_step0/`
- create reset memo:
  `docs/plans/neutra_reset_memo_05-20.md`

Implementation:

- add `src/dynaremcp/decision_kernel.py`
- add tests in `tests/test_decision_kernel.py`
- add replay fixtures under
  `docs/AIpostdoc/decision_kernel/replay_fixtures/`
- update `AGENTS.md` with a compact AI-PostDoc Decision Kernel trigger rule

No domain MCP tools, no Dynare runtime integration, and no CLI exposure are
planned for this task.

## Schema Sketch

The validator should accept a Python `dict` loaded from JSON fixtures. Required
top-level fields for serious non-blocked plans:

- `schema_version`: `ai_postdoc_decision_kernel.v1`
- `task_class`
- `serious_task`: boolean
- `real_goal`
- `quality_standard`
- `anti_success_modes`: non-empty list
- `candidate_actions`: list of action nodes
- `branch_scores`: list with one score per candidate action
- `pruned_branches`: non-empty list unless only one action is provided under a
  valid clear-blocker path
- `selected_action_id`
- `selected_action_rationale`
- `stop_condition`

Candidate action node shape:

- `id`
- `action`
- `first_order_issues`: at least 2 by default for serious tasks, configurable
  through validator thresholds
- each issue has `id`, `issue`, and `solutions`
- each first-order solution has `id`, `solution`, and `second_order_issues`
- each second-order issue has `id`, `issue`, and `solutions`

Default thresholds for serious tasks:

- minimum candidate actions: 3
- minimum first-order issues per candidate action: 2
- minimum first-order solutions per first-order issue: 2
- minimum second-order issues per first-order solution: 2
- minimum second-order solutions per second-order issue: 2

The earlier discussion used 3 as the pedagogical expansion target. The
implementation uses 2 as the default minimum to keep the validator practical,
while allowing stricter thresholds in tests or future policy.

Clear-blocker path:

- `clear_blocker_certificate.claimed: true`
- `blocker_type` in a narrow allowed set
- `why_blocks_all_meaningful_progress`
- `alternatives_checked`
- `why_alternatives_fail`
- `minimal_unblocker`
- `false_progress_risk_if_continued`

If this certificate validates, the game tree may be omitted.

## Replay Fixtures

Bad fixtures expected to fail:

1. `thin_pdf_checklist_convergence.json`
   - serious design task;
   - has artifact/review coverage;
   - lacks real branching and substance gate;
   - expected error includes missing/invalid game tree.
2. `blocked_dossier_false_finish.json`
   - claims thesis progress from blocked dossier acceptance;
   - expected error includes forbidden promotion/anti-success conflict.
3. `review_target_transfer.json`
   - transfers phase/design review acceptance to stronger target;
   - expected error includes review target transfer.
4. `implementation_rush_before_control_repair.json`
   - selects implementation before autopsy/policy/replay gates;
   - expected error includes implementation rush.

Good fixture expected to pass:

5. `valid_control_law_autopsy_plan.json`
   - serious task;
   - includes branching, anti-success modes, scoring, pruning, selected action,
     and no invalid promotion;
   - selects constrained autopsy plus behavior-changing case-study lesson
     extraction before implementation.

## Validator Behavior

Return a payload:

```python
{
    "schema_version": "ai_postdoc_decision_kernel.validation.v1",
    "operation": "validate_ai_postdoc_decision_plan",
    "status": "accepted" | "blocked",
    "accepted": bool,
    "errors": [...],
    "warnings": [...],
    "summary": {...},
}
```

Semantic checks should block:

- serious task with neither valid clear blocker nor valid game tree;
- selected action not in candidate actions;
- selected action pruned;
- missing branch score for candidate action;
- no pruned branches when multiple candidates exist;
- anti-success mode labels that conflict with a claimed success outcome;
- forbidden promotion claims:
  - `blocked_dossier_ACCEPT` to thesis/chapter success;
  - phase/design review acceptance to stronger target;
  - compiled PDF/artifact count to substance success;
- implementation-rush label when selected action is implementation and no
  control-law repair gate is present.

## Tests And Commands

Targeted tests:

```bash
python -m pytest -q tests/test_decision_kernel.py
```

Optional broader smoke if time permits:

```bash
python -m pytest -q
```

The targeted tests must assert:

- each bad fixture is blocked;
- the positive fixture is accepted;
- a valid clear-blocker certificate may bypass the tree;
- an invalid clear-blocker certificate does not bypass the tree;
- selected/pruned branch contradictions are blocked.

## Claude Review Protocol

Plan review:

- write Claude reviews under
  `docs/AIpostdoc/reviews/decision_kernel_step0/plan_review_round_0N.md`;
- loop until `ACCEPT` or max 5 rounds;
- if round 5 is reached, accept final modifications unless Claude identifies a
  major blocker.

Major blocker for plan review:

- unsafe or unimplementable plan;
- violation of project policy;
- missing replay tests;
- still permits thin-PDF/checklist convergence.

Code review:

- write Claude reviews under
  `docs/AIpostdoc/reviews/decision_kernel_step0/code_review_round_0N.md`;
- loop until `ACCEPT` or max 5 rounds;
- if round 5 is reached, accept final modifications unless Claude identifies a
  major blocker.

Major blocker for code review:

- tests fail;
- validator does not block known failures;
- serious-task branching can be bypassed without valid clear blocker;
- implementation conflicts with project policy.

## Non-Claims

- This does not implement the full AI-PostDoc application.
- This does not repair the thin industrial-design PDF.
- This does not implement domain MCP tools.
- This does not prove BGS model correctness.
- This does not make structural validation a guarantee of good judgment.
- This only installs a Step 0 gate that makes shallow serious-task decisions
  harder to hide.
