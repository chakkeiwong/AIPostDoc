You are Claude Code reviewing an AI-PostDoc BGS authorization-prep bundle.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before the first-line verdict.

Target class:

```text
bgs_ms09a_authorization_prep_bundle_review
```

Review the actual live artifacts, not only the governance labels or the review files'
self-declared verdicts.

Inspect:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_skeptical_plan_audit.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_audit_grounding_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_scholarly_exposition_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_reader_facing_exposition_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_common_sense_rendered_artifact_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_fresh_agent_isolation_protocol.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_common_sense_persona_prompts.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_regression_fixture_rejection_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_rendered_foundation/ms08_foundation_render_wrapper.tex
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_rendered_foundation/ms08_foundation_render_wrapper.pdf
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_rendered_foundation/ms08_foundation_rendered_text.txt
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms08_foundation_exposition_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09_project_extension_map_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/pre_ms10_snapshot08_authorization_check.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_chapters.tex
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/human_readable_foundation_exposition.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/human_readable_foundation_exposition_linkage.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/project_extension_map.md
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

Reject unless all are true:

- `ms09a_audit_grounding_review.md` and `ms09a_scholarly_exposition_review.md` are separate
  authorities and neither substitutes for the other.
- Audit grounding verifies live source/equation/notation/derivation/code-alignment linkage for
  every displayed MS08 equation, with NC01-NC10 rows for the live artifact.
- Scholarly exposition review asks whether the foundation teaches the GK2013 constrained-bank QE
  mechanism to a human reader, not whether it completed governance paperwork.
- `ms09a_reader_facing_exposition_gate.md` checks rendered/main-prose metadata hygiene and rejects
  raw audit metadata in reader-facing prose.
- `ms09a_common_sense_rendered_artifact_review.md` uses the rendered PDF or PDF-derived text, not
  only TeX source, sidecars, registries, or governance history.
- The fresh-agent/persona setup prevents repository history, gate labels, or sidecar ledgers from
  rescuing an unreadable rendered artifact.
- The regression fixture review rejects all mandatory failed fixtures for concrete current-schema
  reasons, including metadata pollution in `thesis_snapshot_07_v2`.
- The bundle keeps GK2013 as the primary foundation and treats BGS/SW/OBC/liquidity/observable and
  inference layers as extension or boundary material.
- The bundle does not create Snapshot 08, does not write thesis prose, and does not claim thesis
  progress, executable validation, posterior/likelihood readiness, benchmark completion, or
  reusable product capability.
- The bundle's output is useful in common-sense terms: it tells a future agent whether the compact
  foundation exposition is actually readable and traceable before any thesis-synthesis step.

Reject if any fake-progress mode remains:

```text
audit_compliance_without_scholarly_authorship
metadata_polluted_reader_facing_prose
common_sense_review_without_rendered_artifact
fresh_agent_review_rescued_by_governance_history
regression_fixture_can_pass_current_schema
NC_rows_substituted_for_reader_quality
MS09A_acceptance_overclaimed_as_Snapshot_08_authorization
MS09A_acceptance_overclaimed_as_thesis_progress
MS09A_acceptance_overclaimed_as_executable_validation
MS09A_acceptance_overclaimed_as_product_capability
```

If accepted, include exactly this scope line:

```text
Certification: MS09A_AUTHORIZATION_PREP_BUNDLE_ACCEPTED_LOCAL_ONLY
```

If rejected substantively, give concrete required patches with file paths/sections. If you cannot
inspect the evidence because of a read/tool failure, say `procedural_live_read_failure` and do not
give a substantive rejection.
