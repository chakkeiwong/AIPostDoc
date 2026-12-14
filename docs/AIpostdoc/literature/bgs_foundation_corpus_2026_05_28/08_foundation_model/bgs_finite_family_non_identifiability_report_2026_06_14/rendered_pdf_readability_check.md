# Rendered PDF Readability Check

Date: 2026-06-14

Rendered artifact:

```text
bgs_finite_family_non_identifiability_report.pdf
```

Derived text:

```text
bgs_finite_family_non_identifiability_report_pdf_text.txt
```

## Why This Check Was Needed

The first compiled PDF had substantive content, but the wide candidate and blocker tables
extracted as fragmented table columns. That was a reader-facing layout defect. The same report was
therefore repaired by replacing wide tables with compact lists and branch subsections.

## Checks

| check | verdict | evidence |
| --- | --- | --- |
| PDF rebuilt after same-report repair | PASS | `pdfinfo` reports 5 pages, file size 103,736 bytes |
| PDF-derived text regenerated | PASS | `pdftotext` output refreshed after the rebuild |
| all 8 candidates visible | PASS | all eight `cand_l64*_l68*_eq8*` names appear in PDF-derived text |
| planning-leading candidate visible | PASS | `cand_l64a_l68a_eq8a` appears in summary, candidate list, debug path, and conclusion |
| branch/source boundaries visible | PASS | `L64-C`, `CBL`, `OBC/ZLB`, `QE`, and `YAML` appear in blocker and guard contexts |
| non-claims visible | PASS | final debugged model, singleton corrected model, branch truth, BGS correctness, executable readiness, runtime readiness, and thesis progress are listed as non-claims |
| wide-table extraction issue repaired | PASS | focused search found no orphan table headers such as `class`, `branch vector`, `current status`, `blocker`, or `why it blocks singleton` in the PDF-derived text |
| front-door human readability | PASS_WITH_LIMITS | PDF-derived text opens with `We do not yet have "the" BGS model.` before candidate audit labels |
| visual spot check | PASS_WITH_LIMITS | final PDF is shorter and demotes candidate labels to the audit appendix; visual spot check from the prior table-repair round is superseded by PDF-derived text review for the human rewrite |

## Limitations

This is a local rendered-artifact readability check, not a scientific validation. Long technical
identifiers still wrap in the audit appendix, but the opening argument no longer requires the reader
to parse those identifiers first.

## Verdict

```text
RENDERED_PDF_READABILITY_PASS_WITH_LIMITS_FOR_SENIOR_PI_READING
```
