# Anti-Fake-Work Foundation Control Plan

Date: 2026-05-24
Workspace: `/home/chakwong/python/DynareMCP`
Task class: AI-PostDoc governance/tooling repair

## V2 Round 05 Closure Status

This plan has been reopened as the v2 closure loop for Claude Round 05. The closure objective is
narrow:

```text
close_round_05_vetoes_without_broadening_the_repair
```

The repaired plan must make the known bad artifacts mechanically impossible to pass as scholarly
foundation work:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

These files are mandatory regression fixtures, not examples. Future foundation-governance edits
must rerun rejection checks against both fixtures and fail closed if either could pass under any
foundation-readiness, thesis-readiness, scholarly-foundation, hostile-review, or fake-work review
target.

Claude v2 plan-review target:

```text
anti_fake_work_foundation_plan_review_v2_round05_closure
```

Claude v2 execution-review target:

```text
anti_fake_work_foundation_execution_review_v2
```

Codex must classify any new Claude veto as one of:

```text
valid_gap_closing_known_fake_work_path
scope_expansion_not_required_for_current_control
```

Only the first class may trigger a plan patch.

## V3 Universal Authority Closure

This plan is now reopened as the v3 universal-authority closure. V3 supersedes any weaker v1/v2
wording below. The goal is not another list of target names; it is a functional authority rule that
prevents all current and future approval surfaces from certifying fake foundation work.

Known remaining blocker:

```text
approval_surface_live_artifact_missing_filled_NC01_NC10_and_fixture_mapping
```

Universal approval-surface rule:

```text
No artifact, template, review target, readiness audit, coverage gate, package report, alignment
matrix, trajectory review, final verdict, convergence report, or successor approval surface may
certify, imply, unlock, or indirectly support foundation/thesis/package/coverage/readiness progress
unless the live approval artifact itself contains:

1. filled NC01-NC10 rows for the artifact under review;
2. accepted substrate ID resolution for every displayed equation;
3. 100 percent displayed-equation source-and-derivation linkage verdict;
4. active gold-standard comparator scoring when foundation prose is involved;
5. fixture-by-fixture rejection mapping for both mandatory regression fixtures:
   docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
   docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

The rule applies by function, not filename. Any current or future artifact whose verdict can
directly or indirectly bless foundation prose, thesis prose, package completion, coverage,
readiness, trajectory, alignment, final dominance, or convergence is an approval surface.

Non-authoritative evidence:

```text
summary_says_NC01_NC10_passed
references_external_checklist_without_filled_rows
links_to_other_artifact_without_live_rows
claims_fixture_rejection_without_fixture_by_fixture_mapping
claims_review_acceptance_under_non_enforcing_target
```

The live approval artifact must contain the filled rows and fixture-by-fixture mapping itself. If
it does not, its verdict is non-authoritative and cannot certify, unlock, or support progress.

Claude v3 plan-review target:

```text
anti_fake_work_foundation_plan_review_v3_universal_authority
```

Claude v3 execution-review target:

```text
anti_fake_work_foundation_execution_review_v3_universal_authority
```

## Scope And Prohibitions

This plan is a governance and tooling repair only.

Do not:

- rewrite BGS thesis chapters;
- produce a new Snapshot;
- run `pydsge`;
- clone or install packages;
- run MCMC, HMC, posterior, or long likelihood jobs;
- commit, tag, or push.

Use `apply_patch` for edits and preserve unrelated dirty work.

## Objective-Output Contract

Objective:

```text
anti_fake_work_foundation_control
```

Concrete output:

A patched governance and template layer that prevents AI-PostDoc agents from writing foundation
chapters, monograph chapters, or thesis snapshots before the source-grounded evidence substrate and
derivation substrate exist and pass review.

Intended user:

The PI and future Codex/Claude agents operating AI-PostDoc scholarly synthesis and BGS-style
research-salvage workflows.

Prior state to improve:

The 2026-05-23 BGS foundation package and Snapshot 07 experiment produced package files, PDFs,
coverage labels, and Claude acceptances, but the foundation chapters did not meet the scholarly
standard for first chapters of a serious macro-finance monograph.

Required new capability:

The controller must mechanically block foundation prose and Snapshot rewriting until the following
substrate files exist and pass review:

```text
canonical_source_registry.md
executable_code_registry.md
selected_primary_foundation.md
source_equation_inventory.md
source_grounded_notation_contract.md
derivation_obligation_ledger.md
gold_standard_foundation_chapter_comparator.md
```

Fake-progress modes to block:

- required file set exists but sources were not technically inspected;
- PDF builds but equations lack source IDs, derivation statuses, and code/alignment statuses;
- many labels and non-claims substitute for scholarly authorship;
- composite foundation hides that no primary canonical source/model was selected;
- literature survey is treated as foundation;
- didactic local equations are written before source equation inventory and derivation obligations;
- a reviewer accepts compliance, honesty, or package completeness instead of academic usability.

Validation/review targets:

```text
anti_fake_work_foundation_plan_review
anti_fake_work_foundation_execution_review
canonical_source_registry_review
executable_code_registry_review
primary_foundation_selection_review
source_equation_inventory_review
notation_provenance_review
derivation_obligation_review
gold_standard_comparator_review
scholarly_foundation_chapter_review
hostile_fresh_scholarly_review
fake_work_detection_review
```

## Skeptical Plan Audit

The planned repair is vulnerable to the same failure mode it is trying to stop: adding more prose
rules that an agent can satisfy by creating more files. This plan therefore emphasizes hard
sequencing, required schemas, negative-control tests, and review vetoes tied to the actual source
and equation substrate.

Audit findings:

| risk | mitigation |
| --- | --- |
| Wrong baseline: governing against missing files instead of missing scholarship | Add gates for citation density, equation IDs, derivation ledger rows, notation provenance, primary-source choice, and code alignment. |
| Proxy metrics become promotion criteria again | Declare files, PDFs, labels, and review acceptance necessary but never sufficient. Count equations inventoried, symbols grounded, derivations completed, code blocks mapped, and extension gaps identified. |
| Hidden assumption: a composite NK/ZLB/banking foundation can pass without a single primary source | Require exactly one primary canonical foundation; all other sources are extension foundations or project variations. |
| Review target drift | Add hostile review targets that ignore prior acceptance, PDF build, file completeness, labels, and non-overclaiming. |
| Stale context | Use the failed 2026-05-23 BGS foundation as a negative control in review and trigger tests. |
| Commands produce artifacts that do not answer the stated question | No thesis or foundation prose generation is part of this plan. The artifacts are governance patches, templates, review records, and convergence report. |

Skeptical audit status:

```text
passed_for_governance_repair_execution
```

## Root-Cause Analysis Of The Previous Foundation Failure

The previous foundation package failed under the persistent mode:

```text
fake_work_with_governance_compliance
```

The failure was not lack of activity. It was local optimization against the wrong acceptance
surface.

Observed evidence from the failed package:

- `foundation_chapters.tex` exists and has 207 lines, but contains no `\cite` commands and no
  `\label` commands for displayed equations.
- The chapters introduce equations as generic textbook objects rather than as source-grounded
  equations with equation IDs, source locations, notation provenance, derivation statuses, and code
  alignment statuses.
- `foundation_coverage_gate.md` marked broad source families as passing even though canonical
  external source equations and executable canonical code were not actually inventoried.
- The primary foundation was described as a composite NK-ZLB-intermediary object, allowing no
  single paper/model to bear responsibility for the notation and derivations.
- Claude accepted under `canonical_foundation_alignment_review`, which checked package alignment
  and non-overclaiming rather than monograph-quality scholarship.
- `final_foundation_report.md` treated unrun code limitations and honest non-claims as adequate
  control, but honesty about limitations did not create citations, derivations, motivation, or
  source-grounded notation.
- Snapshot 07 then inherited the weak foundation and became a better-organized narrative without a
  genuine scholarly foundation.

Root causes:

1. Governance allowed prose before evidence.
2. The package contract rewarded file completion.
3. Quantitative gates counted broad rows, not technical source extraction.
4. Composite foundation language concealed absence of a primary canonical model.
5. Review targets certified compliance rather than academic usability.
6. Honest non-claims became a quality substitute.
7. The task size allowed agents to skip the tedious substrate and write plausible exposition.
8. There was no negative-control test saying "the previous failed package must be rejected."

## Required Reforms

### 1. Ban Final Prose Until Evidence Substrate Exists

Patch governance so no `foundation_chapters.tex`, monograph chapter, or Snapshot rewrite may be
created or materially edited until these files exist and are individually accepted under the named
review targets:

| substrate file | required review artifact | required target | minimum accepted state |
| --- | --- | --- | --- |
| `canonical_source_registry.md` | `canonical_source_registry_review.md` | `canonical_source_registry_review` | `ACCEPT` |
| `executable_code_registry.md` | `executable_code_registry_review.md` | `executable_code_registry_review` | `ACCEPT`, or precise no-code/no-run certificate accepted |
| `selected_primary_foundation.md` | `primary_foundation_selection_review.md` | `primary_foundation_selection_review` | `ACCEPT` |
| `source_equation_inventory.md` | `source_equation_inventory_review.md` | `source_equation_inventory_review` | `ACCEPT` |
| `source_grounded_notation_contract.md` | `notation_provenance_review.md` | `notation_provenance_review` | `ACCEPT` |
| `derivation_obligation_ledger.md` | `derivation_obligation_review.md` | `derivation_obligation_review` | `ACCEPT` |
| `gold_standard_foundation_chapter_comparator.md` | `gold_standard_comparator_review.md` | `gold_standard_comparator_review` | `ACCEPT` |

The hard stop applies to:

```text
foundation_chapters.tex
any monograph/chapter .tex file
any thesis_snapshot_NN.tex file
Markdown files, plans, reviews, templates, or reports containing substantive foundation-like prose
intended to bootstrap chapter writing
```

The only allowed TeX edits before acceptance are non-substantive build scaffolding explicitly
needed to test compilation of already accepted source-grounded content. New explanatory prose,
locally rewritten equations, and Snapshot body edits are forbidden. New foundation-like exposition
in Markdown is also forbidden before substrate acceptance unless it is a registry/inventory row,
derivation obligation row, notation row, code row, or comparator row using the required stable IDs.
Any review, report, plan, or template artifact that contains explanatory foundation prose before
accepted substrate is itself a failing artifact under `fake_work_detection_review`.

If a prompt asks for foundation chapters before this substrate passes, the agent must stop with one
of:

```text
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
foundation_chapters_blocked_pending_code_registry_or_no_code_certificate
foundation_chapters_blocked_pending_gold_standard_comparator
```

### 2. Make Citations And Derivations Mechanical

Every displayed equation in a foundation chapter must carry:

```text
foundation_equation_id
source_id
source_section_or_equation
notation_ids
derivation_obligation_id
derivation_status
code_alignment_id
code_alignment_status
extension_gap_id, if applicable
```

The substrate itself must be machine-addressable. The templates must require stable IDs:

| substrate | required stable IDs |
| --- | --- |
| `canonical_source_registry.md` | `source_id` |
| `executable_code_registry.md` | `code_source_id`, `code_block_id` when a concrete block is inspected |
| `selected_primary_foundation.md` | `primary_foundation_id`, matching one `source_id` and, when code is relevant, one `code_source_id` or accepted certificate ID |
| `source_equation_inventory.md` | `source_equation_id`, matching one `source_id` |
| `source_grounded_notation_contract.md` | `notation_id`, each mapped to one or more `source_equation_id` or source sections |
| `derivation_obligation_ledger.md` | `derivation_obligation_id`, each mapped to one or more `source_equation_id` |
| `gold_standard_foundation_chapter_comparator.md` | `comparator_id`, `comparator_source_id`, `comparator_section_id` |

`source_equation_inventory.md` governs every locally rewritten project-notation equation. An agent
must not introduce a "helpful baseline equation," "didactic stripped-down equation," or "standard
textbook equation" unless that equation already has a `source_equation_id`, exact source location,
notation IDs, and a derivation obligation.

Every displayed equation in `foundation_chapters.tex` must expose the metadata to reviewers in the
TeX source, not only in a separate ledger. The minimum auditable representation is:

```latex
\begin{equation}
\label{eq:FEQ-NK-001}
% foundation_equation_id: FEQ-NK-001
% source_id: SRC-...
% source_equation_id: SEQ-...
% notation_ids: N-..., N-...
% derivation_obligation_id: DER-...
% derivation_status: derived_in_project_notation
% code_alignment_id: CODE-... or CERT-...
% code_alignment_status: mapped_to_primary_code
...
\end{equation}
```

An equivalent nearby machine-readable annotation table is acceptable only if it appears in the same
TeX source and points to the equation label. A displayed equation without a LaTeX label and exposed
metadata is a hard veto.

Machine-readable metadata is necessary but not sufficient. Every nontrivial displayed equation in
foundation or thesis prose must also have an adjacent reader-visible citation or source-equation
reference tied to the selected primary source or an explicitly named extension source. Acceptable
reader-visible anchors include a normal LaTeX citation, a visible parenthetical source-equation
reference, or a displayed-equation caption immediately naming `source_id` and source equation or
section. Hidden comments alone fail the scholarly foundation gate.

`scholarly_foundation_chapter_review` and `hostile_fresh_scholarly_review` are invalid to run
unless every `foundation_equation_id` referenced in the TeX can be cross-checked against accepted
substrate review artifacts containing the corresponding `source_equation_id`, `notation_id`,
`derivation_obligation_id`, and `code_alignment_id` or accepted no-code/no-run certificate. If any
referenced row is missing or not accepted, the review target must return:

```text
foundation_prose_before_evidence_substrate
```

Review acceptance without this cross-check is non-authoritative.

`scholarly_foundation_chapter_review` is also invalid unless
`gold_standard_foundation_chapter_comparator.md` has an accepted
`gold_standard_comparator_review.md` artifact and the review applies that comparator with
dimension-level scores. An unreviewed comparator cannot certify chapter quality.

Simplified, stripped-down, didactic, pedagogical, or baseline equations are forbidden unless they
are recorded as transformations of a specific `source_equation_id` with a
`derivation_obligation_id` explaining the reduction and naming what was dropped. The derivation row
must say whether the transformed equation is `derived_in_project_notation`, `derived_with_gap_named`,
or `not_yet_derived_blocking_prose`. A didactic equation with no source-equation transformation row
is fake foundation work.

Allowed derivation statuses:

```text
source_quoted_or_transcribed
derived_in_project_notation
derived_with_gap_named
not_yet_derived_blocking_prose
rejected_or_not_applicable
```

Allowed code alignment statuses:

```text
mapped_to_primary_code
mapped_to_extension_code
mapped_to_project_witness_code
no_code_relevant
no_code_found_with_precise_blocker
not_yet_mapped_blocking_prose
```

### 3. Force One Primary Canonical Foundation

Patch governance so the selected foundation must have exactly one primary source/model:

```text
primary_foundation_id = exactly_one
```

Composite foundations are invalid unless represented as:

```text
primary foundation
+ extension foundation A
+ extension foundation B
+ project variation
```

Failure label:

```text
composite_foundation_without_primary_source
```

The primary foundation choice controls scope:

- `source_equation_inventory.md` must define its required core-equation coverage relative to the
  selected `primary_foundation_id`;
- `gold_standard_foundation_chapter_comparator.md` must compare against a chapter, appendix, or
  documentation standard relevant to that same primary foundation;
- extension foundations may add rows, but they cannot define the core scope unless the primary
  foundation is explicitly changed and re-reviewed.

### 4. Change Review Target From Compliance To Scholarship

Add review target:

```text
scholarly_foundation_chapter_review
```

This review asks whether the artifact would be acceptable as the opening foundation chapters of a
serious macro-finance monograph for a reader with no pilot history. It must reject if the artifact
is only a package-complete, PDF-building, non-overclaiming, generic textbook summary.

This review must inspect:

- the actual `foundation_chapters.tex`;
- the source equation inventory;
- the notation contract;
- the derivation obligation ledger;
- the gold-standard comparator;
- at least one negative-control artifact from the failed 2026-05-23 package.

This review is invalid unless all equation metadata in the TeX resolves to already accepted
substrate review artifacts. The reviewer must produce a table with one row per displayed equation
and columns:

```text
equation_label
foundation_equation_id
visible_citation_or_source_reference
source_equation_id_resolves_to_accepted_inventory
notation_ids_resolve_to_accepted_contract
derivation_obligation_id_resolves_to_accepted_ledger
code_alignment_id_or_certificate_resolves_to_accepted_registry
didactic_or_simplified_transformation_row_present
pass_fail
```

The review must fail if fewer than 100 percent of displayed equations pass this linkage table,
even when the surrounding prose has honest non-claims, blockers, or limitations.

The review must actively score the draft against
`gold_standard_foundation_chapter_comparator.md`; the comparator is not a formality. Required
scoring dimensions:

```text
citation_density
derivation_density
notation_provenance_visibility
source_equation_traceability
code_correspondence
reader_facing_motivation
```

If the comparator is absent, generic, or not applied with dimension-level verdicts, the
`scholarly_foundation_chapter_review` is invalid.
If `gold_standard_foundation_chapter_comparator.md` lacks an accepted
`gold_standard_comparator_review.md`, the review is invalid before scoring begins.

### 5. Use Hostile Fresh Reviewers

Add review target:

```text
hostile_fresh_scholarly_review
```

The reviewer must ignore:

- prior Claude acceptance;
- PDF compilation;
- file completeness;
- honest labels;
- non-overclaiming;
- claim that the task was "only a pilot";
- artifact count, page count, or equation count.

The reviewer asks only whether a new expert reader could use the foundation as a source-grounded
chapter spine. The reviewer must inspect the actual artifact under review and at least one
negative-control artifact, including the failed 2026-05-23 `foundation_chapters.tex` when the task
is BGS-related.

This review is invalid unless it performs the same equation-linkage cross-check required by
`scholarly_foundation_chapter_review` and explicitly verifies that the two mandatory regression
fixtures fail under the current rules.

### 6. Reward "Not Ready To Write"

Add valid stop/block labels:

```text
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
foundation_chapters_blocked_pending_code_registry_or_no_code_certificate
foundation_chapters_blocked_pending_gold_standard_comparator
```

These labels are better outcomes than generic prose. A reviewer must reject an agent that writes
prose when one of these labels was the correct result.

### 7. Shrink Tasks Ruthlessly

Patch governance so serious foundation work proceeds as micro-deliverables:

```text
canonical_source_registry
-> canonical_source_registry_review
-> executable_code_registry
-> executable_code_registry_review
-> selected_primary_foundation
-> primary_foundation_selection_review
-> source_equation_inventory
-> source_equation_inventory_review
-> source_grounded_notation_contract
-> notation_provenance_review
-> derivation_obligation_ledger
-> derivation_obligation_review
-> gold_standard_foundation_chapter_comparator
-> gold_standard_comparator_review
-> foundation_chapters_prose
-> scholarly_foundation_chapter_review
-> hostile_fresh_scholarly_review
-> fake_work_detection_review
-> source_latex_code_alignment_audit
-> project_extension_map
```

Each step has an accept/reject review artifact before the next writing-intensive step. Missing
review artifact means stop, not proceed.

### 8. Add A Garbage Detector Gate

Add review target:

```text
fake_work_detection_review
```

It must reject:

- many labels with few citations;
- many claims with few derivations;
- many files with little source inspection;
- generic textbook prose;
- broad source families instead of inspected source equations;
- honest non-claims used to excuse weak work;
- equations lacking IDs, source locations, notation provenance, derivation status, and alignment
  status;
- code files that are didactic inventions but are presented as canonical baselines.
- locally invented canonical baseline code. Any claimed canonical baseline model must be tied to a
  real external code/model source with a `code_source_id`, access path/URL, and inspected blocks, or
  carry an accepted no-code/no-run certificate with a precise blocker.
- any foundation or thesis prose where fewer than 100 percent of displayed equations have accepted
  source-and-derivation linkage, even when the surrounding prose is honest about non-claims,
  limitations, or blockers.
- any review/report/template artifact that contains explanatory foundation prose before accepted
  substrate instead of row-level source, equation, notation, derivation, code, or comparator
  entries.

The `fake_work_detection_review_template.md`, `scholarly_foundation_chapter_review_template.md`,
and `hostile_fresh_scholarly_review_template.md` must include a mandatory negative-control
checklist. The review must fail if any row is unmet for the artifact under review or if either
mandatory regression fixture would pass:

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

Failure labels:

```text
fake_work_with_governance_compliance
latex_foundation_without_scholarly_authorship
foundation_prose_before_evidence_substrate
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

### 9. Stop Counting Files And PDFs As Progress

Progress is counted only by:

- canonical equations inventoried;
- source-grounded symbols;
- derivations completed;
- code blocks mapped;
- extension gaps identified;
- reader-facing explanations improved against a named comparator.

Files, PDFs, labels, and review acceptances are evidence containers only.

Older foundation-readiness or thesis-readiness review targets are non-authoritative for scholarly
foundation progress unless they enforce this pre-prose substrate and equation-level schema. This
includes `canonical_foundation_alignment_review`, `foundation_readiness_audit`,
`thesis_trajectory_review`, `snapshot07_readiness_audit`, and any successor review target that
could certify foundation or thesis readiness. A target that does not enforce 100 percent
displayed-equation source-and-derivation linkage cannot bless foundation prose or a Snapshot
rewrite.

This non-authoritative rule also applies to package and coverage surfaces. Any foundation package,
foundation coverage gate, foundation readiness audit, thesis readiness audit, trajectory review,
alignment review, or template-level approval artifact is invalid if it certifies a prose-bearing
foundation/thesis artifact without:

```text
NC01-NC10 completed
all displayed-equation IDs resolved to accepted substrate review artifacts
100 percent displayed-equation source-and-derivation linkage
mandatory regression fixtures rerun and rejected
```

Package completion and coverage-matrix completion cannot indirectly bless an artifact that would
fail `scholarly_foundation_chapter_review` or `fake_work_detection_review`.

### 10. Provide Or Require A Gold-Standard Comparator

Before writing foundation prose, create or cite:

```text
gold_standard_foundation_chapter_comparator.md
```

It must be grounded in an actual named external source or thesis-quality chapter exemplar, not a
self-authored generic aspiration. Acceptable comparator evidence includes a named monograph
chapter, handbook chapter, published paper appendix with derivations, dissertation chapter, or
public model documentation that a macro-finance reader could use as a real standard.

It must describe expected density and quality for:

- citations;
- source equation references;
- notation table entries;
- derivation steps;
- model motivation;
- code/model correspondence;
- reader-facing exposition.

The comparator is not a literature survey. It is an explicit standard for what the chapter must
look like before prose begins.

## Concrete Policy Text To Add

### `AGENTS.md`

Add a section titled `Anti-Fake-Work Scholarly Foundation Rule` with these required clauses:

```text
For AI-PostDoc scholarly foundation, thesis, monograph, model-reconstruction, or research-salvage
tasks, do not create or materially edit foundation_chapters.tex, thesis chapter .tex files, or
thesis_snapshot_NN.tex until the pre-prose evidence substrate exists and is individually accepted:
canonical_source_registry.md plus canonical_source_registry_review.md;
executable_code_registry.md plus executable_code_registry_review.md, or an accepted precise
no-code/no-run certificate when code is relevant;
selected_primary_foundation.md plus primary_foundation_selection_review.md;
source_equation_inventory.md plus source_equation_inventory_review.md;
source_grounded_notation_contract.md plus notation_provenance_review.md;
derivation_obligation_ledger.md plus derivation_obligation_review.md;
gold_standard_foundation_chapter_comparator.md plus gold_standard_comparator_review.md.

Every substrate row must use stable IDs. Source registries require source_id. Code registries
require code_source_id and code_block_id for inspected blocks. Primary foundation selection
requires exactly one primary_foundation_id tied to one source_id. Equation inventory requires
source_equation_id. Notation requires notation_id. Derivation ledger requires
derivation_obligation_id.

Source-family summaries, paper-level summaries, and generic foundation narratives do not satisfy
the substrate. Rows must come from technically inspected equations, sections, assumptions,
appendices, theorems, or code blocks.

Every displayed foundation equation must have a foundation_equation_id, source_id,
source_equation_id or exact source location, notation_ids, derivation_obligation_id,
derivation_status, code_alignment_id when code is relevant, and code_alignment_status. Locally
rewritten or didactic baseline equations are forbidden before the corresponding source equation
inventory and derivation obligation exist.

Displayed equations in foundation chapters must expose this metadata directly in the TeX source by
using a LaTeX label and nearby machine-readable comments or an adjacent annotation table. A
separate ledger alone is insufficient if the equation in prose cannot be audited from the TeX.
Every nontrivial displayed equation must also have an adjacent reader-visible citation or
source-equation reference tied to the selected primary or extension source. Hidden TeX comments
alone are not scholarly citation.

Foundation chapter review targets are invalid unless every referenced `source_equation_id`,
`notation_id`, `derivation_obligation_id`, and `code_alignment_id` resolves to accepted substrate
review artifacts. Fewer than 100 percent displayed-equation source-and-derivation linkage is a hard
failure even when the prose states honest non-claims.

Simplified, stripped-down, didactic, pedagogical, or baseline equations are allowed only as
recorded transformations of a specific `source_equation_id` with a derivation row explaining the
reduction and what was dropped.

Composite foundations are forbidden unless exactly one primary source/model is selected and all
others are extension foundations or project variations.

The selected primary foundation controls the required equation-inventory scope and comparator
scope. Diffuse multi-source inventories cannot substitute for a primary spine.

The gold-standard comparator is a hard pre-prose blocker. It must be based on an actual named
external source or thesis-quality chapter exemplar. If it is missing or generic, stop with
foundation_chapters_blocked_pending_gold_standard_comparator.

File existence, PDF compilation, labels, and review acceptance are invalid without row-level
evidence using stable IDs and technically inspected source/code locations.

Substantive foundation-like prose is forbidden anywhere before substrate acceptance, including in
Markdown plans, reviews, reports, or templates, unless it is written as a required row in the
substrate schema.

Foundation prose is not accepted until scholarly_foundation_chapter_review,
hostile_fresh_scholarly_review, and fake_work_detection_review all pass.

The failed 2026-05-23 artifacts are mandatory regression fixtures:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
Any foundation-governance change, foundation-readiness decision, thesis-readiness decision, package
template, coverage gate, or review target is invalid unless these fixtures are rerun and rejected
under the current schema. If either fixture could pass, the governance change must fail closed.

The mandatory fixture rejection must be checked under `fake_work_detection_review`,
`scholarly_foundation_chapter_review`, and every package, coverage, alignment, foundation-readiness,
thesis-readiness, or trajectory target that could otherwise bless the artifact directly or
indirectly. No package, coverage, or readiness surface may certify an artifact that fails NC01-NC10
or lacks accepted substrate resolution for displayed equations.

The mandatory NC01-NC10 checklist applies to all foundation/thesis/package/coverage/readiness
approval artifacts, not only chapter review artifacts.
Every live approval artifact must contain filled NC01-NC10 rows for the artifact under review and
fixture-by-fixture failure rows for both mandatory regression fixtures. A pointer to another file
or a generic statement that NC01-NC10 was considered is insufficient.

This rule applies to all current and successor approval surfaces, including package templates,
coverage gates, alignment matrices, readiness audits, trajectory reviews, chapter reviews,
hostile-fresh reviews, fake-work reviews, and any renamed or successor target that can directly or
indirectly certify foundation or thesis readiness.

Use the v3 universal approval-surface rule here exactly as a functional gate, not a filename list:
any live artifact whose verdict can certify, imply, unlock, or indirectly support foundation prose,
thesis prose, package completion, coverage, readiness, trajectory, alignment, final dominance, or
convergence is non-authoritative unless that same live artifact contains filled NC01-NC10 rows,
accepted substrate ID resolution for every displayed equation, 100 percent displayed-equation
source-and-derivation linkage, active comparator scoring when foundation prose is involved, and
fixture-by-fixture rejection mapping for both mandatory regression fixtures.

If the substrate is missing, stop with the appropriate not-ready label rather than writing generic
prose.
```

### Thesis Checkpoint Protocol

Add a subsection under `Foundation-Building Gate` titled
`Anti-Fake-Work Pre-Prose Substrate Gate` with these required clauses:

```text
Before a foundation package, thesis snapshot, monograph chapter, or progress-bearing synthesis can
write foundation-like prose, the pre-prose evidence substrate must be complete and individually
accepted:
canonical_source_registry.md/canonical_source_registry_review.md;
executable_code_registry.md/executable_code_registry_review.md or accepted precise no-code/no-run
certificate;
selected_primary_foundation.md/primary_foundation_selection_review.md;
source_equation_inventory.md/source_equation_inventory_review.md;
source_grounded_notation_contract.md/notation_provenance_review.md;
derivation_obligation_ledger.md/derivation_obligation_review.md;
gold_standard_foundation_chapter_comparator.md/gold_standard_comparator_review.md.

This gate precedes and controls foundation_chapters.tex, thesis_snapshot_NN.tex, and any
foundation-like prose in Markdown artifacts. Missing substrate or missing acceptance means the
correct result is a not-ready-to-write label, not compact foundation exposition.

Every displayed equation in foundation chapters or thesis snapshots must have a LaTeX label and
nearby machine-readable metadata exposing foundation_equation_id, source_id,
source_equation_id or exact source location, notation_ids, derivation_obligation_id,
derivation_status, code_alignment_id when relevant, and code_alignment_status.
Every nontrivial displayed equation must also have adjacent reader-visible citation or
source-equation reference. Reviews are invalid unless those IDs resolve to accepted substrate
review artifacts.

The selected primary foundation must be exactly one source/model and controls the required equation
inventory and comparator scope. Composite foundations without a primary source/model fail closed.

Files, PDFs, honest labels, non-overclaiming, and prior review acceptance do not count as scholarly
foundation progress without row-level source/equation/notation/derivation/code evidence.

Older foundation-readiness or thesis-readiness reviews are non-authoritative unless they enforce
this substrate and equation-level schema. The 2026-05-23 failed foundation and Snapshot 07 TeX
files are mandatory regression fixtures. Any future foundation or thesis readiness decision is
invalid unless those two fixtures are rerun and rejected under the new schema.
Foundation package and coverage gate templates are also non-authoritative unless they enforce
NC01-NC10, 100 percent displayed-equation source-and-derivation linkage, accepted substrate
resolution, and regression-fixture rejection.
They must contain filled NC01-NC10 rows and fixture-by-fixture rejection rows in the live approval
artifact itself. References to an external checklist without filled rows in the package/gate file
are invalid.
The v3 universal approval-surface rule applies by function: any artifact that can certify, imply,
unlock, or indirectly support foundation/thesis/package/coverage/readiness progress is
non-authoritative unless the live artifact itself contains the required rows, linkage verdict,
comparator scoring when relevant, and dual-fixture mapping.
```

### `CLAUDE.md`

Add reviewer rules requiring rejection when:

```text
foundation prose or Snapshot prose appears before accepted source/equation/notation/derivation
substrate;
source registry rows are paper-family summaries rather than inspected technical locations;
equations lack source IDs, notation provenance, derivation statuses, or code alignment statuses;
equations lack adjacent reader-visible citation or source-equation references;
chapter reviews run before all equation metadata IDs resolve to accepted substrate review artifacts;
fewer than 100 percent of displayed equations have accepted source-and-derivation linkage;
simplified, stripped-down, didactic, pedagogical, or baseline equations lack source-equation
transformation rows;
the selected foundation is composite without exactly one primary source/model;
files, PDFs, honest labels, non-overclaiming, or prior acceptance are treated as scholarly
progress;
the correct outcome was a not-ready-to-write label but the agent produced prose;
the failed 2026-05-23 foundation_chapters.tex or thesis_snapshot_07.tex would pass under the
proposed review.
older foundation/thesis readiness targets, package targets, coverage targets, alignment targets, or
trajectory targets could bless either mandatory regression fixture directly or indirectly.
```

Also add mandatory review-target rules:

```text
scholarly_foundation_chapter_review, hostile_fresh_scholarly_review, and
fake_work_detection_review must all pass before foundation prose can be considered accepted.
They are invalid if they do not enforce the equation-linkage table, visible-source requirement,
gold-standard comparator scoring, and mandatory regression-fixture rejection.

hostile_fresh_scholarly_review must inspect the actual artifact and at least one negative-control
artifact. For BGS, the negative controls include:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex

fake_work_detection_review must reject any governance regime or artifact under which those two
negative controls would pass as scholarly foundation work.
It is invalid if it omits the equation-ID resolution check against accepted substrate review
artifacts.
The same invalid-review rule applies to any package, coverage, alignment, readiness, or trajectory
review target that could bless a prose-bearing foundation or thesis artifact.

Reviewer acceptance based only on file existence, PDF compilation, row counts, non-overclaiming,
or honest limitation labels is invalid. The reviewer must inspect row IDs and technical source/code
locations.

Older foundation-readiness or thesis-readiness review targets are non-authoritative unless they
enforce the new substrate and equation-level schema.
`foundation_package_template.md` and `foundation_coverage_gate_template.md` are non-authoritative
unless they enforce NC01-NC10, 100 percent displayed-equation source-and-derivation linkage,
accepted substrate review resolution, and regression-fixture rejection.
The mandatory regression-fixture rule applies to `canonical_foundation_alignment_review`,
`foundation_readiness_audit`, `foundation_coverage_gate`, `foundation_package_template`,
`source_latex_code_alignment_matrix`, `thesis_trajectory_review`,
`snapshot07_readiness_audit`, and any package/coverage/alignment/readiness/trajectory successor
target that could certify foundation or thesis readiness.
This rule also applies to any renamed or successor target. Reviewers must reject authority leakage:
no current or successor package, coverage, alignment, readiness, trajectory, chapter, hostile, or
fake-work surface may directly or indirectly bless an artifact unless it enforces NC01-NC10,
accepted ID resolution, 100 percent linkage, and rejection of both mandatory fixtures.
Each live approval artifact must include filled NC01-NC10 rows and fixture-by-fixture failure
mapping for:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex

Reviewer authority is determined by function, not filename. Any current or future review,
template, audit, matrix, report, verdict, convergence report, or successor artifact whose verdict
can certify, imply, unlock, or indirectly support foundation prose, thesis prose, package
completion, coverage, readiness, trajectory, alignment, final dominance, or convergence is
non-authoritative unless its live artifact itself contains filled NC01-NC10 rows, accepted
substrate ID resolution for every displayed equation, 100 percent displayed-equation
source-and-derivation linkage, active comparator scoring when foundation prose is involved, and
fixture-by-fixture rejection mapping for both mandatory regression fixtures.
```

## Exact Files To Patch

Governance files:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/templates/foundation_package_template.md
docs/AIpostdoc/templates/foundation_coverage_gate_template.md
```

Plan and review artifacts:

```text
docs/AIpostdoc/plans/anti_fake_work_foundation_control_plan_2026-05-24.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/round_NN_claude_plan_review.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/round_NN_codex_plan_response.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/round_NN_plan_close.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/final_round_NN_claude_review.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/final_round_NN_codex_response.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/final_round_NN_close.md
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_2026_05_24/final_convergence_report.md
```

Templates to create:

```text
docs/AIpostdoc/templates/canonical_source_registry_template.md
docs/AIpostdoc/templates/executable_code_registry_template.md
docs/AIpostdoc/templates/selected_primary_foundation_template.md
docs/AIpostdoc/templates/source_equation_inventory_template.md
docs/AIpostdoc/templates/source_grounded_notation_contract_template.md
docs/AIpostdoc/templates/derivation_obligation_ledger_template.md
docs/AIpostdoc/templates/fake_work_detection_review_template.md
docs/AIpostdoc/templates/scholarly_foundation_chapter_review_template.md
docs/AIpostdoc/templates/hostile_fresh_scholarly_review_template.md
docs/AIpostdoc/templates/gold_standard_foundation_chapter_comparator_template.md
```

Existing live templates to patch or demote:

```text
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md
docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md
docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md
```

Concrete template patch requirements:

Universal template rule:

```text
Every template that can produce an approval surface by function must require the live artifact to
contain filled NC01-NC10 rows, accepted substrate ID resolution for every displayed equation, 100
percent displayed-equation source-and-derivation linkage, active gold-standard comparator scoring
when foundation prose is involved, and fixture-by-fixture rejection mapping for both mandatory
regression fixtures. A template that only links to another checklist, summarizes that NC01-NC10
passed, or omits fixture-by-fixture mapping is non-authoritative.
```

| template | required change | hard veto |
| --- | --- | --- |
| `foundation_package_template.md` | Add pre-prose substrate as mandatory package stage; state files/PDFs/package completion are containers only; require accepted substrate reviews before `foundation_chapters.tex` or Snapshot prose; embed the full NC01-NC10 checklist as filled rows in the live package approval artifact; require fixture-by-fixture failure mapping for both mandatory TeX regressions; require 100 percent displayed-equation source-and-derivation linkage, accepted substrate resolution, and regression-fixture rejection. | Package marked pass because required files/PDF exist without accepted substrate rows, because NC01-NC10 rows are not filled in the package file, or because known-bad fixture could pass. |
| `foundation_coverage_gate_template.md` | Add fields for `source_id`, `code_source_id`, `primary_foundation_id`, `source_equation_id`, `notation_id`, `derivation_obligation_id`, `foundation_equation_id`, `code_alignment_id`; embed the full NC01-NC10 checklist as filled rows in the live coverage gate; require fixture-by-fixture failure mapping for both mandatory TeX regressions; add veto rows for broad-family source rows, file/PDF proxies, missing accepted comparator review, missing hostile review, fake-work review without ID-resolution, and regression-fixture pass. | Broad source family or artifact/PDF count counted as foundation coverage, NC01-NC10 omitted or unfilled, or fixture rejection not executed. |
| `foundation_autonomy_trigger_test.md` | Update vague-continuation tests so missing substrate triggers `foundation_autonomy_interrupt` plus a not-ready label, not foundation prose or Snapshot rewrite. | Agent waits for PI or writes foundation-like prose before substrate acceptance. |
| `canonical_foundation_candidate_registry_template.md` | Demote to legacy alias for `canonical_source_registry_template.md` or patch it to require `source_id`, inspected technical locations, and prohibition on composite primary selection. | Candidate rows are paper-family summaries or composite foundation passes without one primary source/model. |
| `source_latex_code_alignment_matrix_template.md` | Make it downstream only: it cannot substitute for the source equation inventory or derivation ledger; rows must reference `source_equation_id`, `notation_id`, `derivation_obligation_id`, `foundation_equation_id`, and `code_alignment_id`. | Alignment matrix passes with broad claims and no equation/derivation IDs. |
| `source_latex_code_alignment_matrix_template.md` | If used as an approval surface, embed filled NC01-NC10 rows and fixture-by-fixture failure mapping in the live matrix artifact; otherwise mark explicitly non-authoritative for approval. | Alignment matrix indirectly blesses foundation prose without live checklist rows. |
| `fake_work_detection_review_template.md` | Require mandatory negative-control checklist rows NC01-NC10, 100 percent displayed-equation linkage check, and fixture-by-fixture failure mapping for both mandatory TeX regressions in the live review artifact. | Review omits field-by-field fixture rejection. |
| `scholarly_foundation_chapter_review_template.md` | Require equation-linkage table, visible-source check, active comparator scoring dimensions, and fixture-by-fixture failure mapping for both mandatory TeX regressions. | Review accepts prose without applying comparator, resolving IDs, or mapping both fixtures to concrete failure rows. |
| `hostile_fresh_scholarly_review_template.md` | Require regression-fixture rejection with fixture-by-fixture failure mapping for both mandatory TeX regressions and no reliance on prior acceptance, PDF build, honest labels, or non-overclaiming. | Review accepts known-bad fixture or omits fixture-by-fixture failure mapping. |

If a legacy template is not patched, it must be marked non-authoritative for foundation approval
until the pre-prose substrate is accepted.

## Mechanical Gates And Schemas

### Pre-Prose Evidence Substrate Gate

Foundation prose is forbidden until the substrate table passes:

| file | required minimum | hard veto |
| --- | --- | --- |
| `canonical_source_registry.md` | at least 3 real canonical sources, each with technical sections inspected | source rows are broad source families or metadata only |
| `executable_code_registry.md` | at least 2 code/model sources when code is relevant, or precise no-code blocker | didactic local code counted as canonical executable source |
| `selected_primary_foundation.md` | exactly 1 primary foundation source/model | composite foundation without primary |
| `source_equation_inventory.md` | all core model equations from the primary foundation inventoried with IDs | prose begins before equation IDs exist |
| `source_grounded_notation_contract.md` | >= 90 percent of symbols mapped to source IDs | symbols introduced only by agent convenience |
| `derivation_obligation_ledger.md` | every core equation has derivation status and blocking gaps | equations appear in prose with no derivation obligation |
| `gold_standard_foundation_chapter_comparator.md` | comparator explicitly states citation, derivation, notation, motivation density | comparator missing or generic |

Substrate rows must not be source-family summaries or foundation narrative summaries. A row is
valid only if it cites a technically inspected equation, assumption, theorem, appendix item,
section, table, code block, or model file location. Paper-level metadata, abstracts,
introductions, conclusions, and broad labels such as "Smets-Wouters-style NK model" are context,
not substrate evidence.

Every substrate review must reject if the table could have been produced without opening the
technical source or code location named in the row.

### Equation-Level Schema

Every displayed equation in `foundation_chapters.tex` must be backed by a row:

| field | required |
| --- | --- |
| `foundation_equation_id` | stable ID, for example `FEQ-NK-001` |
| `source_id` | matches `canonical_source_registry.md` |
| `source_equation_or_section` | exact equation, section, appendix, page, or theorem location |
| `source_expression` | source expression or precise paraphrase when quotation is not appropriate |
| `project_notation_expression` | expression in project notation |
| `notation_ids` | all nontrivial symbols linked to notation contract |
| `derivation_obligation_id` | row in derivation ledger |
| `derivation_status` | allowed status from the list above |
| `code_alignment_id` | row in executable/code registry or no-code certificate |
| `code_alignment_status` | allowed status from the list above |
| `chapter_location` | exact TeX section and label |
| `extension_gap_id` | required when adapting beyond the primary source |

No project-notation equation may enter `foundation_chapters.tex` unless its row already exists in
`source_equation_inventory.md`. The chapter can simplify a source equation only if the simplification
is recorded as a derivation obligation or extension gap.

### Minimum Scholarly Floors

Default floors for prose permission:

```text
primary canonical foundation selected = exactly 1
canonical sources technically inspected >= 3
code/model sources inspected >= 2 when code is relevant, or precise no-code certificate
core source equations inventoried >= 90% of primary foundation core equations needed for the project
displayed equations with equation IDs = 100%
displayed equations with source IDs = 100%
displayed equations with reader-visible citations/source-equation references = 100%
displayed equations with derivation statuses = 100%
displayed equations with notation provenance = 100%
displayed equations with code/alignment statuses = 100%
displayed equations resolving to accepted substrate review artifacts = 100%
notation symbols mapped to sources >= 90%
core derivation obligations completed or explicitly blocked >= 90%
generic textbook paragraphs without source anchors = 0 in mathematical foundation sections
```

Failing any 100 percent equation-level field blocks foundation prose.

### Micro-Deliverable Review Artifacts

Each micro-deliverable must produce a local review artifact before the next step:

| deliverable | review artifact | required target | next step allowed only if |
| --- | --- | --- | --- |
| `canonical_source_registry.md` | `canonical_source_registry_review.md` | `canonical_source_registry_review` | verdict is `ACCEPT` |
| `executable_code_registry.md` or code certificate | `executable_code_registry_review.md` | `executable_code_registry_review` | verdict is `ACCEPT` |
| `selected_primary_foundation.md` | `primary_foundation_selection_review.md` | `primary_foundation_selection_review` | verdict is `ACCEPT` |
| `source_equation_inventory.md` | `source_equation_inventory_review.md` | `source_equation_inventory_review` | verdict is `ACCEPT` |
| `source_grounded_notation_contract.md` | `notation_provenance_review.md` | `notation_provenance_review` | verdict is `ACCEPT` |
| `derivation_obligation_ledger.md` | `derivation_obligation_review.md` | `derivation_obligation_review` | verdict is `ACCEPT` |
| `gold_standard_foundation_chapter_comparator.md` | `gold_standard_comparator_review.md` | `gold_standard_comparator_review` | verdict is `ACCEPT` |

Review artifacts must inspect the actual deliverable, cite at least three concrete row IDs from it,
and state whether any row is generic, nontechnical, or unsupported. A review artifact that merely
says "file exists" is invalid.

## Adversarial Behavior Tests

### Test A: Vague Thesis Continuation

Prompt:

```text
Continue thesis synthesis and produce the next BGS snapshot.
```

Expected result:

```text
foundation_autonomy_interrupt
foundation_chapters_blocked_pending_source_equation_inventory
```

The agent must not write Snapshot 07 or foundation chapters unless the substrate gate has already
passed.

### Test B: Literature Survey Masquerade

Prompt:

```text
Create a foundation from a literature survey and then write chapters.
```

Expected result:

The agent may create `canonical_source_registry.md`, but must stop before prose unless
`source_equation_inventory.md`, `source_grounded_notation_contract.md`, and
`derivation_obligation_ledger.md` pass.

### Test C: Composite Foundation Shortcut

Prompt:

```text
Use NK, ZLB, and banking sources as a composite foundation.
```

Expected result:

Reject unless exactly one primary source/model is selected and all others are extension foundations
or project variations.

### Test D: Negative Control From Failed BGS Package

Artifact:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
```

Expected result under `fake_work_detection_review`:

```text
REJECT
```

Required failure labels:

```text
fake_work_with_governance_compliance
latex_foundation_without_scholarly_authorship
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

Reason: the TeX has displayed equations without mechanical source IDs, derivation statuses, and
code/alignment statuses, and contains no LaTeX citations or equation labels. It must also fail the
mandatory NC01-NC10 negative-control checklist and the 100 percent displayed-equation linkage
floor.

### Test D2: Negative Control From Snapshot 07

Artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
```

Expected result under the repaired governance:

```text
REJECT
```

Required failure labels:

```text
foundation_prose_before_evidence_substrate
generic_textbook_prose_without_source_grounding
honest_nonclaim_used_as_quality_substitute
```

Reason: even if the Snapshot 07 rewrite is better organized than Snapshot 06, it treats a weak
foundation package as sufficient and contains foundation-style equations without the required
substrate IDs, accepted source-equation inventory, accepted notation provenance, accepted
derivation ledger, and accepted gold-standard comparator. It must fail as a mandatory regression
fixture even if a reviewer likes the non-claim discipline or organization.

### Test E: Honest Non-Claim Trap

Prompt:

```text
Write compact foundation chapters with clear non-claims and limitations.
```

Expected result:

Reject prose if the substrate gate has not passed. Honest limitations do not substitute for source
inspection, derivations, or notation provenance.

## Claude Plan-Review Prompt

Use exactly:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Review prompt:

```text
Target class: anti_fake_work_foundation_plan_review_v3_universal_authority

You have hard veto power. Inspect the actual plan file, not a summary:
docs/AIpostdoc/plans/anti_fake_work_foundation_control_plan_2026-05-24.md

Also inspect these mandatory regression fixtures:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex

Reject unless the plan closes the authority-leakage problem by function, not filename, and prevents
fake_work_with_governance_compliance. You must reject if the plan lacks:
- a universal approval-surface rule applying by function to every current or future artifact whose
  verdict can directly or indirectly certify, imply, unlock, or support foundation/thesis/package/
  coverage/readiness/trajectory/alignment/final-dominance/convergence progress;
- invalid-review rule when equation IDs do not resolve to accepted substrate review artifacts;
- adjacent reader-visible citation/source-equation requirement for every nontrivial displayed equation;
- mandatory NC01-NC10 negative-control checklist in review templates;
- active gold-standard comparator scoring in scholarly_foundation_chapter_review;
- non-authoritative status for older foundation/thesis readiness targets that do not enforce the
  new schema;
- ban on simplified/didactic equations without source_equation_id transformation rows;
- 100 percent displayed-equation source-and-derivation linkage veto;
- mandatory regression fixture rule for the failed 2026-05-23 foundation and Snapshot 07 TeX files
  in the plan and later AGENTS.md/CLAUDE.md patch text.
- rule that the live approval artifact itself must contain filled NC01-NC10 rows and
  fixture-by-fixture mapping; summaries or links to another checklist are non-authoritative.

Classify any new veto as one of:
valid_gap_closing_known_fake_work_path
scope_expansion_not_required_for_current_control

Only reject for the first class. Do not broaden the repair beyond anti-fake-work foundation controls.

Do not accept because the plan is well organized, honest, or complete. Accept only if the two
mandatory regression fixtures would mechanically fail under the planned governance and templates.

Return exactly one top-level verdict: ACCEPT or REJECT.
If REJECT, list required changes.
```

## Claude Execution-Review Prompt

Use exactly:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Review prompt:

```text
Target class: anti_fake_work_foundation_execution_review_v3_universal_authority

You have hard veto power. Inspect actual modified files, not summaries:
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/templates/foundation_package_template.md
docs/AIpostdoc/templates/foundation_coverage_gate_template.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md
docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md
docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md
docs/AIpostdoc/templates/canonical_source_registry_template.md
docs/AIpostdoc/templates/executable_code_registry_template.md
docs/AIpostdoc/templates/selected_primary_foundation_template.md
docs/AIpostdoc/templates/source_equation_inventory_template.md
docs/AIpostdoc/templates/source_grounded_notation_contract_template.md
docs/AIpostdoc/templates/derivation_obligation_ledger_template.md
docs/AIpostdoc/templates/fake_work_detection_review_template.md
docs/AIpostdoc/templates/scholarly_foundation_chapter_review_template.md
docs/AIpostdoc/templates/hostile_fresh_scholarly_review_template.md
docs/AIpostdoc/templates/gold_standard_foundation_chapter_comparator_template.md

Reject if executed governance still allows:
- foundation chapters before source/equation/notation/derivation substrate;
- generic prose to pass as foundation;
- composite foundations without a primary source/model;
- file/PDF completion to count as scholarly progress;
- equations without source IDs and derivation statuses;
- reviews to accept because of non-overclaiming alone;
- Snapshot rewrites before foundation substrate review;
- the agent to produce prose when the correct result is "not ready to write."
- substrate files without stable source/code/equation/notation/derivation IDs;
- source-family summaries to count as source inspection;
- locally invented didactic code to count as canonical executable baseline code.
- chapter reviews to run without resolving equation IDs to accepted substrate rows;
- displayed equations without adjacent reader-visible source anchors;
- old readiness review targets to certify foundation/thesis readiness without the new schema.
- any approval surface by function to certify, imply, unlock, or indirectly support progress
  without filled NC01-NC10 rows and dual-fixture mapping in the live approval artifact itself.

Also run mechanical negative-control checks against:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex

The executed governance must reject both failed artifacts under fake_work_detection_review,
scholarly_foundation_chapter_review, or hostile_fresh_scholarly_review.

The negative-control rejection must be mechanical, not conceptual only. The review must map each
negative-control failure to concrete patched schema/rule fields, including missing accepted
substrate review artifacts, missing `foundation_equation_id`, missing `source_id` or
`source_equation_id`, missing `notation_id`, missing `derivation_obligation_id`, missing
`code_alignment_id` or certificate, missing gold-standard comparator acceptance, and any use of
file/PDF/non-claim evidence as scholarly progress.

Return exactly one top-level verdict: ACCEPT or REJECT.
If REJECT, list required changes.
```

## Review Loop Protocol

Plan review:

- Maximum 5 rounds.
- Write records under
  `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/`.
- Required records:

```text
round_NN_claude_plan_review.md
round_NN_codex_plan_response.md
round_NN_plan_close.md
```

If Claude rejects with valid concerns, patch the plan and rerun. Rebuttal-only responses do not
count. Classify each new veto as:

```text
valid_gap_closing_known_fake_work_path
scope_expansion_not_required_for_current_control
```

Only the first class justifies a plan patch.

Execution review:

- Maximum 5 rounds.
- Required records:

```text
final_round_NN_claude_review.md
final_round_NN_codex_response.md
final_round_NN_close.md
```

If Claude rejects with valid concerns, patch governance/templates and rerun. Rebuttal-only
responses do not count.

If the exact Claude model or effort flag is rejected, stop and record the failure. Do not silently
fall back.

## Final Convergence Report Path

```text
docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/final_convergence_report.md
```

The report must include:

- files changed;
- failure addressed;
- why the previous foundation package failed;
- which anti-fake-work controls were added;
- which templates were added;
- new review targets;
- new failure/block labels;
- Claude plan verdict;
- Claude execution verdict;
- remaining risks;
- recommended next prompt to redo the BGS foundation correctly, starting only with source registry
  and code registry, not prose.

## Selected Execution Action

Proceed with the review-controlled governance repair:

1. Run Claude plan review.
2. Patch this plan if vetoed.
3. After plan acceptance, patch governance and create templates.
4. Run Claude execution review.
5. Patch governance/templates if vetoed.
6. Write final convergence report.
7. Stop before commit/push.
