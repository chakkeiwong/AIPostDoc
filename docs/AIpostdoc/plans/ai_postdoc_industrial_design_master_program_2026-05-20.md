# AI-PostDoc Industrial Design Master Program

Date: 2026-05-20
Program name: `ai_postdoc_industrial_design_2026_05_20`
Project root: `/home/chakwong/python/DynareMCP`
Program type: research-engineering design execution

## Supersession Note

This master program is superseded for the thesis-level industrial design continuation by:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v2_closed_loop_product_design_2026-05-25.md
```

Reason: the 2026-05-20 program used correct industrial-design requirements, but later execution
showed that diagnostics were not bound tightly enough to the generation loop. The v2 program adds a
closed-loop product-design controller: each case defect must become user pain, product capability,
surface/workflow, component, data object, API/MCP boundary, MVP ticket, and evaluation test before
it may become thesis prose. This note does not invalidate the historical program record; it prevents
future agents from treating it as the active continuation authority.

## Objective

Produce and execute a governed master program that turns the crude AI-PostDoc
application design into an industrial-grade design proposal and execution package.
The output must be grounded in the BGS full real-life case-study evidence and in
the existing AI-PostDoc learning ledgers.

The industrial-grade target means that a research-engineering team should be able
to understand:

- what problem the AI-PostDoc application solves;
- which Trial-1 failures motivate each requirement;
- what components, APIs, artifacts, and review targets are required;
- how the system is governed during long research runs;
- how success, vetoes, non-claims, and rollout gates are evaluated.

## Assumption From User Prompt

The user left `[INSERT RESEARCH / DESIGN OBJECTIVE HERE]` in the prompt. The
active conversation context makes the intended objective clear enough to execute:
design an industrial-grade AI-PostDoc research application using the BGS case
study and the existing crude design document as inputs. This program records that
assumption explicitly. It does not execute new BGS reconstruction research.

## Non-Goals

- Do not prove, repair, or rerun the BGS model.
- Do not run pydsge or external replication code.
- Do not clone repositories, install packages, commit, tag, or push.
- Do not treat literature citations as evidence for BGS economic claims.
- Do not treat PDF build success, page count, or Claude acceptance as success
  unless the declared acceptance criteria are met.
- Do not create a marketing document. The deliverable is a buildable
  research-system design.

## Evidence Contract

Question: can the existing BGS/AI-PostDoc evidence be converted into a buildable,
reviewed, industrial-grade design proposal for an AI-PostDoc application?

Baseline/comparator:

- baseline: the existing first-cut design document
  `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/ai_postdoc_application_design_2026_05_20.tex`;
- comparator: an industrial design package with requirement traceability,
  component/API boundaries, governance, evaluation, rollout, and critic review.

Primary pass criterion:

- the final package contains a compiled design document plus supporting matrices
  that map observed failures to requirements, components, acceptance tests, and
  evaluation gates.

Veto diagnostics:

- no requirement traceability from Trial-1 failures;
- no explicit artifact-class and target-class non-transferability;
- no component/API matrix;
- no evaluation and rollout plan;
- no Claude Code critical review record;
- final document reads as a log, summary, or aspiration rather than a design
  proposal.

Explanatory diagnostics:

- number of Trial-1 failures mapped to design requirements;
- number of requirements with acceptance tests;
- number of proposed components with inputs, outputs, owner, and failure mode;
- number of governance rules with veto conditions.

What will not be concluded:

- that the AI-PostDoc application has been implemented;
- that the BGS model has been corrected;
- that the BGS thesis artifact is complete;
- that Claude acceptance under one target class certifies any other class.

Preserving artifact:

- final convergence report under
  `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/final_convergence_report.md`.

## Skeptical Plan Audit

Verdict: execution may proceed with scope controls.

- Wrong baseline risk: the baseline is not page count or the prior design PDF.
  The baseline is whether the package is buildable by a research-engineering
  team. The plan uses requirement, component, and evaluation matrices to avoid
  cosmetic improvement.
- Proxy metric risk: PDF build, artifact count, and Claude acceptance are not
  promotion criteria. They are diagnostics. The primary criterion is traceable,
  buildable design content.
- Missing stop condition risk: the program stops only after the phase artifacts,
  phase reviews, and final convergence report exist, or after a valid blocked
  certificate records a missing permission/tool.
- Unfair comparison risk: the program compares to the crude design document only
  as a starting point, not as a straw target. It also checks against Trial-1
  failure ledgers and design governance needs.
- Hidden assumption risk: the placeholder objective is resolved explicitly above.
  If this assumption is wrong, the final report must mark the program as
  objective-mismatch blocked.
- Stale context risk: the program reads current repo artifacts before writing
  outputs and cites local paths in execution logs.
- Environment mismatch risk: no package installation, external code execution,
  GPU use, or BGS runtime dependency is required.
- Artifact-answer risk: the required outputs directly answer the design problem:
  traceability, architecture, APIs, governance, evaluation, and review.

## Phases

| Phase | Name | Main output | Review target |
| --- | --- | --- | --- |
| 1 | Evidence-to-requirements extraction | `requirements_traceability_matrix.md` | `phase_execution_review_requirements` |
| 2 | Method/architecture and API design | `component_api_matrix.md` and `artifact_governance_matrix.md` | `phase_execution_review_architecture` |
| 3 | Implementation-level design document synthesis | `.tex`, `.bib`, and compiled `.pdf` | `phase_execution_review_design_document` |
| 4 | Validation/evaluation, rollout, and governance packaging | `evaluation_and_rollout_plan.md` | `phase_execution_review_evaluation` |
| 5 | Final integration and convergence | final convergence report | `final_program_convergence_review` |

Subplans live under `docs/AIpostdoc/plans/subplans/`.

Phase-role mapping for auditability:

- Phase 1 is the evidence and requirements phase.
- Phase 2 is the method phase: it turns requirements into architecture,
  component contracts, artifact states, and API responsibilities.
- Phase 3 is the implementation-design phase: it writes the industrial design
  document at enough specificity to guide implementation, without implementing
  production services.
- Phase 4 is the validation phase: it defines evaluation gates, rollout stages,
  observability, and veto diagnostics.
- Phase 5 is the convergence phase: it verifies that the program created,
  reviewed, and executed the requested master program and subplans.

## Artifact Map

Design package:

- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/requirements_traceability_matrix.md`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/component_api_matrix.md`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/artifact_governance_matrix.md`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/evaluation_and_rollout_plan.md`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/ai_postdoc_industrial_design_2026_05_20.tex`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/ai_postdoc_industrial_design_2026_05_20.bib`
- `docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_20/ai_postdoc_industrial_design_2026_05_20.pdf`

Review package:

- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/master_program_review_round_01.md`
- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/master_program_review_round_02.md`
- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/master_program_round_02_codex_response.md`
- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/subplan_review_round_01.md`
- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/phase_0N_execution_log.md`
- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/phase_0N_claude_review_round_01.md`
- `docs/AIpostdoc/reviews/ai_postdoc_industrial_design_2026_05_20/final_convergence_report.md`

## Governance Rules

- Every substantive claim in the design package must map to a support class:
  Trial-1 evidence, design citation, engineering inference, accepted governance,
  or non-claim.
- Claude review target classes are non-transferable.
- A phase review accepts only that phase output.
- The final convergence review may cite phase acceptance but must still evaluate
  the integrated package.
- The design may propose future MCPs/tools, but must not imply they already
  exist unless the repo contains them.
- Local BGS artifacts are witnesses for AI-PostDoc design requirements, not
  evidence that BGS has been repaired.
- If a phase cannot meet its artifact contract, write a blocked certificate with
  missing inputs, attempted actions, and next smallest unblocker.

## Claude Review Target Classes

- `master_program_governance`: reviews this master program and its audit.
- `phase_subplan_governance`: reviews all phase subplans for completeness.
- `phase_execution_review_requirements`: reviews Phase 1 artifacts.
- `phase_execution_review_architecture`: reviews Phase 2 artifacts.
- `phase_execution_review_design_document`: reviews Phase 3 artifacts.
- `phase_execution_review_evaluation`: reviews Phase 4 artifacts.
- `final_program_convergence_review`: reviews the integrated package and final report.

Acceptance under one target class must not be reused as acceptance under another.

## Stop Conditions

Valid success stop:

- all phase artifacts exist;
- LaTeX compiles;
- every phase has an execution log;
- every phase has at least one named Claude review-attempt record, plus either
  an `ACCEPT` verdict or a recorded Claude-unavailable/blocked certificate with
  internal critical review;
- final convergence report exists.

Valid blocked stop:

- an external review command is unavailable after the required attempt;
- a required input is missing and cannot be inferred from local context;
- the user redirects the objective;
- a safety or permission boundary blocks a required action.

Invalid stops:

- stopping after naming the next phase;
- stopping because a PDF compiled;
- stopping because Claude accepted a narrower target;
- stopping with artifacts but no convergence report.

## Final Acceptance Criteria

The program passes if:

- the master program and subplans exist;
- Claude accepts the master/subplan governance, or a valid review-unavailable
  certificate plus internal review is recorded;
- the requirements matrix maps Trial-1 failures to design requirements and tests;
- the component/API matrix names owners, inputs, outputs, and acceptance tests;
- the design document is a coherent industrial proposal, not a log;
- the design document compiles to PDF;
- the evaluation and rollout plan defines gates, vetoes, metrics, and non-claims;
- phase execution logs and reviews are recorded;
- the final convergence report records verdicts, artifacts, risks, non-claims,
  and recommended next prompt.

## Thesis-Trajectory Checkpoint Applicability

This program is a bounded design execution, not a long BGS research run. It is
not expected to exceed 50 valid research operations before final packaging. If
it does, the thesis-trajectory checkpoint protocol must be triggered before
final synthesis.
