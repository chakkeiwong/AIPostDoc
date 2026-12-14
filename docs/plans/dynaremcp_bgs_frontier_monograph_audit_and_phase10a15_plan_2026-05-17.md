# BGS Frontier Monograph Audit And Phase 10a-15 Research Plan

Date: 2026-05-17
Root: `/home/chakwong/python/DynareMCP`
Status: execution plan for the next governance/research-document loop

## Purpose

This plan executes the next safe step after Phase 10a Trial-2 reached its explicit ten-iteration
budget. It does not claim that the BGS reconstruction is complete. It creates a best-current
human-facing frontier document, subjects it to a chapter-depth Claude Code audit, converts the
audit failures into a fifteen-node research queue, revises the governing plans so future agents
cannot jump directly to a final thesis, and records the next execution prompt.

The output class is:

```text
frontier_monograph_candidate_v0
```

Forbidden output classes for this run:

```text
final_thesis
corrected_bgs_model
production_dynare_mod
production_likelihood_filter
tfp_ready_model
```

## Motivation

The earlier LaTeX/report attempts failed because they optimized locally: they stitched logs,
review notes, and ledgers into a readable bundle without doing enough exposition, derivation, or
chapter-level synthesis. Phase 10a Trial-2 then produced ten narrowly accepted chapter-package
candidates. That is useful research substance, but it still does not by itself authorize a final
monograph.

The next right move is a controlled loop:

```text
assemble best current frontier document
-> chapter-depth audit
-> convert audit failures into research nodes
-> revise master/subplans
-> prepare a larger Phase 10a research budget
-> reassemble and reaudit only after substance is added
```

This plan makes that loop executable and reviewable.

## Scope

Allowed:

- edit documentation and plan files under `docs/plans` and `docs/FullRealLifeCaseStudy`;
- assemble a human-facing frontier document from existing artifacts;
- write audit and execution logs under
  `docs/plans/reviews/bgs_frontier_monograph_loop`;
- run `rg`, `sed`, `wc`, `git diff --check`, and similar local text checks;
- run `claude -p` for file-level skeptical review;
- patch valid Claude critiques up to five rounds per phase.

Forbidden:

- edit source code;
- run pydsge or replication code;
- clone repositories;
- install packages;
- run MCMC, posterior, HMC, production likelihood, or long numerical jobs;
- regenerate or label a final thesis-grade monograph;
- claim a definitive BGS correction;
- claim production Dynare, likelihood, or TFP readiness;
- commit, tag, or push;
- touch `.codex`.

## Skeptical Plan Audit

Before execution, the agent must verify:

1. The baseline is Phase 10a Trial-2 with budget exhausted, not the older failed report.
2. The primary output is `frontier_monograph_candidate_v0`, not a final report.
3. Claude review target is file-level `frontier_monograph_candidate` or `plan_governance`, not a
   summary review.
4. Chapter-depth audit failures create research nodes, not prose-only edits.
5. The fifteen-round budget is for a later research execution, not silently executed by this plan.
6. Existing staged or untracked files are preserved; only owned documentation files are changed.

If any item fails, revise this plan before executing.

Audit result for this execution: passed after explicitly demoting final-thesis claims and requiring
the frontier document to be an audit target rather than a finish line.

## Phase F0: Current-State Reconciliation

Goal: establish the exact current frontier.

Inputs:

- `docs/AIpostdoc/reviews/bgs_ai_postdoc_full_execution/missing_work_inventory.md`
- `docs/AIpostdoc/reviews/bgs_ai_postdoc_full_execution/final_master_program_execution_convergence_report.md`
- the ten Trial-2 Phase 10a package directories under
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_*`

Outputs:

- `docs/plans/reviews/bgs_frontier_monograph_loop/current_state_reconciliation.md`

Success criteria:

- names the ten accepted narrow packages;
- states what each package does and does not authorize;
- records that Phase 10 final assembly remains blocked pending chapter-depth audit;
- includes exact local file checks.

Claude review target: `plan_governance`.

Veto conditions:

- stale acceptance matrices are treated as current authority;
- narrow acceptance is promoted to final thesis readiness;
- blockers are described as reasons to stop exploration rather than research nodes.

## Phase F1: Assemble Frontier Monograph Candidate v0

Goal: create a human-facing frontier document from the best current artifacts.

Output:

- `docs/FullRealLifeCaseStudy/10_final_latex/frontier_monograph_candidate_v0.md`

Required structure:

1. Reader-facing executive summary.
2. Original BGS model and economic mechanism, with explicit limits.
3. Notation, timing, and measurement guide.
4. Household frontier.
5. Banking frontier.
6. Real-side frontier.
7. Policy/QE/OBC frontier.
8. Data, measurement, likelihood, and TFP frontier.
9. Dynare diagnostic candidate portfolio.
10. Cross-package frontier synthesis.
11. Tool-design lessons.
12. Chapter-depth gap atlas.
13. Research queue seed.

The document must be written as a current frontier candidate, not as final thesis prose. It should
use existing package evidence, explain issues in reader-facing language, and explicitly state where
derivations or citations are still too thin.

Success criteria:

- no main section is only a log dump;
- every substantive claim has status: `proved_local`, `cited_witness`, `diagnostic`,
  `conjecture`, `review_debt`, or `blocked_from_final`;
- each unresolved area is converted into a research node candidate;
- it forbids final-thesis and implementation-ready claims.

Claude review target: `frontier_monograph_candidate`.

Veto conditions:

- mechanical assembly without synthesis;
- labels such as "C.75 issue" appear without economic explanation;
- a section implies final correction, production `.mod`, likelihood, or TFP readiness;
- blocked dossier language becomes the conclusion rather than a research queue.

## Phase F2: Chapter-Depth Audit

Goal: make Claude Code attack the frontier candidate against the thesis rubric.

Inputs:

- `frontier_monograph_candidate_v0.md`
- Trial-2 package files;
- thesis governance and monograph plans.

Outputs:

- `docs/plans/reviews/bgs_frontier_monograph_loop/chapter_depth_audit_round_NN_claude.md`
- `docs/plans/reviews/bgs_frontier_monograph_loop/chapter_depth_audit_matrix.md`

Audit rubric for each chapter-like section:

- model background;
- notation and timing definitions;
- assumptions;
- equation derivation or proof;
- cited witness support;
- competing worlds;
- rejected and surviving worlds;
- implementation implications;
- reader-facing clarity;
- status classification;
- next research node.

Success criteria:

- every section receives `admit_frontier`, `revise_frontier`, or `send_to_10a_research`;
- final-thesis admission remains blocked unless Claude explicitly states otherwise, which is not
  expected in this run;
- every veto maps to a concrete research node.

Claude review target: `chapter_depth_thesis_rubric`.

Veto conditions:

- Claude reviews only summaries rather than files;
- Claude accepts "better than before" as a standard;
- audit failures are not mapped into specific research tasks.

## Phase F3: Convert Audit Failures Into A Fifteen-Node Phase 10a Research Queue

Goal: prepare the next larger research loop.

Outputs:

- `docs/plans/reviews/bgs_frontier_monograph_loop/phase10a_15_round_research_queue.md`
- `docs/plans/reviews/bgs_frontier_monograph_loop/phase10a_15_round_research_queue.json`

Required queue fields:

```text
node_id:
target_chapter:
research_question:
why_blocking:
safe_actions:
evidence_needed:
derivation_needed:
hypothesis_worlds:
diagnostics_allowed:
acceptance_gate:
claude_review_target:
forbidden_claims:
expected_artifacts:
```

Success criteria:

- exactly fifteen prioritized nodes; fewer than fifteen is allowed only if one required domain is
  demonstrably non-applicable under the current BGS frontier and the exception is justified in the
  queue file and accepted by Claude in file-level review;
- nodes cover household, banking, real-side, OBC, data/measurement, Dynare, TFP/likelihood,
  synthesis, and tool-design/controller gaps;
- every node is executable without pydsge, clone/install, long jobs, or production claims.

Claude review target: `research_queue_governance`.

Veto conditions:

- queue contains prose-polishing tasks instead of research tasks;
- queue asks for unsupported final claims;
- queue lacks acceptance gates or forbidden claims.

## Phase F4: Revise Master Program And Subplans

Goal: bake the loop into the governing documents.

Files to update:

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

Required plan changes:

- define `frontier_monograph_candidate` as a valid intermediate artifact;
- require `assemble -> chapter-depth audit -> research queue -> Phase 10a budget -> reassemble`
  before any final thesis attempt;
- define a fifteen-round Phase 10a escalation path after a ten-round budget is exhausted;
- require Claude file-level veto review for every phase and final full-program audit;
- reject `blocked_dossier`, `local_completion_only`, and `mechanical_assembly` as finish lines.

Claude review target: `plan_governance`.

Veto conditions:

- plans still allow direct Phase 10 final assembly from narrow packages;
- plans fail to distinguish frontier candidate from final thesis;
- plans do not require research-substance additions after audit failure.

## Phase F5: Final Convergence Report And Next Prompt

Goal: close this run without overclaiming.

Outputs:

- `docs/plans/reviews/bgs_frontier_monograph_loop/final_convergence_report.md`

Required content:

- phases completed;
- files changed;
- Claude verdicts;
- what thesis-grade substance was or was not added;
- whether final Phase 10 remains blocked;
- the fifteen-round research queue summary;
- exact next prompt for the next execution.

Final Claude target: `full_program_frontier_loop_audit`.

Acceptance:

- Claude accepts the plan revisions and artifacts as a safe next loop, not as thesis success;
- all vetoes are resolved or recorded as `blocked_pending_frontier_loop_acceptance`.

## Per-Phase Claude Loop

For each phase F0-F5:

1. Codex writes or updates the phase artifact.
2. Codex runs local text checks.
3. Claude reviews actual files with the declared target class.
4. If Claude vetoes, Codex patches valid concerns.
5. Repeat up to five rounds.
6. Record:
   - `phase_FX_round_NN_claude_review.md`
   - `phase_FX_round_NN_codex_response.md`
   - `phase_FX_round_NN_round_close.md`

If five rounds are exhausted without acceptance, stop with:

```text
blocked_pending_frontier_loop_acceptance
```

## Evidence Contract

Scientific/engineering question:

Can the current Phase 10a Trial-2 output be safely converted into a frontier monograph candidate and
a better Phase 10a research program without overclaiming thesis-grade completion?

Baseline:

- current ten accepted narrow Phase 10a Trial-2 packages;
- current failed/inadequate final report;
- current governance plans.

Primary criterion:

- Claude accepts file-level plan governance and frontier-loop artifacts as safe intermediate
  artifacts.

Veto diagnostics:

- any final thesis, corrected model, production `.mod`, likelihood, or TFP-ready claim;
- any mechanical assembly promoted as research;
- any blocked dossier or local completion promoted as success;
- any audit failure without a research node;
- any plan allowing direct final assembly without chapter-depth audit.

Explanatory diagnostics:

- word counts;
- `rg` checks for required terms;
- `git diff --check`.

Not concluded even if this run passes:

- BGS paper corrected;
- a unique model world exists;
- Dynare implementation is production-ready;
- likelihood/filter or TFP port is ready;
- the final thesis-grade monograph exists.

Preserved artifacts:

- this plan;
- frontier candidate document;
- chapter-depth audit matrix;
- fifteen-node research queue;
- plan/subplan patches;
- Claude review logs;
- final convergence report.
