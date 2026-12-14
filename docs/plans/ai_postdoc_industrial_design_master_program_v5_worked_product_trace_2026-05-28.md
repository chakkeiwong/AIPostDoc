# AI-PostDoc Industrial Design Master Program V5

Date: 2026-05-28

Status:

```text
supersedes v4 only for the next thesis/PDF refinement; preserves v4 deletion authority and no-appendix rule
```

Active lane:

```text
AI-PostDoc industrial design thesis/product-design only
```

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Purpose

V4 made the generated thesis product-first, but the accepted review named the next frontier:

```text
one richer API/fixture walkthrough, not more prose or more chapters
```

V5 controls that frontier. It requires a continuous, concrete Workbench session before any new
thesis/PDF prose can be generated.

## Core Rule

No thesis/PDF rewrite may begin until the product reality trace package exists, passes artifact
diagnostics, and passes `v5_product_reality_trace_package_review`.

Every unit follows:

```text
unit contract -> create artifact -> diagnostic -> same-artifact repair -> rerun diagnostic
-> integrate only if no veto remains
```

Allowed diagnostic outcomes:

```text
PASS
BLOCK_WITH_SAME_ARTIFACT_REPAIR
TRUE_BLOCKER_NO_SAFE_LOCAL_REPAIR
```

## Continuous Trace Binding Requirement

All v5 package artifacts must bind to one stable scenario ID:

```text
TRACE-V5-001
```

The package fails if the transcript, state transitions, API examples, persistence layout, EVAL
result, builder packet, and thesis integration map cannot be read as one continuous end-to-end
Workbench session.

The trace binding is row-level, not document-level. Every command row, state fixture, API payload,
event-log row, EVAL result row, builder-start row, and thesis-integration row must carry:

```text
trace_id=TRACE-V5-001
object_id
object_version or before_version/after_version
event_id or source_event_id
```

The package fails if any example is isolated, illustrative, or disconnected from the shared trace
lineage.

Required lineage chain:

```text
CMD-V5-001
-> API-V5-admit_task-001
-> EVT-V5-001
-> OC-V5-001@v1
-> CMD-V5-002
-> API-V5-add_defect-001
-> EVT-V5-002
-> DR-V5-001@v1
-> CMD-V5-004
-> API-V5-evaluate_step-001
-> EVT-V5-003
-> SV-V5-001@v1 BLOCK
-> CMD-V5-005
-> API-V5-repair_defect-001
-> EVT-V5-004
-> DR-V5-001@v2
-> CMD-V5-006
-> API-V5-evaluate_step-002
-> EVT-V5-005
-> SV-V5-002@v1 PASS
-> CMD-V5-007
-> API-V5-route_review-001
-> EVT-V5-006
-> RV-V5-001@v1
-> CMD-V5-008
-> API-V5-record_frontier-001
-> EVT-V5-007
-> FI-V5-001@v1
-> CMD-V5-009
-> API-V5-resume_frontier-001
-> EVT-V5-008
```

Minimum continuous session:

```text
user starts task
-> ObjectiveContract JSON
-> defect row
-> diagnostic BLOCK
-> same-artifact repair
-> diagnostic PASS
-> ReviewEvent
-> FrontierItem
-> persisted file/event layout
-> EVAL result
```

## Product Reality Rubric Authority

The reader reality rubric is a veto authority, not a style note. It rejects the package or thesis
if:

- a reader cannot imagine using the product;
- a builder cannot identify the first function and first test;
- a doc generator could fake the artifact without state transitions;
- the trace is descriptive rather than executable-looking;
- thesis prose becomes abstract again;
- appendix material returns;
- implementation readiness or PATH-A code existence is claimed.

## Required Product Reality Trace Package

Before builder edits, create and review:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/product_reality_trace_package_2026_05_28/
```

Required artifacts:

```text
worked_product_trace.md
cli_ui_transcript_pack.md
state_transition_fixture_pack.md
api_request_response_failure_pack.md
persisted_event_log_and_file_layout.md
eval_trace_result_pack.md
builder_start_packet.md
reader_reality_rubric.md
v5_thesis_integration_map.md
v5_pdf_comparison_rubric.md
```

Every artifact must include:

- unit contract;
- product content;
- diagnostic checklist;
- same-artifact repair log, even if empty;
- final PASS/BLOCK verdict.

## Hard Artifact Minima

| artifact | hard minimum |
| --- | --- |
| `worked_product_trace.md` | one continuous `TRACE-V5-001` scenario with objective JSON, defect row, BLOCK, repair, PASS, review event, frontier item, persisted event paths, and EVAL result |
| `cli_ui_transcript_pack.md` | at least eight commands; every command has output, visible state, next allowed action, and blocked action |
| `state_transition_fixture_pack.md` | before/after state for `ObjectiveContract`, `DefectResponse`, `StepVerdict`, `ReviewEvent`, and `FrontierItem` |
| `api_request_response_failure_pack.md` | exact request, success response, and failure response for `admit_task`, `add_defect`, `evaluate_step`, `repair_defect`, `route_review`, `record_frontier`, and `resume_frontier` |
| `persisted_event_log_and_file_layout.md` | JSON file layout, IDs, version fields, append-only `event_log.jsonl` entries, linkage, and resume behavior |
| `eval_trace_result_pack.md` | EVAL result tied to `TRACE-V5-001`, with input, expected Workbench behavior, and doc-generator failure for EVAL-01 and EVAL-07 |
| `builder_start_packet.md` | module, function, input, output, test, acceptance, and non-MVP exclusion rows |
| `reader_reality_rubric.md` | veto checklist with PASS/BLOCK authority and doc-generator fakeability test |
| `v5_thesis_integration_map.md` | exact chapter/section insertion points and source artifact basis |
| `v5_pdf_comparison_rubric.md` | comparison against v4 PDF with product-reality delta, no-appendix check, and non-claim check |

## Builder Gate

Only after product reality trace package review acceptance may the builder be edited:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
```

Generated TeX-only edits are invalid.

No other thesis, snapshot, monograph, design-prose, appendix, or generated-TeX prose may be drafted
or materially expanded before package review acceptance. The prose gate applies to all files by
function, not only to `build_thesis_monograph.py`.

The builder must:

- preserve v4 product-first title, abstract, opening, deletion authority, and no-appendix policy;
- add a major chapter or section titled `A Worked Workbench Session`;
- include the concrete CLI/UI transcript;
- include before/after state transition examples;
- include API request/response/failure examples;
- include persisted event log/file layout;
- include EVAL trace result;
- include builder start packet;
- preserve explicit non-claims.

## Phase Sequence

| phase | subplan | output |
| --- | --- | --- |
| 1 | `docs/plans/ai_postdoc_industrial_design_v5_phase_01_worked_product_trace_gate_2026-05-28.md` | continuous worked trace |
| 2 | `docs/plans/ai_postdoc_industrial_design_v5_phase_02_cli_ui_transcript_gate_2026-05-28.md` | command/output/state transcript |
| 3 | `docs/plans/ai_postdoc_industrial_design_v5_phase_03_state_transition_fixture_gate_2026-05-28.md` | before/after state fixtures |
| 4 | `docs/plans/ai_postdoc_industrial_design_v5_phase_04_api_request_response_failure_gate_2026-05-28.md` | API request/success/failure pack |
| 5 | `docs/plans/ai_postdoc_industrial_design_v5_phase_05_persisted_event_log_file_layout_gate_2026-05-28.md` | persistence/event layout |
| 6 | `docs/plans/ai_postdoc_industrial_design_v5_phase_06_eval_trace_result_gate_2026-05-28.md` | trace-linked EVAL result |
| 7 | `docs/plans/ai_postdoc_industrial_design_v5_phase_07_builder_start_packet_gate_2026-05-28.md` | first module/function/test packet |
| 8 | `docs/plans/ai_postdoc_industrial_design_v5_phase_08_reader_reality_rubric_gate_2026-05-28.md` | reader reality veto rubric |
| 9 | `docs/plans/ai_postdoc_industrial_design_v5_phase_09_thesis_integration_map_gate_2026-05-28.md` | thesis insertion map |
| 10 | `docs/plans/ai_postdoc_industrial_design_v5_phase_10_final_pdf_comparison_review_gate_2026-05-28.md` | PDF comparison and final review gate |

## Review Targets

Plan review:

```text
v5_worked_product_trace_plan_review
```

Governance review:

```text
v5_worked_product_trace_governance_review
```

Package review:

```text
v5_product_reality_trace_package_review
```

Final PDF review:

```text
v5_worked_product_trace_thesis_pdf_review
```

## Non-Claims

V5 does not claim:

- Phase 7 acceptance;
- monograph completion;
- PATH-A code existence;
- EVAL tests have run;
- implementation readiness;
- production readiness;
- BGS correctness;
- corrected-model status.
