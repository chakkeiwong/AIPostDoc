# PDF Comparison Rubric

## Unit Contract

Compare the regenerated PDF against the current accepted 2026-05-28 product-spine PDF.

## Baseline

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Baseline accepted scope:

```text
industrial_design_pdf_after_product_design_spine_review
```

Baseline weaknesses:

- title and abstract still partly BGS-anchored;
- later TOC long and dense with control-law/case-study chapters;
- data/state model compressed relative to source product document.

## Comparison Criteria

| criterion | v4 pass condition |
| --- | --- |
| Product-first framing | title, abstract, and first chapter lead with AI Postdoc Workbench |
| Structure | generated chapter order follows thesis_structure_map |
| Deletion/subordination | inherited chapters are cut/merged/demoted according to matrices |
| Architecture | diagram/text-equivalent appears with nodes and edges |
| Workflow | end-to-end user action/state/diagnostic/repair/review/frontier appears |
| Examples | schema, API, and test examples appear in body |
| Evaluation | EVAL-01 through EVAL-07 appear with doc-generator contrast |
| Appendix | no structural appendix |
| Non-claims | no code existence or readiness claim |

Page count and word count are explanatory only.

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Baseline comparison present | PASS |
| Page/word count not quality criteria | PASS |
| Reader-facing product taste criteria present | PASS |
| Final review scope specified | PASS |

## Same-Artifact Repair Log

```text
No repair required.
```

## Final Verdict

```text
PASS
```
