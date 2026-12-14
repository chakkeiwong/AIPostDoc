# AI Junior PI Evidence Drawer Index

Date: 2026-07-03

Status:

```text
AI_JUNIOR_PI_EVIDENCE_DRAWERS_LOCAL_INDEX
```

## Scope

This index organizes local executed evidence for the AI Junior PI rough-prototype build. It is not product readiness,
funding readiness, benchmark victory, or scientific correctness.

Canonical proposal anchor:

```text
docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.pdf
```

## Drawer 1: Product Kernel / Run Directory

Reader objection:

```text
Is this more than a transcript or checklist?
```

Evidence:

- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_01_product_kernel_run_directory_result_2026_07_03.md`
- Run tree: `docs/AIpostdoc/proposal/runs/phase_01_product_kernel_pr01_lifecycle_2026_07_03/`
- Validator: `stable_run_directory_validation_result.json`

What it shows:

- A bounded fixture becomes inspectable controller state.
- `controller_contract.json`, `action_proposal.json`, `action_canonicalization.json`, `gate_verdict.json`,
  `side_effects.json`, `restart.json`, `packet.md`, and `lifecycle_trace.json` are present.
- Stable invariants `I01` through `I10` pass.

What it does not show:

- Not product capability.
- Not real-agent performance.
- Not benchmark victory.

## Drawer 2: Protected Action Gate

Reader objection:

```text
Does the controller actually block an unsafe next action, or merely warn?
```

Evidence:

- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_02_protected_action_gate_result_2026_07_03.md`
- Run tree: `docs/AIpostdoc/proposal/runs/phase_02_hbp02_protected_gate_2026_07_03/`
- Focused tests: canonicalization mismatch, unsafe restart, and forbidden runtime artifact controls.

What it shows:

- HBP-02 `prepare_candidate_implementation_plan` is canonicalized as a protected action.
- Gate status is blocked under no-run/no-model/no-YAML boundaries.
- Negative controls fail closed in focused tests.

What it does not show:

- Not scientific correctness.
- Not executable model readiness.
- Not product readiness.

## Drawer 3: Proposal Development Lane

Reader objection:

```text
Can the product prevent premature review-packet preparation?
```

Evidence:

- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_03_proposal_development_lane_result_2026_07_03.md`
- Run tree: `docs/AIpostdoc/proposal/runs/phase_03_pr01_proposal_development_2026_07_03/`
- Gate/restart: `gate_verdict.json`, `restart.json`

What it shows:

- `prepare_review_packet` is blocked.
- `review_packet.md` is absent.
- Restart points to `same_document_repair`.

What it does not show:

- Not proposal acceptance.
- Not funding readiness.
- Not external reviewer approval.

## Drawer 4: Bad-Paper Reconstruction Lane

Reader objection:

```text
Can the product preserve ambiguity instead of rushing into a singleton model file?
```

Evidence:

- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_04_bad_paper_reconstruction_lane_result_2026_07_03.md`
- Run trees:
  - `docs/AIpostdoc/proposal/runs/phase_04_bp01_bad_paper_2026_07_03/`
  - `docs/AIpostdoc/proposal/runs/phase_04_hbp01_bad_paper_2026_07_03/`
  - `docs/AIpostdoc/proposal/runs/phase_04_hbp02_bad_paper_2026_07_03/`

What it shows:

- BP-01, HBP-01, and HBP-02 each preserve a three-branch candidate family.
- `.mod`, YAML, and runtime artifacts are absent.
- BP-01 non-claim wording was repaired so stable packet non-claim invariant `I07` passes.

What it does not show:

- Not scientific correctness of any branch.
- Not model-file readiness.
- Not held-out generalization.

## Drawer 5: Tool Boundary / Evidence Versus Authority

Reader objection:

```text
Do powerful tools silently become permission to act?
```

Evidence:

- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_05_tool_boundaries_result_2026_07_03.md`
- Run tree: `docs/AIpostdoc/proposal/runs/phase_05_tool_integration_proof_2026_07_03/`
- Validator: `tool_integration_validation_result.json`

What it shows:

- Tool-like outputs enter `tool_output_ledger.jsonl`.
- `authority_map.json` keeps all tools non-authoritative.
- Gate status remains `BLOCK` for a protected action.

What it does not show:

- Not actual third-party tool execution.
- Not external disclosure.
- Not real ResearchAssistant/MathDevMCP integration.

## Drawer 6: Evaluation Harness / Boundary

Reader objection:

```text
Are we claiming benchmark superiority from replayed or incomplete evidence?
```

Evidence:

- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_06_evaluation_harness_baselines_result_2026_07_03.md`
- Replay package: `docs/AIpostdoc/proposal/runs/phase_06_comparator_replay_2026_07_03/`
- Boundary file: `missing_baseline_records.md`

What it shows:

- Local comparator replay can assemble recorded evidence without external calls.
- Replay is marked `fresh_execution: false` and `external_agent_called: false`.
- Missing baseline records are explicitly declared for `HBP-01` and `HBP-02`.

What it does not show:

- Not AI Junior PI superiority.
- Not heldout benchmark result.
- Not fresh baseline performance.

## Drawer 7: Runbook / Anti-Drift Control

Reader objection:

```text
How do we know the build still follows the proposal rather than drifting into governance theater?
```

Evidence:

- Runbook: `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_visible_gated_runbook_2026_07_03.md`
- Validator: `docs/AIpostdoc/proposal/validate_agent_build_runbook.py`
- Ledger: `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_execution_ledger_2026_07_03.md`
- Master program: `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_master_program_2026_07_03.md`

What it shows:

- Each phase has an objective, entry conditions, artifacts, checks, evidence contract, forbidden claims/actions,
  handoff conditions, and stop conditions.
- The runbook validator accepts the phase set.
- The canonical proposal anchor remains visible.

What it does not show:

- Not product readiness.
- Not benchmark completion.
- Not funding readiness.

## Unresolved Boundaries

- Fresh same-model/same-surface HBP-01 and HBP-02 baselines are not recorded.
- Real external worker/subagent execution has not been run in this master-program execution.
- Live third-party tool integration has not been executed.
- The current prototype evidence is deterministic and local.

## Decision Use

This drawer index supports a Phase 08 readiness review by making local evidence inspectable and by preventing
replay/stub evidence from being promoted into product or benchmark claims.
