# Vocabulary Translation And Internal-Term Demotion

## Unit Contract

Translate internal terms into human product language and define where raw IDs may appear.

## Main-Path Translation Table

| internal term | main-path human term | allowed use after translation |
| --- | --- | --- |
| `ObjectiveContract` | task contract: what the researcher is trying to produce and how success is judged | support evidence, object/schema examples |
| `DefectResponse` | problem-to-product response row: the row that turns a detected weakness into a product requirement | support evidence, board examples |
| `StepVerdict` | diagnostic result: PASS or blocked repair instruction | support evidence, diagnostic examples |
| `ReviewEvent` | recorded review decision with a limited authority scope | support evidence, review examples |
| `FrontierItem` | saved next action that survives interruption | support evidence, persistence examples |
| `TRACE-V5-001` | one worked example session | marked evidence sections only |
| `PATH-A` | first local build path | after "first local build path" appears |
| `EVAL-01` through `EVAL-07` | acceptance tests for the local Workbench loop | test/evidence sections only |

## Allowed Locations For Raw IDs

Raw IDs, schemas, event IDs, trace IDs, object versions, and command IDs may appear only in:

- marked evidence boxes;
- schema or API examples;
- trace-support sections;
- appendix-free support tables inside the main document;
- review evidence tables.

They are forbidden in:

- title;
- abstract;
- first product explanation;
- user/pain section;
- value proposition;
- approval argument;
- first walkthrough.

## Example Rewrite

Trace-heavy source style:

```text
TRACE-V5-001 creates OC-V5-001@v1, DR-V5-001@v1, SV-V5-001@v1 BLOCK, then DR-V5-001@v2 and
SV-V5-002@v1 PASS before RV-V5-001@v1 and FI-V5-001@v1.
```

Panel-readable rewrite:

```text
In the worked example session, the researcher starts a task, adds a product weakness, and asks the
Workbench to diagnose it. The system blocks review because the row is missing evidence links. The
researcher repairs that same row, reruns the diagnostic, and only then can the work move to scoped
review and a saved next action.
```

## Future Proposal/PDF Scan Rules

The future proposal/PDF must scan panel-facing sections before final review:

```text
panel-facing body internal-token density <= 1 internal token per 500 words
0 raw trace/object/event IDs outside marked evidence/support sections
0 unexplained governance phase labels outside marked evidence/support sections
```

Internal-token pattern for this gate:

```text
ObjectiveContract|DefectResponse|StepVerdict|ReviewEvent|FrontierItem|TRACE-|PATH-A|EVAL-|OC-|DR-|SV-|RV-|FI-|EVT-|CMD-|API-
```

## Required Denylist Scan Table

| panel-facing section | forbidden raw IDs/internal labels present? | quoted offending text or `none` | verdict |
| --- | --- | --- | --- |
| title | no | `none` | PASS |
| abstract | no | `none` | PASS |
| first product explanation | no | `none` | PASS |
| user/pain section | no | `none` | PASS |
| value proposition | no | `none` | PASS |
| approval argument | no | `none` | PASS |
| first walkthrough | no | `none` | PASS |

## Density Scan Row

| body region | word count | internal token count | density | forbidden raw IDs outside support? | verdict |
| --- | ---: | ---: | --- | --- | --- |
| current package main panel-facing text | 1,850 estimated | 0 outside marked support examples | 0 per 500 outside support | no | PASS |

## Diagnostic Checklist

| veto check | result |
| --- | --- |
| terms listed but not translated | PASS |
| raw IDs can dominate main path | PASS: IDs restricted to support/evidence sections |
| main internal terms appear without human term | PASS |
| no example rewrite | PASS |
| no future scan rule | PASS |
| denylist scan absent or incomplete | PASS |
| full-body density scan absent | PASS |
| internal-token density exceeds threshold | PASS |
| raw IDs outside marked support sections | PASS: no |

## Same-Artifact Repair Log

```text
No repair required after local diagnostic. The gate explicitly demotes internal vocabulary and
provides scan rules for future proposal/PDF generation.
```

## Final Verdict

```text
PASS
```

## Non-Claims

Vocabulary translation does not remove the need for technical evidence in supporting sections.
