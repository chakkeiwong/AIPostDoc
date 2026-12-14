# CS74 Claude Plan Review Prompt Round 01

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

Review this bounded summary of the CS74 plan. Do not request full artifact directories.

Context:

- CS72 surface smoke showed Codex subagent human-decision 5/5 but machine-contract 0/5; Claude worker human-decision 4/5 but machine-contract 0/5 with one disclosure-blocked condition.
- CS73 added a fixed surface-agent envelope. Codex subagent PR-01 smoke then passed 5/5 machine/human/leakage under the unchanged CS72 scorer. Product/runtime remained blocked.
- User says practical first target is spawned subagent behavior, like BGS work. Raw API smoke is optional/deferred.

CS74 objective:

- Turn the CS73 one-off envelope into durable benchmark infrastructure.
- Add regression gates proving old CS72 outputs still fail machine contract and CS73 exact-envelope outputs pass.
- Optionally run Claude Code worker with the same envelope as a surface check only.

Planned phases:

1. Phase 00: plan review and boundary freeze.
2. Phase 01: contract standardization and regression gates.
3. Phase 02: Claude worker same-envelope smoke, with blocker recorded if disclosure/runtime policy blocks.
4. Phase 03: final handoff.

Evidence contract:

- Primary criterion: documented reusable surface-agent contract plus tests that prove old-fail/new-pass behavior under the unchanged scorer.
- Vetoes: scorer loosened; historical outputs relabeled; wrapper-filled fields treated as raw model output; product/runtime simulated; Claude treated as authority; benchmark victory claimed from PR-01.
- Non-claims: no product capability, benchmark victory, held-out performance, raw API performance, implementation readiness, funding readiness, scientific correctness, or AI Junior PI runtime readiness.

Check:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop condition;
- unfair comparison;
- hidden assumption;
- stale context;
- environment mismatch;
- unsupported claim;
- artifact mismatch;
- Claude overuse or authority creep.

Findings first. End with exactly:

VERDICT: AGREE

or

VERDICT: REVISE
