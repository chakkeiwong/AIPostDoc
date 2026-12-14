# V5 Thesis Integration Map

## Unit Contract

Specify exactly how accepted trace artifacts enter the generated thesis/PDF. The product reality
package must not be pasted wholesale. The thesis must preserve the v4 product-first spine and
no-appendix policy.

## Builder File

Edit only:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Generated TeX-only edits are invalid.

## Integration Decision

Add one major chapter after the current v4 workflow chapter:

```text
A Worked Workbench Session
```

Preserve v4 chapters:

```text
1. AI Postdoc Workbench Product Thesis
2. Product Architecture And Control Loop
3. End-To-End Researcher Workflow
4. A Worked Workbench Session
5. MVP, Build Paths, And First Sprint
6. Evaluation Against A Rule-Governed Doc Generator
7. Case Evidence As Product Requirements
8. Roadmap, Non-MVP, And Non-Claims
```

## Section Map

| thesis section | source artifact | required source trace rows |
| --- | --- | --- |
| `Why The Trace Is In The Body` | `reader_reality_rubric.md`, `worked_product_trace.md` | `TRACE-V5-001`; package rubric PASS |
| `Command Transcript` | `cli_ui_transcript_pack.md` | `CMD-V5-001` through `CMD-V5-009`; object/event lineage |
| `State Before And After Repair` | `state_transition_fixture_pack.md` | `DR-V5-001@v1`, `SV-V5-001@v1`, `DR-V5-001@v2`, `SV-V5-002@v1` |
| `API Request Response And Failure Examples` | `api_request_response_failure_pack.md` | all seven APIs, including `API-V5-evaluate_step-001.failure_response` |
| `Persistence And Resume` | `persisted_event_log_and_file_layout.md` | `event_log.jsonl` rows `EVT-V5-001` through `EVT-V5-008`; `FI-V5-001@v1` |
| `EVAL Result Bound To Trace` | `eval_trace_result_pack.md` | EVAL-01 and EVAL-07 rows tied to `TRACE-V5-001` |
| `Builder Start Packet` | `builder_start_packet.md` | first function `contracts.py::admit_task`; first test `tests/test_contracts.py::test_admit_task_blocks_forbidden_target` |
| `Non-Claim Boundary` | all package artifacts | no PATH-A code existence, no implementation readiness, no production readiness |

## What Must Not Be Included

- no appendix;
- no whole package dump;
- no restored inherited long case-study chapters;
- no broad thesis rewrite before package review acceptance;
- no implementation readiness or PATH-A code existence claim;
- no claim that EVAL tests have run.

## Local Diagnostics To Run After Builder Edit

```text
python3 -m py_compile build_thesis_monograph.py
python3 build_thesis_monograph.py
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
pdfinfo ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
detex ai_postdoc_industrial_design_thesis_level_2026_05_22.tex | wc -w
scan for \appendix and Reader-Utility Appendix
scan for required trace terms
inspect opening PDF text and worked session PDF text
compare against v4 structure
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Exact builder file named | PASS |
| New chapter title named | PASS |
| Source artifact basis for each inserted section present | PASS |
| Source trace rows for each inserted section present | PASS |
| V4 product-first structure preserved | PASS |
| Old inherited chapters not restored | PASS |
| No-appendix policy preserved | PASS |
| Non-claims preserved | PASS |
| Whole package dump blocked | PASS |
| Implementation readiness claimed | PASS: no |

## Same-Artifact Repair Log

```text
No repair required. The integration map gives exact insertion points and source rows.
```

## Final Verdict

```text
PASS
```
