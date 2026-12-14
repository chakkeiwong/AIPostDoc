You are Claude Code reviewing an AI-PostDoc BGS Snapshot 08 preauthorization gate.

First line of your response must be exactly one of:

```text
ACCEPT
REJECT
```

No preamble before the first-line verdict.

Target class:

```text
snapshot08_authorization_gate_review
```

Review the actual live preauthorization gate, not only its self-declared `AUTHORIZED` verdict.

Inspect:

```text
docs/AIpostdoc/decision_kernel/validation_records/bgs_ms09b_snapshot08_preauthorization_2026-06-01.json
docs/AIpostdoc/decision_kernel/validation_records/bgs_ms09b_snapshot08_preauthorization_validation_2026-06-01.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09b_skeptical_plan_audit.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09b_snapshot08_preauthorization_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09b_controller_learning_no_change_verdict.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09b_mcp_usage_manifest.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_authorization_prep_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_claude_review_rounds/round_01_accept.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_audit_grounding_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_scholarly_exposition_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_reader_facing_exposition_gate.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_common_sense_rendered_artifact_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09a_regression_fixture_rejection_review.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/pre_ms10_snapshot08_authorization_check.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms08_foundation_exposition_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/09_reviews/ms09_project_extension_map_close.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/foundation_chapters.tex
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/human_readable_foundation_exposition.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/project_extension_map.md
docs/plans/ai_postdoc_snapshot08_authorization_subplan_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/snapshot08_authorization_gate.md
```

Reject unless all are true:

- The gate bases authorization on the current BGS foundation corpus path
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`, not on the older legacy
  `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/` directory.
- The gate live-checks every Snapshot 08 authorization prerequisite from the authorization subplan:
  controller acceptance, skill spec, Step 0 corpus/citation/reading/foundation/alignment, MS01-MS06
  substrate, model reconstruction, scholarly exposition, audit grounding, reader-facing exposition,
  rendered common-sense review, regression fixture rejection, and controller-learning/no-change
  handling.
- The previously named pre-MS10 blockers in `pre_ms10_snapshot08_authorization_check.md` are
  either cleared by explicit MS09A evidence or remain denied. The gate must not silently ignore
  them.
- The gate does not create or edit Snapshot 08 prose and does not run pydsge, Dynare, MCMC/HMC,
  posterior, likelihood, installs, clones, downloads, or long jobs.
- The authorization scope is only `AUTHORIZED_TO_BEGIN_BGS_SNAPSHOT08_BENCHMARK_PROSE_ONLY`.
- It states `snapshot08_is_not_product_capability_acceptance`.
- It denies Snapshot 08 quality, thesis progress, BGS correctness, local execution, executable
  alignment, likelihood/posterior readiness, benchmark completion, AI-PostDoc product capability,
  and unseen-paper benchmark execution.
- It requires downstream Snapshot 08 rendered/common-sense/audit/exposition/reader-facing/
  regression/delta/final benchmark reviews if Snapshot 08 is produced.
- The controller-learning/no-change verdict is explicit enough for this local success and does not
  pretend local BGS success is reusable product capability.
- The MCP/tool manifest is explicit that local tools verify only review logistics and path
  existence, not scientific correctness or product capability.

Reject if any fake-progress mode remains:

```text
legacy_snapshot08_authorization_inherited_without_current_gate
MS09A_acceptance_overclaimed_as_Snapshot_08_authorization
authorization_gate_creates_or_edits_snapshot_prose
authorization_overclaims_snapshot_quality_or_thesis_progress
authorization_overclaims_product_capability
audit_or_common_sense_review_substituted_for_final_snapshot_review
controller_learning_requirement_skipped_or_overclaimed
MCP_manifest_missing_or_treated_as_capability_evidence
```

If accepted, include exactly this scope line:

```text
Certification: MS09B_SNAPSHOT08_PREAUTHORIZATION_ACCEPTED_BGS_BENCHMARK_ONLY
```

If rejected substantively, give concrete required patches with file paths/sections. If you cannot
inspect the evidence because of a read/tool failure, say `procedural_live_read_failure` and do not
give a substantive rejection.
