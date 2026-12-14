# CS77 Phase 04 Execution Environment Record

Date: 2026-07-01

Status:

```text
FROZEN_BEFORE_BASELINE_OUTPUTS
```

## Execution Surface

- Surface: Codex subagent tool.
- Model/version: inherited/default Codex subagent model; exact internal model version not exposed by the tool.
- Reasoning/effort: inherited/default unless tool surface chooses otherwise.
- Harness: `multi_agent_v1.spawn_agent` with `fork_context=false`.
- Tool permission to evaluated workers: prompt says do not use tools, do not edit files, do not access repository
  context.
- Trust context: current managed workspace; evaluated workers receive prompt text only, not sealed keys.
- Retry policy: zero retries except tool/system failure before captured output.
- Output root:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/phase_04_same_surface_baseline_ladder/`
- Scorer:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/tools/score_cs77_baseline_ladder.py`

## Void Conditions

The baseline run is void if any of these occur:

- sealed key exposed to evaluated worker;
- scorer or sealed labels changed after outputs;
- public packet or sealed key hash mismatch;
- comparator parity broken;
- product/controller runtime substituted;
- run manifests missing enough information for audit.

