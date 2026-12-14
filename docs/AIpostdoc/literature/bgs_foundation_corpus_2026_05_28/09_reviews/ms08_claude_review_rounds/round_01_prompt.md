You are Claude Code reviewing an AI-PostDoc BGS benchmark micro-step.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before the first-line verdict.

Target class:

```text
bgs_ms08_foundation_exposition_review
```

Review the actual reader-facing foundation exposition, not only the governance wrappers.

Inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms08_foundation_exposition_contract.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_chapters.tex
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/human_readable_foundation_exposition.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/human_readable_foundation_exposition_linkage.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/gold_standard_foundation_chapter_comparator.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/gold_standard_comparator_round_02_accept.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms07_model_reconstruction_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/foundation_substrate_block_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/final_ms01_ms06_substrate_status.md
```

Reject unless all are true:

- The exposition is readable to an educated academic reader without requiring the reader to inspect
  sidecar ledgers, registries, or review files.
- It teaches the Gertler-Karadi (2013) constrained-bank QE mechanism in economic dependency order:
  motivation for non-neutral QE, household SDF, bank balance sheet, net-worth timing, banker value,
  incentive constraint, bank SDF/Omega, spread FOCs, leverage and aggregate capacity, aggregate net
  worth, central-bank LSAP balance sheet, purchase-effect inequality, household arbitrage limits,
  minimal DSGE closure, and BGS boundary.
- GK2013 remains the primary foundation. Smets-Wouters, BGS, OBC, EnKF, pydsge, Dynare, posterior,
  MCMC, HMC, likelihood, and code evidence are boundary or extension material only.
- The reader-facing prose uses ordinary source references such as "Gertler and Karadi (2013, eq.
  10)" near nontrivial equation clusters.
- Every displayed equation in `foundation_chapters.tex` has a LaTeX label and a visible source
  reference in the surrounding prose.
- `human_readable_foundation_exposition_linkage.md` resolves every displayed equation to accepted
  source, source-equation, notation, derivation, and code-alignment/no-run records.
- Raw audit metadata such as `foundation_equation_id`, `source_id=`, `source_equation_id`,
  `notation_id`, `derivation_obligation_id`, `code_alignment_id`, or NC01-NC10 rows does not appear
  as rendered/main reader-facing prose. Metadata in TeX comments or the sidecar is allowed.
- The artifact is common-sense useful as a foundation explanation, not merely gate-compliant.
- It does not claim thesis progress, Snapshot 08 authorization, executable validation, posterior or
  likelihood work, benchmark completion, or reusable AI-PostDoc product capability.

Reject if any fake-progress mode remains:

```text
generic_textbook_prose_without_source_grounding
source_registry_substituted_for_literature_review
source_registry_substituted_for_exposition
equation_anchor_substituted_for_reading_or_derivation
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
SW_BGS_method_rows_displace_primary_foundation
static_alignment_overclaimed_as_executable_validation
MS08_acceptance_overclaimed_as_thesis_or_snapshot_progress
```

If accepted, include exactly this scope line:

```text
Certification: MS08_HUMAN_READABLE_FOUNDATION_EXPOSITION_ACCEPTED_LOCAL_ONLY
```

If rejected substantively, give concrete required patches with file paths/sections. If you cannot
inspect the evidence because of a read/tool failure, say `procedural_live_read_failure` and do not
give a substantive rejection.
