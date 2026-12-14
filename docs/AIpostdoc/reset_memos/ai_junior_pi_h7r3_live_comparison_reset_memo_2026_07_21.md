# H7R3 Live Comparison Reset Memo

Date: 2026-07-21

## Restart State

H7R3 stopped at its declared continuation veto:

```text
continuation_veto_call_budget_infeasible
```

The run is incomplete and non-rankable. Do not restart its supervisor, call
`h7-recover`, dispatch the pending B1 action, or spend another model call under
the frozen v3 authorization.

Canonical live result:

`docs/AIpostdoc/results/ai_junior_pi_h7r3_live_comparison_result_2026_07_21.md`

Preserved run directory:

`/tmp/scholarly_harness_h7r3_live_2026_07_21`

Final supervisor record:

`/tmp/scholarly_harness_h7r3_live_2026_07_21/supervisor_final.json`

## Exact Frontier

- Calls attempted: `35` of `74`.
- Calls accepted: `23`.
- Fresh-call failures: `11`.
- Persistent B0 vetoes: `1`.
- Remaining ceiling: `39`.
- Worst-case calls remaining: `40`.
- Pending restored action:
  `f101__B1__unit-002__edit_compile_readback`.
- Run status: `interrupted_fresh_action_restored`.
- tmux supervisor: exited.

The pending action is a preserved rollback frontier, not authority to resume.

## Evidence Reached

- f101 C1 completed both bounded units.
- f101 B0 was terminally vetoed after its first persistent post-call failure;
  it was not retried.
- f101 C2 completed both units and its one global repair/reverification branch;
  reverification rejected it with three residual global defects.
- f101 B1 completed unit 1 but stopped during unit-2 edit/readback.
- f102 did not start.
- No global readers, blind readers, oracle adjudicators, or score completed.

Therefore do not claim a winner, a durable-state benefit, readability
improvement, context-rot reduction, scientific correctness, or harness
retention/retirement.

## Why Execution Stopped

The dominant engineering failures were exact packet-hash miscopies and long
calls that reached the 1,200-second timeout. One timed-out edit also created
unauthorized `.readback_*` image directories inside the isolated arm; rollback
removed them. These failures consumed the frozen budget before the primary
evidence stage.

The run nevertheless confirmed that:

- each attempt was preserved in a separate directory;
- fresh failures restored exact pre-state;
- the B0 persistent arm was terminally vetoed and never retried; and
- call-budget infeasibility stopped the supervisor before an unauthorized call.

## Protected Boundaries

- M7 TeX/PDF remained byte-identical to `HEAD`.
- `/home/chakwong/.codex/skills/repair-scholarly-readability/SKILL.md` was not
  edited.
- Git `HEAD` remained `8976ed05eda3be36c3b54df6ae9ab24f9fc58bf3`.
- No commit or push occurred.

Unrelated dirty-worktree changes belong to other active lanes and must not be
reverted.

## Next Human Decision

The next boundary is not another H7R3 call. The PI must decide whether to close
this as an informative engineering negative result or authorize a separately
named H7R4 redesign. A credible redesign must pass a new skeptical preflight
that addresses:

1. controller-side response binding instead of fragile exact model retyping of
   a 64-character packet hash;
2. packet/context size and why calls reached hundreds of thousands of input
   tokens;
3. bounded readback tooling and scratch-path policy;
4. timeout and call-budget design under observed latency; and
5. preservation of the same B1 comparator, two-fixture blind-reader/oracle
   criterion, and nonclaim boundaries.

Changing any of those items changes the frozen comparison object. It requires
a new contract and explicit authorization; it must not be smuggled into this
run as recovery.

