# Revised Draft PDF Render Validation

Date:

```text
2026-06-07
```

Rendered artifact:

```text
docs/AIpostdoc/reviews/revised_draft_pdf_after_validator_evidence_2026_06_07/rendered_artifact/ai_postdoc_workbench_validator_evidence_proposal.pdf
```

Source:

```text
docs/AIpostdoc/reviews/revised_draft_pdf_after_validator_evidence_2026_06_07/rendered_artifact/ai_postdoc_workbench_validator_evidence_proposal.tex
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/revised_draft_pdf_after_validator_evidence_2026_06_07/rendered_artifact/ai_postdoc_workbench_validator_evidence_proposal.txt
```

Commands:

```text
latexmk -pdf ai_postdoc_workbench_validator_evidence_proposal.tex
pdftotext -layout ai_postdoc_workbench_validator_evidence_proposal.pdf ai_postdoc_workbench_validator_evidence_proposal.txt
pdfinfo ai_postdoc_workbench_validator_evidence_proposal.pdf
```

Result:

```text
latexmk: success
PDF pages: 8
PDF text extraction: success
```

Text scan:

```text
validator evidence visible
restart-record validator visible in opening
32 passed evidence visible in PDF text
non-claims visible
```

Verdict:

```text
PASS_REVISED_DRAFT_RENDER_AND_TEXT_EXTRACTION_WITH_LENGTH_CAVEAT
```

Limitation:

```text
The draft is stronger but longer than the prior proposal. The next polish should tighten rather
than add new evidence sections.
```
