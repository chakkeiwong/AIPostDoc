# MS09A Fresh-Agent Isolation Protocol

Date: 2026-06-01
Target: `common_sense_rendered_artifact_review`

## Rendered Artifact

```text
09_reviews/ms09a_rendered_foundation/ms08_foundation_render_wrapper.pdf
09_reviews/ms09a_rendered_foundation/ms08_foundation_rendered_text.txt
```

The PDF-derived text is allowed as the review input for retell/comprehension. Typography, page
layout, and visual hierarchy claims remain limited because no screenshot persona run is performed
in this MS09A bundle.

## Allowed Persona Context

Personas receive only:

```text
artifact title
artifact class: foundation_exposition
PDF-derived rendered text
page count: 4
task: retell and critique the artifact as a reader-facing foundation note
```

Personas must not receive:

```text
repo history
source TeX
source Markdown
sidecar ledgers
prior review verdicts
governance history
approval labels
Snapshot 08 authorization context
```

## Isolation Verdict

```text
FRESH_AGENT_ISOLATION_PROTOCOL_READY
```

Non-claims:

```text
not_common_sense_pass_by_itself
not_Snapshot_08_authorization
not_thesis_progress
```
