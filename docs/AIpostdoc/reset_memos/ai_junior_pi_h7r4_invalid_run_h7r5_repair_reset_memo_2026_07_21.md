# H7R4 Invalid Run And H7R5 Repair Reset Memo

Date: 2026-07-21

## Restart State

Do not resume, recover, score, or dispatch another call in:

`/tmp/scholarly_harness_h7r4_live_2026_07_21`

H7R4 is invalid and non-rankable because recovery raced a still-live original
controller and action 2 began before canary inspection. Its two attempts and all
raw/bound outputs are preserved.

Canonical result:

`docs/AIpostdoc/results/ai_junior_pi_h7r4_live_comparison_result_2026_07_21.md`

## H7R5 Deterministic Repair

The successor contract is:

`tests/fixtures/scholarly_harness/h7r5/h7_contract.json`

It adds:

- one OS-level exclusive controller lock shared by dispatch and recovery;
- explicit `controller_active_recovery_veto` and
  `controller_active_no_concurrent_dispatch` states; and
- terminal usage/error bookkeeping for post-call validation failures.

Focused tests pass, including the exact concurrent-lock and terminal-call paths.
H7R5 has made zero model calls. Do not launch it without a new explicit PI
authorization.

## Protected Boundaries

- do not edit M7;
- do not modify the installed readability skill;
- do not commit or push;
- preserve H7R3 and H7R4 run directories and attempts;
- do not reinterpret H7R4's two calls as comparison evidence.
