# Render Validation

Date:

```text
2026-06-05
```

## Commands

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_slice_proposal.tex
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_decision_card.tex
pdftotext ai_postdoc_workbench_slice_proposal.pdf ai_postdoc_workbench_slice_proposal.txt
pdftotext ai_postdoc_workbench_decision_card.pdf ai_postdoc_workbench_decision_card.txt
```

## Results

| artifact | result |
| --- | --- |
| `ai_postdoc_workbench_slice_proposal.pdf` | rendered, 2 pages, 148579 bytes |
| `ai_postdoc_workbench_slice_proposal.txt` | extracted from rendered PDF |
| `ai_postdoc_workbench_decision_card.pdf` | rendered, 1 page, 141875 bytes |
| `ai_postdoc_workbench_decision_card.txt` | extracted from rendered PDF |

## Limitation

```text
Fresh-reader reviews use PDF-derived text. Layout, color, and box hierarchy are only indirectly
represented in the extracted text, so typography is explanatory rather than decisive in this run.
```
