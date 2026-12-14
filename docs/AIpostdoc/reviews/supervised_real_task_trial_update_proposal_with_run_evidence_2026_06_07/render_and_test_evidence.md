# Render And Test Evidence

Date:

```text
2026-06-07
```

## Render

Command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_workbench_full_proposal.tex
```

Working directory:

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/rendered_artifact/
```

Result:

```text
success
ai_postdoc_workbench_full_proposal.pdf
7 pages
180787 bytes
```

Nonfatal log notes:

```text
Underfull hbox warnings in the monitored-suite table.
```

## Rendered Text Extraction

Command:

```text
pdftotext ai_postdoc_workbench_full_proposal.pdf ai_postdoc_workbench_full_proposal.txt
```

Result:

```text
success
```

## Tests

Focused command:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py
```

Result:

```text
6 passed in 0.02s
```

Adjacent subset:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_decision_kernel.py tests/test_execution_persistence.py
```

Result:

```text
26 passed in 0.03s
```

