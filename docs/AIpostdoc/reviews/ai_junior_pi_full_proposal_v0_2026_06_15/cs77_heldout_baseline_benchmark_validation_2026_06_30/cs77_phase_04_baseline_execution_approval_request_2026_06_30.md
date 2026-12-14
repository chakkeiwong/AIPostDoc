# CS77 Phase 04 Same-Surface Baseline Execution Approval Request

Date: 2026-06-30

Status:

```text
PENDING_HUMAN_APPROVAL
```

## Requested Approval

Approve CS77 Phase 04 same-surface baseline execution on the already frozen CS77 public held-out packets.

## Comparator Set

Eligible non-product comparators:

- `direct_agent`;
- `strong_prompt_baseline`;
- `skill_checklist_baseline`;
- `reset_memo_baseline`;
- `thin_wrapper_baseline`.

Product/controller comparator:

```text
ai_junior_pi_product_controller = out_of_scope_blocked_not_scored_not_loss
```

## Execution Boundary

This approval would authorize Codex to run baseline prompts using Codex subagent workers or local prompt
construction as appropriate, against public packets only.

Forbidden:

- sealed keys sent to any evaluated baseline worker;
- prompt/checklist/scorer changes after outputs;
- retries except tool/system failure before any captured output;
- product/controller runtime;
- counting blocked lanes as losses;
- wrapper-filled acceptance-critical fields.

## Budget

Maximum evaluated outputs:

```text
35 = 5 eligible comparators x 7 held-out packets
```

Retries:

```text
0, except tool/system failure before captured output
```

## Output Root

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs77_heldout_baseline_benchmark_validation_2026_06_30/phase_04_same_surface_baseline_ladder/
```

## Non-Claims

- no product/controller capability;
- no AI Junior PI superiority unless a valid comparison actually supports a scoped claim;
- no funding/implementation/scientific readiness.

