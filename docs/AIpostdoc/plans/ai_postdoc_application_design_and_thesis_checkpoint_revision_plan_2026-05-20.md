# AI-PostDoc Application Design And Thesis-Checkpoint Revision Plan

Date: 2026-05-20
Project root: `/home/chakwong/python/DynareMCP`
Review role: `modification_plan`

This plan is a `modification_plan` under
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It specifies governance and design-document changes. It is not a BGS research-execution plan and
must not be reviewed as a research node unless explicitly promoted.

## Skeptical Plan Audit

Question: can this task be completed without drifting into new BGS research?

Verdict: yes, with scope controls.

- Wrong baseline risk: the baseline is not the Stopguard300 PDF or any recent log-shaped summary.
  The baseline is the master-program thesis definition: a self-contained academic monograph for a
  macro-finance reader with no pilot history.
- Proxy metric risk: PDF build success, artifact count, Claude acceptance under narrow targets, and
  honest labels are not promotion criteria for thesis trajectory.
- Hidden assumption risk: literature citations support AI-PostDoc design, not BGS economic claims.
- Environment risk: no pydsge, package installation, source-code edits, commits, tags, or pushes are
  required.
- Artifact-answer risk: the outputs answer the requested design/governance problem if they include
  a reviewed plan, design proposal, patched governance files, and final convergence report.

Execution may proceed after Claude accepts this plan.

## Failure To Address

The Stopguard300 run and follow-up LaTeX synthesis showed that research-operation progress and
master-drift audits can pass while the actual thesis artifact does not improve toward the true goal:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

The failure was not lack of logs. It was lack of a recurring thesis-trajectory checkpoint that
forces the current best thesis-shaped document to improve during research execution.

## Objectives

1. Record the failure in AI-postdoc learning notes and remedy ledgers.
2. Produce a detailed LaTeX design proposal for an AI PostDoc application using Codex, Claude Code,
   MCPs, and proposed tools.
3. Patch the BGS master program and subplans so every serious run produces a thesis snapshot every
   50 valid research operations and feeds the snapshot review back into scoring.
4. Review the plan, design document, and final governance changes with Claude Code as a hard-veto
   critic using role-scoped target classes.

## Design-Document Plan

Output directory:

```text
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/
```

Required files:

- `ai_postdoc_application_design_2026_05_20.tex`
- `ai_postdoc_application_design_2026_05_20.pdf`
- `ai_postdoc_application_design_2026_05_20.bib`
- `literature_evidence_notes.md`
- `tool_proposal_matrix.md`
- `thesis_checkpoint_protocol.md`

The LaTeX document will be a design proposal, not a log. It will include:

1. abstract;
2. motivation from BGS failure history;
3. problem statement;
4. architecture;
5. agent roles;
6. MCP/tool ecosystem;
7. research-tree controller;
8. UCB/high-value branch scoring;
9. 50-operation thesis-trajectory checkpoint;
10. thesis snapshot requirements;
11. reviewer target classes;
12. literature review;
13. proposed new MCP/tool capabilities;
14. implementation roadmap;
15. evaluation plan;
16. failure modes and mitigations;
17. governance laws;
18. appendices with schemas and checklists.

## Literature Plan

Bounded literature lookup is allowed only for AI-PostDoc design support. The design document will
cite access dates and separate design citations from BGS evidence.

Required citation families:

- agent/tool-use workflows: ReAct, Toolformer, AutoGen, Tree of Thoughts, MCP;
- MCTS/UCB: UCB1, UCT, MCTS survey;
- reproducible scientific workflows: literate programming, Snakemake, Galaxy, reproducible
  computational research rules;
- formal methods/proof assistants: Lean, Coq, Isabelle/HOL;
- human-in-the-loop and reviewer systems: human-AI collaboration and LLM-as-judge/reviewer
  literature.

## AI-PostDoc Architecture To Propose

Roles:

- Codex orchestrator/author: frontier controller, file editing, LaTeX integration, tool execution,
  and final packaging.
- Claude Code critic: hard-veto reviewer scoped by target class; acts as dissertation examiner for
  thesis trajectory and design-document quality.
- MCP tool specialists:
  - MathDevMCP for derivations, proof obligations, algebra, and typed checks;
  - DynareMCP for model branch, `.mod`, badge, and implementation-diagnostic artifacts;
  - ResearchAssistant for source, citation, witness, and literature evidence;
  - proposed additional MCPs for thesis trajectory and provenance.
- Human PI checkpoints: high-level judgment after evidence packages, not routine blockers.

## Required New Tool/MCP Proposals

The design document and tool matrix must cover:

- source-value trace emitter;
- solved-state manifest generator;
- observation matrix generator;
- typed DSGE proof/linearization tools;
- equation provenance graph;
- claim registry manager;
- thesis snapshot compiler;
- thesis trajectory evaluator;
- reviewer-target router;
- evidence/citation auditor;
- artifact-to-chapter integrator.

Each tool proposal must include owner, inputs, outputs, schema/API need, motivating failure,
acceptance test, and integration point.

## Thesis-Trajectory Checkpoint Law To Add

Every serious research run must produce a thesis checkpoint every 50 valid research operations:

```text
thesis_snapshot_NN/
  thesis_snapshot_NN.tex
  thesis_snapshot_NN.pdf
  chapter_gap_matrix.md
  claim_registry_delta.md
  thesis_readiness_audit.md
  thesis_trajectory_review.md
  scoring_feedback.md
```

The checkpoint must update the current best thesis-shaped draft. A new log-shaped synthesis is
insufficient.

Review target:

```text
thesis_trajectory_review
```

The critic must answer:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

The checkpoint verdict must update branch scoring:

- increase value for branches that improved thesis exposition, closed a thesis-blocking gap, or
  created exact child work needed for thesis improvement;
- reduce value for branches that only produced local artifacts, labels, or ledgers;
- force score-policy reconsideration after two consecutive weak snapshots.

## Governance Files To Patch

At minimum:

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

Required governance changes:

- every 50 valid research operations, produce `thesis_snapshot_NN`;
- snapshot updates current best thesis-shaped `.tex` and compiles a PDF;
- snapshot includes chapter gap matrix, claim registry delta, and thesis-readiness audit;
- review target class is `thesis_trajectory_review`;
- Claude reviews as a skeptical macro-finance dissertation examiner;
- drift audit must include the self-contained-monograph question;
- two consecutive weak thesis snapshots force scoring and direction reconsideration;
- research progress counts only if it improves the thesis draft, closes a named thesis-blocking
  gap, or creates exact child work needed to improve the thesis draft;
- artifact production, honest labels, candidate-model acceptance, and stop certificates do not by
  themselves imply thesis trajectory progress.

## Claude Review Loops

All Claude calls must use exactly:

```bash
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

If the exact model or effort flag is rejected, stop and record the failure. Do not silently fall
back.

Plan loop:

- target class: `ai_postdoc_design_plan_governance`;
- review actual plan file;
- loop up to 5 rounds or convergence.

Design-document loop:

- target class: `ai_postdoc_design_document`;
- inspect `.tex`, `.pdf`, `.bib`, and supporting files;
- loop up to 5 rounds or convergence.

Final governance loop:

- target class: `thesis_checkpoint_master_governance`;
- inspect actual modified governing files;
- loop up to 5 rounds or convergence.

## Acceptance Criteria

The task is complete only when:

- the failure is recorded in AI-postdoc notes and ledgers;
- Claude accepts this plan or the loop stops with a valid recorded failure;
- the design document, bibliography, literature notes, tool matrix, and checkpoint protocol exist;
- the design document compiles to PDF;
- Claude accepts the design document or the loop stops with a valid recorded failure;
- the governing master program and subplans include the 50-operation thesis checkpoint law;
- Claude accepts the final governance changes or the loop stops with a valid recorded failure;
- the final convergence report records files changed, verdicts, remaining risks, and next prompt.

## Non-Goals And Forbidden Actions

- Do not execute new BGS research.
- Do not run pydsge or external replication code.
- Do not clone or install packages.
- Do not edit source code.
- Do not commit, tag, or push.
- Do not treat the design document as proof that the BGS thesis artifact is complete.
