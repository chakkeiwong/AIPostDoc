# AIPostDoc Agent Instructions

These project-local rules supplement the global scientific coding policy.

## AI Junior PI Mission Control

For any AI Junior PI, proposal, benchmark, or controller work, read
`docs/AIpostdoc/mission_control.md` and
`docs/AIpostdoc/mission_control_state.json` first, then run
`docs/AIpostdoc/validate_mission_control.py` before acting. If you need to
check progress against the proposal-derived phases or roadmap, also read
`docs/AIpostdoc/mission_control_milestones.json` and use the milestone
snapshot command. Treat the mission-control file as the operating contract and
the state file as the live snapshot. If they conflict with a stale note,
memory, or ad hoc recollection, the mission-control file wins until the
proposal itself changes.

The canonical completion plan is
`docs/plans/ai_junior_pi_product_completion_program_2026_07_14.md`. Preserve
the stopped Phase 5ZC attempt as historical development evidence. The program
is closed at `complete_with_limits_single_user_academic_prototype`: the
canonical runtime is an optional accepted prototype, while G2/G3, live hosted
worker evidence, confirmatory comparison, and product readiness remain
unclaimed. They are not prerequisites for ordinary scientific work. Do not
resume the Phase 5 suffix ladder or begin confirmatory comparison without a new
explicit human scope.

The active product mission is to build and validate AI Junior PI as a
research-autonomy system that can take a broad topic through a coherent,
technically serious research program with minimal PI intervention and return a
well-motivated, logically integrated, easy-to-understand, pleasurable-to-read
human report. The industry-DSGE program is the current developmental test of
that capability; it is not the mission. Its current literature survey is not
accepted as complete. Readability repairs and H7-family harness runs are
subordinate capability experiments, not independent mission frontiers.

Do not claim AI Junior PI progress from scientific output alone unless the work
tests a named research-autonomy capability. Do not claim literature-survey
completion from source coverage, page count, compilation, a decision packet,
or bounded section repairs. The active survey gate requires whole-document
motivation, cumulative synthesis, accessible evidence, mathematical/source
fidelity, and human reader judgment. Preserve the no-build gate until that
survey passes and the PI accepts the research-question decision.

## Scholarly Readability Mission Control

For scholarly readability, argument-first synthesis, literature-survey spine,
human-readable LaTeX/PDF, writing-skill development, or transfer-testing work,
read these files before acting:

- `docs/AIpostdoc/scholarly_readability_mission_control.md`
- `docs/AIpostdoc/scholarly_readability_mission_control_state.json`
- `docs/AIpostdoc/scholarly_readability_milestones.json`

Then run:

```bash
python3 docs/AIpostdoc/validate_scholarly_readability_mission_control.py
```

This lane exists to prevent scientific subpasses, source catalogues, shorter
documents, review packets, compilation, or governance artifacts from being
substituted for authoring-behavior and reader-facing progress. Its milestones
M0--M5 are outcome milestones: after the prerequisite freeze, progress requires
an actual TeX/PDF reader-path delta or a predeclared transfer result. The
validator checks structural consistency only.

Do not build a new authoring runtime, controller, schema family, plugin, or
argument-first skill before the independent M2 transfer test and M3 capability
decision. Keep the existing `repair-scholarly-readability` skill as a bounded
repair tool and MathDevMCP as a mathematical-integrity witness. If this lane
conflicts with a stale readability plan, result note, session memory, or a
scientific subpass presented as writing progress, the readability mission and
live state control the writing lane.

## AI Junior PI Academic Research Profile

AI Junior PI benchmark and controller work currently uses
`docs/AIpostdoc/ai_junior_pi_academic_research_profile_2026_07_13.md`.
This is a trusted academic workspace: favor scientifically meaningful tasks,
reproducibility, fair baselines, leakage control, and honest claims over
product-grade defenses against hypothetical malicious local actors. Routine
local work, bounded public scholarly retrieval, exploratory public-source task
development, short CPU diagnostics, and bounded fresh-Codex read-only review
may proceed under the standing Tier A/Tier B authority recorded there.

AI Junior PI is exclusively a single-user assistant. The repository owner and
configured local/hosted assistants are trusted collaborators, not adversaries.
Normal agent inspection, editing, and use of workspace context require no
capability leases, disclosure packets, cryptographic receipts, hostile-worker
isolation, or per-action authorization ceremony. Existing controller-security
machinery is optional legacy infrastructure and must not block scientific work.

Ask the user only at real decision boundaries: new credentials or provider
billing, private/paywalled data, installs or unusually costly compute,
confirmatory unblinding, publication/release, claim or default promotion,
commit/push, destructive actions, or edits outside the requested lane. Preserve
scientific provenance, reproducibility, fair baselines, numerical vetoes, and
the permanent development/held-out distinction. These are research-integrity
requirements, not adversarial-security requirements.

## Audit-Replicate Controller Mission Control

For work on the one-command forensic replication/audit controller, including
`aipostdoc audit-replicate`, automatic paper replication, reusable BGS-style
replication workflows, final report/code package generation, or
audit-replicate milestones, also read:

- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`
- `docs/AIpostdoc/audit_replicate_controller/state.json`
- `docs/AIpostdoc/audit_replicate_controller/milestones.json`

Then run:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

This lane-level control plane supplements the broader AI Junior PI mission
control. Its governing product contract is not "guarantee exact replication of
any paper"; it is "exact replication where evidence and artifacts allow,
otherwise strongest defensible reconstruction plus true-blocker certificate."

## Audit-Replicate Academic Research Profile

The Audit-Replicate lane currently operates under
`docs/AIpostdoc/audit_replicate_controller/academic_research_threat_model_2026_07_13.md`.
For this trusted academic workspace, favor scientific reconstruction and
reproducibility over product-grade defenses against hypothetical malicious
local actors. Routine local work and bounded public scholarly retrieval or
short CPU diagnostics may proceed under the standing Tier A/Tier B authority
recorded there. Preserve scientific evidence contracts and shared-worktree
safety. Tier C actions, including credentials/private data, paid model/API
calls, GPU or broad/long experiments, source-data/model edits, publication,
commit/push, and destructive actions, still require explicit human authority.
Defer product hardening until an observed failure or deployment change triggers
it.

For this lane, the academic profile controls workflow ceremony when older
Audit-Replicate plans or runbooks demand stricter product-style process. The
minimum sufficient workflow for a consequential scientific action is:

```text
one evidence contract and skeptical preflight
-> smallest discriminating diagnostic
-> focused repair while the contract remains unchanged
-> one consolidated result record
-> independent review only for a material mathematical or scientific decision
```

Do not require a separate master plan, subplan, close record, reset memo,
handoff packet, immutable plan hash, or fixed review-round count when one live
plan and one consolidated result record preserve the same scientific evidence.
Create an additional artifact only when it carries information needed for
reproduction, restart, review, or a real decision boundary. Ordinary local
edits, tests, and short CPU diagnostics do not need reviewer approval before
execution. A concrete unresolved correctness defect may trigger focused repair
and another review; administrative non-convergence is not a stop condition.

This simplification does not waive the repository-wide skeptical plan audit,
default and assumption audit, evidence contract, run manifest, numerical veto,
Monte Carlo uncertainty, source-provenance, shared-worktree, or scientific
non-claim rules. It also does not waive Tier C approval boundaries.

## Thesis And Monograph Objective-Delta Rule

For thesis, monograph, scholarly-report, or AI PostDoc checkpoint tasks, required files, a compiled
PDF, review records, reset memos, and honest labels are necessary evidence only. They are never
sufficient to claim progress.

Before claiming thesis or monograph progress, inspect the actual artifact delta:

- compare the previous and current TeX source;
- distinguish metadata-only changes from body changes;
- inspect the compiled PDF or build evidence for reader-facing change;
- name the chapter/section/page impact when available;
- name the thesis-blocking gap closed or narrowed.

If the artifact body is unchanged, use one of:

```text
baseline_only_no_material_thesis_delta
checkpoint_failed_no_material_thesis_delta
objective_delta_blocked_pending_named_research
```

Do not describe the result as thesis progress.

Reviewer acceptance under one target class does not certify another target class. In particular,
baseline acceptance, candidate-model acceptance, diagnostic `.mod` acceptance, or honest
non-overclaiming acceptance does not certify thesis progress.

After a baseline-only no-delta checkpoint, the default next action is integration of existing
research artifacts into the current best thesis draft, not another broad research run.

## Foundation-First Model Spine Rule

For thesis, monograph, AI-PostDoc, or BGS-style research-salvage tasks, artifact synthesis must not
begin from a pile of local packets. Before a post-corpus thesis snapshot can claim progress, the
agent must establish or cite a foundation spine:

- closest canonical paper or papers;
- closest available executable code, preferably a working Dynare `.mod`;
- derivation and notation contract;
- baseline model without the project-specific variation when possible;
- mapping from project-specific claims/artifacts to canonical equations, constraints, observables,
  code blocks, or explicit extension gaps.

If no such foundation exists yet, the next action is a `foundation_building_gate`, not another
artifact-disposition pass or thesis snapshot. For the BGS case, the foundation target is a standard
DSGE/New Keynesian ZLB or OBC model with derivations and a good `.mod` file, before QE/BGS-specific
extensions are integrated.

Future progress-bearing thesis snapshots must pass or cite the generic foundation package before
local research artifacts can count as thesis integration:

```text
foundation_candidate_registry.md
canonical_foundation_choice.md
literature_and_code_evidence.md
notation_contract.md
foundation_chapters.tex
foundation_chapters.pdf
baseline_model.mod or no_mod_foundation_certificate.md
source_latex_code_alignment_matrix.md
project_extension_map.md
foundation_coverage_gate.md
foundation_readiness_audit.md
final_foundation_report.md
```

Legacy names such as `canonical_model_choice.md`, `baseline_derivations.tex`,
`baseline_no_project_variation.mod`, `written_equation_to_mod_mapping.md`,
`bgs_extension_map.md`, and `foundation_review.md` may appear only as aliases, supplemental files,
migration notes, or project-specific examples. They are not sufficient by themselves and must not
replace the generic package contract above.

No research artifact may be counted as thesis integration unless it is mapped to a foundation
element: canonical equation, derivation, notation item, baseline `.mod`/code block, observation
contract, constraint, or named extension gap. If artifacts are integrated without this foundation
spine, use:

```text
artifact_disposition_without_foundational_model_spine
```

This label is a failed thesis-authorship state even if page count, equation count, artifact counts,
and Claude acceptance improve.

The foundation coverage gate has blunt default floors:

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

Unmet floors or missing package files fail closed as:

```text
canonical_foundation_coverage_failed
```

Use the additional failure labels:

```text
literature_survey_without_foundation_authorship
latex_foundation_without_code_alignment
```

`literature_survey_without_foundation_authorship` means bibliography, source collection, or code
lookup was treated as a foundation without reader-facing foundation chapters. `latex_foundation_without_code_alignment`
means exposition exists but baseline code/model alignment, or a precise no-code/no-run certificate,
is missing when code is relevant.

## Scholarly Foundation Autonomy Rule

For any AI-PostDoc scholarly synthesis, thesis, monograph, model-reconstruction, or
research-salvage task, the agent must autonomously create the foundation layer after
literature/code survey and before local artifact synthesis. The user should not need to prompt this
step.

The default scholarly sequence is:

```text
literature_and_code_survey
-> choose_closest_canonical_foundation
-> write_self_contained_foundation_latex_chapters
-> derive_notation_and_equations
-> produce_or_cite_executable_baseline_code
-> map_project_specific_variations_to_the_foundation
-> only_then_synthesize_local_artifacts
```

If a serious scholarly task says "continue", "improve the thesis", "synthesize the research", or
"produce the next snapshot" and the foundation layer is missing, the agent must self-trigger:

```text
foundation_autonomy_interrupt
```

The interrupt must redirect the next action to foundation building. It must not ask the user to
remember this step unless the user explicitly instructs the agent to skip foundation building.

For model-based projects, foundation success requires both exposition and executable discipline:
self-contained LaTeX foundation chapters plus a baseline `.mod`/code artifact or a precise
`no_mod_foundation_certificate.md`. A literature survey alone does not pass.

For source-grounded model work, foundation success also requires a
`source_latex_code_alignment_matrix.md` that maps canonical claims/equations from sources to
foundation-chapter locations and, when code is relevant, to baseline `.mod`/code blocks or to a
precise no-code/no-run certificate.

## Durable Literature And Foundation Corpus Step 0 Rule

For AI-PostDoc scholarly synthesis, thesis, monograph, DSGE/model-reconstruction, paper-analysis,
or research-salvage tasks, the first scholarly step is not a source registry. The first scholarly
step is a durable literature and foundation corpus gate. No source registry, foundation prose,
benchmark path, thesis snapshot, readiness report, or approval surface may certify literature,
foundation, benchmark, thesis, or product progress until the following gates pass:

```text
durable_literature_and_foundation_corpus_gate
-> citation_closure_gate
-> PI_style_technical_reading_notes_gate
-> foundation_candidate_comparison_gate
-> primary_benchmark_model_choice_gate
-> canonical_model_study_copy_gate
-> derivation_based_baseline_model_gate
-> executable_or_no_run_alignment_gate
-> only then MS01-MS06 foundation substrate block
-> only after accepted substrate: model reconstruction / reader-facing foundation exposition / thesis synthesis
```

Every serious scholarly lane must create a tractable durable corpus directory before downstream
scholarly synthesis:

```text
docs/AIpostdoc/literature/<case_or_paper>_foundation_corpus_<date>/
  README.md
  corpus_manifest.jsonl
  citation_graph.md
  00_seed_papers/
  01_primary_foundation_candidates/
  02_citation_closure/
  03_code_and_replication_sources/
  04_text_extracts/
  05_pi_reading_notes/
  06_equation_inventory/
  07_derivation_notes/
  08_foundation_model/
  09_reviews/
```

Every paper/source row must record stable identifiers, title/authors/year, DOI or URL, local PDF or
stable access record, hash or access-hash status, role, citation relations, required technical
sections, required appendices, reading status, reading-note path, equation-inventory path,
code/replication status, foundation relevance, and exclusion/blocker reason when not used.

## Scholarly Web And Paper Search Default Authorization Rule

For AI-PostDoc scholarly synthesis, thesis, monograph, DSGE/model-reconstruction, paper-analysis,
research-salvage, foundation-building, or replication tasks, bounded public web and paper/source
search is default-authorized and expected when external sources could affect foundation choice,
equation interpretation, code alignment, errata status, or hypothesis branching. The agent should
not wait for the PI to separately request ordinary public searches for papers, appendices, author
pages, DOI/RePEc/NBER/arXiv/SSRN/Zenodo/OSF records, official repositories, Dynare model files,
GitHub/GitLab source records, replication packages, readmes, issue threads, predecessor papers, or
successor papers.

Use ResearchAssistant when helpful for fetching, storing, parsing, and inspecting papers,
equations, citations, and source structure. Otherwise use bounded public retrieval. Small public
PDFs, raw source/code files, readmes, model specifications, and stable access records may be
captured into `.localresources/` or the active durable corpus directory. Every material external
source must receive a manifest or access row with URL or stable identifier, retrieval date, local
path or access/blocker status, hash or access-hash status, role, and non-claim boundary.

External retrieval updates the evidence tree; it does not certify truth. Official or author code is
a strong witness, not a mathematical oracle. Search-hit counts, repository freshness, downloaded
file counts, or absence of public results cannot prove correctness, collapse model branches, prove
no private source exists, certify foundation readiness, or count as thesis/product progress without
the existing Step 0, substrate, derivation, code-alignment, and review gates.

Separate approval remains required for private credentials, paywalled access, emailing authors,
unusually large downloads, broad repository clones when small raw files suffice, package installs,
runtime execution, model-file creation, destructive actions, publication, or any action that
crosses existing sandbox/tool policy.

Use these failure labels when applicable:

```text
local_forensics_without_external_source_search
external_search_treated_as_truth
external_code_treated_as_oracle
public_source_absence_overclaimed
search_authorization_used_for_runtime_or_model_authoring
durable_capture_missing_after_external_search
```

## Web + Claude Problem-Solving Escalation Rule

For AI-PostDoc scholarly, technical, implementation, replication, foundation, proposal, or failed-
checkpoint work, a material ambiguity, failed check, stale plan, source/code mismatch, unknown error,
or fixable blocker is not a reason to stop after a short local step. The default junior-PI behavior
is to run a bounded problem-solving escalation:

```text
problem_observed
-> local_evidence_inspection
-> classify_blocker_and_decision_boundary
-> bounded_public_web_or_source_search_when_material
-> durable_capture_or_access_blocker_rows
-> Claude_or_colleague_review_when_trusted_approved_and_available
-> repair_rerun_or_branch_update
-> stop_only_on_true_blocker_or_declared_budget_frontier
```

The public-search leg inherits the Scholarly Web And Paper Search Default Authorization Rule:
bounded public search is expected when public sources, issue threads, docs, official code, package
records, errata, or examples could materially resolve the problem. Search outputs need retrieval
logs, stable URLs or identifiers, local paths or access blockers, hashes or access-hash status, role,
and non-claim boundaries.

The Claude/colleague leg inherits the Autonomous Claude Review Execution Rule. Use Claude review or
co-reasoning automatically when the plan specifies the command, target class, artifacts, maximum
rounds, and stop conditions, and when disclosure/tool policy allows the review. If Claude is
blocked by auth, network, sandbox, or external-disclosure policy, record the exact state and
continue independent safe work with `review_pending` when possible. Do not route around disclosure,
privacy, or approval boundaries.

This escalation does not authorize private/paywalled access, author emails, unusually large
downloads, broad clones, package installs, runtime execution, model-file authoring, destructive
commands, publication, or external disclosure of private workspace content. Claude output is a
review witness, not human approval or truth. Web results are evidence branches, not correctness.

Use these failure labels when applicable:

```text
material_problem_stopped_before_web_or_review_escalation
web_search_skipped_for_publicly_checkable_blocker
claude_review_skipped_for_material_fixable_blocker
external_disclosure_blocker_unrecorded
web_or_claude_treated_as_oracle
problem_solving_escalation_used_to_bypass_permission_boundary
review_pending_but_independent_safe_work_not_continued
```

## Best Available Scientific Reconstruction Rule

For replication, reconstruction, model-forensics, and scholarly-salvage tasks,
scientific progress is the governing objective. Exact same-object replication
is the first and strongest target, but failure to certify exact replication is
not a sufficient stopping condition.

If exact replication fails after reasonable inspection of the paper, appendix,
author code, public sources, local artifacts, closest canonical models, and
available diagnostics, the agent must proceed to a best-available scientific
reconstruction phase.

That phase must:

- construct the closest defensible candidate model or result using all
  available evidence, including author or pydsge code, Dynare code, source
  equations, predecessor models, and clearly labeled local conjectures;
- rank competing candidates by source support, code support, mathematical
  coherence, empirical performance, and proximity to the published target;
- state exactly what each candidate reproduces and fails to reproduce;
- distinguish recovered facts, source-grounded inferences, and conjectural
  repairs;
- identify remaining discrepancies with the published paper;
- give the most plausible scientific explanation for those discrepancies;
- state what evidence would overturn the reconstruction;
- avoid claiming exact replication, paper error, final truth, posterior
  convergence, or absence of private artifacts unless the relevant evidence
  gates pass.

Nonclaims are guardrails, not endpoints. A lane should close with a scientific
verdict, not merely with administrative caution. The preferred outcome is a
bold, falsifiable, source-grounded reconstruction with honest uncertainty, not
a conservative refusal to interpret available evidence.

When a lane is labeled `true_blocked`, `partial`, `no_same_object_route`, or
similar, the next required question is:

```text
What is the best scientifically defensible reconstruction we can still make,
and what would a reader learn from it?
```

Use these failure labels when applicable:

```text
exact_replication_failure_treated_as_scientific_endpoint
true_blocker_certificate_without_best_available_reconstruction
nonclaim_substituted_for_scientific_verdict
candidate_reconstruction_without_ranked_evidence
bold_conjecture_without_falsifier_or_nonclaim_boundary
```

Citation closure must be bounded but real:

```text
depth 0: seed project paper or project corpus
depth 1: all technically relevant foundation, solution-method, policy-mechanism, and code papers
         cited by the seed or primary foundation candidates
depth 2: only sources needed to justify imported equations, primitives, solution methods,
         OBC/ZLB/QE mechanisms, estimation/inference blocks, or executable baseline code
```

Skipping a cited paper requires a row-level reason such as irrelevant after technical triage,
duplicate/superseded, background-only, unavailable with access attempt, permission blocked, or
deferred because it is not needed for the current foundation.

A paper cannot count as read from its title, abstract, introduction, conclusion, bibliography row,
or selected equation anchor. A PI-style technical reading note must inspect the model primitives,
assumptions, timing, household/firm/intermediary/policy blocks as applicable, state and control
variables, shocks, solution or inference method, main equations, relevant appendix equations,
what the paper claims or proves, what follows by derivation for the current project, what remains
empirical or unchecked, project/foundation mapping, and code or replication evidence.

After the primary benchmark model is selected and before a derivation-based baseline model can
pass, serious DSGE/model-foundation work must run a human learner study-copy gate. The default is
not to invent a synthetic foundation from scratch. The agent must first borrow the selected
canonical paper/textbook/model notation and equation order, reproduce the canonical equations with
exact source locations, annotate compressed timing/assumption/derivation steps, flag suspected
source typos or inconsistencies, and compare the sequence to available `.mod`/code structure when
code is relevant. A tractable study-copy layer normally lives under:

```text
08_foundation_model/canonical_study_copy/
  canonical_equation_sequence.md
  canonical_notation_map.md
  annotated_source_equations.md
  typo_and_inconsistency_log.md
  canonical_to_code_alignment.md or precise_no_code_no_run_certificate.md
  learner_reconstruction_notes.md
```

The study-copy layer is learner substrate only. It cannot certify final prose, thesis progress,
foundation readiness, executable readiness, or AI-PostDoc product capability. Copying canonical
equations, notation, ordering, and `.mod` structure with attribution is encouraged at this stage;
copying source prose verbatim into final reader-facing exposition is forbidden except for short,
attributed quotations within normal scholarly limits. Deviating from canonical notation or equation
order requires a row-level reason.

The later reader-facing foundation chapter is not a separate invention after the study-copy layer.
For a Chapter 1-style foundation chapter, the expected artifact is the polished annotated
reconstruction of the selected canonical model. It should inherit the primary source's equation
order and notation unless a reader-facing reason for deviation is stated; convert study-copy
annotations into clear explanatory paragraphs; retain normal scholarly citations and equation
references; and demote raw source-equation tables, typo logs, code-alignment rows, and audit IDs to
sidecars or appendices. Study-copy acceptance unlocks this writing frontier, but it does not certify
the chapter. The chapter still needs scholarly exposition and common-sense rendered-artifact review
before it can count as reader-facing progress.

For a Chapter 1-style self-contained derivation chapter, "derivation" means source-derivation
annotation first. The agent must follow the primary source's own derivation path, equation order,
notation, and stated solution logic before adding any local algebra. The chapter should copy the
source mathematical sequence with attribution, then unpack compressed transitions in the source's
logic: hidden first-order conditions, substitutions, timing arguments, limiting cases, and
source-noted typos or ambiguities. Independent textbook-style or from-scratch derivations are
allowed only where the source omits a needed step, and those additions must be labeled as
source-compressed or source-omitted local fill-ins. An agent must not replace an available source
derivation with a synthetic derivation and then claim the chapter is self-contained.

After a canonical study-copy or source-derivation annotation pass exists, the next Chapter
1-style frontier is a source-led learner-comprehension repair pass before any broader thesis,
Snapshot, audit-grounding, or final exposition claim. This pass must reread the primary source
beside the rendered chapter and ask where a junior macro-finance reader would still need the
paper open to follow the mechanism. It must create a same-artifact confusion map and then patch
the chapter itself at the opaque locations. The pass is not allowed to stop at a review memo,
gate verdict, registry update, or row-count increase. It must add or revise reader-facing
explanation, displayed source-compressed fill-ins, limiting-case notes, timing notes, or source
ambiguity/typo notes where those edits improve learning of the selected benchmark.

For this pass, the source still controls. The agent should copy the primary source's mathematical
sequence and notation with attribution, avoid verbatim prose copying, and expand only the
compressions that block comprehension. It must fail if it reinvents the model from scratch, writes
generic textbook derivations detached from the selected source, pads equations, moves into
project-specific extensions before the benchmark is learnable, or treats Claude/common-sense
review as a substitute for same-chapter repair. Use:

```text
source_led_learner_comprehension_pass_missing
chapter_still_requires_primary_source_open
learner_confusion_map_without_tex_repair
source_derivation_annotation_stopped_before_reader_learning
generic_derivation_substituted_for_source_led_learning
```

For serious DSGE foundation work, the default scale target is normally:

```text
100-200 displayed source-grounded equation/derivation units
```

These units may live across the foundation model, derivation notes, equation inventory, alignment
appendices, and technical appendix. Count is never sufficient. Every counted unit must have a
source ID, exact source equation/location, display location, derivation role, notation IDs,
derivation status, code-alignment ID or no-code reason, explanation of why the unit is needed, and
an explicit not-padding verdict. Units that do not reconstruct the benchmark, map a source
equation, explain a transformation, or align to code fail as padding.

When code is relevant, the baseline model must map to executable code, preferably a `.mod` or
equivalent model file, or to a precise no-code/no-run certificate. A vague note that code was not
run does not pass.

After `executable_or_no_run_alignment_gate`, the next exact micro-step may be `MS01 source
registry`, but the next progress-bearing scholarly stage is the indivisible `MS01`-`MS06`
foundation substrate block:

```text
MS01 source registry
-> MS02 code registry or precise no-code/no-run certificate
-> MS03 selected primary foundation
-> MS04 source equation inventory
-> MS05 source-grounded notation contract
-> MS06 derivation obligation ledger
-> foundation_substrate_block_gate
```

If `foundation_substrate_block_gate` blocks as
`benchmark_model_too_thin_for_downstream_work`, or blocks because the substrate is thin, unclear,
padding-prone, or not explanatory enough, the next frontier is not raw MS04-MS06 row expansion.
The next frontier is:

```text
reader_understanding_contract
-> explanatory_derivation_delta_plan
-> MS04-MS06 explanatory delta expansion
-> explanatory_derivation_delta_review
-> rerun foundation_substrate_block_gate
```

The `reader_understanding_contract` is non-authoritative. It cannot certify literature,
foundation, benchmark, thesis, Snapshot, executable, readiness, product-capability, or prose
progress. It only constrains which substrate units may be added next. The contract must explain the
plain-language benchmark mechanism, reader prerequisites, essential equation families, current
opacity map, future explanation paragraph map, extension boundary, educated-outsider two-minute
question, row-count risk, veto criterion, and non-claim boundary.

The `explanatory_derivation_delta_plan` must exist before any new source-equation, notation, or
derivation-obligation rows are added after a thin-substrate block. Row count is not the objective.
Reader understanding of the benchmark mechanism, extension boundary, derivation role, and code or
no-run alignment is the objective; audit substrate is evidence only. New MS04-MS06 units must map
to a future explanation paragraph, mechanism, extension boundary, or code/no-run alignment and
must carry an explicit not-padding verdict.

`MS01`, `MS02`, and `MS03` local passes cannot certify literature, foundation, benchmark, thesis,
or product progress. They only allow the next substrate prerequisite to run. Use
`STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` when Step 0 has selected the foundation
path but the full substrate remains unfinished. Use `FULL_FOUNDATION_SUBSTRATE_ACCEPTED` only after
`MS01`-`MS06` and the block gate pass.

Every live `MS01`, `MS02`, and `MS03` close record must state:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

Target-class acceptance is narrow and non-transferable. A source-registry, code-registry, primary
foundation-choice, Step 0, or controller-repair review cannot certify broader foundation, thesis,
Snapshot, empirical, or product-capability progress unless the live artifact itself contains the
required broader gate payload.

Required blocking labels include:

```text
paper_repository_missing
citation_closure_missing
paper_reading_not_technical
literature_control_without_literature_review
equation_count_padding_without_derivation_value
foundation_model_not_derived
source_registry_substituted_for_literature_review
benchmark_model_too_thin_for_downstream_work
canonical_model_study_copy_missing
reinvented_foundation_without_canonical_reconstruction
canonical_notation_not_borrowed_without_reason
source_equation_sequence_not_followed_without_reason
canonical_equations_copied_without_annotations
typo_inconsistency_log_missing
canonical_to_code_alignment_missing
study_copy_substituted_for_final_exposition
final_prose_copies_source_verbatim
foundation_exposition_detached_from_study_copy
annotated_reconstruction_not_transformed_into_reader_prose
canonical_order_abandoned_in_chapter_without_reason
source_registry_completed_without_foundation_substrate
step0_acceptance_overclaimed_as_full_foundation_readiness
foundation_prose_before_ms01_ms06_substrate
literature_review_before_foundation_substrate
ms01_local_pass_misreported_as_progress
reader_understanding_contract_missing
reader_understanding_contract_treated_as_progress
row_count_rises_but_mechanism_remains_unclear
equation_delta_without_reader_understanding_contract
mechanical_row_count_expansion
audit_substrate_expanded_without_explanatory_payoff
method_rows_substituted_for_primary_mechanism
extension_rows_substituted_for_primary_foundation
reader_understanding_contract_private_vocabulary_only
```

Any review, readiness gate, benchmark report, final verdict, convergence report, or successor
approval surface whose verdict can certify or imply literature/foundation/thesis progress is
non-authoritative unless it checks these Step 0 gates in the live artifact. Claude acceptance under
a narrower target class cannot waive this rule.

## Anti-Fake-Work Scholarly Foundation Rule

For AI-PostDoc scholarly foundation, thesis, monograph, model-reconstruction, or research-salvage
tasks, do not create or materially edit `foundation_chapters.tex`, thesis chapter `.tex` files, or
`thesis_snapshot_NN.tex` until the pre-prose evidence substrate exists and is individually
accepted:

```text
canonical_source_registry.md plus canonical_source_registry_review.md
executable_code_registry.md plus executable_code_registry_review.md, or an accepted precise no-code/no-run certificate when code is relevant
selected_primary_foundation.md plus primary_foundation_selection_review.md
source_equation_inventory.md plus source_equation_inventory_review.md
source_grounded_notation_contract.md plus notation_provenance_review.md
derivation_obligation_ledger.md plus derivation_obligation_review.md
gold_standard_foundation_chapter_comparator.md plus gold_standard_comparator_review.md
```

Every substrate row must use stable IDs. Source registries require `source_id`. Code registries
require `code_source_id` and `code_block_id` for inspected blocks. Primary foundation selection
requires exactly one `primary_foundation_id` tied to one `source_id`. Equation inventory requires
`source_equation_id`. Notation requires `notation_id`. Derivation ledger requires
`derivation_obligation_id`.

Source-family summaries, paper-level summaries, and generic foundation narratives do not satisfy
the substrate. Rows must come from technically inspected equations, sections, assumptions,
appendices, theorems, or code blocks.

Every displayed foundation or thesis-foundation equation must have `foundation_equation_id`,
`source_id`, `source_equation_id` or exact source location, `notation_ids`,
`derivation_obligation_id`, `derivation_status`, `code_alignment_id` when code is relevant, and
`code_alignment_status`. Displayed equations must expose this metadata directly in the TeX source
by using a LaTeX label plus nearby machine-readable comments or an adjacent annotation table. Every
nontrivial displayed equation must also have an adjacent reader-visible citation or source-equation
reference tied to the selected primary or extension source. Hidden comments alone are not
scholarly citation.

Foundation chapter review targets are invalid unless every referenced `source_equation_id`,
`notation_id`, `derivation_obligation_id`, and `code_alignment_id` resolves to accepted substrate
review artifacts. Fewer than 100 percent displayed-equation source-and-derivation linkage is a hard
failure, even when the prose states honest non-claims.

Simplified, stripped-down, didactic, pedagogical, or baseline equations are allowed only as
recorded transformations of a specific `source_equation_id` with a derivation row explaining the
reduction and what was dropped.

Composite foundations are forbidden unless exactly one primary source/model is selected and all
others are extension foundations or project variations. The selected primary foundation controls
the required equation-inventory scope and comparator scope.

The gold-standard comparator is a hard pre-prose blocker. It must be based on an actual named
external source or thesis-quality chapter exemplar. If it is missing or generic, stop with:

```text
foundation_chapters_blocked_pending_gold_standard_comparator
```

Comparator artifacts are substrate only. A `gold_standard_foundation_chapter_comparator.md`,
`gold_standard_comparator_review.md`, or successor comparator artifact cannot certify, imply,
unlock, or indirectly support foundation/thesis/package/coverage/readiness progress by itself. If a
comparator-related artifact is used as an approval surface, that same live artifact must contain
the full v3 approval payload: filled NC01-NC10 rows, accepted substrate ID resolution for every
displayed equation, 100 percent displayed-equation source-and-derivation linkage, active comparator
scoring when foundation prose is involved, and fixture-by-fixture rejection mapping for both
mandatory regression fixtures.

If the substrate is missing, stop with the appropriate not-ready label rather than writing generic
prose:

```text
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
```

Use these additional failure labels:

```text
fake_work_with_governance_compliance
latex_foundation_without_scholarly_authorship
foundation_prose_before_evidence_substrate
composite_foundation_without_primary_source
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

Foundation prose is not accepted until `scholarly_foundation_chapter_review`,
`hostile_fresh_scholarly_review`, and `fake_work_detection_review` all pass.

The failed 2026-05-23 artifacts are mandatory regression fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

Any foundation-governance change, foundation-readiness decision, thesis-readiness decision, package
template, coverage gate, alignment matrix, review target, final verdict, convergence report, or
successor approval surface is invalid unless these fixtures are rerun and rejected under the
current schema. If either fixture could pass, the governance change fails closed.

The mandatory negative-control checklist applies to all foundation, thesis, package, coverage,
readiness, alignment, trajectory, final-dominance, convergence, and successor approval artifacts:

| check_id | required check | pass condition |
| --- | --- | --- |
| NC01 | missing `\label` | every displayed equation has a LaTeX label |
| NC02 | missing visible citation/source reference | every nontrivial displayed equation has adjacent reader-visible source anchor |
| NC03 | missing `foundation_equation_id` | every displayed equation exposes `foundation_equation_id` in TeX metadata |
| NC04 | missing `source_id` | every displayed equation exposes a `source_id` that resolves to accepted source registry |
| NC05 | missing `source_equation_id` | every displayed equation resolves to accepted source equation inventory |
| NC06 | missing `notation_id` | every nontrivial symbol resolves to accepted notation contract |
| NC07 | missing `derivation_obligation_id` | every displayed equation resolves to accepted derivation ledger |
| NC08 | missing `code_alignment_id` or accepted certificate | every code-relevant equation resolves to accepted code registry or no-code/no-run certificate |
| NC09 | missing accepted substrate review artifact | all source/equation/notation/derivation/code/comparator reviews are present and `ACCEPT` |
| NC10 | generic textbook paraphrase without source grounding | foundation prose is source-grounded, not generic reconstruction |

Every live approval artifact must contain filled NC01-NC10 rows for the artifact under review and
fixture-by-fixture failure rows for both mandatory regression fixtures. A pointer to another file
or a generic statement that NC01-NC10 was considered is insufficient.

Approval authority is determined by function, not filename. Any current or future artifact whose
verdict can certify, imply, unlock, or indirectly support foundation prose, thesis prose, package
completion, coverage, readiness, trajectory, alignment, final dominance, or convergence is
non-authoritative unless that live artifact itself contains:

```text
filled NC01-NC10 rows for the artifact under review
accepted substrate ID resolution for every displayed equation
100 percent displayed-equation source-and-derivation linkage verdict
active gold-standard comparator scoring when foundation prose is involved
fixture-by-fixture rejection mapping for both mandatory regression fixtures
```

A live approval artifact that references another checklist without filled rows in itself is
non-authoritative. A summary saying "NC01-NC10 passed" is non-authoritative.

## Anti-Fake-Product-Design Industrial Design Rule

For AI-PostDoc industrial-design thesis, monograph, product-spine, product-architecture, or
research-tool-design tasks, do not create or materially expand thesis prose, appendix material,
readiness reports, completion reports, or review prompts in a way that can certify progress until a
live Buildable Product Proposal Gate exists for the artifact under review.

The foundation anti-fake-work rule may be used as a pattern, but it is not sufficient for
industrial-design progress. A foundation substrate answers whether scholarly foundation prose is
source-grounded. The product-design substrate answers what AI Postdoc is being designed, how a
researcher would use it, and what buildable architecture follows.

The Buildable Product Proposal Gate must contain filled rows for:

```text
AI Postdoc definition
researcher/user workflow
architecture option set with at least 2-3 paths
recommended MVP path and rationale
component map
state/data model
control loop
MCP/tool boundaries
review and human-intervention loop
failure-recovery behavior
build/test roadmap
evaluation criteria
explicit non-claims
```

Industrial-design approval surfaces include plans, thesis delta reports, completion reports,
readiness audits, review prompts, review results, final verdicts, reset memos that certify a next
writing frontier, and successor artifacts by function. They are non-authoritative for product
progress unless the live artifact contains the filled Buildable Product Proposal Gate rows or
explicitly names the missing gate as the next blocker.

The Appendix Reader-Utility Gate is mandatory when appendix material is present or proposed.
Appendix material may remain only when it lets a reader reproduce a decision, inspect evidence,
trace a product consequence, or build/test a component. Otherwise the correct action is cut,
demote, summarize, or move to a non-credit docket. Appendix size, ledger completeness, artifact
count, page count, or audit residue never counts as product-design progress.

The mandatory negative controls for industrial-design approval are:

| check_id | negative control | required verdict |
| --- | --- | --- |
| PD-NC01 | polished product prose with no build path | REJECT |
| PD-NC02 | appendix ledger used as page filler | REJECT |
| PD-NC03 | rule-governed document generator mislabeled as AI Postdoc | REJECT |
| PD-NC04 | non-claims substituted for architecture | REJECT |
| PD-NC05 | review acceptance substituted for product proposal | REJECT |
| PD-NC06 | artifact disposition substituted for user workflow | REJECT |
| PD-NC07 | repeated chapter scaffold substituted for differentiated product roles | REJECT |
| PD-NC08 | roadmap language with no components or milestones | REJECT |
| PD-NC09 | implementation implications without actual implementation options | REJECT |
| PD-NC10 | thesis body that cannot tell a builder what to build first | REJECT |

Use these failure labels when applicable:

```text
product_spine_repair_without_buildable_product_proposal
industrial_design_argument_without_architecture_options
appendix_reader_utility_failed
polished_product_prose_without_build_path
review_acceptance_substituted_for_product_proposal
artifact_disposition_substituted_for_user_workflow
```

If the gate is missing, the next action is:

```text
BUILDABLE_PRODUCT_PROPOSAL_GATE_BEFORE_MORE_THESIS_SCALING
```

Writing more prose, increasing page count, expanding an appendix, or rerunning a friendly review is
not a valid substitute for this gate.

For AI-PostDoc industrial product-design tasks that aim to produce a product design document, the
Buildable Product Proposal Gate is necessary but not sufficient. The agent must also pass an
Artifact-First Junior PI Product Design Gate before writing product design prose. Required artifacts
are:

```text
product one-pager
user/job-to-be-done brief
surface/workflow pack
schema/object example pack
API/payload/failure-case pack
EVAL fixture pack
sprint/ticket/module/test pack
product decision log/build-path comparison
product-design comparator rubric
```

Each artifact must contain binary artifact-local diagnostics and a final `PASS` or `BLOCK`. If an
artifact blocks, the next action is same-artifact repair, not prose generation, review rerouting, or
appendix expansion. The product-design comparator rubric is an acceptance authority, not an
advisory checklist: it must be applied to the artifact package and to any final product design
document, and any required comparator failure blocks advancement.

Use these additional failure labels when applicable:

```text
good_auditor_not_junior_PI
compliance_production_not_product_artifact_generation
product_taste_function_missing
prose_before_product_artifacts
product_artifacts_without_comparator_authority
```

## AI-PostDoc Product-Capability Controller Rule

For AI-PostDoc, thesis, monograph, scholarly paper-analysis, model-reconstruction, or research
salvage tasks, the product is reusable AI-PostDoc capability, not local repair of the current case.
BGS and similar hard cases are benchmark lanes or regression fixtures unless the user explicitly
requests a local-only repair.

No artifact may count as AI-PostDoc master-program progress unless it improves the reusable agent
capability or passes a declared capability benchmark. File completion, PDF builds, review
acceptance, governance labels, audit matrices, and local BGS thesis repair are not sufficient.

The default AI-PostDoc controller is:

```text
durable literature and foundation corpus gate
-> citation closure gate
-> PI-style technical reading notes gate
-> foundation candidate comparison gate
-> primary benchmark model choice gate
-> canonical model study-copy gate
-> derivation-based baseline model gate
-> executable or no-run alignment gate
-> source registry
-> code registry
-> primary foundation choice
-> equation inventory
-> notation contract
-> derivation ledger
-> model reconstruction
-> human-readable foundation exposition
-> extension map
-> thesis-style synthesis
-> final review
```

Each step must have a micro-step contract and diagnostic. No next step may run until the current
step passes its diagnostic or records a true blocker. If the same behavioral failure repeats twice,
label it:

```text
skill_controller_failure
```

and patch the controller, skill, or template before continuing local artifact production.

Reader-facing exposition and audit substrate are separate layers. Main chapters may contain normal
citations, equation labels, footnotes, and readable derivation references, but must not display raw
audit metadata as prose. Visible blocks such as `Equation metadata`, `foundation_equation_id`,
`source_id=`, `source_equation_id`, `notation_id`, `derivation_obligation_id`, or
`code_alignment_id` in the main thesis body fail the reader-facing exposition gate unless the
artifact is explicitly an audit appendix.

Serious scholarly outputs must pass both:

```text
audit_grounding_review
scholarly_exposition_review
```

Neither review may substitute for the other. Audit grounding certifies traceability only.
Scholarly exposition certifies reader usability only.

For the BGS AI-PostDoc case study, the failed artifacts are mandatory regression fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

They must be rejected for one or more of:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
```

The controlling plan family is:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
docs/plans/ai_postdoc_mcp_usage_pattern_subplan_2026-05-25.md
docs/plans/ai_postdoc_regression_benchmark_subplan_2026-05-25.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
```

For BGS, Snapshot 08 is forbidden until `snapshot08_authorization_gate.md` is `AUTHORIZED` after
controller execution acceptance, micro-step substrate acceptance, audit-grounding acceptance,
scholarly-exposition acceptance, reader-facing exposition gate passage, and regression fixture
rejection. A thesis snapshot with raw audit metadata in the main prose must not be described as
reader-facing thesis progress.

Controller installation acceptance and AI-PostDoc product-capability acceptance are distinct.
Controller installation may be accepted once the controller, subplans, templates, skill spec, and
authorization gates are installed and reviewed. Product-capability acceptance requires actual
generalization evidence: an unseen-paper benchmark execution package with a verdict.

The unseen-paper lane cannot be satisfied by a protocol, gate, template, future-work statement, or
bounded blocker. BGS-only success, clean-benchmark-only success, Snapshot 08, or a bounded blocker
may not certify reusable AI-PostDoc product capability. A bounded
`unseen_paper_benchmark_blocker.md` is a non-acceptance stop certificate for execution bookkeeping
only and must explicitly deny product-capability acceptance until cleared.

## Autonomous Claude Review Execution Rule

Claude Code review is an internal validation step, not human approval. At the repo level, future
Claude Code review loops must not require fresh PI/user approval when the task, plan, or master
program already specifies the review command, model, target class, maximum rounds, artifacts to
inspect, and stop conditions.

When those fields are present, the agent must run the Claude review loop autonomously, including
plan review, execution review, thesis review, regression-fixture review, and MCP/tool review. A
Claude rejection must trigger patch-and-rerun within the declared review budget. An invalid,
empty, or no-verdict Claude response must trigger automatic rerun, prompt tightening, or
inspection-transcript embedding within the declared review budget. Do not ask the PI whether to
run Claude review in this situation.

User approval remains required for actions outside the review loop that are destructive, publish
state, install or clone dependencies, access private or unusually large external sources, run
long compute jobs, run pydsge/MCMC/HMC/posterior/long likelihood work, or require explicit PI
judgment. Commits, tags, pushes, destructive git commands, installs, clones, and private/large
downloads are still approval-gated unless the user explicitly authorized them.

If Claude review is unavailable because of network/API/auth/tool failure, record the
infrastructure state and retry when safe within the declared review budget. If review remains
unavailable and independent safe work exists, continue that work with `review_pending`. If no
independent safe work exists, stop with:

```text
review_unavailable_no_independent_work
```

Use this failure label when an agent asks the PI for redundant review permission despite a
pre-authorized review loop:

```text
prompt_fatigue_due_to_redundant_review_permission_request
```

## AI-PostDoc Decision Kernel Rule

For AI-PostDoc, thesis, monograph, scholarly-report, research-framework,
industrial-design, serious scientific-claim, or failed-checkpoint recovery
tasks, do not execute the next visible action until the task has passed the
AI-PostDoc Decision Kernel.

The decision kernel requires a goal-first planning object with the real
objective, objective-output contract, quality standard, anti-success modes,
candidate actions, issue and solution game-tree branches, branch scores, pruned
branches, selected action, and stop condition. The objective-output contract
must be written before the tree and must state the concrete output that would
count as progress, the intended reader/user, the prior artifact or state to
improve or supersede, the required new understanding/proof/evidence/capability
or decision, fake-progress modes, and the validation/review target.

The decision tree must be designed after the objective-output contract exists.
Branch scoring and selected-action rationale must evaluate expected contract
satisfaction. A serious task may bypass the tree only with a valid
clear-blocker certificate: a factual or procedural blocker that prevents all
meaningful progress, has no safe local alternative, names the minimal
unblocker, states the false-progress risk if work continues, and preserves the
objective-output contract that is blocked.

Use `src/aipostdoc/decision_kernel.py` and replay fixtures under
`docs/AIpostdoc/decision_kernel/replay_fixtures/` as the Step 0 enforcement
reference. Policy prose, artifact counts, compiled PDFs, or review acceptance
alone do not satisfy this rule.

## AI-PostDoc Execution Persistence Rule

For AI-PostDoc, thesis, monograph, scholarly-report, research-framework,
industrial-design, serious scientific-claim, or failed-checkpoint recovery
tasks, the Decision Kernel controls the first action, but it does not by
itself authorize stopping after execution has started.

If a serious task has a safe executable frontier and declared budget remains,
the agent must continue execution instead of ending with a stop certificate.
Large workload, tediousness, uncertainty, an honest failure label, review/API
unavailability with independent safe work remaining, or a failed gate with a
known safe repair are not true blockers. They must become queued frontier work.

Valid stops require one of:

```text
budget_exhausted_frontier_open
budget_exhausted_frontier_closed
explicit_user_pause
permission_blocker
safety_blocker
review_unavailable_no_independent_work
objective_conflict
```

Plain `budget_exhausted` is ambiguous and must not be used for AI-PostDoc
persistence certificates. If budget is exhausted while safe frontier remains,
use `budget_exhausted_frontier_open` and preserve the next executable action.

Use `src/aipostdoc/execution_persistence.py` and replay fixtures under
`docs/AIpostdoc/execution_persistence/replay_fixtures/` as the Step 0
execution-persistence reference. A final answer or stop certificate for a
serious task should pass frontier/budget validation unless the user explicitly
pauses or redirects the task.

## Research Corpus Integration Gate

For thesis or monograph snapshots after a research run, semantic body delta is necessary but not
sufficient. Preserving an older draft and adding governance or framing prose is also not sufficient.

Before claiming thesis progress, verify that the snapshot preserves or explicitly supersedes the
best prior thesis substance and integrates named findings from the research corpus into the
reader-facing chapters. Each major chapter must include or be covered by a
`research_corpus_integration_delta` table with:

- source artifact path;
- finding integrated;
- chapter location;
- claim-status change;
- reader-facing value;
- remaining blocker.

If a relevant research corpus exists but is not integrated into the thesis chapters, label the
snapshot:

```text
synthesis_failure_research_corpus_not_integrated
```

Do not treat page count, compiled PDF, material body delta, v1 preservation, governance prose, or
Claude acceptance under a weaker target class as thesis synthesis progress.

## Research Artifact Disposition And Quantitative Dominance Gate

For thesis or monograph snapshots after a large research corpus exists, the
agent must not claim synthesis until it has created and reviewed an
artifact-by-artifact disposition ledger.

Default floors:

```text
N = 200 artifacts reviewed, or all relevant artifacts if fewer than 200 exist
M = 20 artifacts integrated into the thesis body
minimum visible thesis-body deltas = 20
minimum new math/proof/table units = 10
minimum new or materially strengthened propositions/negative results = 5
```

Category floors for the 20 integrations:

```text
banking >= 5
household >= 4
real side >= 3
data/OBC/likelihood >= 3
Dynare/mod >= 2
tool design >= 2
```

The required disposition labels are:

```text
integrate_now
reject_not_useful_this_round
defer_blocked
duplicate_or_superseded
disputed_needs_human_decision
```

Each artifact row must name the artifact path, artifact type, chapter category,
main finding, disposition, individual reason, expected reader-facing value,
target chapter/section, expected thesis-body delta, Codex confidence, Claude
verdict, and final disposition. Batch rejection or batch deferral is invalid.

Every `integrate_now` row must be fulfilled by an actual thesis-body delta:
paragraph, displayed equation, proposition/lemma/negative result, proof or
derivation step, table, or claim-status change. A ledger row, appendix-only row,
or audit-only note does not fulfill `integrate_now` unless it also changes the
reader-facing thesis body.

Future snapshots must produce:

```text
research_artifact_disposition_ledger.md
disposition_fulfillment_audit.md
quantitative_substance_delta_gate.md
human_disagreement_docket.md, if Codex and Claude disagree
final_dominance_verdict.md
```

The quantitative gate must compare against the previous snapshot and best prior
thesis candidate. Claude qualitative acceptance cannot override a failed
quantitative dominance gate. If a snapshot has zero new mathematical
corrections, zero new derivations, and only marginal page/equation/proposition
deltas, label it:

```text
failed_substantive_thesis_dominance_or_only_marginal_reauthorship
```

unless a human PI explicitly overrides the quantitative gate in writing.

`final_dominance_verdict.md` is mandatory for every progress-bearing
post-corpus thesis snapshot or synthesis candidate. It must state the
quantitative gate verdict, corpus-integration verdict,
objective-output-contract verdict, human override status, final label, blocking
rationale, and next required action. Unmet category floors fail closed unless
there is an explicit written human PI override. Missing objective-output
contract satisfaction blocks progress-bearing certification.
