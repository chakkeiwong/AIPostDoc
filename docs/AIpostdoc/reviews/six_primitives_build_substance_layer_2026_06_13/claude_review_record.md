# Claude Review Record

Date: 2026-06-13

Review command:

```text
timeout 240 bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name six-primitives-build-substance-review-r1 --model sonnet --effort low "Read and follow docs/AIpostdoc/reviews/six_primitives_build_substance_layer_2026_06_13/claude_compact_review_prompt.md exactly. Do not edit files."
```

## Verdict

```text
ACCEPT_WITH_LIMITS
```

## Reviewer Summary

Claude judged that each primitive has concrete substance: what it does, example usage, build path,
state object, and first fixture. It also judged that the package mostly answers the prompt/skill
file objection through typed state, transition checks, forbidden-action enforcement, durable
restart state, and negative controls.

Claude also judged that a small engineering team could identify the first build slice: local
CLI/library, markdown/JSON or JSONL state, modules such as `contracts.py`, `claim_gate.py`,
`handoff.py`, `fixtures.py`, `state_store.py`, and minimal CLI plus fixture-driven tests.

## Required Fixes Raised

Claude raised three practical limits:

1. Some self-certifying PASS tables and verdict blocks added a compliance smell.
2. The package needed one stitched end-to-end example through the stack.
3. The day-one MVP core should be separated more sharply from later companion structure.

## Repair Applied

The package was patched to:

- add `One Stitched Walkthrough` to `build_substance_layer.md`, using the grant-abstract case from
  input through prompt failure, ContractRecord, ClaimBoundary, HandoffLedger, EvaluationFixture, and
  final output folder;
- add `Day-One Hard Core` to `build_substance_layer.md`, naming ContractRecord, ClaimBoundary,
  HandoffLedger, EvaluationFixture, state store, minimal CLI, and FX-01/FX-02/FX-03/FX-06;
- mark DriftVerdict, HumanDecisionPacket, review routing, MCP orchestration, UI, and multi-user
  permissions as deferred companion structure for the first proof;
- add the same day-one/deferred split to `sprint_ticket_pack.md`;
- add hard-core and deferred state object split to `build_path_decision_log.md`;
- remove the self-certifying artifact-local PASS table from the readable `build_substance_layer.md`;
- update local common-sense review to reflect the post-Claude repair.

## Post-Repair Checks

Post-repair checks confirmed:

- `One Stitched Walkthrough` is present;
- `Day-One Hard Core` is present;
- deferred companion structure is present;
- the key output sentence `Do not prepare the internal-review packet. Repair aims and feasibility
  first.` is present;
- the readable layer no longer contains the removed self-certifying diagnostics table;
- non-claim boundaries remain present.

## Authority Scope

This review certifies only product-design substance with limits. It does not certify product
capability, implementation readiness, production readiness, proposal acceptance, funding readiness,
thesis progress, BGS correctness, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy.
