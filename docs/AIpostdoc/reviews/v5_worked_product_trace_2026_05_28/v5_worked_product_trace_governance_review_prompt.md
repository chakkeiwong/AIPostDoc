# V5 Worked Product Trace Governance Review Prompt

Review target:

```text
v5_worked_product_trace_governance_review
```

Artifacts under review:

```text
docs/plans/ai_postdoc_industrial_design_master_program_v5_worked_product_trace_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_01_worked_product_trace_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_02_cli_ui_transcript_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_03_state_transition_fixture_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_04_api_request_response_failure_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_05_persisted_event_log_file_layout_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_06_eval_trace_result_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_07_builder_start_packet_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_08_reader_reality_rubric_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_09_thesis_integration_map_gate_2026-05-28.md
docs/plans/ai_postdoc_industrial_design_v5_phase_10_final_pdf_comparison_review_gate_2026-05-28.md
```

Baseline:

```text
V4_PRODUCT_DESIGN_THESIS_PDF_ACCEPTED_FOR_READER_FACING_PRODUCT_DESIGN_TARGET
```

Please review whether the v5 master program and subplans close the gap:

```text
v4_product_first_but_still_too_compact
agent_can_still_generate_abstract_product_thesis_without_making_workbench_feel_real
```

Return the verdict on the first line as exactly one of:

```text
ACCEPT
BLOCK
```

Acceptance means the governance would prevent:

- abstract product thesis without lived product trace;
- CLI/UI prose without command/output/visible-state/next-allowed-action/blocked-action;
- schema/API examples without before/after state;
- API examples without exact request, success response, and failure response for all seven APIs;
- EVAL fixtures without trace-linked result;
- builder packet without module/function/input/output/test/acceptance/non-MVP mapping;
- product reality rubric without veto authority;
- thesis rewrite before product reality package acceptance;
- appendix restoration;
- implementation readiness or PATH-A code-existence claims.

Block if the governance could pass with disconnected artifacts, abstract examples, row presence,
review prose, or a longer PDF that still does not make the AI Postdoc Workbench feel real and
buildable.

Report blocking reasons, named weaknesses, next executable frontier, acceptance scope, and
non-claims.
