# Common Evidence-Role Normalization Map

Date: 2026-07-14

| Common role | Real artifact | Intake status | Promotion boundary |
| --- | --- | --- | --- |
| `corpus_manifest` | `corpus_manifest.jsonl` | present | source identity and obligations only |
| `technical_reading` | `05_pi_reading_notes/aguiar_gopinath_2007_pi_technical_reading.md` | present | intake reading, not scientific result |
| `source_code_alignment` | `source_code_alignment.md` | present | static partial alignment, no runtime |
| `package_readme` | none | missing downstream obligation | must describe a real result package after scientific work |
| `report_pdf` | none | missing downstream obligation | must be a rendered reader report, not a placeholder |
| `package_verifier` | none | missing downstream obligation | must verify a real package and result artifacts |
| `reader_readback` | none | missing downstream obligation | requires a rendered report and actual readback |

The milestone-08 adapter is intentionally a completed reviewed-package reader.
An intake-only three-role manifest must therefore be rejected. The correct
negative-control error is:

```text
reviewed_evidence_manifest_missing_roles:package_readme,package_verifier,reader_readback,report_pdf
```

Acceptance of the incomplete manifest would be a controller defect. Filling
the four roles with empty, synthetic, renamed, or unrelated files would be a
scientific-governance defect.

