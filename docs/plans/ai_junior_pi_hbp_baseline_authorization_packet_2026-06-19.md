# AI Junior PI HBP Baseline Authorization Packet Plan

Date: 2026-06-19

Status:

```text
ACTIVE_LOCAL_AUTHORIZATION_PACKET_ONLY
```

## Goal

Close master-plan frontier `0.859CS33` on the safe local branch by writing a compact authorization
packet for the missing HBP-01/HBP-02 baseline runs. The packet should make the human decision
concrete:

```text
Do we authorize fresh same-model baseline calls for HBP-01 and HBP-02?
```

## Skeptical Plan Audit

This plan could be wrong if it quietly runs the baselines. It will not. It only writes a local
authorization packet.

This plan could be wrong if it asks for a vague benchmark. The packet must name the exact missing
rows already declared in the replay package: HBP-01/HBP-02 under `direct_agent`, `strong_prompt`,
and `skill_checklist`.

This plan could be wrong if it implies that fresh baseline outputs alone prove AI Junior PI wins.
They do not. They only fill missing comparator rows. Scoring, replay assembly, and reader review
remain separate steps.

This plan could be wrong if it hides cost/risk. The packet must identify external model usage,
repo-content disclosure, prompt leakage, non-determinism, and possible baseline wins.

Audit verdict:

```text
AUDIT_PASS_LOCAL_PACKET_SAFE_EXTERNAL_EXECUTION_STILL_BLOCKED
```

## Evidence Contract

Question:

```text
Can we produce a human-readable authorization packet that lets the PI approve, deny, or modify the
missing HBP baseline execution without ambiguity?
```

Baseline/comparator:

```text
Existing comparator design, replay assembler package, recorded PR-01/BP-01 baseline rows, and
missing_baseline_records.md.
```

Pass criterion:

```text
Packet names exact proposed calls, inputs, output paths, scoring artifacts, stop rules, risks,
cost/disclosure boundary, and non-claims.
```

Veto diagnostics:

```text
packet authorizes execution by itself
packet omits exact fixture/condition matrix
packet omits disclosure/cost risk
packet implies benchmark win or product capability
packet asks for broad vague approval
```

Artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_authorization_packet_2026_06_19.md
```

## Planned Work

1. Inspect existing comparator and replay evidence.
2. Write the authorization packet.
3. Review the packet for human decision clarity and non-overclaiming.
4. Patch the master plan and close record if accepted.
5. Do not run Claude/Codex/external baseline calls.

## Non-Claims

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, AI Junior PI win over baselines, runtime,
`.mod`, YAML, model-file authorization, BGS correctness, or thesis progress.
