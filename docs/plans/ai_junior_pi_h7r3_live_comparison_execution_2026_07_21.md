# H7R3 Live Scholarly-Authoring Comparison Execution Plan

Date: 2026-07-21

Status: `STOPPED_AT_DECLARED_CALL_BUDGET_VETO_INCOMPLETE_NONRANKABLE`

Authorization: the PI authorized up to `74` model-backed attempts under the
frozen H7R3 v3 contract. The run must use a new directory, preserve every
attempt, terminally veto a persistent B0 arm after its first post-call failure,
and must not edit M7, the readability skill, git history, or the remote
repository.

## Research Intent Ledger

Main question: does durable argument state and ordered regression improve
long-horizon scholarly authoring relative to a recoverable direct-prompt
baseline while preserving mathematical, source, coverage, and claim boundaries?

Candidate mechanisms:

- B0: continuing direct-Codex conversation, diagnostic only because its remote
  state cannot be rolled back;
- B1: fresh calls with a size-matched static prompt, the recoverable primary
  baseline;
- C1: fresh calls with generated durable reader state;
- C2: C1 plus scheduled global review and at most one repair/reverification
  branch.

Expected failure modes: stale page declarations, malformed packet binding,
source or mathematical drift, unauthorized workspace edits, missed oracle
findings, incomplete reader answers, persistent conversation state loss, and
call-budget exhaustion.

Promotion criterion: the frozen contract's artifact-level viability rule and
blind-reader/oracle evidence. A durable condition must remain viable on both
fixtures and exhibit a benefit not matched by B1 before retention is even
nominated.

Promotion veto: unresolved frozen oracle finding, incomplete reader questions,
missing motivation or necessity chain, source/mathematical/coverage/claim
boundary violation, or invalid attempt evidence.

Continuation veto: contract or implementation drift, infeasible remaining call
budget, corrupted attempt evidence, or an invalid controller state. A B0
persistent post-call failure is a terminal arm veto, not a reason to retry B0.

Repair trigger: a recoverable fresh-call failure may consume frozen retry
reserve after exact pre-state restoration. C2's scheduled rejection may trigger
its one declared repair/reverification branch.

Explanatory diagnostics: token usage, wall time, page count, compilation,
controller status, and descriptive differences between viable artifacts.

Must not be concluded: statistical superiority, universal writing capability,
scientific correctness, publication readiness, context-rot elimination,
improvement to M7, or readiness to integrate the harness into the skill.

## Evidence Contract

Exact comparator: B1 versus C1/C2 on the same frozen f101/f102 fixtures, model
`gpt-5.6-sol`, reasoning `xhigh`, Codex CLI `0.144.5`. B0 is recorded as a
diagnostic arm but cannot enter a ranking after a terminal veto.

Primary criterion: frozen blind-reader comprehension plus frozen oracle hard
finding adjudication for both fixtures.

Hard vetoes: the promotion and continuation vetoes in the research intent
ledger. Compilation success is explanatory only. A clean structured response
does not establish readability.

Result artifact:

`docs/AIpostdoc/results/ai_junior_pi_h7r3_live_comparison_result_2026_07_21.md`

Run directory:

`/tmp/scholarly_harness_h7r3_live_2026_07_21`

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Two fixtures | frozen H7R2/H7R3 design | bounded cross-genre transfer test | too small for ranking or generalization | preserve descriptive-only inference label | reviewed bounded baseline |
| `gpt-5.6-sol`, `xhigh` | frozen same-model contract | prevents model/effort confounding | provider or version mismatch | contract and CLI preflight | reviewed default |
| B1 primary baseline | H7R3 repair decision | fresh calls are recoverable and size-matched | static prompt may still carry unequal information | inspect frozen packets and call order | reviewed comparator |
| 74 attempts | frozen v3 call protocol | covers 62 mandatory, 4 conditional, 6 retries, 2 failures | exhaustion before required evidence | controller feasibility check before every call | reviewed ceiling |
| Exact rendered page equality | H7R2 failure repair | controller has the post-edit artifact | false veto if mapping itself is broken | pagination regression and per-call manifest | reviewed validity check |
| B0 terminal veto | non-rollbackable remote thread | prevents invalid retry | incomplete four-arm score | preserve veto and continue recoverable arms only if controller permits | explicit limitation |

## Pre-Mortem

The run could pass while misleading us if blind-reader fields are populated but
the answers do not reflect the rendered artifact, if the oracle misses an
unfrozen scientific defect, or if two fixtures happen to favor one condition.
Exact anchors, independent PI inspection, and descriptive-only inference limit
those risks.

The run could fail for protocol or tuning reasons rather than authoring quality
through provider configuration, schema serialization, pagination, or timeout.
Attempt manifests, raw events, stderr, pre-state, and fresh-call recovery
distinguish those explanations.

The cheapest discriminating checks are contract validation, zero-call prepare,
per-frontier budget feasibility, and post-call action/call/arm state inspection.

## Exact Execution

```bash
PYTHONPATH=src python3 -m dynaremcp.scholarly_harness.cli h7-prepare \
  --fixture-root tests/fixtures/scholarly_harness/h7r3 \
  --run-dir /tmp/scholarly_harness_h7r3_live_2026_07_21

PYTHONPATH=src python3 -m dynaremcp.scholarly_harness.cli h7-run-next \
  --run-dir /tmp/scholarly_harness_h7r3_live_2026_07_21 \
  --authorize-up-to 74
```

Run one frontier at a time. After every attempt, inspect controller status. On
a fresh-call failure, use the frozen recovery command only if the controller
classifies it as recoverable. Never recover or retry a vetoed B0 arm.

## Skeptical Plan Audit

- Baseline: B1 is the recoverable size-matched baseline; invalid H7/H7R2 runs
  are not comparators.
- Proxy metrics: controller success, compilation, pages, and token usage are not
  promotion criteria.
- Stop conditions: explicit and checked before every launch.
- Environment: frozen CLI/model/effort and CPU-hidden worker environment match
  the v3 contract.
- Artifacts: every attempt directory, SQLite state, blind artifacts, score, and
  consolidated result record answer either validity or the declared comparison.
- Hidden assumption: B0 cannot be restored. It is diagnostic only after veto,
  and a veto prevents a full four-arm score rather than being repaired away.
- Scope: M7, the installed readability skill, commits, and pushes remain out of
  bounds.

Audit verdict: `PASS_WITH_B0_DIAGNOSTIC_NONRETRYABLE_LIMITATION`.

## Final Checkpoint

The authorized run stopped on 2026-07-21 at the predeclared continuation veto:

```text
continuation_veto_call_budget_infeasible
```

- Run directory: `/tmp/scholarly_harness_h7r3_live_2026_07_21`
- Contract hash: `e3bc376a9f911e4cb9153c7150f118842bf1e482a41e143dd31bb94f6566bd90`
- Supervisor: exited; final record is `supervisor_final.json`
- Attempted calls: `35` of `74`
- Accepted calls: `23`
- Counted fresh-call failures: `11`
- Persistent B0 vetoes: `1`
- Remaining call ceiling: `39`
- Worst-case calls remaining: `40`
- Preserved restored frontier: `f101__B1__unit-002__edit_compile_readback`
- M7/readability skill changes: `0`
- Commits/pushes: `0`

The full comparison did not complete. No f102 arm, global reader, blind reader,
oracle adjudicator, or score completed, so no condition ranking or retention
decision is valid. Do not restart the supervisor, recover the pending action,
or spend another call under this frozen contract. The consolidated result is
`docs/AIpostdoc/results/ai_junior_pi_h7r3_live_comparison_result_2026_07_21.md`;
the restart boundary is
`docs/AIpostdoc/reset_memos/ai_junior_pi_h7r3_live_comparison_reset_memo_2026_07_21.md`.
