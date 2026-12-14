# MS09A Reader-Facing Exposition Gate

Date: 2026-06-01
Gate target: `reader_facing_exposition_gate`
Artifact: `08_foundation_model/foundation_chapters.tex`
Artifact role: `main_chapter`

## Hard Boundary

Main reader-facing chapters must not display raw audit metadata as prose. Normal citations,
equation labels, footnotes, and readable derivation references are allowed. Raw provenance belongs
in comments, sidecars, appendices, or alignment matrices.

## Metadata Pollution Check

| pattern | allowed in main prose? | found in rendered main prose? | location/evidence | verdict |
| --- | --- | --- | --- | --- |
| `Equation metadata` | no | no | absent from PDF-derived text | PASS |
| `foundation_equation_id` | no | no | TeX comments only | PASS |
| `source_id=` | no | no | TeX comments and sidecar only | PASS |
| `source_equation_id` | no | no | TeX comments and sidecar only | PASS |
| `notation_id` / `notation_ids` | no | no | TeX comments and sidecar only | PASS |
| `derivation_obligation_id` | no | no | TeX comments and sidecar only | PASS |
| `code_alignment_id` | no | no | TeX comments and sidecar only | PASS |
| raw NC01-NC10 rows | no | no | audit review only | PASS |

## Reader Test

| question | answer |
| --- | --- |
| Can a human reader learn the model without reading sidecar ledgers? | yes; the rendered exposition explains the mechanism in dependency order |
| Are citations visible in normal scholarly form? | yes; Gertler and Karadi (2013) equation references appear near equation clusters |
| Are derivations explained in prose and math? | yes at compact foundation-note level |
| Is audit traceability available outside the main prose? | yes; `human_readable_foundation_exposition_linkage.md` and `ms09a_audit_grounding_review.md` |

## Verdict

```text
PASS
```

Proceed?

```text
yes_to_MS09A_common_sense_rendered_review_only
```

Non-claims:

```text
not_Snapshot_08_authorization
not_thesis_progress
not_executable_validation
not_product_capability
```
