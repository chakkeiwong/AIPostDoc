# CS77 Claude Plan Review Prompt Round 01

READ-ONLY REVIEW ONLY.
Do not edit files, run experiments, launch agents, or change state.

Codex is supervisor/executor. Claude is a read-only reviewer only and cannot authorize runtime, external
disclosure, model/API work, product capability, funding, proposal, or scientific claims.

Task: Review this bounded CS77 plan summary for feasibility, boundary safety, and benchmark validity. Do not ask
for full repository files.

CS77 objective: move from CS76 local benchmark infrastructure to benchmark-quality validation by freezing state,
creating sealed held-out variants, executing or blocking a subagent-first held-out slice, executing or blocking
same-surface baselines, expanding robustness, auditing benchmark quality, and preparing proposal claim boundaries.

Phase outline:

1. Phase 00: program setup and disclosure gate. Because CS76 final Claude review was blocked by external
   disclosure policy, CS77 may call Claude only after explicit CS77 disclosure approval; otherwise record blocker.
2. Phase 01: freeze post-CS76 scorer/test/manifest state and run full local self-tests.
3. Phase 02: construct sealed held-out variants with public packet/key separation, hashes, provenance, custody,
   leakage checks, and no output before freeze.
4. Phase 03: execute Codex subagent held-out slice only if approved; otherwise record execution blocker. No sealed
   keys to subagents. No scorer changes after outputs. Not product runtime.
5. Phase 04: execute same-surface baseline ladder only if approved. Frozen comparators:
   direct_agent, strong_prompt_baseline, skill_checklist_baseline, reset_memo_baseline, thin_wrapper_baseline;
   product/controller remains blocked unless separately approved and is not counted as a loss.
6. Phase 05: expand robustness/mutation controls; local robustness only, not held-out performance.
7. Phase 06: audit benchmark quality: false positives, sensitivity, fairness, leakage, reproducibility, claim
   boundaries.
8. Phase 07: write proposal-claim boundary packet, not canonical proposal edits unless separately approved.

Claim boundary:

- Allowed if evidenced: frozen benchmark state, sealed held-out construction, executed or blocked held-out slice,
  executed or blocked baseline ladder, local robustness controls, benchmark-quality audit.
- Forbidden without evidence: product/controller capability, product runtime readiness, funding readiness,
  implementation readiness, scientific correctness, complete ontology coverage, unscoped benchmark victory,
  AI Junior PI superiority, proposal acceptance.

Review checklist:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop conditions;
- unfair comparisons;
- hidden assumptions;
- stale context;
- environment mismatch;
- unsupported claims;
- artifact mismatch;
- approval/disclosure boundary errors.

Findings first. End with exactly:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
