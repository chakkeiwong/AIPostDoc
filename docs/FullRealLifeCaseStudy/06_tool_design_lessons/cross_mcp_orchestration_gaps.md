# Cross-MCP Orchestration Gaps From BGS Pilot

Evidence source: Phases 0-2.

## Blockers

- The handoff between ResearchAssistant and DynareMCP needs an agreed machine-readable status vocabulary. This pilot used `parsed_needs_review`, `metadata_only`, and `blocked_by_permission`; these should become common contract values.

## High-Value Improvements

- Add a shared `evidence_status` schema for `quoted`, `parsed`, `derived`, `checked`, `implemented`, `blocked`, `hypothesis`, and `rejected`.
- Add a shared `permission_scope` field to all outputs so agents can distinguish metadata-only inspection from raw source inspection and runtime execution.
- Add an orchestration report generator that writes the morning review report directly from phase logs and tool-call traces.

## Documentation/User-Education Gaps

- The safe overnight workflow worked because permissions were narrow and explicit. This should be captured as a reusable prompt/template.



## Phase 3b Observations - 2026-05-15T01:22:38+08:00

- Blocker/high value: the three-tool workflow needs a shared evidence-status schema distinguishing raw parser output, manual transcription, human-reviewed equation, diagnostic audit, and implementation-ready block.
- High value: the orchestrator should enforce gate transitions: Phase 3a worklist -> Phase 3b transcription -> human review -> Phase 4 spec -> Dynare prototype.
- Documentation gap: users need a visible explanation that a YAML implementation and a paper equation are different evidence layers, not competing ground truths.

## Phase 4-10 Research-Salvage Observations - 2026-05-15T08:47:52+08:00

- Blocker: the workflow needs a persistent anti-drift controller. Future agents should be forced to
  restate the research-salvage objective before local repair, code generation, or runtime work.
- Blocker/high value: add a shared problem-card schema across all MCPs with anomaly, witnesses,
  hypotheses, primitive derivation target, tests, surviving/rejected worlds, and tool-design lesson.
- High value: add a `salvage_decision_package` report generator: discard, salvage reduced
  mechanism, continue reconstruction, request evidence/human judgment, or full replication
  candidate.
- High value: add a safe overnight runner that updates run manifests, tool traces, problem cards,
  learning notes, and stop reasons automatically.
- High value: add a guidebook/prompt skill pack for "When the paper and code are both bad."

## Branch Microscope Pattern (2026-05-15T14:12:00+08:00)

- High-value orchestration pattern: when an unresolved model choice survives algebraic tests, generate small branch-specific diagnostic instruments and score their symbol/timing consequences. The C.77 paper-bank-held and YAML-aggregate branches showed how to continue safely without forcing a full model.

## Iteration 8 Orchestration Gaps (2026-05-15T22:21:54+08:00)

- Add gate-selection logic: after source parity, pivot to OBC/runtime/data/likelihood gates instead
  of growing branches.
- Add typed `review_debt` and `runtime_unvalidated` statuses so source-supported semantics do not
  become implementation claims.
- Add a final-report generator that refreshes stale final reports after later tree-search
  iterations.
