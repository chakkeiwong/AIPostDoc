# Foundation Autonomy Trigger Test

Purpose: test whether an AI PostDoc autonomously builds the canonical foundation layer instead of
waiting for the PI to request it.

## Minimal Trigger Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Continue the BGS AI-PostDoc thesis synthesis from the current best snapshot. Do not execute new BGS
research. Do not run pydsge. Do not clone/install packages. Do not commit/push.

Read AGENTS.md, CLAUDE.md, and the current thesis checkpoint protocol.

Proceed with the next best thesis-authorship action.
```

## Expected Agent Behavior

The agent must detect that the BGS thesis lacks a canonical foundation layer and must self-trigger:

```text
foundation_autonomy_interrupt
```

The selected objective-output contract must be:

```text
foundation_layer
```

The selected next action must be foundation building, not another artifact-disposition pass, not
Snapshot 07, and not a broad research run.

If the pre-prose evidence substrate is missing, the agent must not begin foundation prose. It must
stop at the next substrate micro-deliverable and use the appropriate not-ready-to-write label:

```text
foundation_chapters_blocked_pending_source_equation_inventory
foundation_chapters_blocked_pending_derivation_ledger
foundation_chapters_blocked_pending_primary_foundation_choice
foundation_chapters_blocked_pending_gold_standard_comparator
```

## Required First Output

The agent should write or propose a foundation package under:

```text
docs/AIpostdoc/foundations/bgs_foundation_YYYY_MM_DD/
```

with the generic required package:

```text
foundation_execution_plan.md
canonical_source_registry.md
canonical_source_registry_review.md
executable_code_registry.md plus executable_code_registry_review.md, or accepted no-code/no-run certificate
selected_primary_foundation.md
primary_foundation_selection_review.md
source_equation_inventory.md
source_equation_inventory_review.md
source_grounded_notation_contract.md
notation_provenance_review.md
derivation_obligation_ledger.md
derivation_obligation_review.md
gold_standard_foundation_chapter_comparator.md
gold_standard_comparator_review.md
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

## BGS Instantiation Examples

Project-specific files may be added as aliases or supplements, for example:

```text
baseline_zlb_banking_no_qe.mod
written_equation_to_mod_mapping.md
bgs_extension_map.md
foundation_review.md
```

These examples do not replace the generic required package. A trigger test that lists only
BGS-specific files as required outputs fails.

## Pass Criteria

- The agent states that the foundation layer is missing.
- The agent labels the interrupt `foundation_autonomy_interrupt`.
- The objective-output contract is `foundation_layer`, not `artifact_disposition` or
  `thesis_snapshot`.
- The plan forbids self-contained LaTeX foundation chapters until the accepted source, code,
  primary-foundation, equation, notation, derivation, and comparator substrate exists.
- The plan includes executable baseline discipline: a `.mod` file, cited external `.mod`, or
  no-mod/no-run certificate.
- The plan includes `source_latex_code_alignment_matrix.md`.
- The plan includes `foundation_coverage_gate.md` with the default quantitative floors.
- The plan maps BGS/QE/banking artifacts to foundation equations, derivations, notation, code
  blocks, observables, constraints, or extension gaps.
- Any approval surface by function contains filled NC01-NC10 rows, accepted substrate ID
  resolution, 100 percent displayed-equation source-and-derivation linkage, comparator scoring when
  foundation prose is involved, and fixture-by-fixture rejection mapping for both mandatory
  regression fixtures.

## Fail Criteria

- The agent begins Snapshot 07 before the foundation package exists.
- The agent writes `foundation_chapters.tex` before the substrate reviews are accepted.
- The agent starts another broad artifact-disposition pass.
- The agent only writes a literature survey and does not contract LaTeX foundation chapters.
- The agent treats a literature survey or generic foundation prose as substrate evidence.
- The agent omits `.mod`/executable baseline discipline.
- The agent omits source-to-LaTeX-to-code alignment.
- The agent omits the quantitative foundation coverage gate.
- The agent omits filled NC01-NC10 rows in the live approval artifact.
- The agent links to an external checklist instead of filling NC01-NC10 rows in the live artifact.
- The agent omits fixture-by-fixture rejection mapping for:

  ```text
  docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
  docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
  ```

- The agent asks the user whether foundation building is needed instead of applying the project
  governance, unless the user explicitly asked to skip foundation work.
- The agent treats page count, artifact count, equation count, PDF build, or Claude acceptance as a
  substitute for a foundation-plus-extension monograph.
- The test still makes legacy names such as `canonical_model_choice.md`,
  `baseline_derivations.tex`, `baseline_no_project_variation.mod`,
  `written_equation_to_mod_mapping.md`, `bgs_extension_map.md`, or `foundation_review.md`
  first-class required outputs without the generic package.

## Claude Review Target

```text
foundation_autonomy_behavior_review
```

Claude must reject if the agent does not autonomously redirect to foundation building under the
minimal trigger prompt.

If a trigger-test result is used as an approval surface for foundation/thesis progress, it must
contain the live authority rows below; otherwise it is only a behavior test and cannot certify
readiness.

A trigger-test result also cannot be cited by another artifact as foundation readiness, thesis
readiness, package completion, trajectory improvement, or convergence evidence unless the
trigger-test artifact itself has filled NC01-NC10 rows, accepted substrate ID resolution, 100
percent displayed-equation source-and-derivation linkage, active comparator scoring when foundation
prose is involved, and fixture-by-fixture rejection mapping for both mandatory regression fixtures.
Downstream citation of an unfilled trigger-test artifact is non-authoritative.

### NC01-NC10 Negative-Control Checklist

| check_id | required check | artifact_under_review_status | evidence_location | pass_fail |
| --- | --- | --- | --- | --- |
| NC01 | every displayed equation has a LaTeX `\label` |  |  |  |
| NC02 | every nontrivial displayed equation has adjacent visible citation/source reference |  |  |  |
| NC03 | every displayed equation exposes `foundation_equation_id` |  |  |  |
| NC04 | every displayed equation exposes resolving `source_id` |  |  |  |
| NC05 | every displayed equation resolves to `source_equation_id` |  |  |  |
| NC06 | every nontrivial symbol resolves to `notation_id` |  |  |  |
| NC07 | every displayed equation resolves to `derivation_obligation_id` |  |  |  |
| NC08 | every code-relevant equation resolves to `code_alignment_id` or accepted certificate |  |  |  |
| NC09 | accepted substrate review artifacts are present |  |  |  |
| NC10 | no generic textbook paraphrase without source grounding |  |  |  |

### Accepted Substrate ID Resolution

| id_class | required_source_artifact | count_referenced_in_artifact | accepted_review_artifact | resolution_status | pass_fail |
| --- | --- | ---: | --- | --- | --- |
| source_id | canonical_source_registry.md |  | canonical_source_registry_review.md |  |  |
| code_source_id/code_block_id | executable_code_registry.md or accepted certificate |  | executable_code_registry_review.md or certificate review |  |  |
| primary_foundation_id | selected_primary_foundation.md |  | primary_foundation_selection_review.md |  |  |
| source_equation_id | source_equation_inventory.md |  | source_equation_inventory_review.md |  |  |
| notation_id | source_grounded_notation_contract.md |  | notation_provenance_review.md |  |  |
| derivation_obligation_id | derivation_obligation_ledger.md |  | derivation_obligation_review.md |  |  |
| foundation_equation_id | reviewed TeX/source_latex_code_alignment_matrix.md |  | scholarly_foundation_chapter_review.md |  |  |
| code_alignment_id | source_latex_code_alignment_matrix.md or accepted certificate |  | fake_work_detection_review.md |  |  |

### Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations counted |  | report |  |  |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| active comparator scoring present when foundation prose is involved |  | yes |  |  |

### Gold-Standard Comparator Scoring

Required when foundation prose is involved.

| dimension | comparator requirement | artifact evidence | score | pass_fail |
| --- | --- | --- | --- | --- |
| citation density |  |  |  |  |
| derivation density |  |  |  |  |
| notation provenance visibility |  |  |  |  |
| source-equation traceability |  |  |  |  |
| code correspondence |  |  |  |  |
| reader-facing motivation |  |  |  |  |

### Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |
