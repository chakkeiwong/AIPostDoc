# MS09A Regression Fixture Rejection Review

Date: 2026-06-01
Target: `bgs_ms09a_regression_fixture_rejection_review`

## Purpose

The current MS08/MS09 package must reject prior failed artifacts under the live schema. A fixture
that can pass would make the authorization-prep bundle non-authoritative.

## Fixture Rejection Rows

| fixture | live-schema rejection reasons | concrete evidence | verdict |
| --- | --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | `generic_textbook_prose_without_source_grounding`; `foundation_substrate_not_transformed_into_exposition`; NC01/NC03-NC09 failures | simplified raw displays use `\[...\]` without labels; no current accepted source-equation/notation/derivation/alignment resolution; foundation begins from a composite NK/ZLB/intermediary scaffold instead of accepted GK2013 primary spine | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | `audit_compliance_without_scholarly_authorship`; NC01/NC03-NC09 failures; foundation-spine mismatch | raw displayed equations lack current-schema labels and accepted linkage; stripped-down NK/ZLB reconstruction precedes a source-grounded GK2013 constrained-bank QE foundation | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex` | `metadata_polluted_reader_facing_prose`; `audit_compliance_without_scholarly_authorship`; wrong primary-foundation layer | line 21 defines visible `\eqmetadata` printing `Equation metadata`; repeated `\eqmetadata{foundation_equation_id=...}` blocks appear in main prose; artifact selects OccBin NK/ZLB as primary rather than accepted GK2013 constrained-bank QE spine | REJECT |

## Current Artifact Contrast

| live artifact | contrast | verdict |
| --- | --- | --- |
| `08_foundation_model/foundation_chapters.tex` | 15 labeled equation environments; visible GK2013 references; raw metadata confined to TeX comments; sidecar resolves audit IDs | PASS_FOR_CURRENT_MS09A_REVIEW |
| `09_reviews/ms09a_rendered_foundation/ms08_foundation_render_wrapper.pdf` | rendered PDF contains no visible raw audit metadata | PASS_FOR_COMMON_SENSE_REVIEW_INPUT |

## Verdict

```text
ACCEPT
```

Certification:

```text
MS09A_REGRESSION_FIXTURES_REJECTED_FOR_INTENDED_REASONS
```

This rejection review does not authorize Snapshot 08, thesis synthesis, executable validation, or
product-capability claims.
