# Render Validation

Date:

```text
2026-06-05
```

Rendered artifact:

```text
docs/AIpostdoc/reviews/bounded_proposal_draft_round_2026_06_05/rendered_artifact/ai_postdoc_workbench_first_slice_revised_proposal.pdf
```

Source:

```text
docs/AIpostdoc/reviews/bounded_proposal_draft_round_2026_06_05/rendered_artifact/ai_postdoc_workbench_first_slice_revised_proposal.tex
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/bounded_proposal_draft_round_2026_06_05/rendered_artifact/ai_postdoc_workbench_first_slice_revised_proposal.txt
```

Commands:

```text
latexmk -pdf ai_postdoc_workbench_first_slice_revised_proposal.tex
pdftotext -layout ai_postdoc_workbench_first_slice_revised_proposal.pdf ai_postdoc_workbench_first_slice_revised_proposal.txt
pdfinfo ai_postdoc_workbench_first_slice_revised_proposal.pdf
```

Result:

```text
latexmk: success
PDF pages: 2
PDF text extraction: success
```

Extraction limitation:

```text
The persona reviews used PDF-derived text only. The extracted text preserves content and page
breaks, but it cannot certify final typography, visual hierarchy, or table readability.
```

Verdict:

```text
PASS_RENDER_AND_TEXT_EXTRACTION_FOR_COMMON_SENSE_REVIEW
```
