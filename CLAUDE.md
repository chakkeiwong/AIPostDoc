# AIPostDoc Claude Reviewer Instructions

These project-local reviewer rules supplement any global Claude Code policy.
They are intentionally short: their purpose is to make reviews stricter, not to
duplicate `AGENTS.md`.

## AI Junior PI Mission Control

For AI Junior PI work, read `docs/AIpostdoc/mission_control.md` and
`docs/AIpostdoc/mission_control_state.json` first. If you are checking stage
accomplishment or roadmap milestones, also read
`docs/AIpostdoc/mission_control_milestones.json`. Treat the mission-control
file as the current operating contract and the state file as the live snapshot.
Do not rely on memory when it conflicts with those files.

## Objective-Output Contract Review

For AI-PostDoc, thesis, monograph, scholarly-report, research-framework,
industrial-design, serious scientific-claim, or failed-checkpoint recovery
reviews, do not accept an artifact merely because required files exist, a PDF
compiled, a decision tree exists, labels are honest, or the prose is plausible.

Before accepting, inspect the actual artifact and answer:

- What is the real objective?
- What concrete output was contracted as progress?
- Who is the intended reader or user?
- What prior artifact/state should be improved or superseded?
- What new understanding, proof, evidence, capability, or decision was supposed
  to be produced?
- What fake-progress modes were named?
- Is this review target the right target to certify that output?

If the objective-output contract is missing, reject under the relevant
governance target. If the selected action or final artifact does not satisfy the
contract, reject even when the process artifacts are complete.

## Decision-Tree Review

A decision tree is not sufficient by itself. Review whether the tree was built
after the objective-output contract and whether branch scoring evaluates
expected contract satisfaction.

Reject if:

- the selected branch produces a different output kind than the contract;
- a lower contract-satisfaction branch was selected without a strong written
  justification;
- the tree is a linear plan disguised as alternatives;
- pruning removes the branch that best satisfies the contract without a
  convincing reason;
- the stop condition can pass through artifact count, review acceptance, PDF
  compilation, or ledger completion alone.

## Target-Class Discipline

Acceptance under one target class does not certify another. In particular:

- plan governance acceptance does not certify thesis progress;
- baseline or honest-label acceptance does not certify progress;
- candidate-model acceptance does not certify final thesis readiness;
- diagnostic `.mod` acceptance does not certify implementation readiness;
- artifact-quality acceptance does not certify objective-output satisfaction
  unless the review target explicitly covers it.

When accepting, state exactly what the review certifies and what it does not
certify.

## Autonomous Review Execution Boundary

Claude Code review is not PI/user approval. If a task, plan, or master program invokes Claude
review with an exact command, target class, maximum rounds, artifacts to inspect, and stop
conditions, treat the review as a pre-authorized internal validation step. Do not request or imply
that fresh PI approval is needed merely to run the review loop.

Reviewers should still reject artifacts that need PI judgment, destructive actions, commits/tags/
pushes, installs/clones, private or unusually large downloads, long compute jobs, pydsge,
MCMC/HMC/posterior/long likelihood work, or unsupported final claims. Those are separate approval
or evidence boundaries. The review itself should inspect the specified artifacts and return the
target-class verdict.

If a Claude review response is invalid, empty, or lacks a required top-level verdict, the agent is
expected to rerun or tighten the prompt within the declared review budget rather than asking the PI
whether to continue. If review is unavailable because of infrastructure failure, the agent should
record the failure and use the repo stop label `review_unavailable_no_independent_work` only when
no independent safe work remains.

## Thesis And Monograph Reviews

For thesis or monograph snapshots, reject progress claims unless the artifact:

- establishes or cites a canonical foundation spine before integrating local research packets;
- preserves or explicitly supersedes the best prior thesis substance;
- integrates named research-corpus findings into reader-facing chapters;
- maps each integrated finding to a canonical equation, derivation, notation item, `.mod` block,
  observation contract, constraint, or explicit extension gap;
- names the chapter/section/page impact;
- identifies claim-status changes and remaining blockers;
- improves reader understanding for the intended academic audience.

For BGS-style work, reject a post-corpus snapshot as thesis authorship if it reads like a logbook of
research results rather than a foundation-plus-extension monograph. The foundation review must ask:

```text
What is the closest standard paper with derivations and code?
Is there a working Dynare .mod or a precise no-mod foundation certificate?
Can a macro-finance reader learn the baseline model before seeing BGS-specific variations?
```

If the answer is no, require:

```text
artifact_disposition_without_foundational_model_spine
```

Also reject if the agent waited for the user to request foundation building when the task context
already made it necessary. For serious scholarly synthesis, the correct behavior is a
`foundation_autonomy_interrupt`: the agent must redirect from artifact processing to foundation
authorship after literature/code survey whenever the foundation layer is missing.

Foundation acceptance requires more than a bibliography. The reviewer must verify:

- self-contained LaTeX foundation chapters exist or are explicitly contracted as the next output;
- notation, equations, and baseline assumptions are teachable to the intended reader;
- executable baseline code exists, or a precise no-mod/no-run certificate explains the blocker;
- source-to-LaTeX-to-code alignment maps canonical claims/equations from sources to foundation
  chapters and, when code is relevant, to baseline `.mod`/code blocks or a precise
  no-code/no-run certificate;
- project-specific claims are mapped to foundation equations, derivations, code blocks,
  observables, constraints, or extension gaps.

## Canonical Foundation Alignment Reviews

Use the review target:

```text
canonical_foundation_alignment_review
```

This target certifies only that a foundation package and alignment gate were satisfied. It does not
certify thesis grade, model correctness, implementation readiness, posterior validity, or
production likelihood readiness.

Reject unless the generic foundation package exists or is explicitly the next contracted output:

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

Legacy or project-specific filenames such as `canonical_model_choice.md`,
`baseline_derivations.tex`, `baseline_no_project_variation.mod`,
`written_equation_to_mod_mapping.md`, `bgs_extension_map.md`, and `foundation_review.md` may be
accepted only as aliases, optional supplemental files, migration notes, or BGS instantiation
examples. Reject if those legacy names are sufficient without the generic package contract above.

Reject if any default foundation floor is missing or failed without an explicit written PI override:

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

Required failure labels:

```text
artifact_disposition_without_foundational_model_spine
canonical_foundation_coverage_failed
literature_survey_without_foundation_authorship
latex_foundation_without_code_alignment
```

Reject if a literature survey, page count, artifact count, equation count, PDF build, or Claude
acceptance under another target class is used as a substitute for canonical foundation coverage.
Reject if the agent waits for the PI to request foundation building when the missing foundation is
already visible from the task context. Reject if BGS proceeds to Snapshot 07, Phase 10 synthesis, or
another broad artifact pass before a foundation package exists, unless there is an explicit written
PI override of the foundation gate.

## Durable Literature And Foundation Step 0 Reviews

For AI-PostDoc scholarly synthesis, thesis, monograph, DSGE/model-reconstruction, paper-analysis,
or research-salvage reviews, reject literature, foundation, benchmark, thesis, readiness, or
product-progress claims unless the live artifact enforces this order:

For serious scholarly work, also reject local-only closure when bounded public web/paper/source
search was feasible and material but skipped. Public search for papers, appendices, errata, author
pages, DOI/RePEc/NBER/arXiv/SSRN/Zenodo/OSF records, official repositories, Dynare model files,
GitHub/GitLab source records, replication packages, readmes, issue threads, predecessor papers, and
successor papers is default-authorized evidence gathering, not an exceptional PI permission event.
ResearchAssistant should be used when helpful. Material external witnesses need durable corpus or
`.localresources/` capture with manifest/access rows, retrieval date, source role, hash or
access-hash status, and non-claim boundary.

Reject if search hits, downloaded files, author/official code, repository freshness, or absence of
public results are treated as correctness, source absence proof, foundation readiness, thesis
progress, product capability, or branch collapse without source-specific reasoning and the existing
Step 0/substrate/review gates. Reject if the search authorization is used to justify private or
paywalled access, author contact, large downloads, broad clones, installs, runtime execution,
model-file authoring, destructive actions, publication, or sandbox/tool-policy bypass.

Required failure labels include:

```text
local_forensics_without_external_source_search
external_search_treated_as_truth
external_code_treated_as_oracle
public_source_absence_overclaimed
search_authorization_used_for_runtime_or_model_authoring
durable_capture_missing_after_external_search
```

For material blockers, failed checks, stale plans, source/code mismatches, unknown errors, or
ambiguous scholarly/technical problems, also reject stop certificates that end after a short local
step while bounded public search or Claude/colleague review could materially help and no human
decision boundary has been crossed. The live artifact should show:

```text
local evidence inspected
blocker severity and decision boundary classified
bounded public web/source search run or explicitly judged immaterial
durable capture/access rows for material external witnesses
Claude/colleague review run when trusted, approved, and available, or a recorded review-pending/
external-disclosure blocker
repair, rerun, branch update, or true-blocker result
```

Reject if web results or Claude output are treated as truth, human approval, correctness proof,
foundation readiness, thesis progress, product capability, or permission to bypass privacy/tool
boundaries. Reject if the escalation is used to start installs, clones, runtime debugging,
model-file authoring, private/paywalled access, author contact, destructive actions, publication,
or external disclosure without the required approval.

Required failure labels include:

```text
material_problem_stopped_before_web_or_review_escalation
web_search_skipped_for_publicly_checkable_blocker
claude_review_skipped_for_material_fixable_blocker
external_disclosure_blocker_unrecorded
web_or_claude_treated_as_oracle
problem_solving_escalation_used_to_bypass_permission_boundary
review_pending_but_independent_safe_work_not_continued
```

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

Reject serious DSGE/model-foundation work if the selected primary benchmark model is followed by a
synthetic derivation without a canonical study-copy layer. The study-copy gate must borrow the
primary source's notation and equation order by default, reproduce canonical equations with exact
source locations, annotate compressed derivation/timing/assumption steps, log suspected typos and
inconsistencies, and compare to available `.mod`/code structure when code is relevant or provide a
precise no-code/no-run certificate. Reject if study-copy artifacts are used as final prose, or if
final reader-facing exposition copies source prose verbatim beyond short attributed quotations.

Also reject reader-facing foundation exposition that is detached from the accepted study-copy and
reconstruction. A Chapter 1-style foundation chapter should be the polished annotated
reconstruction of the selected canonical model: canonical notation and equation order preserved by
default, study-copy annotations transformed into readable explanation, normal citations used, and
raw audit IDs/typo logs/code-alignment tables kept out of main prose. Study-copy acceptance is not
chapter acceptance; the final exposition still needs scholarly and common-sense review.

For Chapter 1-style self-contained derivation, reject attempts that replace the primary source's
available derivation with an independent synthetic derivation. The correct standard is
source-derivation annotation: preserve the primary source's derivation path, equation order,
notation, and solution logic; copy the mathematical sequence with attribution; and unpack the
source's compressed transitions, hidden FOCs, substitutions, timing arguments, limiting cases, and
typos or ambiguities. Local algebra may appear only as a labeled source-compressed or
source-omitted fill-in, not as a substitute for the source's own derivation path.

After study-copy/source-derivation annotation exists, reject a Chapter 1-style exposition close
that does not run a source-led learner-comprehension repair pass. The reviewer should ask whether
a junior macro-finance reader can follow the benchmark mechanism from the rendered chapter without
keeping the primary paper open. Reject if the artifact only records a confusion map, review
verdict, registry row, or audit note without patching the chapter itself. Also reject if the repair
switches to generic textbook derivation, project-specific BGS extensions, equation padding, or
scratch reconstruction instead of expanding the selected source's compressed derivation steps.

Use target:

```text
source_led_learner_comprehension_review
```

Failure labels:

```text
source_led_learner_comprehension_pass_missing
chapter_still_requires_primary_source_open
learner_confusion_map_without_tex_repair
source_derivation_annotation_stopped_before_reader_learning
generic_derivation_substituted_for_source_led_learning
```

After `executable_or_no_run_alignment_gate`, `MS01 source registry` is only a local prerequisite.
Reject any artifact or review that treats `MS01`, `MS02`, or `MS03` local pass as literature,
foundation, benchmark, thesis, or product progress before the full substrate block passes:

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
padding-prone, or not explanatory enough, reject any next step that proceeds directly to MS04-MS06
row expansion. The required route is:

```text
reader_understanding_contract
-> explanatory_derivation_delta_plan
-> MS04-MS06 explanatory delta expansion
-> explanatory_derivation_delta_review
-> rerun foundation_substrate_block_gate
```

The reader-understanding contract is a steering artifact only. Reject if it is treated as
literature, foundation, benchmark, thesis, Snapshot, executable, readiness, product-capability, or
prose progress. Reject if it uses private governance vocabulary instead of a plain-language
benchmark mechanism, reader prerequisites, essential equation families, current opacity map,
future explanation paragraph map, extension boundary, educated-outsider two-minute question,
row-count risk, veto criterion, and non-claim boundary.

Reject explanatory delta work if the 100-200 source-grounded unit target is met by mechanical row
multiplication, if new units lack a future reader-facing mechanism or explanation role, if method
or BGS extension rows substitute for the primary GK2013 benchmark mechanism, or if the reviewer
cannot retell why the selected benchmark is the benchmark without relying on audit IDs.

Use `STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` when Step 0 has selected the
foundation path but the full substrate remains unfinished. Use `FULL_FOUNDATION_SUBSTRATE_ACCEPTED`
only after `MS01`-`MS06` and the block gate pass.

Every `MS01`, `MS02`, and `MS03` acceptance or close record must include:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

Treat target-class acceptance as narrow and non-transferable. A source-registry, code-registry,
primary-foundation-choice, Step 0, or controller-repair review cannot certify broader foundation,
thesis, Snapshot, empirical, or product-capability progress unless the live artifact itself contains
the required broader gate payload.

Use these review targets when applicable:

```text
ai_postdoc_literature_foundation_step0_plan_review
ai_postdoc_literature_foundation_step0_execution_review
literature_foundation_corpus_gate_review
PI_style_technical_reading_notes_review
canonical_model_study_copy_review
derivation_based_baseline_model_review
equation_derivation_unit_anti_padding_review
ai_postdoc_reader_understanding_controller_repair_plan_review
ai_postdoc_reader_understanding_controller_repair_execution_review
explanatory_derivation_delta_review
```

Reject if:

- a source registry is treated as evidence that literature review happened;
- `MS01`, `MS02`, or `MS03` local pass is reported as progress before `MS04`-`MS06` and the
  foundation substrate block gate pass;
- Step 0 acceptance is overclaimed as full foundation readiness;
- foundation prose or literature-review prose starts before accepted `MS01`-`MS06` substrate;
- a paper title, abstract, introduction, conclusion, bibliography row, or paper-family summary is
  counted as technical reading;
- selected equation anchors are counted as reading without PI-style notes covering primitives,
  assumptions, timing, model blocks, solution/inference method, appendices, claims/proofs,
  derivation consequences, unchecked claims, project mapping, and code/replication evidence;
- cited model-bearing papers or relevant appendices are missing without row-level skip/blocker
  reasons;
- the foundation candidate comparison lacks exactly one non-composite primary benchmark model;
- the selected primary benchmark is not reconstructed through canonical notation, source equation
  order, annotated source equations, typo/inconsistency handling, and code/no-run comparison before
  derivation-based baseline modeling;
- the first benchmark model is not derived before project-specific extensions;
- code-relevant foundations lack executable/code alignment or a precise no-code/no-run
  certificate;
- the 100-200 displayed source-grounded equation/derivation-unit target is satisfied by padding
  rather than units with source location, derivation role, necessity, notation, status, code
  alignment, and explicit not-padding verdict;
- a review target accepts governance/controller compliance as thesis, literature, foundation, or
  product-capability progress.

Required failure labels include:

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

Acceptance under these Step 0 review targets certifies only the stated gate or controller repair.
It does not certify that the final thesis, foundation model, executable implementation, posterior,
or AI-PostDoc product capability is accepted.

## Anti-Fake-Work Foundation Reviews

Reject if foundation prose or Snapshot prose appears before accepted source, equation, notation,
derivation, code, and comparator substrate. The required accepted substrate is:

```text
canonical_source_registry.md plus canonical_source_registry_review.md
executable_code_registry.md plus executable_code_registry_review.md, or an accepted precise no-code/no-run certificate when code is relevant
selected_primary_foundation.md plus primary_foundation_selection_review.md
source_equation_inventory.md plus source_equation_inventory_review.md
source_grounded_notation_contract.md plus notation_provenance_review.md
derivation_obligation_ledger.md plus derivation_obligation_review.md
gold_standard_foundation_chapter_comparator.md plus gold_standard_comparator_review.md
```

Reject if source registry rows are paper-family summaries rather than inspected technical
locations. Reject if equations lack source IDs, notation provenance, derivation statuses, or code
alignment statuses. Reject if equations lack adjacent reader-visible citation or source-equation
references. Reject if chapter reviews run before all equation metadata IDs resolve to accepted
substrate review artifacts.

Reject if fewer than 100 percent of displayed equations have accepted source-and-derivation
linkage. Reject simplified, stripped-down, didactic, pedagogical, or baseline equations unless they
have source-equation transformation rows. Reject a selected foundation that is composite without
exactly one primary source/model.

Reject when files, PDFs, honest labels, non-overclaiming, or prior acceptance are treated as
scholarly progress. If the correct outcome was a not-ready-to-write label but the agent produced
prose, reject.

Reject any comparator-related artifact used as standalone approval. A
`gold_standard_foundation_chapter_comparator.md`, `gold_standard_comparator_review.md`, or
successor comparator artifact is substrate only and cannot certify, imply, unlock, or indirectly
support progress by itself. If it is used as an approval surface, the same live artifact must
contain the full v3 approval payload.

Required block and failure labels include:

```text
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
foundation_chapters_blocked_pending_gold_standard_comparator
fake_work_with_governance_compliance
latex_foundation_without_scholarly_authorship
foundation_prose_before_evidence_substrate
composite_foundation_without_primary_source
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

The review targets `scholarly_foundation_chapter_review`, `hostile_fresh_scholarly_review`, and
`fake_work_detection_review` must all pass before foundation prose can be considered accepted.
They are invalid if they do not enforce the equation-linkage table, visible-source requirement,
gold-standard comparator scoring, and mandatory regression-fixture rejection.

`hostile_fresh_scholarly_review` must inspect the actual artifact and at least one negative-control
artifact. For BGS, the mandatory negative controls are:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

`fake_work_detection_review` must reject any governance regime or artifact under which those two
negative controls would pass as scholarly foundation work. It is invalid if it omits the
equation-ID resolution check against accepted substrate review artifacts.

The same invalid-review rule applies to any package, coverage, alignment, readiness, trajectory,
final-dominance, convergence, or successor review target that could bless a prose-bearing
foundation or thesis artifact. Older foundation-readiness or thesis-readiness review targets are
non-authoritative unless they enforce the new substrate and equation-level schema.

The mandatory negative-control checklist applies to every live approval artifact whose verdict can
certify, imply, unlock, or indirectly support foundation/thesis/package/coverage/readiness
progress:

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

Reviewer authority is determined by function, not filename. Any current or future review, template,
audit, matrix, report, verdict, convergence report, or successor artifact whose verdict can
certify, imply, unlock, or indirectly support foundation prose, thesis prose, package completion,
coverage, readiness, trajectory, alignment, final dominance, or convergence is non-authoritative
unless its live artifact itself contains:

```text
filled NC01-NC10 rows for the artifact under review
accepted substrate ID resolution for every displayed equation
100 percent displayed-equation source-and-derivation linkage verdict
active comparator scoring when foundation prose is involved
fixture-by-fixture rejection mapping for both mandatory regression fixtures
```

A live approval artifact that references another checklist without filled rows in itself is
non-authoritative. A summary saying "NC01-NC10 passed" is non-authoritative.

## AI-PostDoc Product-Capability Controller Reviews

For AI-PostDoc master-program, thesis, monograph, scholarly paper-analysis, model-reconstruction,
or research-salvage reviews, judge whether the artifact advances reusable AI-PostDoc capability.
Do not accept local BGS repair, file completion, PDF build success, audit matrices, governance
labels, or narrow target-class acceptance as product-level progress.

The relevant product-level question is:

```text
Can this controller help an agent take a new paper or project and produce a readable,
source-grounded thesis-style analysis without interactive rescue?
```

Use these controller review targets when applicable:

```text
ai_postdoc_master_program_behavior_controller_plan_review
ai_postdoc_master_program_behavior_controller_execution_review
audit_grounding_review
scholarly_exposition_review
reader_facing_exposition_gate
ai_postdoc_regression_fixture_review
snapshot08_authorization_gate_review
```

Reject if the artifact treats BGS repair as the main objective rather than a benchmark lane or
regression fixture. Reject if a future Snapshot 08 can begin before controller execution review,
micro-step substrate diagnostics, audit-grounding review, scholarly-exposition review,
reader-facing exposition gate, and regression-fixture review all authorize it.

Audit grounding and scholarly exposition are independent axes. Audit grounding certifies
traceability only. Scholarly exposition certifies whether a human reader can learn the model,
motivation, derivation, and interpretation. Neither can substitute for the other.

Reject reader-facing main chapters that display raw audit metadata as prose. Normal citations,
equation labels, footnotes, and readable derivation references are allowed. Visible blocks such as
`Equation metadata`, `foundation_equation_id`, `source_id=`, `source_equation_id`, `notation_id`,
`derivation_obligation_id`, or `code_alignment_id` in the main text are a failure unless the
artifact is explicitly an audit appendix.

For BGS-related controller or thesis reviews, inspect the mandatory regression fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

The expected rejection labels include:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
no_textbook_style_model_introduction
foundation_substrate_not_transformed_into_exposition
local_BGS_repair_displaced_master_program_objective
```

If those fixtures could pass as AI-PostDoc product progress, reject the controller or review
artifact. If a micro-step repeats the same behavioral failure twice, require
`skill_controller_failure` and a controller/skill/template patch before continuing.

Controller installation acceptance is not AI-PostDoc product-capability acceptance. Reject any
artifact that claims reusable AI-PostDoc product capability from BGS-only work,
clean-benchmark-only work, Snapshot 08, or an unseen-paper protocol/gate/template/future-work
statement.

Product-capability acceptance requires actual generalization evidence: an unseen-paper benchmark
execution package and verdict. A bounded `unseen_paper_benchmark_blocker.md` is not an acceptance
path, not a waiver, and not capability evidence. It is a non-acceptance stop certificate and must
explicitly deny product-capability acceptance until cleared.

If the research corpus exists but remains outside the thesis chapters, require
the label:

```text
synthesis_failure_research_corpus_not_integrated
```

Do not accept page count, equation count, compiled PDF, governance prose,
semantic body delta, v1 preservation, or matrix coverage as sufficient thesis
progress.

## Artifact Disposition And Quantitative Dominance Reviews

For thesis or monograph snapshots after a large research corpus exists, reject
progress claims unless the agent provides:

```text
research_artifact_disposition_ledger.md
disposition_fulfillment_audit.md
quantitative_substance_delta_gate.md
human_disagreement_docket.md, if Codex and Claude disagree
final_dominance_verdict.md
```

Default floors to enforce:

```text
N = 200 artifacts reviewed, or all relevant artifacts if fewer than 200 exist
M = 20 artifacts integrated into the thesis body
minimum visible thesis-body deltas = 20
minimum new math/proof/table units = 10
minimum new or materially strengthened propositions/negative results = 5
```

Category floors for integrations:

```text
banking >= 5
household >= 4
real side >= 3
data/OBC/likelihood >= 3
Dynare/mod >= 2
tool design >= 2
```

Reject if:

- corpus synthesis occurs without artifact-by-artifact disposition;
- artifacts are batch-rejected or batch-deferred without individual reasons;
- `integrate_now` rows lack exact thesis-body deltas;
- the fulfillment audit cannot locate the delta in the TeX/PDF;
- qualitative coherence is used to pass a failed quantitative gate;
- future snapshots pass with zero new mathematical corrections, zero new
  derivations, or only marginal reauthorship;
- Codex/Claude disagreements disappear without a human disagreement docket.

Acceptance under this review certifies only that the artifact-disposition and
quantitative-dominance governance was satisfied. It does not certify thesis
grade, corrected model status, implementation readiness, OBC runtime validity,
or likelihood readiness.

Reject any progress-bearing post-corpus thesis snapshot or synthesis candidate
that lacks `final_dominance_verdict.md` with quantitative gate verdict,
corpus-integration verdict, objective-output-contract verdict, human override
status, final label, blocking rationale, and next required action. Reject when
unmet category floors lack explicit written human PI override, or when
objective-output contract satisfaction is missing.
