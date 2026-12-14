# Phase 4A-1 JSONL Firewall Plan Review Bundle

READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

## Objective

Review whether the next local, model-free repair gate can close a reproduced
Codex JSONL false pass without broadening authority or mistaking a zero tool
counter for evidence.

## Bound Artifacts

- program: `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/master_program.md`
- subplan: `docs/plans/ai_junior_pi_closed_loop_recovery_2026_07_11/subplans/phase_04a_01_codex_jsonl_firewall.md`
- blocked source snapshot SHA-256:
  `bf24e82ab47564d47f37a1d57f6b3e6b3f5571f2206f923e3909e5645fc4a382`
- blocked test snapshot SHA-256:
  `01a231f730a7b47452fe027c9a7ef9d11137a0401668f9dbc8aae65bf57b992f`

## Reproduced False Pass

The current parser accepts allowed coarse event/item types without exact
schemas or a required ordered thread/turn/item lifecycle. A nominal reasoning
item containing nested `command` and `tool_call` fields plus one completed
agent message can return `accepted=true` and `tool_event_count=0`, even with
missing thread/turn starts.

## Proposed Repair Invariant

- exactly one ordered thread and turn lifecycle;
- exact top-level schema per event type;
- exact safe schema per reasoning and agent-message item state;
- valid per-item state transitions and unique completion;
- recursive closure by exact schemas, so unknown/actionable nested fields are
  rejected rather than counted after the fact;
- exactly one completed agent message supplies the final payload;
- every original exploit receives a deterministic red test before repair;
- no provider/model contact and no Phase 4 live artifact.

## Evidence Contract

- Baseline: reproduced coarse-allowlist false pass.
- Primary criterion: original nested-field and lifecycle exploits fail closed;
  the exact positive lifecycle still passes.
- Vetoes: any unknown field, missing start, invalid transition, duplicate
  completion, or actionable nested payload is accepted.
- Explanatory only: parser speed, event count, and green test count by itself.
- Not concluded: SSE correctness, transport safety, G2, model behavior,
  product readiness, or authorization.

## Review Questions

1. Does the subplan define an implementable exact lifecycle without relying on
   `tool_event_count=0` as self-certification?
2. Are any event/item states or nested-field channels left materially
   unspecified?
3. Do the entry, exit, and stop conditions preserve the model-free and human
   authorization boundaries?
4. Would the planned artifacts directly demonstrate closure of the reproduced
   false pass?

Findings first. Review for wrong baseline, proxy promotion, hidden assumption,
stale context, environment mismatch, missing stop condition, unsupported
claim, artifact mismatch, feasibility, and boundary safety.

End with exactly:

VERDICT: AGREE

or:

VERDICT: REVISE

## Round 1 Fallback Review Record

- Claude gate: rejected before disclosure by external-workspace-data policy;
  no Claude content review occurred.
- Reviewer: fresh read-only Codex fallback, explicitly weaker than Claude.
- Reviewed subplan SHA-256:
  `1532dad1296ed6fdceaeb903deba9ee59878af02343417ec16e6e42985508ada`.
- Verdict: `REVISE`.
- Repairs requested: normative grammar/state machine, durable same-byte
  red-before-green evidence, explicit adversarial matrix, pinned provenance,
  and plan-hash binding.
- Same-subplan repair: all five requests were incorporated. A rereview must
  bind the new subplan hash; this Round 1 verdict cannot approve later bytes.

## Round 2 Bound Revision

- revised subplan SHA-256:
  `a05dcc33b81c640dd909784d417e19306e2b7237637d3d81a965b840064060e4`;
- immutable exploit fixture SHA-256:
  `77b754f6b6041dd4cb33fe228a21524d7018aac47372fc95f39dd5cb1a447a44`;
- pre-repair reproduction: exit `0`, `accepted=true`,
  `tool_event_count=0`, provider/model not contacted;
- pinned model-free bundle SHA-256:
  `f2c9acb40b8c3ca67b5cb062ab991f86589d92a2251ef6bb47a5e329df5f5949`;
- pinned native CLI: `codex-cli 0.144.1`, SHA-256
  `a96f944d1a596dbfb7fdd84f482be5c50e34b04bb371126840d873e4ebf26902`.

Round 2 should review the normative grammar, adversarial matrix, provenance,
same-byte replay, and boundary only. End with the required exact verdict.

## Round 2 Fallback Review Record

- Reviewer: same fresh read-only Codex fallback.
- Bound subplan: `a05dcc33b81c640dd909784d417e19306e2b7237637d3d81a965b840064060e4`.
- Verdict: `REVISE`.
- Remaining finding: exact parsed-object schemas did not reject duplicate raw
  JSON member names, allowing last-key-wins concealment.
- Repair: the normative decoder now rejects duplicate decoded member names at
  every object depth before mapping materialization, with explicit event,
  item, usage, actionable-first, and equivalent-escape cases.
