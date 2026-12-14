# BGS Thesis-Standard Governance Laws

Date: 2026-05-16
Project root: `/home/chakwong/python/DynareMCP`
Pilot root: `/tmp/dynaremcp_bgs_real_test`
Status: governing plan update for all future BGS monograph/report execution

## Why This Governance Exists

The current Phase 10 LaTeX artifact improved over the earlier machine-log bundle, but it still
failed the user's true standard: a self-contained academic thesis/monograph with complete model
exposition, derivations, citations, alternative hypotheses, and implementation-readiness logic.

That failure is a governance failure, not a LaTeX failure. The agent optimized locally against the
previous bad artifact ("better than a log bundle") instead of optimizing globally against the
absolute thesis-grade requirement. This document overrides weaker acceptance language in the BGS
master program, Phase 10 subplan, forensic reconstruction procedure, and monograph auto-writing
plan.

## Non-Negotiable Laws

### Law 1: Absolute Standard Beats Relative Improvement

No artifact may be accepted because it is "better than before." Acceptance is measured only against
the thesis-grade rubric below. A 38-page readable draft can still be a failed thesis artifact.

### Law 2: The Current Report Is A Failed Draft, Not A Baseline

The existing `final_bgs_forensic_reconstruction_report.pdf` may be used as scaffolding, outline, or
evidence index. It must not be treated as substantially meeting the final requirement.

### Law 3: Review Debt Blocks Thesis Acceptance

`review_debt` is allowed as a claim status, but a chapter or report containing material review debt
cannot be marked `accepted` or `thesis_grade`. It can only be marked:

- `draft_with_review_debt`;
- `blocked_pending_derivation`;
- `blocked_pending_evidence`;
- `blocked_pending_human_judgment`.

Review debt is honest, but it is not completion.

### Law 4: Missing Substance Triggers Research Work, Not Prose Smoothing

If a chapter lacks a primitive derivation, citation, page crop, equation table, data contract, or
implementation gate, the next action is to create and execute the missing research/proof/evidence
task. The agent must not replace missing substance with polished summary prose.

### Law 5: Independent Critic Veto Is Mandatory

A thesis-grade claim requires an independent adversarial review pass. Preferred reviewer:
Claude Code or another independent model/agent instructed to act as a skeptical dissertation
examiner. If such a reviewer is unavailable, the artifact must be marked `unreviewed_draft`, not
`thesis_grade`.

The critic has veto power. A veto means the author must revise, add evidence, run derivations, or
mark the chapter blocked. The author cannot overrule the critic by saying the artifact improved.

### Law 6: Claim Registry Before Prose

No new monograph drafting pass may begin until the claim registry maps every planned substantive
claim to:

- source witness or derivation target;
- proof/citation/diagnostic/conjecture/blocked status;
- chapter destination;
- reviewer status;
- implementation implication.

### Law 7: Proof Obligations Are First-Class Work Items

Every equation-level doubt must create a proof obligation. A proof obligation must include:

- economic object;
- paper expression and location;
- YAML/code/data/literature witnesses;
- assumptions and symbol mappings;
- proposition;
- derivation/proof plan;
- alternative worlds;
- rejection tests;
- status.

### Law 8: Monograph Completion Requires A Model Atlas

A thesis-grade report must contain a self-contained model atlas before anomaly discussion. The atlas
must explain households, firms, banks, central bank/QE policy, government/asset markets, shocks,
measurement, estimation target, timing, units, normalizations, and state/observable objects.

### Law 9: Implementation Readiness Is A Separate Gate

Dynare, TFP, likelihood/filter, data, and posterior claims must be separately gated. Passing a
source parse, a diagnostic `.mod`, or a row-level CSV check never implies implementation readiness.

The report must not say "no `.mod` is possible" when diagnostic candidates exist. It must document
the `.mod` candidate portfolio and explain why each candidate is diagnostic, reduced, source-parity,
OBC-fixture, blocked, or implementation-ready.

### Law 10: Blocked Is Better Than Fake Completion

If the evidence does not support a thesis-grade final monograph, the correct output is a blocked
thesis dossier with exact missing derivations, citations, evidence, and human decisions. It is not a
thin report labelled final.

### Law 11: The LaTeX Phase Is A Research-Writing Program, Not Formatting

The LaTeX phase must not be treated as "turn logs into prose." It is a full scholarly production
program. If the evidence base is missing a model atlas, proof obligation, citation packet,
equation-status table, data-contract explanation, alternative-world map, or implementation-candidate
portfolio, the LaTeX phase must create or explicitly block that work package before claiming
completion.

### Law 12: No Label-Only Exposition

Internal labels such as `C.75`, `C.76`, `OBC`, `YAML parity`, or `review_debt` are index keys, not
academic explanation. The report must translate every label into the economic object, mathematical
statement, source witness, competing interpretations, and implementation consequence. A reader must
not need the chat transcript, JSON logs, or branch file names to understand the argument.

### Law 13: The Dynare Candidate Portfolio Is Necessary But Not Sufficient

The `.mod` candidate portfolio is one required part of the thesis dossier. It cannot substitute for
the original-model atlas, mathematical derivations, source/citation audit, data/measurement
contract, likelihood/TFP readiness analysis, and tool-design lessons. Conversely, the report cannot
claim "no Dynare path" without documenting the candidate portfolio and the exact tests that would
rank, prune, or promote each candidate.

### Law 14: Audit Is Admission Control, Not A Post-Hoc Label

The thesis audit must decide whether material may enter the monograph as accepted scholarship. It is
not enough to write a thin chapter, run an audit, label the result `draft_with_review_debt`, and
move on. Any failed audit creates mandatory research/proof/evidence work packages and sends the
chapter back to the author loop.

Failed material may appear only in a blocked-work docket or appendix with a clear non-acceptance
label. It must not be integrated into the main monograph as if it were a completed chapter.

### Law 15: Thin Chapters Are Non-Chapters

A substantive chapter with only a few pages of prose fails admission by default. Page count is not
the scholarly target, but extreme shortness is evidence that the chapter probably lacks model
background, definitions, equation tables, derivations, citations, alternative worlds, implementation
implications, or review history.

Each substantive chapter must contain a minimum chapter package:

- reader-facing research question and chapter thesis;
- model-block exposition before issue labels;
- notation, timing, unit, and normalization definitions used in the chapter;
- equation/status table for the block or an explicit reason the block is not equation-based;
- claim registry entries and support status for all substantive statements;
- proposition/proof or derivation sections for mathematical claims;
- source/citation packet for paper, code/YAML, data, documentation, or literature witnesses;
- alternative-world analysis when competing interpretations survive;
- implementation implications and forbidden claims;
- critic review and author response history.

For any substantive chapter shorter than roughly 8 PDF pages or 3,000 words excluding tables,
appendices, and bibliography, the critic must veto unless the chapter is explicitly classified as
front matter, a brief index, or a blocked-work docket. A short chapter can be kept as a work package;
it cannot be counted as thesis-grade scholarship.

### Law 16: Independent Critic Has Hard Veto Power

The independent critic is an examiner, not an advisor. A critic veto is binding. The author agent
must not overrule, ignore, relabel, or average away a veto. The only valid responses are:

- add evidence;
- add or repair derivations;
- clarify definitions and model exposition;
- demote claims to conjecture/review debt/blocked;
- split or expand the chapter package;
- mark the chapter blocked with exact missing evidence or human decision.

An unresolved critic veto blocks chapter acceptance, final monograph integration, and any
`thesis_grade_candidate` label.

### Law 17: Minimum Ten-Round Author/Critic Loop

Before any report can be labelled `thesis_grade_candidate`, the author/critic process must complete
at least ten logged revision-audit rounds across the monograph. The ten rounds are a lower bound,
not a target. If gates still fail after round 10, the author continues until all gates pass or a
true stop condition fires.

Each round must have an artifact directory or log entry with:

- round number;
- chapters or work packages reviewed;
- critic vetoes and required tasks;
- author response;
- evidence/proof work performed;
- gates passed/failed;
- remaining blockers;
- decision to continue, block, or request human judgment.

Stopping before ten rounds is allowed only for a true impossibility: unavailable private evidence,
permission boundary, irreducible contradictory sources that require principal-investigator judgment,
or technical build failure that cannot be locally fixed. "The draft is better" and "the audit
failed" are not stop conditions.

### Law 18: Claude Code Meta-Review Must Accept The Governing Plans

At the end of any execution that claims the BGS pilot plans, Phase 9/10 handoff, or completion
standard are ready, Codex must run an independent Claude Code review of the governing documents:

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`;
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`;
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`.

Claude Code reviews as an independent skeptical examiner of the program design, not as a copyeditor.
It must assess whether the plans prevent local optimization, enforce thesis-grade standards, keep
the BGS work framed as a tool-design/research-salvage experiment, preserve the hard-veto critic
loop, and make the completion standard executable.

Claude Code has hard veto power over the plan-completion standard. Codex must audit Claude's
review, but Codex cannot overrule a Claude veto. The valid Codex responses are:

- accept the critique and patch the plans;
- show evidence that a critique is already satisfied, then ask Claude to re-review;
- narrow an ambiguous critique into an explicit plan patch and ask Claude to re-review;
- stop as `blocked_pending_claude_plan_acceptance` after the maximum loop count.

Codex must loop until Claude Code returns an explicit acceptance or until ten meta-review iterations
are exhausted. If Claude has not accepted by iteration 10, the execution is blocked and no plan,
Phase 10 output, report, or completion standard may be called accepted.

### Law 19: Substantive Rounds Require Measurable Delta

A review or revision round counts only when it changes the state of knowledge, gates, or blockers.
For the ten-round author/critic loop, a counted round must do at least one of:

- close at least one failed thesis gate with evidence;
- add at least one new proof, derivation, source witness, data-contract artifact, diagnostic
  artifact, or implementation-readiness artifact;
- convert at least one ambiguous concern into a concrete work package, blocked decision, or
  human-decision item;
- reject at least one alternative world with an explicit test;
- promote, demote, or prune at least one Dynare/TFP/data readiness claim with evidence.

Empty reviews, copyediting-only passes, restatements of known blockers, or rebuttal-only responses
do not count toward the ten-round minimum.

For the Claude Code plan meta-review loop, a vetoed iteration counts only if Codex produces either:

- a concrete plan-file patch that addresses at least one Claude concern; or
- a cited demonstration that the concern is already satisfied in the governing documents, followed
  by a re-review request.

Rebuttal-only Codex responses do not count as meta-review iterations.

### Law 20: Tool-Design Objective Controls Work-Package Priority

This pilot is a tool-design and research-salvage experiment, not a BGS repair project. Every Phase 9
handoff item, Phase 10 chapter work package, missing-substance task, and review-round response must
include:

```text
objective_class: tool_design | research_salvage | local_bgs_repair
objective_rationale:
```

Definitions:

- `tool_design`: directly improves requirements, schemas, prompts, MCP behavior, orchestration, or
  future-paper workflow.
- `research_salvage`: improves the governed decision about whether the economic idea/model is
  salvageable, implementable, or worth further evaluation.
- `local_bgs_repair`: mainly fixes or deepens BGS-specific paper/code/model content without
  materially improving the pilot decision or tool-design lessons.

Items classified only as `local_bgs_repair` are forbidden unless the user separately approves a
BGS-repair objective. When several safe tasks are available, prioritize tasks that advance both
thesis gates and `tool_design`/`research_salvage`. Deprioritize tasks that merely beautify,
lengthen, or deepen BGS-specific repair.

If the Claude Code meta-review loop reaches ten iterations without acceptance, Codex must write
`04_model_note/monograph_work/claude_plan_meta_review/final_unresolved_meta_review_matrix.md`
with one row per remaining concern: concern, Claude iteration, Codex response, patches attempted,
evidence, current status, and exact reason acceptance was not reached.

### Law 21: Research Dossiers Before Monograph Assembly

The final LaTeX monograph must not be written directly from raw logs, partial ledgers, or a
last-minute synthesis pass. Every substantive chapter must be backed by a Phase 10a research dossier
that has passed the research/write/audit loop or is precisely blocked.

The required loop is:

```text
research -> think -> collect evidence -> derive -> write dossier -> audit -> revise
```

Phase 10 may assemble admitted dossiers and precisely blocked dossier summaries. It may not invent
missing primitive derivations, page/source packets, model-atlas exposition, or implementation
readiness logic during final prose integration. If a needed dossier is missing or not admitted,
Phase 10 must return that work to Phase 10a.

Each dossier must contain the economic object, witness packet, notation/timing, equation inventory,
assumptions, competing hypotheses, derivation targets, propositions/proofs, diagnostic tests,
rejected and surviving worlds, implementation implications, forbidden claims, objective class,
critic review, author response, and admission decision.

## Thesis-Grade Rubric

A final report may be marked `thesis_grade_candidate` only if all gates pass:

1. **Reader self-containment gate**
   - A macro-finance reader can understand the paper, model, notation, evidence, and doubts without
     reading chat logs or JSON ledgers.

2. **Model atlas gate**
   - The original model is reconstructed block by block before anomalies are discussed.
   - Variables, timing, units, transformations, steady-state ratios, and normalizations are defined.

3. **Equation completeness gate**
   - Every equation/block relevant to the candidate implementation is listed, sourced, and assigned
     a status: accepted, corrected candidate, branch-dependent, rejected, or blocked.

4. **Proof/citation gate**
   - Mathematical claims have propositions and proofs.
   - Empirical/data/source claims have citations, hashes, paths, page references, or code witnesses.
   - Diagnostic claims state exactly what the diagnostic does and does not prove.

5. **Alternative-world gate**
   - Surviving worlds are explicit.
   - Rejected worlds have exact rejection tests.
   - No conclusion relies on guessed author intent.

6. **Implementation gate**
   - Dynare, TFP, data, likelihood/filter, and posterior readiness are separately classified.
   - Candidate `.mod` files are included and classified when they exist.
   - Each candidate has pros, cons, assumptions, diagnostics, blocked tests, next tests, and
     forbidden claims.
   - Branch reports without `.mod` files state why no file was generated.
   - "Not implementation-ready" is not collapsed into "no `.mod` exists."

7. **Human-intervention precision gate**
   - Human decisions are precise academic decisions: page crop, sign convention, primitive
     assumption, branch choice, reduced-model approval, data policy, or runtime permission.

8. **Adversarial-review gate**
   - Independent critic review passes.
   - No unresolved critic veto remains.
   - If the critic identifies missing derivation/evidence, the chapter is not accepted.
   - At least ten logged author/critic revision-audit rounds have completed before the final
     thesis-grade claim.

9. **Build and usability gate**
   - LaTeX builds.
   - Cross-references resolve.
   - Appendices are navigable.
   - The report's main text is not a rendered log.

10. **Chapter admission gate**
    - Every substantive chapter passed the minimum chapter package.
    - No thin substantive chapter is counted as accepted scholarship.
    - Failed chapters are represented as work packages or blocked dockets, not as completed
      monograph chapters.

11. **Claude Code plan meta-review gate**
    - Claude Code reviewed the master program, Phase 9, Phase 10, thesis governance, monograph
      plan, and consistency audit.
    - Codex audited Claude's comments, patched valid concerns, and reran Claude review.
    - Claude explicitly accepted the governing plan set, or the status is
      `blocked_pending_claude_plan_acceptance`.
    - No acceptance claim is made after ten failed meta-review iterations.
    - Every counted meta-review iteration has a concrete patch or cited evidence response.
    - If acceptance is not reached, the final unresolved meta-review matrix exists.

12. **Objective-alignment gate**
    - Every Phase 9/10 work package and review-round response has `objective_class` and
      `objective_rationale`.
    - No `local_bgs_repair`-only item is executed without separate approval.
    - Work-package priority favors tool-design and research-salvage evidence over local BGS repair.

13. **Research-dossier admission gate**
    - Every substantive monograph chapter maps to an admitted or precisely blocked Phase 10a
      research dossier.
    - No final prose substitutes for missing research, derivation, citation, or evidence work.
    - The research dossier acceptance matrix exists before Phase 10 assembly.

## Author/Critic Workflow

Use a strict loop for each chapter or block:

1. **Author plan**
   - Define chapter purpose, reader prerequisites, claims, equations, witnesses, proofs, and
     implementation implications.

2. **Pre-draft critic review**
   - Critic checks whether the plan could meet thesis standard.
   - If the plan lacks evidence/proof targets, stop drafting and create research tasks.

3. **Evidence/proof work**
   - Collect page crops, citations, YAML/code witnesses, data evidence, or literature evidence.
   - Run MathDevMCP/DynareMCP/ResearchAssistant checks as appropriate.

4. **Draft chapter**
   - Write human exposition first, machine ledgers in appendices.

5. **Critic review**
   - Critic reviews as a dissertation examiner, not a copyeditor.
   - The critic must list unsupported claims, missing definitions, missing proofs, overclaims,
     unclear worlds, missing citations, and implementation risks.

6. **Revision or research loop**
   - If prose is unclear, revise prose.
   - If substance is missing, create proof/evidence task and execute it.
   - If no allowed task can close the gap, mark the chapter blocked.
   - Continue for at least ten logged author/critic rounds before any thesis-grade label can be
     considered; after ten rounds, continue until all gates pass or a true stop condition fires.

7. **Acceptance**
   - `accepted` only if all gates pass.
   - `draft_with_review_debt` is not accepted.
   - `blocked` is acceptable as an honest outcome but not as thesis completion.
   - Plan/report acceptance also requires the Claude Code meta-review gate when the execution
     reaches Phase 9/10 closure or completion-standard claims.

## Critic Review Schema

Each review must be written as structured text:

```text
chapter:
reviewer:
review_round:
reader_self_containment: pass/fail
model_atlas_completeness: pass/fail
claim_registry_alignment: pass/fail
unsupported_claims:
missing_definitions:
missing_proofs:
missing_citations:
weak_or_missing_evidence:
unclear_alternative_worlds:
implementation_overclaims:
local_optimization_flags:
required_research_tasks:
required_text_revisions:
objective_class:
objective_rationale:
veto: yes/no
acceptance_decision: accepted/revise/blocked
```

The `veto` field is binding. If `veto: yes`, `acceptance_decision` cannot be `accepted`, and the
author must create a new revision round or a precise blocked-work package.

## Claude Code Meta-Review Schema

Each Claude Code plan meta-review must be saved as structured text:

```text
meta_review_iteration:
reviewer: Claude Code
scope:
  - master program
  - Phase 9 subplan
  - Phase 10 subplan
  - thesis governance
  - monograph execution plan
  - consistency audit
completion_standard_executable: pass/fail
hard_veto_loop_enforced: pass/fail
ten_round_loop_enforced: pass/fail
thin_chapter_gate_enforced: pass/fail
phase9_handoff_sufficient: pass/fail
phase10_acceptance_gates_sufficient: pass/fail
anti_drift_controls_sufficient: pass/fail
tool_design_objective_preserved: pass/fail
unsupported_completion_paths:
missing_or_ambiguous_requirements:
local_optimization_risks:
required_plan_patches:
veto: yes/no
acceptance_decision: accepted/revise/blocked
```

Codex must write a response for each iteration:

```text
meta_review_iteration:
codex_audit_of_claude_review:
accepted_critiques:
critiques_already_satisfied_with_evidence:
plan_patches_made:
remaining_disagreements_sent_back_to_claude:
next_iteration_required: yes/no
```

## Local Optimization Detectors

The critic must flag local optimization if any of the following appear:

- the report says "improved" without proving it meets the thesis rubric;
- a chapter summarizes logs instead of teaching the model;
- an equation label is used without economic explanation;
- a `review_debt` item is treated as pass;
- LaTeX build success is used as evidence of scholarly adequacy;
- a diagnostic branch is described as a candidate implementation;
- missing proof is replaced by narrative confidence;
- the agent chooses a clean-looking artifact over a messy but honest derivation/evidence task.

## Required New Work Before Another Final Claim

Before another artifact is called final, at least these work packages must either pass or be
explicitly blocked with evidence:

1. Full original-model atlas and economic-mechanism exposition.
2. Notation, timing, unit, normalization, and measurement dictionary.
3. Equation-by-equation Appendix C.5 status table.
4. Appendix A data/measurement contract chapter.
5. Claim registry mapping every substantive statement to proof, citation, diagnostic evidence,
   conjecture, review debt, or blocked status.
6. Source-to-chapter and source-to-claim map covering paper, appendix, YAML/code, data scripts,
   public documentation, and related literature.
7. Household primitive derivation work package.
8. Real-side primitive derivation work package.
9. C.71 banking equation derivation/review package.
10. Full C.76 old-banker law derivation package.
11. C.77 branch decision package.
12. OBC/complementarity runtime-semantics package.
13. Alternative-world tree and branch-pruning dossier.
14. Dynare candidate/blocked status package.
    - This must include the full `.mod` candidate portfolio, not only a blocked-status summary.
15. TFP/likelihood/data readiness package.
16. Human-intervention checklist with precise academic decisions and decision consequences.
17. Tool-design and MCP-requirements chapter tied to observed pilot evidence.
18. Independent critic review record and author response log.
19. Ten-round author/critic loop log with all vetoes, author responses, proof/evidence work,
    gate decisions, and remaining blockers.
20. Claude Code plan meta-review loop log with up to ten iterations, Codex audit responses, plan
    patches, and final Claude acceptance or blocked status.
21. Final unresolved meta-review matrix if Claude does not accept within ten iterations.
22. Objective-class ledger for Phase 9/10 work packages and review-round responses.
23. Research dossier acceptance matrix mapping every substantive chapter to an admitted or
    precisely blocked dossier.

## Output Status Labels

Allowed final labels:

- `thesis_grade_candidate`: all gates pass and independent critic does not veto.
- `draft_with_review_debt`: readable draft, but one or more thesis gates fail.
- `blocked_thesis_dossier`: honest long-form dossier with exact blockers.
- `implementation_ready`: only if the separate Dynare/TFP/data gates pass.
- `blocked_pending_claude_plan_acceptance`: Claude Code has not accepted the governing plan set
  after available review iterations.

Forbidden labels unless all gates pass:

- `final thesis`;
- `corrected BGS model`;
- `implementation-ready report`;
- `complete annotated paper`;
- `TFP-ready reconstruction`.
