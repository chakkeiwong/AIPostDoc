# Thesis-Trajectory Checkpoint Protocol

Date: 2026-05-20

## Purpose

Prevent a long AI-PostDoc run from accumulating valid local artifacts while failing to improve the
reader-facing thesis.

This protocol is now subordinate to the AI-PostDoc product-capability controller for master-program
case studies. The checkpoint is not merely a BGS thesis repair mechanism. It is a benchmark
instrument for testing whether an AI-PostDoc agent can produce readable, source-grounded
thesis-style analysis without interactive rescue.

The governing question is:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

## Trigger

Every 50 valid research operations in a serious run.

Also trigger before:

- Phase 10 synthesis;
- final stop certificate;
- final user-facing answer after a long run;
- any claim that a partial thesis candidate improved.

## Required Snapshot Package

```text
thesis_snapshot_NN/
  thesis_snapshot_NN.tex
  thesis_snapshot_NN.pdf
  diff_against_previous_snapshot.md
  research_artifact_disposition_ledger.md
  disposition_fulfillment_audit.md
  quantitative_substance_delta_gate.md
  human_disagreement_docket.md, if Codex and Claude disagree
  final_dominance_verdict.md
  chapter_gap_matrix.md
  claim_registry_delta.md
  thesis_readiness_audit.md
  thesis_trajectory_review.md
  scoring_feedback.md
  build_log.txt
```

## Snapshot Requirements

- Update the current best thesis-shaped LaTeX source.
- Do not create a new log-shaped synthesis unless the current best source is unavailable; if so,
  write a `no_current_thesis_base_certificate`.
- Compile a PDF.
- Compare against the previous current-best thesis source/PDF and write
  `diff_against_previous_snapshot.md`.
- Identify changed chapters.
- Identify thesis-blocking gaps closed, narrowed, unchanged, or newly discovered.
- Identify claim-status changes: proved, cited, diagnostic, conjecture, review debt, blocked.
- Identify exact child work needed for the next checkpoint.

## Foundation-Building Gate

Before a post-corpus thesis snapshot can claim progress, it must establish or cite a foundation
spine. Snapshot authorship begins from the closest standard model, not from the research ledger.

This gate is autonomous. After a literature/code survey, a serious AI-PostDoc should trigger
foundation authorship without waiting for a user prompt. If the user asks to continue thesis
synthesis and the foundation package is missing, the controller must emit:

```text
foundation_autonomy_interrupt
```

and redirect the next action to foundation construction unless the user explicitly says to skip it.

The generic foundation package must include:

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
`bgs_extension_map.md`, and `foundation_review.md` may be used only as aliases, optional
supplemental files, migration notes, or project-specific examples. They are not sufficient as the
foundation package unless the generic files above are present or explicitly crosswalked.

The foundation candidate registry must search and score standard papers/code by:

- closeness to the target mechanism;
- existence and quality of a Dynare `.mod` or equivalent executable implementation;
- availability of derivations and notation;
- whether the project-specific variation can be cleanly separated from the baseline;
- suitability as a teaching spine for a macro-finance reader with no pilot history.

For the BGS case, the foundation target is a standard DSGE/New Keynesian ZLB or occasionally
binding constraint model with derivations and a good `.mod` file before QE/BGS-specific extensions
are introduced. Banking or QE papers may be extension foundations, but they cannot substitute for a
clean baseline unless they provide the best teachable no-QE spine or explicitly justify why no such
spine is appropriate.

Each later research-corpus integration must map to a foundation element:

```text
canonical_equation
derivation_step
notation_item
baseline_mod_block
observation_contract
constraint_or_OBC_semantics
explicit_extension_gap
```

If a snapshot integrates artifacts without this model spine, it must be labeled:

```text
artifact_disposition_without_foundational_model_spine
```

This label is a thesis-authorship failure even when page count, equation count, artifact count, or
review acceptance improves. It means the output is still a logbook or dossier rather than a
self-contained foundation-plus-extension monograph.

The foundation gate is accepted only if it produces or contracts both:

- reader-facing LaTeX foundation chapters that teach the canonical model, notation, derivations,
  equilibrium, and project-extension map;
- executable baseline discipline: a baseline `.mod`/code file, an externally cited baseline code
  file with exact path/URL and access date, or a precise no-mod/no-run certificate.

It must also produce `source_latex_code_alignment_matrix.md`, mapping source equations/claims to
foundation-chapter locations and, when code is relevant, to baseline `.mod`/code blocks or a
precise no-code/no-run certificate.

The default foundation coverage floors are:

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

If these floors or required files fail without an explicit written PI override, the snapshot must
be labeled:

```text
canonical_foundation_coverage_failed
```

Additional failure labels:

```text
literature_survey_without_foundation_authorship
latex_foundation_without_code_alignment
```

A literature survey alone is not a foundation. LaTeX chapters without code/model alignment, or a
precise no-code/no-run certificate when code is relevant, are not a foundation. Code/model files
without source-to-LaTeX alignment are not a foundation. Page count, equation count, artifact count,
PDF compilation, or Claude acceptance under another target class cannot substitute for this gate.

The independent review target for this gate is:

```text
canonical_foundation_alignment_review
```

## AI-PostDoc Product-Capability Controller Gate

For AI-PostDoc master-program tasks, the thesis checkpoint must serve reusable agent capability.
BGS is a benchmark lane and regression fixture unless the PI explicitly requests local-only repair.

The controller sequence is:

```text
source registry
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

Each step must pass a micro-step diagnostic before the next step can begin. If the same behavioral
failure repeats twice, record `skill_controller_failure` and patch the controller, skill, or
template before continuing.

Reader-facing thesis chapters must not display raw audit metadata as prose. Normal citations,
equation labels, footnotes, and readable derivation references are allowed. Raw fields such as
`Equation metadata`, `foundation_equation_id`, `source_id=`, `source_equation_id`,
`notation_id`, `derivation_obligation_id`, or `code_alignment_id` belong in sidecars, appendices,
alignment matrices, or TeX comments. If they appear in the main thesis body, the
reader-facing exposition gate fails unless the artifact is explicitly an audit appendix.

Every serious scholarly output must pass both:

```text
audit_grounding_review
scholarly_exposition_review
```

Audit grounding certifies traceability only. Scholarly exposition certifies reader-facing
academic usability only. Neither review can substitute for the other.

Mandatory BGS regression fixtures:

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

Snapshot 08 is not authorized by foundation-package acceptance, PDF compilation, audit metadata,
or Claude acceptance under a narrow target. It requires an explicit `snapshot08_authorization_gate`
verdict of `AUTHORIZED` after controller execution acceptance, micro-step substrate acceptance,
audit-grounding acceptance, scholarly-exposition acceptance, reader-facing exposition gate
passage, and regression fixture rejection.

Snapshot 08 is a BGS benchmark artifact, not reusable AI-PostDoc product-capability acceptance.
Controller installation acceptance and product-capability acceptance are distinct. Product
capability requires actual generalization evidence: an unseen-paper benchmark execution package
with a verdict. A protocol, gate, template, future-work statement, BGS-only success,
clean-benchmark-only success, Snapshot 08, or blocker file cannot certify product capability. A
bounded `unseen_paper_benchmark_blocker.md` is a non-acceptance stop certificate only and must
deny product-capability acceptance until cleared.

### Anti-Fake-Work Pre-Prose Substrate Gate

Before a foundation package, thesis snapshot, monograph chapter, or progress-bearing synthesis can
write foundation-like prose, the pre-prose evidence substrate must be complete and individually
accepted:

```text
canonical_source_registry.md/canonical_source_registry_review.md
executable_code_registry.md/executable_code_registry_review.md or accepted precise no-code/no-run certificate
selected_primary_foundation.md/primary_foundation_selection_review.md
source_equation_inventory.md/source_equation_inventory_review.md
source_grounded_notation_contract.md/notation_provenance_review.md
derivation_obligation_ledger.md/derivation_obligation_review.md
gold_standard_foundation_chapter_comparator.md/gold_standard_comparator_review.md
```

This gate precedes and controls `foundation_chapters.tex`, `thesis_snapshot_NN.tex`, and any
foundation-like prose in Markdown artifacts. Missing substrate or missing acceptance means the
correct result is a not-ready-to-write label, not compact foundation exposition.

Every displayed equation in foundation chapters or thesis snapshots must have a LaTeX label and
nearby machine-readable metadata exposing `foundation_equation_id`, `source_id`,
`source_equation_id` or exact source location, `notation_ids`, `derivation_obligation_id`,
`derivation_status`, `code_alignment_id` when relevant, and `code_alignment_status`. Every
nontrivial displayed equation must also have adjacent reader-visible citation or source-equation
reference. Reviews are invalid unless those IDs resolve to accepted substrate review artifacts.

The selected primary foundation must be exactly one source/model and controls the required equation
inventory and comparator scope. Composite foundations without a primary source/model fail closed.

Files, PDFs, honest labels, non-overclaiming, and prior review acceptance do not count as scholarly
foundation progress without row-level source, equation, notation, derivation, and code evidence.

Comparator artifacts are substrate only. A `gold_standard_foundation_chapter_comparator.md`,
`gold_standard_comparator_review.md`, or successor comparator artifact cannot certify, imply,
unlock, or indirectly support foundation/thesis/package/coverage/readiness progress by itself. If a
comparator-related artifact is used as an approval surface, that same live artifact must contain
the full v3 approval payload.

Older foundation-readiness or thesis-readiness reviews are non-authoritative unless they enforce
this substrate and equation-level schema. The 2026-05-23 failed foundation and Snapshot 07 TeX
files are mandatory regression fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

Any future foundation or thesis readiness decision is invalid unless those two fixtures are rerun
and rejected under the new schema. Foundation package and coverage gate templates are also
non-authoritative unless they enforce NC01-NC10, 100 percent displayed-equation
source-and-derivation linkage, accepted substrate resolution, and regression-fixture rejection.

The mandatory negative-control checklist is:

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

The v3 universal approval-surface rule applies by function, not filename. Any artifact that can
certify, imply, unlock, or indirectly support foundation prose, thesis prose, package completion,
coverage, readiness, trajectory, alignment, final dominance, or convergence is non-authoritative
unless the live artifact itself contains:

```text
filled NC01-NC10 rows for the artifact under review
accepted substrate ID resolution for every displayed equation
100 percent displayed-equation source-and-derivation linkage verdict
active gold-standard comparator scoring when foundation prose is involved
fixture-by-fixture rejection mapping for both mandatory regression fixtures
```

References to an external checklist without filled rows in the live artifact are invalid. A summary
saying "NC01-NC10 passed" is non-authoritative.

## Objective-Realization Gate

A thesis checkpoint is not successful merely because the required files exist or the PDF compiles.
The checkpoint must classify itself into exactly one of:

```text
thesis_progress_snapshot
baseline_only_no_material_thesis_delta
checkpoint_failed_no_material_thesis_delta
objective_delta_blocked_pending_named_research
```

`thesis_progress_snapshot` is allowed only when the thesis body materially changes and the delta
closes or narrows at least one named thesis-blocking gap for the intended macro-finance reader.

`baseline_only_no_material_thesis_delta` is allowed only for Snapshot 00 or an explicitly declared
baseline reset. It must not be described as thesis progress. Its controller action must be to plan
the next integration operation from existing research artifacts into the thesis draft.

`checkpoint_failed_no_material_thesis_delta` is required when a progress checkpoint produces no
material thesis-body delta. A failed checkpoint may still be useful evidence, but it cannot support
Phase 10 synthesis, budget success, or a claim that the AI PostDoc program is moving in the right
direction.

`objective_delta_blocked_pending_named_research` is non-progress. It is allowed only when the agent
proves that no honest thesis-body improvement can be made without named research, evidence,
derivation, or integration work. It must name the blocking work and the next test. It cannot support
a thesis-progress claim.

`diff_against_previous_snapshot.md` must include:

- previous thesis source and PDF path;
- current thesis source and PDF path;
- changed files;
- changed chapters or sections;
- approximate pages affected when available;
- separate TeX inspection evidence, including body-versus-metadata classification;
- separate PDF inspection evidence, including whether reader-facing body content changed;
- reader-facing concepts newly explained or clarified;
- thesis-blocking gaps closed, narrowed, unchanged, or newly discovered;
- claim-status deltas;
- final outcome label from the four labels above.

The hard veto is:

```text
No material thesis-body delta means no thesis-progress credit.
```

## Review Target

```text
thesis_trajectory_review
```

The critic must review as a skeptical macro-finance dissertation examiner. Acceptance under this
target does not imply thesis grade. It only certifies trajectory.

## Required Critic Questions

1. Can this become a self-contained academic monograph for a macro-finance reader with no pilot
   history?
2. Did the last 50 operations materially improve the thesis draft?
3. What can that reader understand now that they could not understand in the previous snapshot?
4. Which pages, chapters, or sections changed?
5. Which named thesis-blocking gap was closed or narrowed?
6. Which chapters remain non-chapters under the thesis governance?
7. Did the run produce local artifacts without thesis trajectory movement?
8. Which branch scores should increase, decrease, split, park, or prune?
9. What exact child work is required before the next checkpoint?

If the critic cannot identify a new reader-facing understanding, a changed section, and a narrowed
thesis-blocking gap, then the checkpoint is not a `thesis_progress_snapshot`.

## Research Corpus Integration Gate

For any checkpoint after a substantial research run, objective realization also requires a
`research_corpus_integration_gate`. This gate exists because Snapshot 01 changed the body while
regressing against the earlier thesis substance, and Snapshot 02 preserved the earlier thesis but
still did not synthesize the accumulated research corpus into the chapters.

A checkpoint may claim thesis progress only if it:

- preserves or explicitly supersedes the best prior thesis substance;
- integrates named findings from the research corpus into the relevant reader-facing chapters;
- includes `research_corpus_integration_delta` evidence for every major chapter affected;
- explains page-count, equation-density, or chapter-substance regressions rather than hiding them;
- distinguishes governance/framing additions from model/evidence synthesis.

Each `research_corpus_integration_delta` table must include:

```text
source_artifact_path
finding_integrated
chapter_location
claim_status_change
reader_facing_value
remaining_blocker
```

If a relevant research corpus exists but is not integrated into the thesis chapters, the checkpoint
must be labeled:

```text
synthesis_failure_research_corpus_not_integrated
```

For the BGS case, the minimum integration checklist after Stopguard300 is:

- Banking: C.75/C.77/C.71/C.76 chapter material;
- Household: C.52/C.57/SDF/labor-scale bridge material;
- Real side: C.58/C.67/C.68 candidate worlds and primitive-proof blockers;
- Data/OBC: observation contract, OBC semantics, covariance/likelihood blockers;
- Dynare: branch/badge matrix;
- Tool design: requirements tied to exact thesis blockers.

The critic must reject thesis progress if the research corpus remains outside the thesis chapters,
even if the snapshot has a material body delta or preserves an older draft.

## Artifact Disposition And Quantitative Substance Gate

For any checkpoint after a substantial research corpus exists, corpus
integration must begin with artifact-by-artifact disposition, not a general
instruction to synthesize.

Default floors:

```text
N = 200 artifacts reviewed, or all relevant artifacts if fewer than 200 exist
M = 20 artifacts integrated into thesis body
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

The disposition ledger must inspect artifacts one by one. Allowed dispositions:

```text
integrate_now
reject_not_useful_this_round
defer_blocked
duplicate_or_superseded
disputed_needs_human_decision
```

Each row must include artifact path, artifact type, chapter category, main
finding, disposition, individual reason, expected reader-facing value, exact
chapter/section target, expected thesis-body delta, Codex confidence, Claude
verdict, and final disposition. Batch rejection or batch deferral is invalid.

Every `integrate_now` row must be fulfilled in
`disposition_fulfillment_audit.md` with the final TeX location and body delta
type. Valid body delta types are paragraph, displayed equation,
proposition/lemma/negative result, proof or derivation step, table, or
claim-status change. Appendix-only rows and audit-only rows do not satisfy the
gate unless the reader-facing thesis body also changes.

The quantitative gate must compare the new snapshot against both the previous
snapshot and the best prior thesis candidate. It must report page delta, TeX
line delta, chapter/section delta, displayed-equation delta, formal
proposition/negative-result delta, proof/derivation delta, table delta, new
mathematical correction count, new derivation/proof count, new or materially
strengthened proposition/negative-result count, integrations completed, and
category-floor status.

If the snapshot fails these floors, the snapshot must be labeled:

```text
failed_substantive_thesis_dominance_or_only_marginal_reauthorship
```

Claude qualitative acceptance cannot override a failed quantitative gate. A
human PI may override the gate only with an explicit written decision.

If Codex and Claude disagree about disposition, fulfillment, gate status, or
dominance, the checkpoint must produce `human_disagreement_docket.md`. Disputed
items cannot silently disappear from the synthesis record.

Every post-corpus progress-bearing snapshot must also produce
`final_dominance_verdict.md` with:

```text
quantitative_gate_verdict
corpus_integration_verdict
objective_output_contract_verdict
human_override_status
final_label
blocking_rationale
next_required_action
```

Missing `final_dominance_verdict.md` blocks thesis-progress credit.
Unmet category floors fail closed unless there is an explicit written human PI
override. Missing objective-output contract satisfaction blocks
progress-bearing certification.

## Score Feedback Law

- Increase value for nodes that improved thesis exposition, closed a named thesis-blocking gap, or
  created exact child work needed for thesis improvement.
- Decrease value for nodes that only produced local artifacts, labels, ledgers, or review records.
- Increase uncertainty/exploration value for underexplored chapters that prevent self-contained
  exposition.
- If two consecutive snapshots fail to improve trajectory, the controller must recompute scoring,
  branch selection, depth/breadth policy, and local optimization risk.

## Stop Validity

For a serious run with at least 50 valid operations:

- missing required snapshot means stop validity fails;
- a snapshot missing `diff_against_previous_snapshot.md` means stop validity fails;
- `baseline_only_no_material_thesis_delta` may support only a baseline reset, not a progress claim;
- `checkpoint_failed_no_material_thesis_delta` may still allow continuation, but cannot support
  final synthesis or budget-success claims;
- `objective_delta_blocked_pending_named_research` may support only a named research/integration
  blocker and next-test ladder, not a progress claim;
- two consecutive failed snapshots without score/direction reconsideration means controller drift.

## Agent Self-Interruption Rule

Before reporting checkpoint success, the agent must inspect the actual thesis-source delta. If it
is satisfying the snapshot checklist while the thesis body is unchanged, it must stop and write one
of:

```text
baseline_only_no_material_thesis_delta
checkpoint_failed_no_material_thesis_delta
objective_delta_blocked_pending_named_research
```

It must then redirect the next controller action toward integration of existing research into the
thesis, unless the user explicitly requested a baseline-only checkpoint.
