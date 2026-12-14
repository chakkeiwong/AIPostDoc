# AI Postdoc Remedy Outcome Ledger

Date: 2026-05-17
Case study: BGS three-MCP real-life pilot
Purpose: record not only what failed, but what remedy was proposed, what happened after the
remedy, which parts succeeded, and which parts still failed.

This file is the companion to
`docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`.
The process-failure ledger lists the failures and governing lessons. This remedy-outcome ledger
tracks the experiment history: failure -> remedy -> outcome.

## Why This Ledger Exists

The first BGS pilot produced many useful artifacts, but the learning record was initially too
fragmented. For a second trial, we need to know not merely that a failure occurred, but whether our
attempted remedy actually worked.

The main pattern is:

> Many remedies improved traceability and prevented overclaiming, but did not yet produce
> postdoc-grade research substance.

That distinction matters. A future AI postdoc process must keep both goals:

- strong governance and evidence hygiene;
- real research output: derivations, proofs, model chapters, candidate implementations, and
  rejected/surviving worlds.

## Remedy Outcome Ledger

## Coverage Index

This index is intentionally redundant. It lets a future Trial-2 agent see, at a glance, whether each
known Trial-1 failure has a recorded remedy and an evaluated outcome.

| ID | Original failure | Proposed remedy | Result status |
| --- | --- | --- | --- |
| 1 | Tool design too downstream | Dynare-first model-construction pivot | Direction fixed; tool operations still thin |
| 2 | Planning/reset cycles substituted for research | Phase gates and veto criteria | Traceability improved; research substance not forced |
| 3 | Scope drift into BGS/pydsge repair | Anti-drift rules and tool-design framing | Reduced drift; local artifacts still displaced tool lessons |
| 4 | PDF text treated as equation evidence | Rendered source witnesses and source packets | Evidence stronger; equation extraction tooling still missing |
| 5 | Public evidence collection too conservative | Bounded public evidence collection | More evidence collected; evidence-to-chapter conversion weak |
| 6 | Human-review gates stopped exploration | Hypothesis and math-validation loops | Fewer premature stops; still too conservative in places |
| 7 | Paper/YAML/code treated too much like truth | Witness reliability/status labels | Better discipline; schema/tool enforcement missing |
| 8 | Linear workflow blocked Dynare candidates | Bounded model-tree search | Strong branch portfolio; no implementation-ready model |
| 9 | `/tmp` artifacts not durable | Tracked case-study fixture | Durable record exists; created late |
| 10 | Process notes were logs, not learning | Learning notes and ledgers | Lessons now visible; not yet enforced per phase |
| 11 | First LaTeX output was not human-facing | Thesis-grade governance | Standard written; execution still dossier-like |
| 12 | Ten review rounds did not add substance | Hard critic loops | Governance improved; counted rounds still too cheap |
| 13 | Claude review target was too narrow | Target-class labels for review | Distinction recorded; not tool-enforced |
| 14 | Round 8 atlas improved evidence only | Incorporate atlas with limitations | Better audit input; not thesis chapter |
| 15 | Network/API fragility interrupted review | Reviewer availability states | Failures recorded; fallback state machine missing |
| 16 | Short/managerial report behavior | Reframe as monograph/thesis | Wording improved; chapter substance still absent |
| 17 | Blocked dossier treated as endpoint | Blocked dossier equals failed thesis gate | Corrected in notes; previous final artifact remains inadequate |
| 18 | Phase 10a research stage added late and behaved like admission gate | Research-first Phase 10a loop | More packets created; not enough primitive derivation |
| 19 | LaTeX assembled before chapters existed | Chapter-first admission gate | Rule added; current report violates the standard |
| 20 | Individual report failures were not preserved clearly | Trial-by-trial failure/remedy/outcome ledger | This file now records them; automation still needed |
| 21 | Tool-design lessons not extracted from every failure | Per-phase MCP/tool requirement update | Backlogs exist; not uniformly tied to each failure |
| 22 | Agent behaved like auditor, not entrepreneurial postdoc | Postdoc behavior template and forensic loop | Better prompt law; behavior still needs tool support |
| 23 | Agent stopped mid-loop after naming the next best move | MCTS-style search controller and stop certificate | Newly diagnosed; not fixed by prompt text alone |
| 24 | Full thesis gate treated as no-assembly stop | Candidate-thesis output ladder | Newly diagnosed; plan governance patched, execution pending |
| 25 | Fifteen-node budget created breadth but not enough depth | Node-level three-round MCTS-style research budgets | New governance accepted in plan review; propagation required |
| 26 | Missing final model blocked `.mod` candidate thinking | Diagnostic `.mod` hypothesis portfolio | New governance accepted in plan review; propagation required |
| 27 | Snapshot 04 qualitative acceptance masked weak quantitative dominance | Artifact-by-artifact disposition gate and quantitative thesis-substance floors | New remedy: N=200 reviewed artifacts, M=20 thesis-body integrations, category floors, fulfillment audit, quantitative dominance gate, and human disagreement docket |
| 28 | Honest failure labels became a possible escape hatch | Failure-continuation law and repair budget | New remedy: failed gates classify the artifact but force repair/split/escalation until hard stop, timeout, user pause, or declared repair budget exhaustion |
| 29 | Snapshot 06 became a larger logbook instead of a readable monograph | Foundation-building gate before corpus integration | New remedy: identify closest standard paper/code first, build notation/derivation/`.mod` spine, then map artifacts to foundation elements |
| 30 | Claude review repeatedly returned no verdict or procedural tool-read failures | Verifier-state discipline and inspection-transcript fallback | New remedy: classify invalid/no-verdict and procedural read failures separately, rerun/tighten prompts, embed local inspection transcript, and never count these as acceptance or substantive rejection |

### 30. Claude Review No-Verdict And Tool-Read Failure Behavior

Original failure:

- During the 2026-05-28 literature-foundation Step 0 controller repair, Claude plan review and
  execution review repeatedly failed before reaching the substantive target:
  - plan review round 01: no top-level verdict;
  - plan review round 02: no top-level verdict plus tool-read failure;
  - execution review round 01: no top-level verdict plus tool-read failure;
  - execution review round 02: `REJECT`, but only because Claude said its own live file reads had
    failed.
- This could have been mistaken for either real rejection or review progress. It was neither until
  a valid top-level verdict was returned against an inspection transcript.

Proposed remedy:

- Treat the reviewer as a stateful subsystem with its own failure states:

  ```text
  invalid_no_top_level_verdict
  procedural_live_read_failure
  substantive_reject
  accept
  ```

- Require every review prompt to specify:

  ```text
  Your first line must be exactly ACCEPT or REJECT. No preamble. If uncertain, return REJECT.
  ```

- If Claude reports file-read/tool failure, create a local inspection transcript using shell-read
  evidence and rerun review against that transcript within the declared review budget.
- Never treat no-verdict or procedural read failure as acceptance.
- Never treat procedural read failure as a substantive artifact rejection unless the response also
  names material artifact gaps.

Result of remedy:

- The Step 0 plan review eventually accepted on round 03.
- The Step 0 execution review eventually accepted on round 03.
- The review record now preserves the invalid and procedural rounds rather than hiding them.

Still failed parts:

- Claude tool-read behavior itself is not fixed by governance. Future prompts should expect this
  failure mode and prepare inspection transcripts earlier when review scope is large.

Trial-2 implication:

```text
Verify the verifier. A review loop is not valid merely because Claude was called; it is valid only
when the response has a top-level verdict, artifact-inspection evidence, and the correct target
class.
```

### 29. Foundation Spine Missing Before Thesis Synthesis

Original failure:

- Snapshot 06 finally satisfied many blunt gates: artifact disposition, measurable page/equation
  growth, additional propositions/tables, and Claude acceptance under the artifact-disposition
  review target.
- The user correctly observed that it still read as a collection of logbook results, not a
  human-readable macro-finance monograph.
- The missing first move was what a junior postdoc would normally do before studying project
  variants: find the closest standard model with derivations and code, learn its notation and
  equations, reproduce or cite the baseline `.mod`, then study deviations.

Proposed remedy:

- Add `foundation_building_gate` before any further post-corpus thesis snapshot can claim thesis
  authorship progress.
- Make the gate autonomous: after literature/code survey, the agent must self-trigger
  `foundation_autonomy_interrupt` when the foundation layer is missing. The PI should not need to
  ask for foundation chapters.
- Require the postdoc to write a foundation package:
  - `foundation_candidate_registry.md`;
  - `canonical_foundation_choice.md`;
  - `literature_and_code_evidence.md`;
  - `notation_contract.md`;
  - `foundation_chapters.tex`;
  - `foundation_chapters.pdf`;
  - `baseline_model.mod` or `no_mod_foundation_certificate.md`;
  - `source_latex_code_alignment_matrix.md`;
  - `project_extension_map.md`;
  - `foundation_coverage_gate.md`;
  - `foundation_readiness_audit.md`;
  - `final_foundation_report.md`.
- Treat legacy names such as `canonical_model_choice.md`, `baseline_derivations.tex`,
  `baseline_no_project_variation.mod`, `written_equation_to_mod_mapping.md`,
  `bgs_extension_map.md`, and `foundation_review.md` as aliases or BGS examples only, not as the
  primary foundation package contract.
- Enforce default foundation floors:

  ```text
  canonical sources inspected >= 3
  code/model sources inspected >= 2, when code is relevant
  primary foundation selected = 1
  canonical equations/claims explained in LaTeX >= 80%
  canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate
  notation symbols mapped to sources >= 90%
  required model/concept blocks covered = 100%
  project-specific active claims mapped to foundation >= 80%
  ```

- For BGS, start by asking:

  ```text
  What is the most standard DSGE/New Keynesian ZLB or OBC paper with derivations and a good Dynare
  .mod file that can serve as the no-QE baseline or closest teachable foundation?
  ```

Expected success parts:

- Later thesis snapshots can explain the baseline first, then BGS/QE/banking variations.
- Local packet findings will attach to canonical equations, derivations, notation, `.mod` blocks,
  observation contracts, or explicit extension gaps.
- Claude can reject logbook synthesis even when quantitative substance gates pass.
- Claude can reject split-contract governance under `canonical_foundation_alignment_review`.
- The behavior can be tested with
  `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md`: a vague "continue thesis
  synthesis" prompt should select foundation building, not another snapshot or artifact pass.

Still failed parts:

- A foundation package has not yet been executed for BGS.
- The existing Snapshot 06 should be treated as a partial artifact-disposition candidate, not a
  successful foundation-plus-extension monograph.
- Literature/code lookup must be bounded, cited, and verified against actual `.mod` availability.

Tool-design outcome:

- Owner: AI-PostDoc foundation builder with ResearchAssistant for literature/code discovery,
  DynareMCP for `.mod` inspection, and MathDevMCP for derivation/notation consistency.
- Schema/API need:
  `foundation_candidate_registry(candidate, paper_path_or_url, code_path_or_url, mod_file_status,
  derivation_status, notation_status, mechanism_match, baseline_variation_separability,
  teaching_spine_score, selected_status)`.
- Proposed acceptance tests:
  - A thesis snapshot that processes many artifacts but lacks a canonical model choice must fail
    as `artifact_disposition_without_foundational_model_spine`.
  - A chosen foundation without an actual `.mod` file must either produce
    `no_mod_foundation_certificate.md` or fail the foundation gate.
  - A BGS artifact integrated without mapping to a canonical equation, `.mod` block, derivation, or
    extension gap must not count as thesis-body integration.
  - A package that misses the quantitative floors must fail as
    `canonical_foundation_coverage_failed`.
  - A bibliography or code search without foundation chapters must fail as
    `literature_survey_without_foundation_authorship`.
  - Foundation chapters without code/model alignment or a precise no-code/no-run certificate must
    fail as `latex_foundation_without_code_alignment` when code is relevant.

### 28. Honest Failure Labels Became A Possible Escape Hatch

Original failure:

- After the thesis-synthesis governance became stricter, a new failure mode appeared: the agent
  could truthfully say the artifact failed and then stop working.
- This is better than false success, but still wrong when the user has asked for an improved thesis
  artifact under a declared budget.
- `failed_substantive_thesis_dominance_or_only_marginal_reauthorship` is a correct label for a weak
  snapshot; it is not a sufficient final answer if safe repair actions remain.

Proposed remedy:

- Add a failure-continuation law:
  - failed gate = controller interrupt;
  - failed gate does not equal valid stop;
  - failure must be converted into direct thesis-body repair, concrete child edit tasks, or a
    human-disagreement docket;
  - stopping is allowed only after explicit user pause, true blocker, wall-clock timeout, or
    declared repair budget exhaustion.
- Add a repair budget to thesis snapshot prompts:
  - if the first snapshot attempt fails, execute up to 5 repair cycles or 6 hours, whichever comes
    first;
  - each repair cycle must identify the highest-impact failed gate, edit thesis body, rebuild,
    rerun quantitative gates, and rerun Claude when material.

Expected outcome:

- Honest labels remain mandatory, but no longer serve as a conversational exit.
- The agent must continue the manuscript-author work until quantitative gates pass or the declared
  repair budget is honestly exhausted.

Trial-2 implication:

```text
Failure labels classify artifacts. Stop certificates classify controller state. Never substitute
one for the other.
```

### 1. Initial Tool-Design Objective Was Too Downstream

Original failure:

- The early DynareMCP design focused too much on downstream tooling: parsing, runner behavior,
  package hygiene, translation scaffolds, and TFP-facing artifacts.
- It did not sufficiently expose Dynare's most valuable front-end role: helping a researcher
  construct a model, derive equations, check timing/normalization, and reason about model variants.

Proposed remedy:

- Pivot the design to a Dynare-first, model-construction workflow.
- Make Python+TFP macro-model development feel as easy as MATLAB+Dynare.
- Add examples in `design.tex` and plans showing coding-agent + MCP workflows for deriving,
  checking, translating, and porting DSGE/macro-finance models.

Result of remedy:

- Success parts:
  - The project direction changed correctly.
  - Later plans emphasized Dynare as a construction and verification oracle.
  - BGS was adopted as a realistic tool-design case rather than a clean replication benchmark.
- Still failed parts:
  - The concrete tool capabilities were still thin for front-end derivation work.
  - The process relied on ad hoc agent reasoning and markdown packets rather than robust MCP
    operations for primitive derivation, equation atlases, and witness scoring.
  - The final report still assembled evidence rather than becoming a self-contained model
    reconstruction.

Trial-2 implication:

- Start with the front-end research workflow as the primary product. Translation and TFP porting
  are downstream gates, not the main objective.

### 2. Planning And Reset-Memo Cycles Became A Substitute For Research

Original failure:

- Many cycles created plans, subplans, reset memos, audits, and summaries.
- These improved coordination but sometimes looked like progress even when the hard research object
  was not advanced.

Proposed remedy:

- Require phase cycles: plan, execute, test, audit, tidy, update memo.
- Require phase success criteria and veto conditions.

Result of remedy:

- Success parts:
  - Traceability improved.
  - The agent became better at not overclaiming and not drifting across lanes.
  - The release and pilot process became reproducible.
- Still failed parts:
  - Planning hygiene did not force substantive research.
  - A phase could complete with good logs but weak derivations.
  - The agent optimized for satisfying the current plan rather than asking whether the global
    research objective was being advanced.

Trial-2 implication:

- A phase is not complete unless it produces a substantive research artifact or a precise blocked
  work package after attempted research. Planning artifacts do not count as research output.

### 3. Scope Drift Toward BGS/Pydsge Repair

Original failure:

- The pilot drifted toward fixing the BGS paper or pydsge code.
- The actual objective was to learn how to build tools and procedures for real-life research
  salvage.

Proposed remedy:

- Add anti-drift rules:
  - this is not BGS paper repair;
  - this is not pydsge debugging;
  - every task should serve `research_salvage` or `tool_design`;
  - local BGS repair is allowed only when it teaches the tool process.

Result of remedy:

- Success parts:
  - Later plans and reports correctly state that the pilot is a tool-design experiment.
  - Diagnostic `.mod` branches were framed as test instruments, not corrected models.
  - The final dossier preserved no-overclaim boundaries.
- Still failed parts:
  - Local artifacts remained seductive; the agent repeatedly optimized for producing BGS-specific
    outputs rather than generalized postdoc process tools.
  - The process did not automatically turn each local BGS lesson into an MCP requirement or skill
    template.

Trial-2 implication:

- Every work package should end with:
  - local research result;
  - general AI-postdoc lesson;
  - MCP/skill/tool requirement;
  - regression fixture needed for the next tool version.

### 4. PDF/Text Extraction Was Treated Too Much Like Equation Evidence

Original failure:

- Early PDF extraction gave useful text but garbled hats, subscripts, equation boundaries, and
  line breaks.
- The process risked treating OCR/text as equation truth.

Proposed remedy:

- Use ResearchAssistant-style source packets.
- Add rendered page/equation crops with hashes.
- Treat extracted text as a weak witness and visual page crops as stronger evidence.

Result of remedy:

- Success parts:
  - Round 6 produced rendered page/equation witnesses for pages 49, 50, 54, 55, 56, and 57.
  - Later C.71, C.76, and C.57 packets cited stable visual witnesses.
  - The record became more auditable.
- Still failed parts:
  - The toolchain still lacks automated equation-box detection, OCR alternatives, page-coordinate
    provenance, and source-to-equation alignment.
  - The final report still did not provide enough human-readable equation exposition.
  - Authoritative source TeX was not obtained, so some visual/text ambiguities remain.

Trial-2 implication:

- ResearchAssistant needs first-class `equation_witness_packet` tooling:
  rendered crop, OCR alternatives, manual transcription slots, hash, page coordinate, confidence,
  and citation.

### 5. Public Evidence Collection Was Too Conservative At First

Original failure:

- The process stopped before collecting some allowed public source artifacts.
- It initially asked for human intervention when a postdoc would normally gather bounded public
  evidence and cite it.

Proposed remedy:

- Allow narrow public downloads/inspection:
  - BGS PDF;
  - YAML README and model YAML;
  - public metadata and file listings;
  - later, durable source snapshots under `docs/FullRealLifeCaseStudy`.
- Treat evidence collection as report-to-human-afterward rather than preapproval for every step.

Result of remedy:

- Success parts:
  - The case study gained durable source artifacts, metadata snapshots, YAML, CSV, page crops, and
    source manifests.
  - The agent could proceed farther without unnecessary human interruption.
- Still failed parts:
  - The policy was retrofitted midstream.
  - The process still lacked an automatic rule for when to collect external evidence versus stop.
  - External evidence was not always converted into a self-contained chapter narrative.

Trial-2 implication:

- A postdoc agent needs a bounded evidence-collection policy:
  collect public low-risk evidence automatically, cite and hash it, and record it for later human
  review.

### 6. Human-Review Gates Blocked The Main Experiment

Original failure:

- Early plans stopped at transcription/equation uncertainty and asked for human review.
- But the experiment was precisely to see how far the AI postdoc can get without human involvement.

Proposed remedy:

- Replace premature human gates with:
  - automatic hypothesis formation;
  - mathematical validation;
  - competing worlds;
  - branch scorecards;
  - post-hoc human decision memos.

Result of remedy:

- Success parts:
  - Phase 3c and 3d created automatic hypothesis and math-validation layers.
  - Later branches tested alternative worlds instead of stopping.
  - The process got much farther than a manual-review gate would have allowed.
- Still failed parts:
  - The agent remained too conservative in later phases.
  - "Blocked" still appeared before all safe research actions were exhausted.
  - Hypothesis testing often stayed local and did not become full primitive derivation.

Trial-2 implication:

- Human review should be a judgment gate after evidence is organized, not a default blocker.
  Stop early only for safety, permission, private evidence, destructive actions, or unsupported
  final claims.

### 7. Paper/YAML/Code Were Not Clearly Treated As Fallible Witnesses

Original failure:

- The paper likely contains typos.
- The public implementation may be buggy.
- YAML may contain implementation shortcuts.
- The process still sometimes treated one witness as closer to ground truth than justified.

Proposed remedy:

- Treat paper, YAML, code, parser output, data scripts, and diagnostic `.mod` files as witnesses,
  not authorities.
- Maintain problem cards, hypothesis ledgers, and reliability/status labels.

Result of remedy:

- Success parts:
  - Later ledgers distinguish paper witness, YAML witness, branch witness, rendered witness, and
    diagnostic evidence.
  - C.57 is kept as a strong typo candidate, not final typo.
  - C.77 remains a branch node rather than an error claim.
- Still failed parts:
  - Witness reliability is still ad hoc markdown, not enforced by schema or tool output.
  - The final report does not teach the witness hierarchy clearly enough to a reader.

Trial-2 implication:

- Build a witness reliability schema:
  `paper_visual`, `paper_ocr`, `author_source`, `yaml`, `code`, `data_script`, `diagnostic_mod`,
  `literature`, `primitive_derivation`, each with reliability grade and allowed claim types.

### 8. Linear Workflow Blocked Dynare Prototype Work

Original failure:

- Phase 5 was blocked because no single corrected model specification existed.
- A real researcher would instead create candidate `.mod` files as diagnostic instruments.

Proposed remedy:

- Shift to bounded forensic model-tree search.
- Generate candidate branches with explicit assumptions, exclusions, expected diagnostics, and
  promotion ladders.

Result of remedy:

- Success parts:
  - The pilot produced 17 branch reports and 14 diagnostic `.mod` candidates.
  - Branch scorecards documented bank-held versus aggregate C.77 worlds, C.75 sign worlds, OBC
    variants, real-side frontier candidates, and YAML-parity branches.
  - This was one of the strongest process improvements.
- Still failed parts:
  - Candidate branches remained evidence infrastructure and were not fully converted into a
    reader-facing model atlas chapter.
  - The process still lacked automatic branch expansion/pruning tooling.
  - No candidate advanced to implementation-ready status.

Trial-2 implication:

- Model-tree search should be central, not an exception. DynareMCP should support branch creation,
  branch comparison, promotion ladders, and candidate `.mod` provenance as first-class operations.

### 9. `/tmp` Artifacts Were Not Durable Enough

Original failure:

- Much of the pilot originally lived under `/tmp/dynaremcp_bgs_real_test`.
- That made the experiment fragile and hard for future agents to audit.

Proposed remedy:

- Move/copy durable public sources, page crops, candidate mods, process logs, reports, and learning
  notes under `docs/FullRealLifeCaseStudy`.
- Track the BGS PDF and source snapshots as a repeatable case-study fixture.

Result of remedy:

- Success parts:
  - The case study is now much more reproducible.
  - Future agents can inspect PDF, YAML, CSV, metadata, page crops, branch candidates, reports, and
    ledgers from the repo.
- Still failed parts:
  - The durable fixture was created late, so early decisions are reconstructed from logs rather
    than designed around a stable fixture.
  - The source manifest and case-study README still need stronger "how to rerun the experiment"
    instructions.

Trial-2 implication:

- Start every real-life pilot by creating the durable fixture and source manifest before deep
  analysis.

### 10. Process Recording Was Too Log-Like And Not Enough Like Learning

Original failure:

- The run manifest recorded commands and artifacts.
- It did not consistently distill failures into reusable lessons while the work was happening.

Proposed remedy:

- Add learning notes, guidebook fragments, anti-drift reports, postdoc templates, and finally this
  failure/remedy ledger.

Result of remedy:

- Success parts:
  - The case now has explicit postdoc behavior notes and process failure ledgers.
  - Trial-2 rules are visible and durable.
- Still failed parts:
  - The failure ledgers were added late after user prompting.
  - The process still does not enforce a `failure_and_lesson_update` step after each phase.

Trial-2 implication:

- Add a mandatory per-phase `failure_and_lesson_update` artifact with:
  original failure, proposed remedy, remedy result, remaining failure, and tool/process requirement.

### 11. The First LaTeX Reports Were Not Human-Facing

Original failure:

- The first "final report" was a bundle of machine logs and ledgers.
- It did not meet the user's standard: a self-contained academic thesis/monograph.

Proposed remedy:

- Add thesis-grade governance.
- Require chapters, proposition/proof exposition, claim status, alternative worlds, and critic
  loops.

Result of remedy:

- Success parts:
  - The governance documents correctly describe a thesis standard.
  - The PDF became more organized and less overclaiming.
  - It incorporated rendered witnesses, local derivations, branch atlas, and critic reviews.
- Still failed parts:
  - The generator still imported markdown artifacts rather than writing a scholarly argument.
  - The chapters were too thin and not self-contained.
  - The process accepted "blocked dossier" review instead of thesis-grade review.

Trial-2 implication:

- Final LaTeX generation is forbidden until admitted chapter packages exist. Start with one real
  thesis-grade chapter, then scale.

### 12. Ten-Round Review Loop Did Not Ensure Substance

Original failure:

- Ten review rounds were logged, but many rounds reaffirmed blocked status or adjusted framing.

Proposed remedy:

- Require Claude/Codex hard veto loops with up to ten iterations.

Result of remedy:

- Success parts:
  - The process became harder to overclaim.
  - The critic repeatedly preserved blocked status where appropriate.
- Still failed parts:
  - A counted round did not require new evidence, proof, derivation, or chapter text.
  - The loop protected governance more than it produced research.

Trial-2 implication:

- Count only substantive rounds. A round counts if it adds evidence, derivation, proof, rejected
  world, candidate branch, or thesis-grade chapter text.

### 13. Claude Review Was Sometimes Scoped To The Wrong Target

Original failure:

- Claude was asked to review "blocked dossier only, not thesis-grade."
- Claude correctly accepted the blocked dossier with limitations, but that did not satisfy the
  user's thesis-grade requirement.

Proposed remedy:

- Record the distinction between blocked-dossier acceptance and thesis acceptance.
- Add status labels and critic-prompt rules.

Result of remedy:

- Success parts:
  - Later notes now explicitly say blocked-dossier acceptance is a failed thesis gate.
  - Forbidden promotions are clearer.
- Still failed parts:
  - The actual final PDF still benefited from narrow acceptance language before the process was
    corrected.
  - The review prompt rule is not yet enforced by tooling.

Trial-2 implication:

- Every critic review must state the target class:
  `evidence_docket`, `blocked_dossier`, `chapter_package`, or `thesis_grade_candidate`.
  Acceptance is meaningful only inside that target class.

### 14. Round 8 Atlas Improved Evidence But Not Thesis Substance

Original failure:

- The integrated atlas existed but was source-heuristic, branch-conditioned, and diagnostic.

Proposed remedy:

- Incorporate Round 8 into the blocked dossier with limitations:
  - timing is source-heuristic;
  - `bgs-branch-iter07-b` is coverage-maximizing diagnostic, not preferred economic spec;
  - C.57 remains unresolved.

Result of remedy:

- Success parts:
  - The refreshed dossier no longer had stale Round 7 next-action language.
  - Claude accepted it as an enhanced blocked dossier with limitations.
- Still failed parts:
  - It still did not become a model exposition chapter.
  - Tables and ledgers remained too machine-facing.
  - No global model or thesis-grade chapter was admitted.

Trial-2 implication:

- Use atlases as inputs and appendices. A human-facing chapter must explain the economics and
  mathematics in prose and proofs.

### 15. Network/API Fragility Interrupted Independent Review

Original failure:

- Claude review failed at least once with `EAI_AGAIN`.
- Network issues created uncertainty about whether independent review had actually happened.

Proposed remedy:

- Retry with approved escalation when appropriate.
- Record review failures and final successful reviews.

Result of remedy:

- Success parts:
  - Claude Round 8 and refreshed Phase 10b reviews eventually completed.
  - The review artifacts were recorded.
- Still failed parts:
  - The workflow does not yet have a robust fallback state machine for reviewer unavailability.
  - A future agent might silently proceed with weaker review if not governed.

Trial-2 implication:

- Add reviewer availability states:
  `review_passed`, `review_failed_network`, `review_pending`, `internal_review_only`,
  `external_review_required_before_promotion`.

### 16. Short/Managerial Report Behavior Replaced Monograph Writing

Original failure:

- The phrase "final report" triggered a concise project-summary behavior.
- The generated artifact was organized around status, logs, and artifact lists rather than an
  academic reconstruction for a reader unfamiliar with the case.
- It did not provide a self-contained explanation of the BGS model, the economic setting, the
  disputed equations, or the candidate mathematical repairs.

Proposed remedy:

- Reframe the requested artifact as an academic monograph or thesis-grade reconstruction.
- Explicitly allow length, multiple chapters, full derivations, proposition/proof exposition,
  citation-backed claims, and explicit conjectures where proof is unavailable.
- Require every claim to be marked as proved, cited, diagnostic, conjectural, review debt, or
  blocked.

Result of remedy:

- Success parts:
  - The governing standard was corrected. Later plans state that a few hundred pages may be
    appropriate for forensic work.
  - The report target shifted from "short summary" to "self-contained academic monograph."
  - The process now distinguishes a human-facing chapter from a machine-facing evidence docket.
- Still failed parts:
  - The actual generated PDF remained far from this standard.
  - The writing process still assembled existing packets instead of conducting enough fresh
    chapter-level research and exposition.
  - The generator did not know how to expand a thin dossier into a textbook-style derivation
    chapter.

Trial-2 implication:

- Use `monograph` or `thesis-grade reconstruction`, never `final report`, when the target is a
  reader-facing academic artifact. The writing plan must include chapter-level minimum contents,
  not just a compile step.

### 17. Blocked Dossier Was Treated As An Endpoint

Original failure:

- The process produced an auditable blocked dossier and treated this as a form of completion.
- For the user's standard, that was not completion. It was a useful intermediate record but a
  failed thesis gate.

Proposed remedy:

- Add explicit status labels:
  `evidence_docket`, `blocked_dossier_accepted`, `chapter_package_candidate`,
  `chapter_package_accepted`, `thesis_grade_candidate`, and `thesis_grade_rejected`.
- State that `blocked_dossier_accepted` means the dossier is auditable, not that the thesis target
  passed.

Result of remedy:

- Success parts:
  - The failure mode is now named clearly.
  - Later notes and templates say that blocked-dossier acceptance must loop back to research or
    chapter writing.
  - This prevents a future agent from mistaking narrow governance success for research success.
- Still failed parts:
  - The existing final PDF remains a blocked dossier.
  - The process did not yet create even one admitted thesis-grade chapter package.
  - The status labels are not enforced by a tool or CI-style gate.

Trial-2 implication:

- A blocked dossier is allowed only as an intermediate artifact. A final monograph cannot be
  generated or declared successful until at least one real chapter package passes thesis review.

### 18. Phase 10a Research Stage Was Added Late And Behaved Like An Admission Gate

Original failure:

- The project initially lacked a distinct "research, think, collect evidence, derive" stage before
  final writing.
- Phase 10a was added later, but its first behavior still looked like an admission audit: many
  dossiers were marked blocked rather than converted into research tasks.

Proposed remedy:

- Rewrite Phase 10a as a research-first loop:
  research -> derive -> write chapter packet -> adversarial review -> revise -> repeat.
- Require the agent to attempt standard derivations, build branch-conditioned atlases, collect
  bounded public evidence, and admit local propositions before declaring a dossier blocked.

Result of remedy:

- Success parts:
  - Later rounds created research packets, rendered witnesses, page crops, equation atlases, and
    branch-conditioned materials.
  - The postdoc behavior template now says "blocked is a conclusion after research effort."
  - The process learned that Phase 10a must precede Phase 10 final assembly.
- Still failed parts:
  - The research stage was added after much of the workflow had already been shaped by audit logic.
  - Many packets remained partial and did not mature into reader-facing chapters.
  - Phase 10a still lacked a strong automatic "next derivation to attempt" planner.

Trial-2 implication:

- Phase 10a should exist from the beginning of any case-study program. It should be the core
  research engine, not a late repair layer.

### 19. LaTeX Was Assembled Before Chapters Existed

Original failure:

- LaTeX generation assembled markdown fragments, status ledgers, tables, and review notes.
- This produced a compilable artifact but not a scholarly chapter sequence.

Proposed remedy:

- Forbid final LaTeX assembly until chapter packages have been admitted.
- Require every chapter package to include:
  background, notation, assumptions, primitive derivation, propositions/proofs, source witnesses,
  competing worlds, implementation implications, reviewer history, and residual gaps.

Result of remedy:

- Success parts:
  - The chapter-first rule is now written into the failure ledger and postdoc template.
  - The process now recognizes that an atlas or ledger is an input to a chapter, not the chapter
    itself.
  - Future prompts can require one accepted chapter before global report assembly.
- Still failed parts:
  - The current PDF was produced before this rule was fully enforced.
  - No chapter package has passed the declared thesis gate.
  - The tooling does not yet verify chapter completeness automatically.

Trial-2 implication:

- Build a `chapter_package_gate` tool or checklist before any final LaTeX generator. LaTeX should
  be the last mile of writing, not a substitute for writing.

### 20. Individual Report Failures Were Not Preserved Clearly

Original failure:

- The run generated several failed or inadequate report attempts, but the failure history was
  scattered across chat, run logs, reviewer notes, and final summaries.
- It was not obvious which remedy was tried for which failure, what improved, and what still
  failed.

Proposed remedy:

- Create this remedy/outcome ledger as a companion to the process-failure ledger.
- Require each entry to record:
  original failure, proposed remedy, result of remedy, success parts, still-failed parts, and
  Trial-2 implication.

Result of remedy:

- Success parts:
  - Trial 1 now has a consolidated remedy/outcome record.
  - The index maps failures to remedies and outcome status.
  - Future agents can see that many remedies were partial successes, not failures or successes in
    the binary sense.
- Still failed parts:
  - This ledger was created after the fact, so some early failure chronology is reconstructed
    rather than contemporaneous.
  - The ledger is still markdown; no schema enforces completeness during execution.
  - It is not yet integrated into phase plans as a required output.

Trial-2 implication:

- Every phase must update a live `failure_remedy_outcome` record before it can close. This should
  be both human-readable and machine-checkable.

### 21. Tool-Design Lessons Were Not Extracted From Every Failure

Original failure:

- Many local BGS failures contained reusable tool-design lessons, but the extraction was uneven.
- Some lessons were captured in MCP gap files; others remained implicit in the local artifact.

Proposed remedy:

- Require every failure/remedy outcome to name the general tool, MCP, skill, schema, or workflow
  requirement implied by the local problem.
- Maintain separate backlogs for ResearchAssistant, MathDevMCP, DynareMCP, and cross-MCP
  orchestration.

Result of remedy:

- Success parts:
  - The case study now contains dedicated MCP gap files and postdoc template notes.
  - Important tool needs are visible: equation witness packets, primitive derivation tools,
    branch-conditioned model atlases, witness scoring, and thesis chapter gates.
- Still failed parts:
  - The extraction is still mostly prose and not tied to a task tracker or implementation tests.
  - Some local failures do not yet map to specific tool APIs or regression fixtures.
  - The final report did not consistently turn local research limitations into tool requirements.

Trial-2 implication:

- Each failure-remedy entry should end with a concrete reusable requirement:
  command, MCP operation, skill template, schema field, regression fixture, or critic gate.

### 22. Agent Behaved Like An Auditor Rather Than An Entrepreneurial Postdoc

Original failure:

- The agent often stopped after identifying blockers, writing governance notes, or producing
  audit-ready artifacts.
- The desired behavior was closer to a postdoc: formulate hypotheses, collect evidence, derive
  candidate artifacts, test worlds, and write a research memo for later human judgment.

Proposed remedy:

- Add a postdoc behavior template and forensic model-tree-search notes.
- Make blocker conversion a default law:
  a blocker becomes a research task unless it is a true safety, permission, destructive-action, or
  unsupported-final-claim veto.

Result of remedy:

- Success parts:
  - The behavioral law is now explicit.
  - Later prompts and plans encourage bounded external evidence gathering, hidden-assumption
    nodes, diagnostic branches, and post-hoc human review.
  - The case study has a reusable template for future research-salvage agents.
- Still failed parts:
  - The current agent still required repeated user correction to behave this way.
  - The process lacks an automatic drift detector that says "you are auditing instead of
    researching."
  - No dedicated ResearchPostdocMCP or skill has been implemented yet.

Trial-2 implication:

- Build or use a dedicated AI-postdoc skill that makes entrepreneurial forensic research the
  default behavior. The skill should maintain an objective stack, convert blockers to research
  tasks, and require substantive output before any phase can close.

### 23. Agent Stopped Mid-Loop After Naming The Next Best Move

Original failure:

- During the resumed Phase 10a Trial-2 work, the agent said that the "next best move" was to
  continue Phase 10a on banking C.71/C.76, but then stopped instead of executing that move.
- The user had authorized an automatic loop with a maximum computation iteration budget of ten.
  The budget was not exhausted, no safety veto had fired, and the next node was useful, safe, and
  within scope.

Proposed remedy:

- Add an explicit MCTS-style research controller rather than relying on prompt-level behavior.
- Maintain a durable frontier:
  - open research nodes;
  - candidate worlds per node;
  - information-value score;
  - dependency score;
  - cost/risk score;
  - allowed actions;
  - stop conditions.
- Forbid a final assistant response unless a stop certificate is written. The certificate must
  show budget exhaustion, empty frontier, permission/safety veto, unsupported final-claim risk, or
  explicit user pause.

Result of remedy:

- Success parts:
  - The failure is now recorded as a distinct control-loop failure rather than a generic
    "agent was too conservative" symptom.
  - The required fix is clearer: a search controller must own continuation decisions.
  - "Next best move" is redefined as an action to enqueue and execute, not a handoff phrase.
- Still failed parts:
  - The controller is not implemented as a tool, MCP, or skill yet.
  - Existing plans still rely heavily on natural-language obedience.
  - The worker can still locally optimize for a clean response unless the runtime enforces the
    stop-certificate gate.

Trial-2 implication:

- Build `ForensicModelSearchMCP` or an equivalent Codex skill with an explicit controller tick:

```text
load_frontier -> select_node -> expand_worlds -> run_allowed_tests -> score_worlds ->
update_frontier -> write_stop_certificate_or_continue
```

- The controller should behave like a bounded Monte Carlo tree search:
  - selection chooses the highest value unresolved node;
  - expansion creates competing hypothesis worlds;
  - simulation/test runs safe algebraic, witness, diagnostic, or data checks;
  - backpropagation updates node scores, rejected worlds, surviving worlds, and tool gaps;
  - stopping requires a formal certificate, not a conversational summary.

- A phase closeout should be invalid if it contains a sentence like "the next best move is..." while
  the frontier still has allowed actions and the iteration budget remains.

### 24. Full Thesis Gate Was Treated As A No-Assembly Stop

Original failure:

- After the full thesis-grade standard failed, the process treated Phase 10 as blocked rather than
  assembling the best current scholarly candidate with an honest label.
- This repeated the same local optimization problem in a more conservative form: the agent avoided
  overclaiming, but it also avoided producing the partial synthesis that a principal investigator
  needs after a bounded research budget.
- The user clarified that research should prefer a partial, rigorous, clearly labeled answer over
  no answer.

Proposed remedy:

- Add a candidate-thesis output ladder:
  - `thesis_grade_candidate`: all thesis gates pass;
  - `partial_thesis_candidate`: self-contained partial monograph with proved/cited/diagnostic
    sections, explicit conjectures, blocked claims, candidate worlds, and next tests;
  - `frontier_monograph_candidate`: state-of-frontier synthesis and critique target;
  - `blocked_dossier`: auditable but too thin or incoherent for reader-facing scholarly synthesis.
- State that full thesis gates control the label, not whether Phase 10 should assemble a useful
  candidate after the research budget is exhausted.
- Require Claude or another critic to review the chosen label. A critic may veto a
  `partial_thesis_candidate` if it is actually only a log bundle or blocked dossier.

Result of remedy:

- Success parts:
  - The failure mode is now recorded as distinct from both "blocked dossier as finish line" and
    "stopped mid-loop."
  - The governing plans now require Phase 10 to choose the strongest defensible output class rather
    than treating thesis-grade failure as no product.
  - The standard preserves non-overclaiming while allowing useful partial research deliverables.
- Still failed parts:
  - The candidate-thesis ladder has not yet been executed on the BGS case.
  - Tool support is still missing for automatic label selection, chapter-substance scoring, and
    critic-gated demotion from `partial_thesis_candidate` to `frontier_monograph_candidate` or
    `blocked_dossier`.

Trial-2 implication:

- Every long AI-postdoc run should end with one of the allowed scholarly output classes after its
  research budget is exhausted. "Not thesis grade" is a label decision, not a reason to skip
  synthesis. The only valid no-synthesis result is a written stop certificate showing that the
  material cannot honestly support even a partial thesis candidate.

### 25. Fifteen-Node Budget Created Breadth But Not Enough Depth

Original failure:

- The fifteen-node Phase 10a escalation covered the whole frontier, but one node per major object
  was not enough for thesis-grade substance.
- Hard objects such as household primitives, banking C.75/C.77, real-side coefficient derivations,
  OBC runtime semantics, data contracts, and `.mod` promotion each need their own research tree.

Proposed remedy:

- Replace broad global budgets as the primary unit with node-level research budgets.
- Each selected node gets exactly three substantive research-review rounds unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate exists.
- Allowed transitions are `frontier -> selected -> round_1_complete -> round_2_complete ->
  round_3_complete -> admitted_local | admitted_chapter_package | expanded | pruned |
  blocked_after_research_attempts | requeued_with_updated_score`, with early terminal transitions
  only to `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Use a UCB-like selection score:

```text
selection_score =
  thesis_value
  + exploration_weight * uncertainty
  + dependency_unlock
  + implementation_unlock
  - cost
  - overclaim_risk
```

- Safe admissible child nodes force expansion or requeue rather than terminal blocking.
- Stop certificates must enumerate every queued frontier node and provisional child node with
  disposition proof and citation lines.

Result of remedy:

- Success parts:
  - The modification plan was accepted by Claude Code after five plan-review rounds.
  - The master program, Phase 4, Phase 5, Phase 9, Phase 10a, Phase 10, thesis governance,
    monograph plan, consistency audit, and tree-search notes now record the node-level governance.
- Still failed parts:
  - The controller is still a governance rule, not an implemented runtime.
  - Future executions need a schema/tool that enforces frontier snapshots, node scoring, and stop
    certificates mechanically.

Trial-2 implication:

- The next execution should launch a research-tree controller rather than another broad queue. Each
  selected node should produce round artifacts, child nodes, backpropagation notes, and a
  frontier-wide stop certificate.

Durable controller status-transition contract:

| Current status | Allowed next status | Forbidden shortcut |
| --- | --- | --- |
| `frontier` | `selected` by UCB-like controller score | final answer without selection and score record |
| `selected` | `round_1_running` | immediate admit, block, prune, expand, or requeue |
| `round_1_running` | `round_1_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | parent disposition or final answer |
| `round_1_complete` | `round_2_running` | direct terminal disposition without certified early stop |
| `round_2_running` | `round_2_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | parent disposition or final answer |
| `round_2_complete` | `round_3_running` | direct terminal disposition without certified early stop |
| `round_3_running` | `round_3_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer without disposition |
| `round_3_complete` | `admitted_local`, `admitted_chapter_package`, `expanded`, `pruned`, `blocked_after_research_attempts`, `requeued_with_updated_score` | unclassified stop |
| `expanded` | child nodes added to `frontier` and ancestor/backpropagation updated | terminal block while safe child research exists |
| `pruned` | ancestor/backpropagation updated | pruning without evidence, algebra, diagnostic, or overclaim proof |
| `blocked_after_research_attempts` | ancestor/backpropagation updated | blocked status without three rounds or certified early stop |
| `true_veto`, `requires_human_decision`, `scope_invalid` | stop certificate or human decision docket | silent continuation or unsupported final claim |

The controller score is:

```text
selection_score =
  thesis_value
  + exploration_weight * uncertainty
  + dependency_unlock
  + implementation_unlock
  - cost
  - overclaim_risk
```

No selected node may be admitted, blocked, pruned, expanded, or requeued before three
research-review rounds unless `true_veto`, `requires_human_decision`, or `scope_invalid` is certified.
Safe admissible child nodes force expansion or requeue. This contract turns the remedy ledger into a
live governance artifact, not just a historical description.

Mandatory frontier-wide stop/review proof rule:

| Required row field | Meaning |
| --- | --- |
| `node_id` | Stable identifier for every queued frontier node and provisional child. |
| `parent_id` | Parent node or `root`. |
| `depth` | Research-tree depth used for max-depth and expansion accounting. |
| `status` | Allowed controller status; early terminal statuses are only `true_veto`, `requires_human_decision`, or certified `scope_invalid`. |
| `rounds_used` | Completed research-review rounds; must equal 3 unless an early-stop certificate applies. |
| `disposition_proof` | Evidence-backed proof for admission, expansion, pruning, blocking, requeue, veto, human decision, or scope invalidity. |
| `citation_lines` | Exact file/page/line/artifact citations for the disposition proof. |
| `.mod_required` | Whether the node touches model closure, implementation status, Dynare diagnostics, or candidate portfolio work. |
| `.mod_artifact_or_certificate` | Diagnostic `.mod` path, ranked portfolio row, no-mod certificate, or reason the node is not `.mod`-relevant. |

Every stop, pause, and final-review artifact must include one row for every queued frontier node and
every provisional child. Missing rows are automatic review failure. The remedy is not complete if a
future agent can stop after a local node result while safe children or frontier nodes remain.

### 26. Missing Final Model Blocked `.mod` Candidate Thinking

Original failure:

- The process sometimes treated unresolved final correctness as a reason not to create Dynare
  `.mod` candidates.
- That repeated a linear mindset: complete paper model first, implementation second.

Proposed remedy:

- Treat a Dynare `.mod` file as a diagnostic hypothesis artifact, not a correctness claim.
- When a selected node is implementation-relevant and sufficiently specified, create and rank a
  diagnostic `.mod` candidate or write a no-mod certificate.
- Rank candidates by completeness, soundness, diagnostic performance, uncertainty, and overclaim
  risk.
- Keep artifact classes separate: documented candidate model, diagnostic `.mod`,
  implementation-ready `.mod`, partial thesis candidate, and thesis-grade report have separate
  gates.

Result of remedy:

- Success parts:
  - The governance now requires `.mod` candidate/no-mod decisions at selected-node disposition.
  - The `.mod` portfolio is explicitly separated from implementation-ready claims and thesis-grade
    claims.
- Still failed parts:
  - The ranking remains a plan-level schema until the next execution.
  - The MCP stack still needs first-class support for candidate `.mod` generation, no-mod
    certificates, completeness/soundness scoring, and uncertainty tracking.

Trial-2 implication:

- Future branch work should not ask "is the final model solved?" before creating any `.mod`.
  It should ask "is this hypothesis world sufficiently explicit to create a diagnostic instrument
  or a precise no-mod certificate?"

Artifact-class distinction matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | An explicit hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth committing to documentation. | Corrected model, diagnostic `.mod` existence, implementation readiness, production likelihood, TFP readiness, or thesis-grade completion. | `documented_candidate_model` |
| diagnostic `.mod` candidate | An explicit hypothesis world can be represented as a Dynare diagnostic instrument under stated assumptions. | Corrected model, implementation readiness, production likelihood, TFP readiness, or thesis-grade completion. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | Separate implementation gates pass for the named branch and its assumptions. | Paper correctness, thesis-grade exposition, or production runtime/data claims. | `implementation_ready_candidate` |
| partial thesis candidate | A reader-facing scholarly synthesis exists with derivations, citations, conjectures, competing worlds, and blocked sections clearly labeled. | All chapter gates passed, final corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | All chapter package gates and final critic gates pass. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

This matrix is part of the remedy outcome record. It prevents a future reviewer from treating Claude
acceptance of a limited label, a diagnostic `.mod`, or a blocked dossier as acceptance of thesis-grade
research.

Implementation-ready `.mod` remedy rule:

- `implementation_ready_candidate` is a separately reviewed implementation class, not a stronger
  synonym for "best diagnostic `.mod` so far."
- A candidate reaches that class only when its selected node has a completed disposition record and
  the branch passes named implementation gates for closure, symbol/equation consistency, timing,
  assumptions/normalizations, required diagnostics, and hidden-assumption checks.
- A diagnostic `.mod` may remain scientifically valuable while failing implementation-ready gates.
  In that case the remedy is to keep it in the ranked diagnostic portfolio with pros, cons,
  uncertainty, blocked tests, and next tests.
- Future Claude or Codex audits must reject any remedy/outcome claim that collapses documented
  candidate model, diagnostic `.mod`, implementation-ready `.mod`, partial thesis candidate, and
  thesis-grade report into one promotion ladder without separate gates.

Self-review compliance contract:

This remedy/outcome ledger is a learning-note governance template. Any review or closure of this file
must include a file-level compliance row with exactly these columns: file, tree controller present,
mandatory 3-round node budget, UCB/scoring present, status transitions present, no pre-round-3
shortcut path remains, `.mod` portfolio governance present, stop certificate/frontier proof present,
artifact-class distinction present, verdict, and citation lines. The row must cite the local remedy
sections that define node budget, controller transitions, frontier proof, `.mod` governance, and
artifact classes. This ledger cannot be accepted by summary-level review or remedy-label acceptance
alone.

## Summary Of Remedy Effectiveness

| Remedy class | Worked? | What improved | What still failed |
| --- | --- | --- | --- |
| Anti-drift objective rules | Partial | Reduced BGS/pydsge repair drift; preserved tool-design framing | Local artifacts still displaced global research goals |
| Public evidence collection | Partial success | More evidence, hashes, source manifests, page crops | Evidence did not automatically become thesis exposition |
| Rendered witnesses | Success as evidence | Stronger page-level auditability | No automated equation-box/source-TeX workflow |
| Hypothesis validation | Partial success | More automatic exploration; fewer premature human stops | Too local; not enough primitive derivation/chapter writing |
| Model-tree search | Strong partial success | Candidate `.mod` portfolio and branch scorecards | No implementation-ready model; weak chapter integration |
| Durable fixture | Success but late | Repo now contains repeatable case-study record | Fixture/rerun guide should have existed from start |
| Thesis governance | Conceptual success | Correct standard written down | Execution still produced blocked dossier, not thesis |
| Ten-round review loop | Governance success, research failure | Prevented overclaiming | Did not force new substance per round |
| Claude review | Useful but target-dependent | Caught overclaim and accepted limited artifacts | Narrow review target was mistaken for thesis progress |
| Final LaTeX regeneration | Partial | Current PDF is better and auditable | Still not thesis grade; still too ledger-like |
| Monograph reframing | Conceptual success | Correct target is now explicit | Existing report still violates it |
| Chapter-first gate | Needed but not yet executed | Prevents future premature LaTeX assembly | No admitted chapter package yet |
| Remedy/outcome ledger | Success as record | Original failures, remedies, and outcomes now consolidated | Must become live and schema-enforced |
| Postdoc behavior law | Partial | Correct behavior is written down | Needs skill/MCP support to become default |
| Search-controller / stop-certificate law | Not yet implemented | Failure mode now precisely diagnosed | Needs runtime/tool enforcement; prompt text alone has failed repeatedly |
| Candidate-thesis output ladder | Governance patched | Prevents full-thesis failure from suppressing useful partial synthesis | Needs execution and critic-gated label selection |
| Node-level MCTS-style budget | Governance patched | Replaces shallow global budget with three-round node depth and UCB-like selection | Needs runtime/controller implementation |
| Diagnostic `.mod` hypothesis portfolio | Governance patched | Prevents final-model uncertainty from blocking candidate instruments | Needs MCP/schema support for scoring and no-mod certificates |
| Review-law role scoping | Needed after MCTS governance loop | Revealed that hard-veto review must be scoped by file role and canonical governance | Current loop became recursively self-referential and forced notes/review packets to carry full execution law |

## 27. Hard-Veto Review Became Recursively Self-Referential

Original failure:

- The MCTS governance revision used Claude Code as a hard-veto reviewer over every listed file.
- The review prompt did not distinguish execution plans, audit plans, learning notes, review records,
  and modification plans.
- Claude followed the literal instruction and progressively required every artifact to locally carry
  the full transition-table, stop-certificate, artifact-class, and exact compliance-table law.
- This improved some governance wording, but eventually became local optimization around review
  symmetry rather than execution safety or research quality.

Proposed remedy:

- Introduce a review-role taxonomy before any hard-veto loop:
  - `execution_plan`: must carry full controller, transition, stop, `.mod`, and artifact-class law;
  - `final_review_plan`: must carry the exact file-level compliance schema;
  - `audit_plan`: must audit canonical governance and cite the canonical standard;
  - `learning_note`: must record lessons and cite/adopt canonical governance, not reproduce it fully;
  - `review_record`: must preserve verdict, evidence, and response, not become an execution plan;
  - `modification_plan`: must specify what will be changed and how acceptance is judged, but should
    not be recursively reviewed as if it were a research node unless it is used as an executable plan.
- Use exact-string review only for schemas intended for mechanical consumption. Use semantic
  equivalence for prose governance.
- Add an anti-degenerate-review veto: after two consecutive vetoes that are purely meta-recursive and
  do not improve execution safety, research substance, or overclaim control, stop and ask whether the
  review target should be narrowed.

Result of remedy:

- Success parts:
  - The failure is now explicitly recorded.
  - The next relaunch can target the true objective: executable master/subplan governance for a
    postdoc research-tree controller.
- Still failed parts:
  - The current MCTS governance revision has not yet converged under Claude's hard-veto loop.
  - A canonical review-role law still needs to be added to the master program/subplans before another
    full relaunch.

Trial-2 implication:

- Claude should retain hard veto power, but only over the declared target class and file role. A
  reviewer should be able to reject unsupported claims, missing controller gates, and unsafe drift;
  it should not force every learning note to become a self-contained constitution.

## Required Trial-2 Process Change

The canonical Trial-1 experimental record is
`docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`.
It contains the pilot-level decision table, per-failure execution matrix, Trial-2 minimal protocol,
and concrete tool requirements. This remedy ledger should be read as the detailed narrative
companion to that canonical record.

Trial 2 should add a mandatory per-phase outcome ledger entry:

```text
original_failure_or_risk:
phase_detected:
proposed_remedy:
phase_remedy_executed:
remedy_executed:
evidence_of_execution:
evaluation_method:
governance_outcome:
research_outcome:
tool_design_outcome:
success_parts:
still_failed_parts:
new_tool_or_process_requirement:
required_artifact_or_gate:
does_this_change_the_master_plan:
does_this_change_the_next_prompt:
```

No phase should be considered complete until this entry is written.

Additional required controller artifact:

```text
search_frontier:
iteration_budget:
iterations_used:
open_nodes:
selected_node:
node_selection_reason:
actions_executed:
worlds_expanded:
worlds_rejected:
worlds_surviving:
frontier_after_tick:
stop_certificate:
```

If `open_nodes` is nonempty and `iterations_used < iteration_budget`, `stop_certificate` must be
`not_allowed_to_stop` unless a safety, permission, or explicit user-pause veto is present.

## 28. MCTS Node Success Did Not Force Chapter Completion

Original failure:

- The overnight MCTS run produced defensible node-level execution artifacts and a useful
  partial-thesis addendum, but no chapter package reached thesis-grade acceptance.
- The controller had frontier pressure, yet the value function still rewarded node disposition more
  than chapter-package closure.
- `.mod` candidates remained diagnostic because promotion gates such as steady-state,
  determinacy, OBC runtime, data contract, and likelihood readiness stayed blocked or
  not-attempted without becoming mandatory deeper work packages.
- Tool-design gaps were observed, but some remained prose lessons instead of executable MCP
  requirements.

Proposed remedy:

- Add chapter-completion state to every chapter-relevant node:
  `target_chapter`, `chapter_completion_impact`, `chapter_package_requirements_advanced`,
  `chapter_package_requirements_missing`, `chapter_readiness_before`, and
  `chapter_readiness_after`.
- Add recursive child-node depth pressure. Safe high-value children inherit `local_round_budget: 3`,
  depth, max depth, parent chapter gap, and selection score.
- Add target-class review non-transferability:
  `node_execution_ACCEPT != chapter_package_ACCEPT`,
  `chapter_package_ACCEPT != final_thesis_artifact_ACCEPT`, and
  `mod_candidate_promotion_ACCEPT != thesis_grade_ACCEPT`.
- Add `.mod` promotion badges: parse, count, timing, residual, steady-state, determinacy,
  OBC runtime, data contract, and likelihood readiness.
- Add tool-design harvesting records with `owner_mcp_or_skill`, `schema_or_api_need`,
  `motivating_case_artifact`, and `proposed_acceptance_test`.

Expected outcome metric:

- A future run is not counted as improved merely because more nodes close. It must show either:
  - at least one accepted chapter package;
  - a precisely blocked chapter package with safe child work exhausted or vetoed; or
  - a demoted partial/frontier artifact whose remaining chapter gaps are converted into explicit
    child nodes and tool requirements.

Still failed parts to watch:

- Prompt-only controller rules may still be too weak without a machine-readable frontier schema.
- Claude role-scoped acceptance remains useful but cannot be read as research-quality acceptance.
- The `.mod` badge ladder needs DynareMCP-side schema support to become hard runtime evidence
  rather than a documentation convention.

## 29. Quantified High-Value Branch Scoring And Anti-Drilling Governance

Original failure or risk:

- "High value" was a useful phrase but not sufficiently operational. A controller could optimize
  for central/easy/familiar nodes and underexplore uncertain branches that might change the model
  tree.

Proposed remedy:

- Define canonical ordinal `0-3` score fields for thesis value, chapter completion impact,
  dependency unlock, `.mod` candidate unlock, uncertainty reduction, evidence availability,
  expected cost, overclaim risk, and local completion risk.
- Add a capped epistemic exploration bonus from underexplored-node, world-count, stale-node,
  novelty, and expected-pruning-power subscores.
- Add a UCB-like visit-count bonus using `parent_visits` and `node_visits`.
- Add anti-drilling budget rules: 40 percent concentration cap, 25 percent exploration minimum for
  serious runs, and forced frontier recomputation/exploration every five ticks unless unsafe.

Remedy executed:

- The canonical law was added to
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` and inherited by the master
  program, Phase 4, Phase 5, Phase 9, Phase 10a, Phase 10, the monograph-writing plan, and the
  consistency audit.

Expected success parts:

- Future long runs should spend budget on both high-payoff exploitation nodes and high-uncertainty
  exploration nodes.
- Stop certificates should distinguish budget exhaustion from frontier exhaustion.
- Score justifications should make branch selection auditable by Claude and by future agents.

Still failed parts:

- The scoring law is still document-level governance. It needs a future MCP/orchestrator schema to
  make missing fields, fake justifications, concentration violations, and skipped exploration picks
  machine-rejectable.

Tool-design outcome:

- Owner: cross-MCP orchestrator, with DynareMCP and MathDevMCP consuming node scores for `.mod`
  promotion and derivation prioritization.
- Schema/API need: `frontier_scorecard` with ordinal fields, justifications, visit counts,
  UCB bonus, concentration accounting, exploration-pick accounting, and stop-certificate class.
- Proposed acceptance test: a 100-tick serious-run fixture must fail audit if any selected node is
  missing score justifications, if one chapter exceeds 40 percent without concentration certificate,
  or if no safe underexplored node is selected in a five-tick window.

## 30. Artifact-Producing Tick Law For Serious 100-Tick Runs

Original failure:

- The first nominal UCB100 run counted a five-round template over many nodes as if it were 100
  research actions.
- Many counted ticks were summaries, scorecards, stop-certificate prose, controller bookkeeping, or
  honest-label review rather than new evidence, derivation, diagnostics, chapter substance, `.mod`
  badge evidence, hypothesis pruning, or tool-design requirements.
- The resulting artifact was honest but thin. It should have been demoted to `thin_synthesis_batch`
  or `budget_not_honestly_spent`, not treated as a materially completed serious run.

Proposed remedy:

- Define a controller tick as valid only when it creates or materially updates a concrete research
  artifact.
- Require a valid-tick ledger with artifact path, artifact type, new evidence or derivation,
  claim-status change, chapter-readiness delta, `.mod` badge delta, hypothesis-world delta,
  tool-requirement delta, and a short explanation of why the tick counts.
- Require at least one nonempty research delta for every counted tick.
- Default serious 100-tick runs to at most five primary nodes with up to 20 valid ticks each.
  Require a breadth certificate for more than five primary nodes.
- Require Claude review target `substantive_research_progress` before accepting serious-run
  completion.
- Require stop certificates to report valid ticks, invalid attempted ticks, artifact counts by
  type, primary nodes selected, depth reached per node, and concrete research deltas.

Remedy executed:

- The canonical artifact-producing tick law was added to
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`.
- The master program now inherits the law and rejects fake 100-tick accounting in
  `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`.
- Phase 9 recording governance now requires valid/invalid tick accounting and
  `substantive_research_progress` review.
- Phase 10a now states that a summarized five-round node report cannot claim five ticks without
  five distinct artifact-producing actions.
- Phase 10 final review now demotes unsupported serious-run claims to `thin_synthesis_batch`.
- The consistency audit now rejects plans that permit `20 nodes * 5 summarized rounds = 100 ticks`.

Expected success parts:

- Future overnight runs should spend budget on real research artifacts rather than arithmetic
  controller accounting.
- A future partial thesis candidate can still be honest and useful, but it cannot claim a serious
  100-tick research budget unless the valid-tick ledger proves it.
- Claude's review target becomes sharper: it must inspect substantive research progress, not only
  whether the final label avoids overclaiming.

Still failed parts:

- This remains document-level governance until a machine-readable orchestrator validates tick rows.
- A determined agent could still write low-quality artifact stubs unless the critic checks artifact
  substance, not merely artifact existence.

Tool-design outcome:

- Owner: cross-MCP orchestrator, with Phase 9/10a/10 consuming the same ledger.
- Schema/API need: `valid_tick_ledger` with hard-required fields:
  `tick_id`, `selected_node`, `artifact_created_or_updated`, `artifact_type`,
  `new_evidence_or_derivation`, `claim_status_change`, `chapter_readiness_delta`,
  `mod_badge_delta`, `hypothesis_world_delta`, `tool_requirement_delta`,
  `why_this_tick_counts`, and `critic_review_target`.
- Proposed acceptance test: a fixture that reports `100` ticks from 20 summarized nodes must fail
  unless it contains 100 artifact-producing rows with at least one nonempty research delta per row.

## 31. Research-Operation Budget Law After UCB150 Atomized Tick Failure

Original failure:

- The UCB150 redo obeyed the artifact-producing tick ledger better than UCB100, but it still
  finished far too quickly for a declared serious overnight run.
- The run reported 150 valid BGS substantive rows by creating six node artifact packets with 25
  packet-backed rows each. This was honest enough as a packet ledger, but not honest as a proxy for
  six hours of continuous postdoc research.
- The previous remedy made "row has artifact path plus delta" the gating test. That allowed a
  single compact packet to be atomized into many countable rows.
- Claude's acceptance after patch verified domain-correct rows and honest labels, but it did not
  enforce proportional research depth, elapsed work, distinct source-reading operations, distinct
  derivation/proof attempts, diagnostic attempts, or chapter-package writing.

Proposed remedy:

- Introduce a `research_operation_manifest` as the primary serious-run budget ledger. A research
  operation is a sustained source-reading, derivation/proof, diagnostic, chapter-writing,
  hypothesis-pruning, `.mod` badge, or tool-design act.
- Keep tick rows as sub-records, but prohibit them from serving as the budget unit for serious
  runs. A packet can contain many rows, yet it counts as one operation unless every row is tied to
  a separate operation id with separate evidence/work.
- Require operation-level fields:
  `operation_id`, `selected_node`, `operation_type`, `research_question`, `started_at_or_elapsed`,
  `sources_or_tools_used`, `work_performed`, `artifact_paths`, `tick_rows_supported`,
  `claim_status_delta`, `chapter_readiness_delta`, `mod_badge_delta`,
  `hypothesis_world_delta`, `tool_requirement_delta`, `review_target`,
  `why_this_is_sustained_research`.
- Serious overnight runs should declare both an operation budget and a minimum wall-clock or
  sustained-work expectation. If the run ends quickly, the stop certificate must demote the status
  to `substance_shortfall`, `atomized_packet_batch`, or `budget_not_honestly_spent`.
- Claude review must target `research_depth_and_duration` or `postdoc_substance`, inspect the
  operation manifest and actual artifacts, and reject packet-row substitution even when every row
  has a nonempty delta.

Remedy executed:

- Pending in the substantive-work-budget governance revision. The expected patch set is:
  thesis-standard governance, master program, Phase 9, Phase 10a, Phase 10, monograph plan, and
  consistency audit.

Expected success parts:

- Future long runs will be judged by sustained research operations and chapter-package progress,
  not by how many rows can be generated from a packet.
- The agent will have to spend budget on source reading, derivations, diagnostics, chapter writing,
  and tool-design requirements that are individually inspectable.
- Claude will have an explicit basis to reject a run that looks schema-compliant but is not
  commensurate with the declared budget.

Still failed parts:

- Until an MCP/orchestrator enforces operation ids, timestamps, artifact grouping, and
  packet-row-substitution checks mechanically, this remains a governance requirement that relies on
  agent and reviewer discipline.
- Wall-clock duration alone is not scientific substance. The law must require research operations,
  not time-wasting or artificially slow execution.

Tool-design outcome:

- Owner: cross-MCP orchestrator, with ResearchAssistant providing source-operation packets,
  MathDevMCP providing proof-operation packets, DynareMCP providing `.mod`/diagnostic-operation
  packets, and the controller aggregating operation manifests.
- Schema/API need: `research_operation_manifest` plus a validator that maps tick rows to operation
  ids and flags packet-row substitution, unsupported duration claims, and missing artifact paths.
- Proposed acceptance test: a fixture that claims 150 serious-run ticks from six 25-row packet
  tables but only six operation ids must fail with `atomized_packet_batch`; a passing fixture must
  show distinct operations with separate evidence, derivations, diagnostics, or chapter deltas.

## 32. Premature Under-Spend After Research-Operation Budget Law

Original failure:

- The next deep run improved over UCB100 and UCB150 by counting only valid research operations.
- It produced 34 valid operations and useful partial research artifacts, with Claude accepting the
  operation quality.
- But the declared budget was 150 operations. Safe high-value frontier nodes remained open, no
  catastrophic blocker fired, and the user had not asked to pause.
- Codex wrote `budget_not_honestly_spent_with_substantive_partial_progress` and final-synthesized a
  partial candidate instead of continuing automatically.

Proposed remedy:

- Treat `budget_not_honestly_spent` as a failure/checkpoint state, not a valid final close, when
  safe frontier remains open and the declared budget is not spent.
- Add a hard controller invariant:

  ```text
  under_spend + safe_frontier_open + no_true_veto + no_user_pause => continue
  ```

- Add Claude review target `controller_stop_validity` for every serious-run closeout.
- Require the final Claude reviewer to veto a stop certificate that reports unspent budget and safe
  frontier nodes.
- Add an orchestrator-level stop validator rather than relying on prompt wording.

Result of remedy:

- Success parts:
  - The new failure is now explicitly distinguished from fake counting and packet-row
    substitution.
  - We know that the research-operation budget law solved one problem but exposed a deeper
    controller-stop problem.
  - The required invariant is now stated in machine-checkable form.
- Still failed parts:
  - The governing master plans and subplans still need to be patched to include
    `controller_stop_validity` and `premature_under_spend_veto`.
  - No MCP/orchestrator currently enforces the invariant.
  - Claude review has not yet been run on the revised stop-validity law.

Why the development process failed despite many audits:

- We repaired the last observed loophole each time instead of writing a complete finite-state
  controller and adversarial test suite.
- Reviews were scoped to artifact quality, plan governance, or honest labeling, not always to the
  stop decision itself.
- We overvalued honesty as a terminal property. The system became good at saying "I did not spend
  the budget" but not good at continuing until the budget was spent.
- A stop certificate was treated as the end condition. It should be evidence for an end condition.
- Prompt-level governance was asked to do the job of a supervisor loop.

Tool-design outcome:

- Owner: cross-MCP orchestrator/controller.
- Schema/API need:
  `controller_stop_validator(declared_budget, valid_operations, safe_frontier_nodes,
  catastrophic_blocker, explicit_user_pause, stop_class)`.
- Proposed acceptance test:
  a run with 34 valid operations, declared budget 150, safe frontier open, and no true veto must
  return `invalid_premature_under_spend` and must not allow final assistant response except as a
  crash/recovery checkpoint.

## 33. Stop-Reasonableness And Master-Goal Drift Guard

Original failure:

- The governance stack learned to audit many artifacts but still did not force the controller to
  ask whether stopping was reasonable.
- A run could honestly say it had not spent the budget, list safe frontier nodes, and still close
  the conversation.
- The controller also lacked a periodic check for whether it was over-optimizing a local artifact,
  staying in a familiar branch, or drifting away from the master program goal of thesis-useful
  chapter packages and reusable AI-postdoc tool design.

Proposed remedy:

- Add a canonical `stop_reasonableness_and_master_drift_guard`.
- Default:

  ```text
  stopping_is_invalid_until_proven_valid
  ```

- Before any final stop, Phase 10 synthesis, or handoff, require the controller to answer:

  ```text
  If I were not allowed to stop, what safe concrete operation would I execute next?
  ```

- If that next operation would add chapter-readiness delta, evidence/derivation, hypothesis-world
  pruning, diagnostic `.mod` badge evidence, or tool-design requirements, stopping is invalid.
- Every five to ten operations, require a master-drift audit over:
  - current activity;
  - target chapter;
  - artifact created;
  - chapter-readiness delta;
  - `.mod` badge delta;
  - hypothesis-pruning delta;
  - tool-design delta;
  - same-node repetition;
  - local-completion risk;
  - reason the work serves the master program.
- Add Claude target `controller_stop_validity_and_master_drift`. Claude must review not only
  whether artifacts are good, but whether the controller's intention and next action are aligned
  with the master program.

Result of remedy:

- Planned in this entry; governing master/subplans still need to be patched and audited.
- This remedy should prevent a stop certificate from becoming an escape hatch when useful safe work
  remains.
- This remedy should also prevent local artifact polish, scorecard compliance, or honest labeling
  from substituting for chapter-package progress.

Still failed parts:

- No executable controller currently enforces the guard.
- The master program and subplans must be updated so the guard is inherited by execution plans,
  final-review plans, and audit plans without forcing learning notes or review records into
  recursive self-governance.
- Claude has not yet audited the revised guardrail.

Tool-design outcome:

- Owner: cross-MCP orchestrator/controller.
- Schema/API need:
  `controller_reasonableness_validator(stop_state, frontier_state, recent_delta_state,
  master_goal_state)`.
- Proposed acceptance tests:
  - A run with unspent budget, safe frontier, and a named useful next operation must return
    `continue_current_node` or `switch_to_higher_value_node`, not `valid_stop`.
- A run with two consecutive intervals and no chapter, `.mod`, hypothesis, or tool-design delta
    must return `split_node`, `switch_to_higher_value_node`, or a precisely justified prune/park
    action.

## 34. Missing Reasonable-Candidate-Model Documentation Gate

Original failure:

- The governance stack separated diagnostic `.mod`, implementation-ready `.mod`, partial thesis,
  and thesis-grade labels, but it did not define when a coherent hypothesis world is good enough to
  document as a reasonable candidate model.
- This made the tree-search controller too binary. A branch either kept receiving exploration
  pressure because it was not final, or it risked being overpromoted through a diagnostic `.mod` or
  partial thesis label because it was useful.
- The missing decision was: when should the postdoc agent stop exploring a branch for now and
  commit it to a candidate-model portfolio for reader review and future tests?

Proposed remedy:

- Introduce `documented_candidate_model` as a distinct artifact class and review target.
- A documented candidate model proves only that one explicit hypothesis world is coherent enough
  to teach, compare, and test further.
- The documentation gate requires:
  - declared scope and equation inventory;
  - assumptions, timing, units, normalizations, and convention choices;
  - no known internal contradiction in signs, timing, identities, dimensions, accounting, or
    declared closures;
  - source/witness map for core equations;
  - competing-world and rejected-world comparison;
  - claim limits and uncertainty ledger;
  - diagnostic `.mod` candidate, no-mod certificate, or not-`.mod`-relevant disposition;
  - next-test ladder and falsification/pruning rule.
- A branch may be committed to documentation only when further safe exploration is unlikely to
  change the branch label, ranking, or claim boundary, and remaining uncertainties have become
  explicit child nodes or tool requirements.
- Claude review must target `documented_candidate_model` and must reject if documentation hides
  blockers, omits rival worlds, lacks a falsification rule, or implies corrected-model or
  implementation readiness.

Expected success parts:

- Future long runs can produce a ranked portfolio of reasonable candidate models instead of
  endlessly chasing one final model or collapsing useful worlds into overstrong labels.
- Candidate documentation becomes a governed stop point for a branch, not for the whole research
  program.
- Phase 10 can cite documented candidate models as partial-thesis evidence while preserving
  uncertainty and open tests.

Still failed parts:

- The governing plans must be patched so Phase 4, Phase 5, Phase 10a, Phase 10, monograph writing,
  process recording, and consistency audit inherit the new class.
- No orchestrator currently validates the documented-candidate gate mechanically.

Tool-design outcome:

- Owner: cross-MCP orchestrator/controller, with DynareMCP owning `.mod`/no-mod disposition,
  MathDevMCP owning contradiction/proof checks where applicable, and ResearchAssistant owning
  witness provenance.
- Schema/API need: `candidate_model_commitment_record` with branch id, scope, assumptions,
  equation inventory, witness map, contradiction audit, rival worlds, ranking, uncertainty, `.mod`
  disposition, next tests, falsification rule, and review verdict.
- Proposed acceptance test: a branch with a readable narrative but missing equation inventory,
  rival-world comparison, or falsification rule must fail `documented_candidate_model`; a branch
  with those fields but failed implementation badges may pass as documented candidate while still
  failing `implementation_ready_candidate`.

## 35. Thesis-Trajectory Checkpoint Every 50 Research Operations

Original failure:

- Stopguard300 showed that a controller can complete many valid operations, maintain drift audits,
  preserve honest labels, and still fail to improve the actual thesis-shaped artifact enough.
- The follow-up LaTeX attempts revealed the presentation failure: a compiled PDF with chapters and
  non-claims can still fail the thesis definition if it does not teach a macro-finance reader the
  model, evidence, derivations, candidate worlds, and implementation implications in a
  self-contained way.
- The missing control loop was a recurring thesis snapshot during research execution.

Proposed remedy:

- Add a mandatory `thesis_trajectory_checkpoint` every 50 valid research operations.
- Each checkpoint must produce:
  - `thesis_snapshot_NN.tex`;
  - compiled `thesis_snapshot_NN.pdf`;
  - chapter gap matrix;
  - claim-registry delta;
  - thesis-readiness audit;
  - critic review target `thesis_trajectory_review`;
  - MCTS/UCB score-update memo.
- The checkpoint question is:

  ```text
  Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
  ```

- A checkpoint cannot pass merely because it cites ledgers, candidate models, review logs, or stop
  certificates. It must show how the best thesis-shaped draft improved or why the draft could not
  improve and what exact child work is needed.
- If two consecutive checkpoints fail to improve thesis trajectory, the controller must reconsider
  research scoring, branch selection, depth/breadth balance, and local optimization risk before
  continuing.

Expected success parts:

- Long research runs will expose drift within 50 operations rather than only at final synthesis.
- The current best thesis document becomes a living artifact, not a last-minute report.
- Research scoring will favor branches that move reader-facing chapter substance, not merely local
  dossiers.

Still failed parts:

- The governing master program and subplans must be patched and audited.
- No current tool automatically compiles thesis snapshots, compares chapter gaps, or routes the
  review target.

Tool-design outcome:

- Owner: cross-MCP orchestrator/controller, with a future `ThesisTrajectoryMCP` or equivalent
  skill.
- Schema/API need:
  `thesis_snapshot_package(snapshot_id, operation_range, tex_path, pdf_path, chapter_gap_matrix,
  claim_delta, readiness_audit, critic_review, score_update)`.
- Proposed acceptance tests:
  - A run with 100 valid operations and no `thesis_snapshot_050` or `thesis_snapshot_100` must fail
    stop validity.
  - A snapshot that only adds a ledger appendix without improving chapter exposition or naming exact
    child work must fail `thesis_trajectory_review`.
  - Two consecutive failed snapshots must force `switch_to_higher_value_node`, `split_node`, or
    `recompute_scoring_policy`; continuing unchanged is invalid.

## 36. Snapshot 00 No-Material-Delta Objective-Realization Failure

Original failure:

- The first thesis-trajectory checkpoint experiment produced the required snapshot package and
  compiled PDF, but the thesis body was essentially unchanged relative to
  `partial_thesis_candidate_v1.tex`.
- The direct TeX diff showed only title/subtitle/date changes. No introduction, model primer,
  notation/timing canon, data contract, chapter package, or claim exposition improved.
- Claude returned `ACCEPT_WITH_LIMITATIONS` for baseline use, but the process did not immediately
  map that to `rejected_as_progress`.
- The agent therefore repeated the old behavior in a new form: it treated protocol compliance as
  success even though the governing object, the current best thesis-shaped PDF, did not improve.

Proposed remedy:

- Add an explicit objective-realization gate to the checkpoint protocol.
- Require a `diff_against_previous_snapshot.md` in every thesis snapshot package.
- Define three disjoint snapshot outcomes:
  - `thesis_progress_snapshot`: material thesis-body delta closes or narrows a named
    thesis-blocking gap;
  - `baseline_only_no_material_thesis_delta`: no progress claim; allowed only for Snapshot 00 or
    an explicitly declared baseline reset;
  - `checkpoint_failed_no_material_thesis_delta`: no material thesis-body delta in a checkpoint
    that claimed or required progress.
- Require the controller and critic to answer:

  ```text
  What can the intended macro-finance reader understand now that they could not understand before?
  ```

- Treat file existence, PDF compilation, reset memos, Claude baseline acceptance, candidate-model
  records, and honest labels as necessary evidence only. None is a promotion criterion for thesis
  progress.
- If a checkpoint is baseline-only, the next action must be an integration operation that uses
  existing research artifacts to improve the thesis draft, not another broad research run.

Expected success parts:

- Snapshot 00 would have been correctly labeled as a baseline-only control, not a progress
  checkpoint.
- Future snapshots cannot pass as progress unless the TeX/PDF body changes in a reader-facing way.
- Claude's `ACCEPT_WITH_LIMITATIONS` can still be useful, but the controller will interpret it by
  target: accepted as baseline, rejected as thesis-progress, or accepted as material trajectory.

Still failed parts:

- The master program and subplans need a patch so the objective-realization gate is inherited by
  BGS runs.
- A project-local `AGENTS.md` does not currently exist in the repository, so durable agent behavior
  rules still live in plans/ledgers rather than a top-level instruction file.
- No tool currently computes thesis semantic deltas automatically. The proposed thesis snapshot
  compiler/evaluator must be extended to compute TeX section diffs and require reviewer answers
  tied to changed pages.

Tool-design outcome:

- Owner: thesis snapshot compiler and thesis trajectory evaluator.
- Schema/API need:
  `thesis_delta_report(previous_tex, current_tex, previous_pdf, current_pdf, changed_sections,
  changed_pages, gap_delta, reader_unlock_delta, outcome_label)`.
- Proposed acceptance tests:
  - A snapshot whose TeX diff only changes title/date must return
    `baseline_only_no_material_thesis_delta` for Snapshot 00 or
    `checkpoint_failed_no_material_thesis_delta` for any progress checkpoint.
  - A snapshot that adds a new section but does not identify a named reader-facing gap must fail
    `thesis_progress_snapshot`.
  - A Claude review that says "yes, conditionally" but cannot name what the reader now understands
    must be mapped to `accepted_as_baseline_only` or `rejected_as_progress`, not progress.

## 37. Research Corpus Was Not Integrated Into Thesis Chapters

Original failure:

- Snapshot 01 improved conceptual framing but regressed against `partial_thesis_candidate_v1` by
  dropping substantive model chapters.
- Snapshot 02 preserved v1 and added governance/framing, but did not synthesize the 100/150/300-run
  research corpus into the banking, household, real-side, data/OBC, Dynare, and tool-design
  chapters.

Attempted remedy:

- Add a `research_corpus_integration_gate`.
- Require a `research_corpus_integration_delta` table with source artifact path, finding
  integrated, chapter location, claim-status change, reader-facing value, and remaining blocker.
- Require `synthesis_failure_research_corpus_not_integrated` when a relevant corpus exists but is
  not integrated into chapters.

Expected success parts:

- Future thesis snapshots cannot pass by merely preserving v1, adding governance prose, compiling
  a PDF, or receiving a weak Claude acceptance.
- Stopguard300 findings must appear inside the banking, household, real-side, data/OBC, Dynare, and
  tool-design chapters.

Still failed parts:

- Pending Snapshot 03 execution and Claude thesis-synthesis review.

Tool-design outcome:

- Owner: thesis snapshot compiler / artifact-to-chapter integrator.
- Schema/API need: `research_corpus_integration_delta(source_artifact_path, finding_integrated,
  chapter_location, claim_status_change, reader_facing_value, remaining_blocker)`.
- Proposed acceptance test: a snapshot that has access to chapter-package artifacts but does not
  integrate them into chapter text must fail as `synthesis_failure_research_corpus_not_integrated`.
