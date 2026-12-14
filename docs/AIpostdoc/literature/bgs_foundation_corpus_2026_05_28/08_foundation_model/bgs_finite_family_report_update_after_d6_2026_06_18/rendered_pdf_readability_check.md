# Rendered PDF Readability Check

Date: 2026-06-18

Rendered artifact:

```text
bgs_finite_family_report_update_after_d6.pdf
```

Text extraction:

```text
bgs_finite_family_report_update_after_d6_pdf_text.txt
```

## Build Evidence

| check | verdict | evidence |
| --- | --- | --- |
| PDF built | PASS | `pdfinfo` reports 5 pages |
| PDF size | PASS | 103,196 bytes |
| PDF text extracted | PASS | `pdftotext` output exists |
| TeX generated | PASS | `bgs_finite_family_report_update_after_d6.tex` exists |

## Readability Checks

| check | verdict | evidence |
| --- | --- | --- |
| front-door readable | PASS | extracted text opens with plain-English conclusion before candidate appendix |
| long table fragmentation avoided | PASS | no wide tables used in report body |
| fused compound scan | PASS | focused scan found no `allcandidate`, `planning-lea`, `sourceboundary`, `helperrow`, `targetmodel`, `cache-style`, `model-file`, `same-candidate`, or `all-candidate` hits |
| all eight candidates visible | PASS | all eight candidate IDs appear in extracted text |
| boundaries visible | PASS | `L64-C`, CBL, OBC/ZLB, QE, and YAML appear |
| non-claims visible | PASS | non-claim list appears in extracted text |
| post-D6 caveat visible | PASS | extracted text states branch-stress and dynamic-signature evidence was warning/localization evidence and did not veto any finite candidate |

## Limitations

The audit appendix still contains long candidate IDs. They are demoted to the appendix rather than
used as the front-door explanation. Some line wraps remain normal PDF text extraction behavior, not
a report-blocking readability defect.

## Verdict

```text
RENDERED_PDF_READABILITY_PASS_WITH_LIMITS_FOR_SENIOR_PI_READING
```
