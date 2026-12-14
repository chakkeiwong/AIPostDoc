# V5 Worked Product Trace Thesis PDF Review Prompt

First line must be exactly:

```text
ACCEPT
```

or

```text
BLOCK
```

Review target:

```text
v5_worked_product_trace_thesis_pdf_review
```

Artifacts under review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
docs/AIpostdoc/reviews/v5_worked_product_trace_2026_05_28/v5_worked_product_trace_thesis_generation_completion_report.md
```

Baseline:

```text
V4_PRODUCT_DESIGN_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

V4 named weakness:

```text
one richer API/fixture walkthrough, not more prose or more chapters
```

Question:

Is the new PDF materially better than v4 because it contains a concrete, lived Workbench session
that makes the AI Postdoc Workbench feel usable and buildable, while preserving v4 product-first
structure and non-claims?

Acceptance requires:

- v4 product-first structure preserved;
- new body chapter or section `A Worked Workbench Session`;
- `TRACE-V5-001` present in the thesis body;
- CLI/UI transcript with command, output, visible state, next allowed action, and blocked action;
- state before/after examples;
- API request, response, and failure response examples;
- persisted file/event layout including `event_log.jsonl`;
- EVAL result tied to the trace;
- builder start packet with first function and first test;
- old inherited chapters not restored;
- no appendix;
- no implementation readiness or PATH-A code-existence claim;
- comparison against v4.

Block if the worked session is abstract, disconnected, appendix-like, a package dump, missing
state/API/failure/persistence/EVAL/builder detail, or if the PDF implies implementation readiness.

## Embedded Inspection Evidence

Generated v5 PDF:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Local diagnostics:

```text
python3 -m py_compile build_thesis_monograph.py: PASS
python3 build_thesis_monograph.py: PASS
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_postdoc_industrial_design_thesis_level_2026_05_22.tex: PASS
pdfinfo: 26 pages, explanatory only
detex word count: 2,351 words, explanatory only
appendix scan: PASS, no \appendix or Reader-Utility Appendix
old scaffold/pending-veto scan: PASS, no hits
required trace term scan: PASS
```

PDF structure:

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

Opening inspection:

```text
The abstract remains product-first and says the v5 body adds a worked Workbench session,
TRACE-V5-001, so the reader can inspect command output, visible state, blocked actions,
before/after object versions, API failure payloads, persisted event rows, EVAL fixture results,
and the first builder function/test.

The reader contract says the body now answers what a worked Workbench session actually shows.
```

Worked-session inspection:

```text
Chapter 4 is titled A Worked Workbench Session.

It says TRACE-V5-001 shows one lived session where a user action changes state, a diagnostic blocks
advancement, the same artifact is repaired, the diagnostic passes, review is routed, the frontier
is persisted, and resume returns the same open work.

It includes a command transcript table with:
- CMD-V5-001 / API-V5-admit_task-001 / EVT-V5-001 / OC-V5-001@v1;
- CMD-V5-002 / API-V5-add_defect-001 / EVT-V5-002 / DR-V5-001@v1;
- CMD-V5-004 / API-V5-evaluate_step-001 / EVT-V5-003 / SV-V5-001@v1 BLOCK;
- CMD-V5-005 / API-V5-repair_defect-001 / EVT-V5-004 / DR-V5-001@v2;
- CMD-V5-006 / API-V5-evaluate_step-002 / EVT-V5-005 / SV-V5-002@v1 PASS;
- CMD-V5-007 / API-V5-route_review-001 / EVT-V5-006 / RV-V5-001@v1;
- CMD-V5-008 / API-V5-record_frontier-001 / EVT-V5-007 / FI-V5-001@v1;
- CMD-V5-009 / API-V5-resume_frontier-001 / EVT-V5-008 / FI-V5-001@v1.

The state section shows before state DR-V5-001@v1, after state DR-V5-001@v2, and the forbidden
transition SV-V5-001@v1 BLOCK -> generate thesis.

The API section includes a request, response, and failure response for evaluate_step, and states
the full package covers admit_task, add_defect, evaluate_step, repair_defect, route_review,
record_frontier, and resume_frontier.

The persistence section names .ai_postdoc_workbench/event_log.jsonl and the versioned object file
layout.

The EVAL section ties EVAL-01 and EVAL-07 to the trace.

The builder start packet names:
first function: contracts.py::admit_task(payload) -> ObjectiveContract
first test: tests/test_contracts.py::test_admit_task_blocks_forbidden_target
```

Non-claims:

```text
The abstract, worked-session chapter, and closing non-claims state that this does not claim PATH-A
code existence, EVAL execution, implementation readiness, production readiness, Phase 7 acceptance,
BGS correctness, corrected-model status, or monograph completion.
```

Known residual risk:

```text
LaTeX build emitted nonfatal underfull/overfull hbox warnings around long IDs, code-like strings,
and tables.
```

After the verdict, include concise rationale, blocking reasons if any, named weaknesses, next
executable frontier, acceptance scope, and non-claims.
