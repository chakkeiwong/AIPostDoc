# Objective-Realization Gate Checklist

Use before claiming success for a thesis, monograph, AI PostDoc checkpoint, or Phase 10 artifact.

## Governed Object

| Field | Value |
| --- | --- |
| Objective |  |
| Current best artifact before work |  |
| Current best artifact after work |  |
| Target reader/user |  |
| Target review class |  |

## V3 Foundation Authority Gate

If this checklist can certify or imply progress for foundation prose, thesis prose, package
completion, coverage, readiness, trajectory, alignment, final dominance, or convergence, it is
non-authoritative unless the live checklist contains the filled rows below.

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

### Regression Fixture Rejection Mapping

| fixture_path | NC failures observed | source/derivation linkage verdict | required verdict | actual verdict |
| --- | --- | --- | --- | --- |
| docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex |  | fail | REJECT |  |
| docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex |  | fail | REJECT |  |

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
| displayed equations with visible source references |  | 100% |  |  |
| displayed equations with code alignment or accepted certificate |  | 100% when relevant |  |  |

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

## Necessary But Not Sufficient Evidence

Check all that exist, but do not treat them as progress by themselves:

- [ ] required files created;
- [ ] PDF compiled;
- [ ] Claude reviewed;
- [ ] reset memo written;
- [ ] stop certificate written;
- [ ] candidate-model portfolio updated;
- [ ] diagnostic `.mod` evidence updated;
- [ ] honest non-overclaiming labels present.

## Objective Delta

- [ ] TeX/body delta inspected.
- [ ] PDF/reader-facing delta inspected.
- [ ] Changed chapters/sections named.
- [ ] Thesis-blocking gap closed or narrowed.
- [ ] New reader understanding stated.

## Required Label

Choose exactly one:

```text
thesis_progress_snapshot
baseline_only_no_material_thesis_delta
checkpoint_failed_no_material_thesis_delta
objective_delta_blocked_pending_named_research
```

## Finalization Rule

If the objective-delta label is missing, ambiguous, or unsupported, finalization is blocked.

```text
No material thesis-body delta means no thesis-progress credit.
```
