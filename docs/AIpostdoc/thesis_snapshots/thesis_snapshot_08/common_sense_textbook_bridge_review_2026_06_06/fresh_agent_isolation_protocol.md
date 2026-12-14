# Fresh-Agent Isolation Protocol

Date: 2026-06-06

Review target:

```text
common_sense_rendered_artifact_review
```

Rendered-only inputs used:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.pdf
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08_rendered_text.txt
```

Reviewer personas may consider only the compiled PDF/PDF-derived text and the
persona prompt. They must not use TeX source, sidecar package files, prior
reviews, governance rules, or repo history as rescue context.

Execution limitation:

```text
LOCAL_CODEX_PERSONA_REVIEW_NOT_EXTERNAL_CLAUDE_OR_SEPARATE_AGENT_RUN
```

This limitation means the review can support a local rendered common-sense
verdict, but it must not be reported as a clean independent multi-agent or
Claude persona pass.
