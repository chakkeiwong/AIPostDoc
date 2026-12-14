# Reader Reality Rubric

## Unit Contract

Create a veto rubric that judges whether the Workbench feels real and buildable. This rubric is an
acceptance authority for the package and final PDF, not a style guide.

## Veto Rubric

| check | veto condition | package verdict |
| --- | --- | --- |
| Reader can imagine use | A reader cannot tell what they would type, see, or do next. | PASS |
| Builder can identify first function/test | The first module/function/test is absent or ambiguous. | PASS |
| Doc generator fakeability | The artifact could be faked without state transitions. | PASS |
| Executable-looking trace | The trace is a descriptive story rather than command/output/state evidence. | PASS |
| Row-level lineage | Any row lacks `trace_id`, command/API/event/object/version linkage. | PASS |
| Cross-artifact continuity | Transcript, state, API, persistence, EVAL, and builder rows do not resolve to one session. | PASS |
| Failure payloads | API pack lacks request, success response, and failure response for required APIs. | PASS |
| Same-artifact repair | The BLOCK does not repair `DR-V5-001` itself before PASS. | PASS |
| Thesis abstraction relapse | Thesis integration map would turn the trace back into abstract prose. | PASS |
| Appendix restoration | Any package or integration path restores appendix material. | PASS |
| Code existence claim | Any artifact implies PATH-A code already exists. | PASS |
| Implementation readiness claim | Any artifact claims implementation or production readiness. | PASS |

## Current Package Judgment

```text
PASS
```

Reason:

The package contains a continuous `TRACE-V5-001` session with commands, outputs, visible state,
before/after state transitions, exact API request/success/failure examples, append-only event
layout, trace-linked EVAL-01/EVAL-07 results, and first-sprint module/function/test rows. It also
states repeatedly that these are design fixtures, not implemented code or readiness evidence.

## Diagnostic Checklist

| check | verdict |
| --- | --- |
| Rubric has veto authority | PASS |
| Rubric rejects nouns/row presence alone | PASS |
| Rubric includes doc-generator fakeability | PASS |
| Rubric includes reader usability test | PASS |
| Rubric includes builder first-function/test test | PASS |
| Rubric includes cross-artifact lineage test | PASS |
| Rubric includes appendix and non-claim tests | PASS |

## Same-Artifact Repair Log

```text
No repair required. The rubric includes all required vetoes and applies them to the package.
```

## Final Verdict

```text
PASS
```
