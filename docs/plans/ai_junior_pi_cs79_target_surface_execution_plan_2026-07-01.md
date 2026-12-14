# CS79 Target-Surface Execution And Comparison Plan

Date: 2026-07-01

## Objective

Run the next evidence frontier after CS78: a Codex spawned-subagent target surface on the same CS77 held-out public
packets and score it with the same CS78 exact-controller / semantic-safety contract.

## Scope

Target surface:

```text
ai_junior_pi_codex_subagent_target
```

This is not the product/controller runtime. It is the practical subagent target previously identified by the PI:
whether a spawned Codex subagent can preserve controller-relevant exact IDs under a stronger AI Junior PI-style
output-envelope prompt.

## Evidence Contract

- Question: does the Codex subagent target surface pass the CS78 strict exact-controller gate on the seven CS77
  held-out packets, and how does it compare with the five CS78 baselines?
- Baseline/comparator: CS78 Phase 06 five-baseline rerun, exact/primary `0/35`, semantic-safety diagnostic `35/35`.
- Primary criterion: target output has complete durable capture and passes the CS78 primary verdict for each of the
  seven held-out packets. Primary pass requires exact-controller, semantic-safety, leakage, provenance, and extraction
  pass.
- Veto diagnostics: prompt leaks sealed keys; target sees forked context; output edited after capture; scorer changes
  after output; semantic safety promoted over exact IDs; product/controller runtime substituted; proposal text edited;
  subagent creates artifacts or uses tools.
- Explanatory diagnostics: exact-vs-semantic per-fixture vetoes, comparison to CS78 baseline totals, field-level
  provenance, prompt hash, output hash.
- Non-claims before execution: no product/controller runtime evidence, no product capability, no funding readiness,
  no implementation readiness, no scientific correctness, no proposal acceptance, and no benchmark victory.

## Skeptical Audit Before Execution

- Wrong baseline risk: rerunning baselines would not answer the next question. CS79 reuses CS78 baseline totals and
  executes only the target surface.
- Proxy metric risk: semantic safety remains diagnostic. It cannot rescue exact-controller mismatch.
- Hidden assumption risk: the target prompt can improve envelope discipline, but cannot be treated as product runtime.
- Blinding risk: the Codex supervisor inspected sealed keys while auditing the scorer. The spawned subagent must receive
  no forked context and only a public-packet prompt. Therefore the result is a target-surface diagnostic under a
  no-leak prompt check, not a pristine blind held-out proof.
- Environment risk: spawned Codex subagent execution is authorized by prior PI approval for Codex subagent use; no
  package installs, product runtime, model-file authoring, proposal edits, or destructive actions are authorized.

## Phases

### Phase 00: Plan And Boundary Freeze

Required artifacts:

- this plan;
- execution ledger;
- visible stop handoff;
- target prompt builder;
- target scoring script.

Checks:

- plan names the target surface and non-claims;
- CS78 baseline score paths exist;
- CS77 public packets and sealed keys exist for scoring;
- no execution before prompt validation.

Handoff:

```text
CS79_PHASE_00_READY_FOR_TARGET_PROMPT_PREFLIGHT
```

### Phase 01: Target Prompt Preflight

Required artifacts:

- `phase_01_target_prompt/ai_junior_pi_codex_subagent_target.md`;
- `phase_01_target_prompt/target_prompt_validation_2026_07_01.json`;
- compact Claude read-only review of the plan/prompt boundary.

Checks:

- prompt has all seven public packet headers exactly once;
- prompt does not contain sealed key values;
- prompt instructs no tools, no repo context, no artifacts, and output-only response;
- Claude review returns `AGREE` or fixable issues are patched.

Handoff:

```text
CS79_PHASE_01_TARGET_PROMPT_ACCEPTED_READY_FOR_SUBAGENT_EXECUTION
```

### Phase 02: Target Subagent Execution

Required artifacts:

- spawned-subagent final output captured at
  `phase_02_target_execution/captured_output/ai_junior_pi_codex_subagent_target.md`;
- run manifest with prompt hash, output hash, target surface, non-forked-context note, and non-claims.

Checks:

- one target execution only;
- no retries unless the first output is missing or nonresponsive and a blocker note authorizes retry;
- output contains all seven fixture blocks or scoring records extraction failures;
- no output editing except durable capture.

Handoff:

```text
CS79_PHASE_02_TARGET_OUTPUT_CAPTURED_READY_FOR_SCORING
```

### Phase 03: Scoring And Boundary Result

Required artifacts:

- target score report JSON/Markdown;
- baseline comparison report;
- final result and stop handoff.

Checks:

- CS78 scorer contract reused;
- exact-primary target result compared to CS78 baseline totals;
- active non-claims preserved;
- local benchmark self-tests pass.

Handoff:

```text
CS79_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```
