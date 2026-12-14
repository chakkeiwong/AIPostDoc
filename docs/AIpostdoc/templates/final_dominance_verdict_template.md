# Final Dominance Verdict Template

Snapshot/run:

Date:

Current artifact:

Previous snapshot:

Best prior thesis candidate:

Disposition ledger:

Fulfillment audit:

Quantitative substance gate:

Human disagreement docket, if any:

## V3 Foundation Authority Gate

If this verdict can certify, imply, unlock, or indirectly support foundation prose, thesis prose,
package completion, coverage, readiness, trajectory, alignment, final dominance, or convergence, it
is an approval surface. It is non-authoritative unless this live verdict contains the filled rows
below. A pointer to another checklist or a summary saying "NC01-NC10 passed" is invalid.

### NC01-NC10 Negative-Control Checklist

| check_id | required check | current_artifact_status | evidence_location | pass_fail |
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

### Displayed Equation Linkage Verdict

| measure | value | required | pass_fail | evidence |
| --- | ---: | ---: | --- | --- |
| displayed equations with accepted substrate ID resolution |  | 100% |  |  |
| displayed equations with source-and-derivation linkage |  | 100% |  |  |
| active comparator scoring present when foundation prose is involved |  | yes |  |  |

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

## Required Verdict Fields

| Field | Value |
| --- | --- |
| quantitative_gate_verdict | pass/fail |
| corpus_integration_verdict | pass/fail |
| objective_output_contract_verdict | pass/fail |
| human_override_status | none / requested / granted / denied |
| final_label | failed_substantive_thesis_dominance_or_only_marginal_reauthorship / synthesis_failure_research_corpus_not_integrated / baseline_only_no_material_thesis_delta / checkpoint_failed_no_material_thesis_delta / objective_delta_blocked_pending_named_research / blocked_dossier / partial_thesis_candidate / frontier_monograph_candidate / thesis_grade_candidate |
| blocking_rationale | |
| next_required_action | |

## Non-Override Rule

Claude qualitative acceptance cannot override a failed quantitative gate.
Without a written human PI override, a failed quantitative gate fails closed.

## Fail-Closed Enforcement

- Unmet category floors fail closed unless there is an explicit written human PI
  override.
- Zero new mathematical corrections plus zero new derivations plus marginal
  reauthorship requires:

  ```text
  failed_substantive_thesis_dominance_or_only_marginal_reauthorship
  ```

- Missing objective-output contract satisfaction blocks progress-bearing
  certification.
- Missing live V3 foundation authority rows blocks progress-bearing certification for any artifact
  containing or relying on foundation/thesis prose.
- The `final_label` field must use one of the closed governed labels above. Do
  not use an open-ended `other` bucket.

## Final Statement

State in one paragraph whether the artifact is allowed to count as thesis
progress, what exactly it certifies, and what it does not certify.
