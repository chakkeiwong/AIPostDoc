# BGS Thesis-Grade Monograph Auto-Writing Plan

Date: 2026-05-16
Project root: `/home/chakwong/python/DynareMCP`
Pilot root: `/tmp/dynaremcp_bgs_real_test`
Status: planning artifact; no execution yet

Governing standard:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- The governance file is controlling. If this plan appears to allow weaker acceptance, the
  governance file overrides it.

## Diagnosis

The current `final_bgs_forensic_reconstruction_report.pdf` is still far below the required
standard. It has a useful chapter skeleton, but it is not self-contained, not sufficiently
expository, and not thesis-grade. It assumes too much prior knowledge of the paper, equation labels,
and pilot history. It summarizes some results instead of teaching the model and proving or citing
every substantive claim.

Update after the failed Phase 10 LaTeX redo:

- A later 38-page "human-facing" rewrite is also insufficient. It is a better draft, not a
  thesis-grade report.
- The failure mode is local optimization: the agent optimized against the previous log bundle
  instead of the absolute thesis standard.
- Therefore, this plan now treats any existing final report as `draft_with_review_debt` until the
  full governance gates pass.
- Future execution must not call the artifact final merely because it has chapters, builds to PDF,
  or improves over an earlier artifact.

The target is not a "final report" in the ordinary project-management sense. The target is a
full-length academic monograph / thesis-style reconstruction that could be handed to a macro-finance
researcher who has not followed the pilot. It may be long. Hundreds of pages are acceptable if the
length preserves evidence, derivations, competing worlds, appendices, and auditability.

This plan governs the entire LaTeX/reporting part of the BGS pilot. It is not limited to Dynare
`.mod` files. The `.mod` candidate portfolio is one required chapter and appendix, but the same
standard applies to the original model exposition, equation reconstruction, mathematical proofs,
data/measurement contract, likelihood/TFP readiness, alternative-world tree, human-decision docket,
and tool-design lessons.

## Target Standard

The final LaTeX artifact must be:

- self-contained for a reader with DSGE/macro-finance training but no pilot history;
- written in chapters, like an academic monograph;
- explicit about the original paper's model, economic mechanism, notation, timing, normalization,
  data, and estimation target;
- rigorous about every mathematical doubt;
- exhaustive enough to preserve the detective work;
- clear about which statements are proved, cited, diagnostic-only, conjectural, review debt, or
  blocked;
- honest about implementation status.

Every substantive claim must satisfy one of the following support statuses:

- `proved`: proved in the monograph from stated assumptions, with derivation shown;
- `cited`: supported by a paper/code/data/documentation/literature witness with citation;
- `diagnostic`: supported by bounded diagnostic evidence only;
- `conjecture`: plausible but not proved or strongly cited;
- `review_debt`: needs principal-investigator review before becoming a correction or implementation
  claim;
- `blocked`: cannot advance under current evidence, permissions, or model closure.

No unclassified substantive claim may remain in the main text.

## Recommended Working Pair

Yes: use a Codex-Claude-style working pair, or more generally an author/critic pair, because this
task needs both sustained construction and adversarial academic review.

Recommended roles:

1. **Codex author/orchestrator**
   - owns the chapter plan, evidence map, LaTeX source, build, and integration;
   - writes chapters from the evidence ledgers;
   - creates derivation appendices and claim tables;
   - runs build/checks and updates the monograph issue tracker.

2. **Claude critic/reviewer** or independent second agent
   - reviews chapter plans and chapter drafts as a skeptical academic referee;
   - checks whether text is self-contained;
   - flags unsupported claims, missing definitions, missing proofs, overclaims, and local drift;
   - insists that every claim is proved, cited, diagnostic, conjectural, review debt, or blocked;
   - produces a structured critique rather than rewriting blindly.

3. **Optional MathDevMCP proof auditor**
   - checks algebraic derivations, sign arguments, market-clearing substitutions, and
     log-linearization steps;
   - emits proof certificates or rejected derivation reports.

4. **Optional ResearchAssistant evidence auditor**
   - checks citations, page references, equation crops, source provenance, and literature support.

5. **Optional DynareMCP implementation auditor**
   - checks whether any `.mod` claim is diagnostic-only, candidate, or implementation-ready.

The pair should loop until convergence, but convergence must be defined by objective gates, not by
"the reviewer has no more comments."

The critic has hard veto power. The author/orchestrator may not override a veto, treat a veto as
ordinary review debt, or integrate the vetoed material as an accepted chapter. A veto creates a
mandatory work package: evidence collection, derivation, source audit, chapter expansion, claim
demotion, or blocked-docket creation.

The author/critic loop must run for at least ten logged rounds before any
`thesis_grade_candidate` label can be considered. Ten rounds are not a stopping target; they are
the minimum defense against local optimization. If the tenth round still finds missing model
exposition, proofs, citations, candidate `.mod` documentation, data semantics, or implementation
logic, the loop continues until the gates pass or a true stop condition fires.

In addition, at the end of execution Codex must call Claude Code for a plan-level meta-review of
the master program, Phase 9, Phase 10, the thesis-standard governance, this monograph plan, and the
consistency audit. This review is about whether the governing workflow itself is strong enough to
produce thesis-grade output and prevent local optimization. Claude Code has hard veto power over
plan readiness. Codex must patch valid critiques and rerun Claude review until Claude accepts or
ten meta-review iterations are exhausted.

This plan now depends on Phase 10a research dossiers. The monograph writer is a compiler and
editor of admitted research dossiers, not a substitute for the missing research stage. If a chapter
does not have an admitted or precisely blocked dossier from
`docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`, return
the work to Phase 10a.

## Convergence Gates

A chapter is accepted only when all gates pass:

1. **Reader gate**
   - A macro-finance reader can understand the chapter without opening JSON logs or chat history.
   - Every internal label is translated into economic and mathematical language.

2. **Model-background gate**
   - The chapter explains the relevant part of the original BGS model before discussing anomalies.
   - Variables, timing, steady-state ratios, and units are defined before use.

3. **Claim-status gate**
   - Every substantive claim is labeled or written as proved, cited, diagnostic, conjecture,
     review debt, or blocked.
   - No unsupported narrative bridge remains.

4. **Proof/citation gate**
   - Mathematical claims have proposition/proof or derivation.
   - Literature or paper/code/data claims cite a witness.
   - Diagnostic claims cite the artifact and explain its limitation.

5. **Alternative-world gate**
   - If more than one interpretation survives, each world is stated explicitly.
   - Rejected worlds include the exact algebraic, timing, dimensional, closure, or evidence reason
     for rejection.

6. **Implementation gate**
   - Dynare, TFP, likelihood, and data-readiness claims are separated.
   - No diagnostic `.mod` file is called a corrected model.

7. **Build gate**
   - LaTeX builds.
   - Long paths/tables may create layout warnings, but there are no undefined references or fatal
     errors.

8. **Adversarial-review gate**
   - An independent critic review is recorded.
   - No critic veto remains unresolved.
   - If no independent critic is available, the chapter status is `unreviewed_draft`, not
     `accepted`.

9. **Review-debt gate**
   - Material review debt blocks thesis acceptance.
   - A chapter with review debt can be kept as `draft_with_review_debt` or
     `blocked_pending_derivation`, but cannot be marked `accepted`.

10. **Absolute-standard gate**
    - The acceptance decision must cite the thesis rubric, not relative improvement.
    - Phrases such as "better than the previous report", "acceptable for now", or "builds cleanly"
      do not satisfy this gate.

11. **Chapter-admission gate**
    - The chapter has a complete chapter package before it is counted as a chapter:
      research question, model-block exposition, definitions, equation/status table,
      claim-support map, derivations/proofs, citations/witnesses, alternative worlds,
      implementation implications, and critic/author history.
    - Thin substantive chapters fail by default. A substantive chapter shorter than roughly
      8 PDF pages or 3,000 words excluding tables, appendices, and bibliography requires a critic
      waiver explaining why it is only front matter, an index, or a blocked-work docket.

12. **Loop-governance gate**
    - At least ten author/critic revision-audit rounds are logged for the monograph before a
      thesis-grade claim.
    - All critic vetoes are resolved by evidence/proof/revision or converted into precise blocked
      work packages.

13. **Claude Code meta-review gate**
    - Claude Code has reviewed the master program, Phase 9, Phase 10, thesis governance,
      monograph plan, and consistency audit.
    - Codex has audited Claude's review and patched valid concerns.
    - The loop has continued until Claude accepts or ten meta-review iterations are exhausted.
    - If Claude does not accept, the output status is `blocked_pending_claude_plan_acceptance`.
    - Each counted vetoed meta-review iteration includes either a concrete plan patch or a cited
      demonstration that the concern is already satisfied. Rebuttal-only responses do not count.

14. **Objective-alignment gate**
    - Every chapter work package, missing-substance task, and review-round response has
      `objective_class: tool_design | research_salvage | local_bgs_repair`.
    - `local_bgs_repair`-only tasks are not executed unless separately approved by the user.
    - Work priority favors tasks that advance both thesis gates and tool-design/research-salvage
      learning.

15. **Research-dossier gate**
    - Every substantive chapter has a backing Phase 10a research dossier.
    - The dossier is `admitted` or precisely blocked.
    - The final monograph does not write around missing dossiers with summary prose.

## Output Layout

Primary output:

- `/tmp/dynaremcp_bgs_real_test/04_model_note/final_bgs_forensic_reconstruction_report.tex`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/final_bgs_forensic_reconstruction_report.pdf`

Working outputs:

- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/claim_registry.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/chapter_outline.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/chapter_acceptance_matrix.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/reviewer_critiques/`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/review_rounds/round_01/`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/review_rounds/round_02/`
- ...
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/review_rounds/round_10/`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/chapter_work_packages/`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/claude_plan_meta_review/iteration_01/`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/claude_plan_meta_review/iteration_02/`
- ...
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/claude_plan_meta_review/iteration_10/`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/revision_log.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/source_to_chapter_map.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/mod_candidate_to_chapter_map.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/proof_obligation_ledger.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/model_atlas_status.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/thesis_gate_review.md`
- `/tmp/dynaremcp_bgs_real_test/05_dynare_model/mod_candidate_portfolio.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/research_dossier_acceptance_matrix.md`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/research_dossiers/`

## Phase 0: Monograph Dossier Readiness Audit

Goal: decide whether Phase 10 has thesis-grade inputs or must first create missing research-writing
work packages.

Instructions:

1. Inventory all existing pilot artifacts under `/tmp/dynaremcp_bgs_real_test`.
2. Inventory Phase 10a research dossiers under `04_model_note/research_dossiers/` and the
   `research_dossier_acceptance_matrix.md`.
3. Classify each artifact as one of:
   - source witness;
   - derivation/proof evidence;
   - diagnostic evidence;
   - implementation candidate;
   - process/tool-design evidence;
   - raw log that cannot appear in the main text without translation.
4. Create `model_atlas_status.md` with one row per required model block:
   households, firms, banks/intermediaries, central bank/QE policy, government/asset markets,
   shocks, market clearing, measurement, estimation target, timing, units, and normalizations.
5. Create a missing-substance queue. Each queue item must say whether the next action is:
   Phase 10a dossier construction, derivation, citation/evidence collection, equation
   transcription, data-contract analysis, Dynare candidate documentation, TFP readiness analysis,
   prose rewrite, or human review.
6. Do not begin final prose integration if the queue contains a missing or non-admitted dossier.
   Return it to Phase 10a first.

Tests:

- No raw log is treated as reader-facing exposition.
- Every missing chapter input has a named work package or a blocked reason.
- The `.mod` candidate portfolio is present in the queue, but it is not the only queued work.
- Every substantive chapter has an admitted or precisely blocked Phase 10a research dossier.

## Phase 0A: Chapter Admission Planning

Goal: prevent thin, label-driven, or log-derived chapters from entering the monograph.

Instructions:

1. For each proposed chapter in `chapter_outline.md`, create a chapter admission record under
   `04_model_note/monograph_work/chapter_work_packages/<chapter_id>/admission.md`.
2. Each admission record must include:
   - `objective_class` and `objective_rationale`;
   - reader-facing chapter question;
   - model block or research object;
   - definitions and notation needed;
   - equation/status table requirements;
   - claim-registry entries;
   - proof obligations;
   - source/citation packet;
   - alternative-world obligations;
   - implementation implications and forbidden claims;
   - expected appendices;
   - minimum evidence/proof tasks needed before drafting.
3. Run a critic admission review before drafting. If the critic says the chapter is thin,
   label-only, missing model background, missing proof targets, or missing citation packets, the
   chapter is `not_admitted`.
4. A `not_admitted` chapter cannot be drafted as a main monograph chapter. Convert it into a
   work package and execute the missing safe tasks first.
5. A chapter that remains impossible under current permissions becomes a blocked-work docket, not a
   thin chapter.

Tests:

- No substantive chapter enters Phase C without an admission record.
- No chapter admission record lacks claim, proof, citation, and model-background obligations.
- Every thin proposed chapter is either expanded through work packages or explicitly treated as
  front matter, index material, or blocked docket.

## Phase A: Evidence Inventory And Claim Registry

Goal: create a complete map from evidence artifacts to monograph claims.

Instructions:

1. Inventory paper, appendix, YAML, code metadata, data, diagnostics, branch ledgers, problem cards,
   derivation reports, and learning notes.
2. Build a `claim_registry.json` with one entry per candidate claim:
   - claim id;
   - plain-English claim;
   - mathematical statement where relevant;
   - support status: proved, cited, diagnostic, conjecture, review debt, or blocked;
   - source artifacts;
   - required proof/citation;
   - chapter target;
   - implementation implication;
   - reviewer status.
3. Build a `source_to_chapter_map.md`.
4. Build a `mod_candidate_to_chapter_map.md` covering every generated `.mod` file and every branch
   report without a `.mod` file. Each entry must include branch id, `.mod` path if present, branch
   report path, branch class, model world represented, and chapter/appendix destination.
5. Build `proof_obligation_ledger.json` with one entry per mathematical doubt:
   - economic object;
   - paper expression and location;
   - code/YAML/data/literature witnesses;
   - definitions and symbol mappings required;
   - candidate proposition;
   - assumptions;
   - proof plan;
   - alternative worlds;
   - rejection tests;
   - proof status;
   - chapter and appendix destination.
6. Do not start writing prose until the initial claim registry, proof-obligation ledger,
   source-to-chapter map, and `.mod` candidate map exist.

Tests:

- Every current problem card maps to at least one monograph claim or blocked question.
- Every major existing derivation report maps to a proposition/proof target.
- Every implementation readiness statement maps to a Dynare/TFP/data gate.
- Every generated `.mod` candidate maps to a monograph chapter section and an appendix entry.
- Every branch report without a `.mod` file is still represented, with the reason no `.mod` was
  generated.
- Every chapter has enough source/proof material to draft honestly, or is marked blocked before
  drafting.

## Phase B: Reader-Centered Chapter Architecture

Goal: design chapters before writing.

Minimum chapter architecture:

1. Front matter:
   executive academic summary, status label, claim-support legend, and how to read the monograph.
2. Research-salvage objective and the original paper's question.
3. Literature and original paper context, including what is being accepted as background and what
   remains a witness rather than ground truth.
4. Complete original-model atlas:
   households, firms, banks/intermediaries, central bank/QE policy, government/asset markets,
   shocks, market clearing, measurement equations, estimation target, timing, units, and
   normalizations.
5. Notation, timing, normalization, and measurement dictionary.
6. Household block reconstruction with primitive derivations and issue status.
7. Firm/real-side block reconstruction with primitive derivations and issue status.
8. Banking/intermediary block reconstruction with balance-sheet, net-worth, and entry-law
   derivations.
9. QE policy, asset-market clearing, and OBC/ZLB semantics.
10. Measurement, data construction, missingness, scaling, and likelihood target.
11. Equation-by-equation annotated candidate specification.
12. Mathematical issue chapters with propositions/proofs, one major economic object per chapter or
    section.
13. Alternative-world tree, branch evidence, rejected worlds, surviving worlds, and decision logic.
14. Dynare `.mod` candidate portfolio and next-phase tests.
15. TFP state-space/likelihood readiness and blocked production claims.
16. Human intervention docket with exact academic choices and downstream implications.
17. Tool-design lessons and MCP requirements.
18. Appendices:
    evidence ledgers, page crops/transcripts, YAML/code witnesses, full derivations, proof
    obligation ledger, claim registry, branch cards/scorecards, data contract, diagnostics,
    candidate `.mod` portfolio, critic reviews, author responses, and thesis-gate review.

Tests:

- A reader can understand the original model before seeing anomaly labels.
- The chapter outline teaches the model before it critiques the paper/code.
- The equation-by-equation candidate specification has a place.
- The Dynare `.mod` candidate portfolio has a dedicated chapter and appendix destination.
- Data/measurement and TFP/likelihood readiness have their own chapters and are not hidden inside
  implementation status.
- Long derivations have appendix destinations.

## Phase C: Chapter Drafting Loop

Goal: draft one chapter at a time to thesis standard.

For each chapter:

1. Select claim-registry entries assigned to the chapter.
2. Write a chapter brief:
   - `objective_class` and `objective_rationale`;
   - purpose;
   - reader prerequisites;
   - claims to prove/cite;
   - figures/tables/equations needed;
   - model-atlas definitions required before the first issue label appears;
   - proof obligations assigned to the chapter;
   - source/citation packets assigned to the chapter;
   - implementation implications and forbidden claims;
   - open review debt.
3. Run a pre-draft critic check on the chapter brief. If it lacks model background, proof targets,
   citations, or alternative-world coverage, create those work packages before prose drafting.
4. Verify that the Phase 0A admission record is `admitted`. If it is `not_admitted`, do not draft
   final prose; execute the work package or write a blocked-work docket.
5. Draft the chapter in LaTeX.
6. Check chapter thickness and substance. A short substantive chapter must be vetoed unless the
   critic records a waiver that it is front matter, an index, or a blocked docket rather than a
   thesis-grade model/proof chapter.
7. Add or update chapter-specific appendices if derivations are too long for the main text.
8. Update the claim registry with proof/citation locations.
9. Build LaTeX.
10. Update `chapter_acceptance_matrix.md` with status:
   `not_started`, `brief_ready`, `drafted`, `critic_veto`, `draft_with_review_debt`,
   `blocked_pending_derivation`, `blocked_pending_evidence`, `blocked_pending_human_judgment`,
   or `accepted`.

Author rule:

- Do not write "C.75 sign issue" without explaining the household SDF/deposit-return object.
- Do not write "C.76 mismatch" without explaining old-banker net worth.
- Do not write "C.77 branch" without explaining new-banker entry and market clearing.
- Do not write "data contract blocked" without explaining observables, source transformations,
  sample window, units, scaling, and missingness.
- Do not write "no Dynare model is possible" when diagnostic `.mod` candidates exist. Explain the
  portfolio and why candidates are diagnostic, reduced, blocked, or not implementation-ready.
- Do not write "TFP not ready" without explaining the missing state ordering, shock ordering,
  observation mapping, data contract, measurement covariance, fixed parameter vector, or reference
  likelihood/filter output.

## Phase D: Independent Critic Loop

Goal: make review adversarial and repeatable.

The independent critic has hard veto power. If the critic writes `veto: yes`, the author must not
mark the chapter accepted, must not integrate it as accepted main text, and must not decide that the
veto is merely a stylistic preference. The author must create and execute the corresponding
research/proof/evidence/revision task, or else mark the chapter blocked with an exact reason.

Minimum loop requirement:

1. Create review-round directories:
   - `04_model_note/monograph_work/review_rounds/round_01/`
   - ...
   - `04_model_note/monograph_work/review_rounds/round_10/`
2. Each round must include:
   - `critic_review.md`;
   - `author_response.md`;
   - `work_performed.md`;
   - `objective_class` and `objective_rationale` for every work item;
   - updated chapter acceptance matrix;
   - updated claim/proof/source maps when relevant;
   - final round decision: continue, block, or pass.
3. Run at least ten rounds across the monograph before any `thesis_grade_candidate` claim.
4. If a chapter or global gate fails in round 10, continue with round 11 and beyond until all
   gates pass or a true stop condition fires.
5. The round count cannot be satisfied by empty reviews. Each round must review at least one
   chapter, proof package, evidence package, implementation package, or global thesis gate.
6. A counted round must close at least one failed gate, add at least one proof/evidence/diagnostic
   artifact, convert one ambiguous concern into a concrete work package or blocked decision, reject
   a world by test, or update an implementation/data/TFP readiness claim with evidence.
7. Copyediting-only, restatement-only, and rebuttal-only rounds do not count.

For each chapter draft, the critic must produce a structured review:

```text
chapter:
reviewer:
review_round:
reader_self_containment: pass/fail
model_atlas_background: pass/fail
claim_registry_alignment: pass/fail
proof_obligation_coverage: pass/fail
source_citation_coverage: pass/fail
alternative_world_coverage: pass/fail
implementation_status_separation: pass/fail
tool_design_lessons_traceable: pass/fail
unsupported_claims:
  - claim text
  - why unsupported
missing_definitions:
missing_proofs:
missing_citations:
missing_equation_statuses:
missing_data_semantics:
missing_mod_candidate_documentation:
overclaims:
unclear_alternative_worlds:
implementation_claim_risks:
local_optimization_flags:
required_research_tasks:
required_revisions:
veto: yes/no
acceptance_decision: accept/revise/blocked
```

The author must respond by:

1. revising the chapter;
2. updating the claim registry;
3. adding proofs/citations or demoting claims to conjecture/review debt/blocked;
4. recording the response in `revision_log.md`.

Convergence rule:

- Continue the author/critic loop until every chapter is `accept` or explicitly marked
  `blocked_pending_derivation`, `blocked_pending_evidence`, or `blocked_pending_human_judgment`.
- Continue for at least ten logged author/critic rounds before any thesis-grade label can be
  considered. After ten rounds, continue if any gate still fails.
- A chapter may not be accepted with unsupported claims.
- A chapter may not be accepted with material review debt.
- `accepted_with_review_debt` is no longer a thesis-grade status. Replace it with
  `draft_with_review_debt` or a precise blocked status.

Substance rule:

- If the critic finds missing derivation, evidence, citation, page crop, data semantics, or
  implementation logic, the next action is a research/proof/evidence work package, not prose
  polishing.

## Phase E: Mathematical Proof Audit

Goal: prevent persuasive prose from replacing proof.

For each proposition:

1. Extract assumptions, definitions, and conclusion.
2. Check algebra by hand and, where possible, with MathDevMCP/symbolic residual tests.
3. Record the proof audit status:
   - `formal_algebra_checked`;
   - `symbolic_residual_checked`;
   - `literature_supported`;
   - `conjecture_only`;
   - `blocked`.
4. Add proof appendices for long derivations.

Mandatory proof targets from current pilot:

- household SDF/deposit-return sign;
- household government-bond portfolio condition mapping;
- old-banker net-worth leading factor and page-image correction;
- new-banker entry bank-held versus aggregate assets;
- OBC/max/complementarity equivalence;
- habit/growth normalization non-equivalence;
- data-contract insufficiency for likelihood claims;
- Dynare diagnostic branch versus implementation-ready model distinction.

Each proof audit must produce either a proposition/proof section, a failed proof with the exact
failure point, or a blocked proof obligation. A paragraph saying that an issue is "unclear" is not a
proof audit.

## Phase F: Evidence And Citation Audit

Goal: ensure every cited claim is traceable.

Instructions:

1. Use ResearchAssistant-style evidence packets for paper equations and page references.
2. Attach YAML/code line witnesses to every implementation comparison.
3. Attach dataset hashes and static script witnesses to data claims.
4. Attach literature witness records where related literature supports a primitive.
5. Mark all weak evidence as review debt, not fact.

Tests:

- No citationless paper/code/data claim remains.
- Every external evidence item has source, access date, and reliability grade.
- Page/OCR uncertainty is visible in the text.
- Every related-literature statement is either cited or demoted to conjecture.
- Every paper/code/YAML comparison states whether the witness is treated as source text, noisy
  implementation evidence, diagnostic artifact, or ground-truth-independent literature support.

## Phase G: Implementation Readiness Audit

Goal: prevent false implementation confidence.

Instructions:

1. Separate:
   - diagnostic `.mod` branch instruments;
   - candidate reduced `.mod` files;
   - full implementation-ready `.mod` files.
2. For each `.mod` artifact, state:
   - branch id and file path;
   - branch class: banking sub-block, surrounding financial closure, real-side frontier,
     source-parity branch, OBC fixture, reduced mechanism candidate, or implementation-ready
     candidate;
   - model world represented;
   - branch assumptions;
   - included/excluded equations;
   - economic pros;
   - economic cons;
   - source/witness support;
   - diagnostics passed;
   - diagnostics blocked;
   - next tests needed to rank, prune, or promote the candidate;
   - further work required before implementation-readiness;
   - forbidden claims.
3. The monograph must include a Dynare `.mod` candidate portfolio chapter. It must fully document,
   at minimum:
   - the total number of branch reports;
   - the total number of generated `.mod` files;
   - branches without `.mod` files and why generation was blocked or pruned;
   - all generated `.mod` candidates grouped by branch class;
   - pros, cons, assumptions, diagnostics, and next-phase tests for each candidate;
   - the current leading candidate(s) and why they are leading;
   - why no candidate is implementation-ready yet, if that remains true;
   - the exact tests that could promote a diagnostic candidate into a reduced candidate or an
     implementation-ready candidate.
4. The appendix must include a full table with one row per `.mod` candidate. Do not collapse
   multiple branches into a generic "Dynare blocked" statement.
5. For TFP readiness, require:
   - closed model;
   - state ordering;
   - shock ordering;
   - observation mapping;
   - data contract;
   - measurement covariance;
   - fixed parameter vector;
   - reference likelihood/filter output.

This phase must also produce a candidate-model promotion ladder:

1. `diagnostic_branch`: exists to test a branch hypothesis; not a candidate implementation.
2. `reduced_candidate`: a deliberately scoped subset with explicit exclusions and closures.
3. `source_parity_candidate`: mirrors a source witness closely but may inherit source errors.
4. `dominant_surviving_candidate`: currently best-supported branch after tests, still reviewable.
5. `implementation_ready`: only after model, data, state-space, and diagnostic gates all pass.

Every `.mod` file and every branch without a `.mod` file must sit on this ladder.

Current known portfolio evidence to preserve in the monograph:

- 17 branch reports exist under `/tmp/dynaremcp_bgs_real_test/05_dynare_model/branches`.
- 14 generated `diagnostic_candidate_mod.mod` files exist under those branch directories.
- The first three branch reports did not generate `.mod` files because they were static/pruned or
  blocked branches.
- The generated candidates include:
  - Iteration 2 C.76/C.77 banking alternatives;
  - Iteration 3 C.75 sign and C.77 banking alternatives;
  - Iteration 5 surrounding financial closure slice;
  - Iteration 6 real-side frontier slices;
  - Iteration 7 household/labor and YAML-parity branches, including a 75-equation/75-variable
    source-backed diagnostic branch;
  - Iteration 9 OBC fixtures for literal max, product-zero complementarity, and `r=rn`
    placeholder semantics.

## Phase H: Final Monograph Integration

Goal: assemble the final long-form report.

Instructions:

1. Merge only admitted and accepted chapter drafts as completed monograph chapters. Explicitly
   blocked chapter dossiers may be summarized in the main text and placed in an appendix, but they
   must not be presented as completed chapters.
2. Before merging, verify that every chapter and work package declares `objective_class` and does
   not consist only of unapproved `local_bgs_repair`.
3. Before merging, verify that every substantive chapter maps to an admitted or precisely blocked
   Phase 10a research dossier.
4. Generate tables:
   - claim registry summary;
   - proof-obligation summary;
   - equation annotation table;
   - model-atlas completeness table;
   - problem-card summary;
   - branch-world summary;
   - Dynare `.mod` candidate portfolio table;
   - next-phase `.mod` test matrix;
   - data/measurement contract status table;
   - TFP/likelihood readiness table;
   - implementation readiness table;
   - human intervention checklist.
5. Ensure appendices contain the full evidence trail and are navigable from the main text.
6. Build PDF.
7. Run final critic review over the whole monograph.
8. Revise until final gates pass or write exact blockers. This includes continuing beyond the
   minimum ten rounds when the critic vetoes or a gate fails.
9. Write `thesis_gate_review.md` with one row per gate:
   gate, evidence, pass/fail, remaining work, whether the issue blocks thesis status, and whether it
   blocks implementation status.

Final gates:

- self-contained reader gate passes;
- model atlas gate passes;
- equation completeness gate passes;
- claim-status gate passes;
- proof/citation gate passes;
- alternative-world gate passes;
- implementation gate passes;
- adversarial-review gate passes;
- review-debt gate passes;
- chapter-admission/thin-chapter gate passes;
- ten-round author/critic loop gate passes;
- Claude Code plan meta-review gate passes;
- objective-alignment gate passes;
- research-dossier gate passes;
- LaTeX build gate passes.

If any final gate fails, the artifact must be labelled `draft_with_review_debt` or
`blocked_thesis_dossier`, not final.

## Phase H2: Claude Code Plan Meta-Review Loop

Goal: make an independent critic accept the governing program itself before the work can be called
ready.

Instructions:

1. Prepare a review packet for Claude Code containing:
   - `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`;
   - `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`;
   - `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`;
   - `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`;
   - `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`;
   - `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`;
   - current completion standard and final gates;
   - current Phase 9 handoff requirements and Phase 10 acceptance requirements.
2. Call Claude Code as an independent skeptical dissertation/program-design examiner.
3. Instruct Claude Code to decide whether the program is acceptable or vetoed. It must specifically
   review:
   - whether the completion standard is thesis-grade and executable;
   - whether Phase 9 produces enough monograph-ready material;
   - whether Phase 10 can no longer emit thin chapters or log-like PDFs;
   - whether hard vetoes and ten-round loops are operational;
   - whether the plan prevents local optimization and drift into BGS repair;
   - whether the tool-design objective remains central;
   - whether stop conditions are neither too conservative nor too permissive.
4. Save Claude's review under
   `04_model_note/monograph_work/claude_plan_meta_review/iteration_NN/claude_review.md`.
5. Codex must audit the review and save
   `04_model_note/monograph_work/claude_plan_meta_review/iteration_NN/codex_response.md`.
6. If Claude vetoes and the critique is valid or ambiguous, Codex must patch the plans and save
   `plan_patch_summary.md`.
7. A vetoed iteration counts only if Codex produces either a concrete plan-file patch or a cited
   demonstration that the requirement already exists. Rebuttal-only responses do not count.
8. Rerun Claude Code review after each counted patch/evidence response.
9. Stop the loop only when Claude explicitly accepts or after iteration 10.
10. If iteration 10 still has a Claude veto, mark the status
   `blocked_pending_claude_plan_acceptance` and do not claim plan readiness or thesis-grade
   completion.
11. If the loop exhausts, write
    `04_model_note/monograph_work/claude_plan_meta_review/final_unresolved_meta_review_matrix.md`
    with each remaining concern, attempted patches, cited evidence, and reason acceptance failed.

Tests:

- A Claude review file exists for each iteration attempted.
- A Codex audit/response exists for each Claude review.
- Valid Claude critiques become plan patches, not ignored comments.
- Claude acceptance is explicit before any accepted completion standard.
- The loop does not exceed ten iterations.
- Vetoed iterations are not rebuttal-only.
- The unresolved meta-review matrix exists if Claude does not accept.

## Phase I: Tool-Design Harvest

Goal: convert monograph friction into MCP requirements.

Instructions:

1. Record where automatic writing failed:
   - missing paper parser/equation crop;
   - missing proof template;
   - missing claim registry schema;
   - missing branch-tree schema;
   - missing data-contract schema;
   - missing LaTeX monograph generator;
   - missing critic/reviewer agent protocol.
   - missing monograph-dossier compiler that turns ledgers into reader-facing chapter briefs;
   - missing proof-obligation tracker linked to MathDevMCP checks;
   - missing `.mod` candidate portfolio generator linked to DynareMCP diagnostics;
   - missing data/measurement semantics explainer linked to ResearchAssistant evidence packets;
   - missing anti-local-optimization monitor for author/critic loops.
   - missing objective-class prioritizer that prevents monograph production from drifting into
     local BGS repair.
2. Write MCP implementation backlog items:
   - ResearchAssistant;
   - MathDevMCP;
   - DynareMCP;
   - ForensicModelSearch orchestration layer;
   - skill/prompt pack.
3. Recommend which tooling to build before the next real paper/code salvage run.

## Stop Conditions

Stop and request human direction only if:

- the monograph would require private/restricted data;
- source inspection requires new permissions beyond public/bounded evidence;
- a final correction claim requires human economic judgment;
- the author/critic loop has completed at least ten substantive rounds and every remaining task
  would require private evidence, unsafe execution, or principal-investigator judgment;
- the Claude Code plan meta-review loop reaches ten iterations without acceptance;
- LaTeX cannot build and the failure is not a local syntax issue;
- the agent is drifting into BGS runtime repair instead of thesis-grade reconstruction.

Do not stop merely because the current draft is inadequate. Convert inadequacy into proof/evidence
work packages and execute all safe compatible packages. Stop only when a governance stop condition
fires.

Do not stop merely because there are many compatible next actions. Rank them, queue them, and
execute the safe ones in dependency order. Human direction is reserved for true mutually exclusive
economic choices, permission boundaries, private/restricted evidence, or definitive public claims.

## Overnight Execution Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Execute the BGS thesis-grade monograph auto-writing plan:

docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md

Use /tmp/dynaremcp_bgs_real_test as the pilot root. Write only under
/tmp/dynaremcp_bgs_real_test unless editing this plan or producing a repo-local plan update is
explicitly requested.

Goal: replace the current insufficient final report with a self-contained academic monograph. The
monograph may be long. Do not optimize for brevity. Every substantive claim must be proved, cited,
diagnostic-only, conjectural, review debt, or blocked.

Important governance:

- First read `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`.
- Treat the existing PDF as a failed draft/scaffold, not as a near-final report.
- Treat Phase 10a research dossiers as the required input to final monograph writing. Do not write
  final chapters directly from logs or partial ledgers.
- Do not accept a chapter with material review debt.
- Do not accept a chapter without independent critic review.
- Treat the independent critic as having hard veto power. A veto forces research/proof/evidence
  work or precise blocking; the author cannot override it.
- Run at least ten substantive author/critic revision-audit rounds before any thesis-grade claim.
- Do not admit thin substantive chapters. A chapter with only a few pages is a failed work package
  unless the critic classifies it as front matter, index material, or a blocked docket.
- When the critic finds missing substance, launch the corresponding proof/evidence work package
  rather than smoothing prose.
- Treat this as a full monograph production program, not a `.mod` appendix rewrite. Cover the model
  atlas, equation reconstruction, mathematical proofs, data/measurement contract, alternative-world
  tree, Dynare candidate portfolio, TFP/likelihood readiness, human-decision docket, and tool-design
  lessons.

Use an author/critic loop. The author drafts; the critic reviews like a skeptical macro-finance
referee with hard veto power. Revise for at least ten logged rounds and then continue until chapter
gates pass or a real stop condition fires.

At the end, call Claude Code to perform a critical meta-review of:

- the master program;
- Phase 9;
- Phase 10;
- the current completion standard;
- the thesis governance and monograph plan.

Codex must audit Claude's review, patch valid concerns, and rerun Claude review until Claude
accepts or ten meta-review iterations are exhausted. Claude has hard veto power over plan
readiness. If Claude does not accept by iteration 10, mark the result
`blocked_pending_claude_plan_acceptance`.

Do not clone repositories, install packages, run pydsge, run MCMC/HMC/posterior jobs, edit repo
source code, commit, tag, or push. Do not claim corrected BGS model, Dynare readiness, data
production readiness, likelihood readiness, or TFP readiness unless the monograph gates prove those
claims.

At the end, build:
/tmp/dynaremcp_bgs_real_test/04_model_note/final_bgs_forensic_reconstruction_report.pdf

Also write:
/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/chapter_acceptance_matrix.md
/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/revision_log.md
/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/review_rounds/
/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/chapter_work_packages/
/tmp/dynaremcp_bgs_real_test/04_model_note/monograph_work/claude_plan_meta_review/

Stop only if the plan's stop conditions fire. Otherwise keep drafting, reviewing, revising, and
building.
```
