# Full Proposal Render Validation

Date:

```text
2026-06-06
```

Rendered artifact:

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/rendered_artifact/ai_postdoc_workbench_full_proposal.pdf
```

Source:

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/rendered_artifact/ai_postdoc_workbench_full_proposal.tex
```

PDF-derived text:

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/rendered_artifact/ai_postdoc_workbench_full_proposal.txt
```

Commands:

```text
latexmk -pdf ai_postdoc_workbench_full_proposal.tex
pdftotext -layout ai_postdoc_workbench_full_proposal.pdf ai_postdoc_workbench_full_proposal.txt
pdfinfo ai_postdoc_workbench_full_proposal.pdf
```

Result:

```text
latexmk: success
PDF pages: 4
PDF text extraction: success
```

Verdict:

```text
PASS_FULL_PROPOSAL_RENDER_AND_TEXT_EXTRACTION
```

Limitation:

```text
The common-sense reads use PDF-derived text only. They can test comprehension, decision clarity,
and first-action clarity, but not final visual polish.
```
