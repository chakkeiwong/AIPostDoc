You are Claude Code reviewing a current AI-PostDoc BGS Snapshot 08 benchmark draft.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before the first-line verdict.

Target class:

```text
bgs_ms10_snapshot08_benchmark_draft_review
```

Review the current June 2 Snapshot 08 body and rendered artifact, not stale May 27 review prompts
or legacy Snapshot 08 labels.

Inspect:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.pdf
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/build_log.txt
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_authorization_gate.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_decision_kernel_plan.json
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_decision_kernel_validation.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_execution_contract.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_review_prerun_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_readiness_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/common_sense_rendered_artifact_review.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/reader_facing_exposition_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/audit_grounding_review.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/scholarly_exposition_review.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/source_latex_code_alignment_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/regression_fixture_rejection_review.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/research_corpus_integration_delta.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/chapter_rewrite_audit.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/claim_registry_delta.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/diff_against_snapshot_07_v2.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/final_dominance_verdict.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_chapters.tex
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/project_extension_map.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09b_snapshot08_preauthorization_close.md
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

Reject unless all are true:

- The actual rendered/current Snapshot 08 is a readable macro-finance benchmark draft, not merely
  a set of review wrappers.
- GK2013 constrained-bank QE is the primary economic foundation. OccBin/OBC/ZLB is an extension or
  method boundary, not the primary foundation.
- The draft explains the foundation in economic order: household SDF, bank balance sheet and net
  worth, banker value, incentive constraint, bank-adjusted SDF, spreads, leverage/capacity,
  central-bank purchases, household arbitrage limits, and DSGE closure.
- BGS is mapped as an extension layer with SW macro backbone, lower-bound policy/QE rules,
  liquidity, observables, shocks, and inference boundaries.
- The draft preserves open scientific frontiers: habit/growth normalization, BGS banking
  primitives, liquidity interpretation, OBC/no-run, and posterior/no-run.
- The PDF builds to 14 pages and rendered text exists.
- All 16 displayed equations have labels and sidecar source/derivation/static-code-or-no-run
  linkage.
- Raw audit metadata such as `Equation metadata`, `foundation_equation_id`, `source_id=`,
  `source_equation_id`, `notation_id`, `derivation_obligation_id`, `code_alignment_id`, or NC rows
  does not appear in rendered/main prose.
- Regression fixtures are rejected for concrete reasons, including visible metadata pollution in
  Snapshot 07 v2 and stale OccBin-first ordering in legacy Snapshot 08.
- The draft does not claim thesis progress, BGS correctness, executable validation,
  likelihood/posterior readiness, benchmark completion, unseen-paper success, or AI-PostDoc product
  capability.

Reject if any fake-progress mode remains:

```text
governance_wrappers_substituted_for_readable_snapshot
legacy_OccBin_first_snapshot_reused_as_current_foundation
metadata_polluted_reader_facing_prose
unlabeled_or_unlinked_displayed_equations
BGS_extension_gap_hidden_by_smooth_prose
static_alignment_overclaimed_as_execution
Snapshot08_draft_overclaimed_as_thesis_progress
BGS_only_snapshot_overclaimed_as_product_capability
```

If accepted, include exactly:

```text
Certification: MS10_SNAPSHOT08_BGS_BENCHMARK_DRAFT_ACCEPTED_LOCAL_ONLY
```

If rejected substantively, give concrete required patches with file paths/sections. If you cannot
inspect the evidence because of a read/tool failure, say `procedural_live_read_failure` and do not
give a substantive rejection.
