# V5 PDF Comparison Rubric

## Unit Contract

Define the comparison and review gate for the regenerated v5 PDF.

## Baseline

Baseline v4 PDF:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Baseline verdict:

```text
V4_PRODUCT_DESIGN_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

Named v4 weakness:

```text
one richer API/fixture walkthrough, not more prose or more chapters
```

## Required V5 Delta

The v5 PDF is better only if:

- v4 product-first title, abstract, and opening remain;
- the body contains `A Worked Workbench Session`;
- worked-session text includes `TRACE-V5-001`;
- command transcript includes command, output, visible state, next allowed action, and blocked
  action;
- state examples include before/after versions;
- API examples include request, success response, and failure response;
- persistence section includes `event_log.jsonl` and `EVT-V5-001` through `EVT-V5-008`;
- EVAL result is tied to trace rows;
- builder start packet names first function and first test;
- no appendix returns;
- no implementation readiness or code-existence claim appears.

## Required Scans

Trace terms:

```text
Worked Workbench Session
TRACE-V5-001
ObjectiveContract
DefectResponse
StepVerdict
ReviewEvent
FrontierItem
command
output
visible state
next allowed action
blocked action
before state
after state
request
response
failure response
event_log.jsonl
EVT-V5-001
EVT-V5-008
EVAL-01
EVAL-07
first function
first test
implementation readiness
```

Appendix terms:

```text
\appendix
Reader-Utility Appendix
```

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Baseline v4 PDF path present | PASS |
| Generated v5 TeX/PDF paths specified | PASS |
| Product-reality delta defined | PASS |
| Opening structure inspection required | PASS |
| Worked-session inspection required | PASS |
| Trace term scan required | PASS |
| No-appendix scan required | PASS |
| No implementation-readiness claim scan required | PASS |
| Final review target named | PASS |

## Same-Artifact Repair Log

```text
No repair required. The rubric states exactly how v5 must be better than v4.
```

## Final Verdict

```text
PASS
```
