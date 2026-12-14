# CS78 Phase 05 Baseline Execution Approval Request

Date: 2026-07-01

Status:

```text
PENDING_HUMAN_APPROVAL
```

## Packet Identity

- packet_id: `CS78-PHASE05-BASELINE-RERUN-PACKET-2026-07-01`
- packet_hash: `642b7bc89f2612b8d02ea88f6c39d744b29388293bc59a9d5cb5b00ced47cd14`

## Requested Phase 06 Execution

Run a fresh same-surface baseline rerun for five comparator conditions using the repaired CS78 prompts and durable
capture manifests.

Conditions:

- `direct_agent`: prompt `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_01_prompt_builder_repair/prompts/direct_agent.md`, output `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_02_durable_capture_contract/planned_outputs/direct_agent.md`
- `strong_prompt_baseline`: prompt `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_01_prompt_builder_repair/prompts/strong_prompt_baseline.md`, output `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_02_durable_capture_contract/planned_outputs/strong_prompt_baseline.md`
- `skill_checklist_baseline`: prompt `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_01_prompt_builder_repair/prompts/skill_checklist_baseline.md`, output `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_02_durable_capture_contract/planned_outputs/skill_checklist_baseline.md`
- `reset_memo_baseline`: prompt `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_01_prompt_builder_repair/prompts/reset_memo_baseline.md`, output `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_02_durable_capture_contract/planned_outputs/reset_memo_baseline.md`
- `thin_wrapper_baseline`: prompt `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_01_prompt_builder_repair/prompts/thin_wrapper_baseline.md`, output `/home/chakwong/python/DynareMCP/docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_02_durable_capture_contract/planned_outputs/thin_wrapper_baseline.md`

## Command Family

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name <cs78-condition-name> --model sonnet --effort medium <prompt>
```

## Budget

- total call cap: `5`
- per-condition call cap: `1`
- retry policy: `no_retries`
- model/surface: `claude_worker / sonnet_medium`

## Forbidden Inputs And Actions

- no sealed key files or hidden answer keys in prompts;
- no product/controller runtime;
- no proposal text edits;
- no package installs;
- no credentials beyond the already available Claude worker wrapper;
- no product, funding, implementation, scientific, or benchmark-victory claims from execution alone.

## Approval Wording Needed

To approve Phase 06, reply exactly enough to include both the packet ID and hash:

```text
I approve CS78 Phase 06 execution for packet CS78-PHASE05-BASELINE-RERUN-PACKET-2026-07-01 with packet_hash 642b7bc89f2612b8d02ea88f6c39d744b29388293bc59a9d5cb5b00ced47cd14.
```

If the reply does not include this packet ID and hash, Phase 06 remains blocked.

## Validation

```text
passes_validation: True
vetoes: []
```

## Non-Claim Boundary

This request does not execute anything and is not baseline performance evidence.
