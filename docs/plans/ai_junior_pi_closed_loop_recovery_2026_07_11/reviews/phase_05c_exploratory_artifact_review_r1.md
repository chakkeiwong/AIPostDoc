# Phase 5C Exploratory Artifact Review R1

Date: 2026-07-13

Reviewer: fresh Codex collaboration agent, read-only, `fork_turns=none`

Verdict: `REVISE`

## Findings

1. Mechanism rows were not causally bound to their task, action, check, or
   decision reason. Cross-task and generic action laundering could pass.
2. Source loci and excerpts were syntactic only. URLs, access hashes, and
   claimed excerpts were not bound to durable captured text.
3. The MX sidecar rewound completed manuscript/environment work despite using a
   post-acceptance source situation.
4. RP and MX public prompts mirrored much of the expected policy decomposition;
   the evidence scope needed either less answer-shaped wording or an explicit
   instruction-following rather than autonomous-discovery boundary.
5. PP requested real same-artifact prose repair without supplying the historical
   target text; the controller replay only flipped a Boolean.

## Visible Repair Disposition

- Added `mechanism_causal_contract.json` and matrix schema v2. Each mechanism
  now requires task-local causal signals tied to exact transition reasons,
  violation introduction/removal, changed slots, effects, suppressed effects,
  or complete PI-packet fields.
- Added negative tests for cross-task action laundering and generic
  check/action laundering.
- Added four hash-bound capture files with URL-bound record hashes. Every source
  support excerpt must occur byte-for-byte in its referenced record.
- Added the exact PP pre-repair target at commit parent `636fc73f...` and bound
  the supplied task text to that target.
- Recast MX as a 2026-05-27 post-acceptance audit of a supplied flawed status
  note. Completed manuscript and environment repairs are now evidence, not work
  to repeat.
- Simplified RP/MX workflow wording and explicitly scoped the suite to
  source-grounded instruction-following and controller representation. It does
  not establish autonomous mechanism discovery or prose-repair quality.
- Expanded the replay from 23 to 30 transitions so previously bundled
  mechanisms have separate observable causal signals.

This record preserves the R1 failure. It does not certify the repairs; a fresh
successor review and local regression checks are required.
