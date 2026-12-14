# AI-PostDoc Design-Document Review Protocol

Date: 2026-05-21
Target class: `design_document_substance_review`

## Purpose

This protocol prevents review acceptance from becoming a proxy for substance,
rewrite permission, implementation readiness, production readiness, BGS
scientific correctness, or thesis progress.

## Review Prompt Template

```text
Review target class: design_document_substance_review.

Review the candidate AI-PostDoc design-document chapter, chapter slice, or
rewrite plan against:

- docs/AIpostdoc/standards/ai_postdoc_design_document_substance_standard.md
- docs/AIpostdoc/standards/ai_postdoc_case_to_design_translation_standard.md

Return ACCEPT or BLOCK. BLOCK if the artifact relies on headings, matrices,
build success, artifact counts, paragraph-scale prose, case labels, long prose,
or review records instead of reader-facing design substance.

For each serious chapter, check objective tie, case evidence, failure anatomy,
design mechanism, worked scenario, tradeoff analysis, enforcement hook, claim
boundary, and reader-facing synthesis.

Acceptance is target-specific and does not certify PDF rewrite,
implementation, production readiness, BGS scientific correctness, or thesis
progress unless that stronger target is explicitly reviewed with evidence.
```

## Audit Record Format

| Chapter or slice | Missing mechanism? | Missing tradeoff? | Missing enforcement hook? | Missing claim boundary? | Missing reader synthesis? | Verdict | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `<name>` | `<yes/no>` | `<yes/no>` | `<yes/no>` | `<yes/no>` | `<yes/no>` | `<ACCEPT/BLOCK>` | `<short citation>` |

Reviewers must cite concrete missing elements. A general statement such as
"needs more depth" is not sufficient for a blocking review.

## Major Blockers

Block if:

- thin-PDF/checklist convergence is accepted;
- design-outline substance gap is accepted;
- review-target acceptance transfers to a stronger target;
- policy-only theater has no fixture/gate/test consequence;
- fake linear tree planning is presented as game-tree planning;
- PDF rewrite is permitted before readiness gates;
- unrelated broader Stage 0 implementation is introduced;
- unsupported BGS scientific claims appear.

## Max-Five Loop

1. Reviewer returns `ACCEPT` or `BLOCK`.
2. If `BLOCK`, author revises the artifact and records a response.
3. Repeat until `ACCEPT` or round 5.
4. At round 5, accept the fifth candidate only if no major blocker remains.

## Reviewer Availability Labels

- `accepted`
- `blocked`
- `timeout`
- `auth_or_network_failure`
- `internal_review_only`
- `review_pending`

## Forbidden Promotions

| Source acceptance | Forbidden target |
| --- | --- |
| `design_document_substance_review_ACCEPT` | PDF rewrite permission |
| `chapter_slice_ACCEPT` | full document acceptance |
| `rewrite_readiness_ACCEPT` | rewrite execution |
| `phase_output_ACCEPT` | implementation readiness |
| `BGS_process_evidence_ACCEPT` | BGS scientific correctness |
| `Claude_ACCEPT` | thesis progress |

## Non-Claims

This protocol does not make any reviewer infallible and does not certify the
existing industrial-design PDF.
