# Phase 4C Result Fresh-Codex Review

Date: 2026-07-12

Target class: local fresh-agent controller integration substitute only, not
P4B or external-provider G2; Phase 5A planning only, no pilot execution.

Every counted reviewer was distinct from the Phase 4C treatment worker and was
requested with `fork_turns="none"`, read-only scope, and no execution or
authorization authority.

## Availability Record

- `p4c_final_result_review`: interrupted after the bounded review window; no
  verdict returned and silence was not counted as acceptance.
- `p4c_close_review_narrow`: returned the material finding below.

## Round 1 Finding

The reviewer found one material integrity gap. The constrained FC-07 repair
verified the old manifest file's SHA-256 but did not validate every
per-artifact hash inside that old manifest before replacing it. Semantically
admissible unrelated drift could therefore have been silently rebaselined.
The pre-repair claim that every manifest-bound artifact had already been
verified was unsupported.

The reviewer separately confirmed that the process observer is attached to the
actual sealed-G1 `Popen` and found no material Phase 5A boundary defect.

```text
VERDICT: REVISE
```

## Visible Repair

- refactored manifest validation so the repair must validate the old schema,
  exact inventory, and every per-artifact live hash before mutation;
- added a negative control that drifts an unrelated captured prompt and
  requires rejection before rebaseline;
- retained the one-shot corrected-state rejection test;
- reconstructed the historical pre-repair manifest byte-for-byte at SHA-256
  `2a5f50ae...` from the current manifest plus the quarantined derived hashes;
- established that 25 unrelated old/current manifest hashes and current live
  bytes agree, only the two declared derived artifacts changed, the process
  observation was added, and no artifact was removed;
- corrected the result language: the original repair checked five outer
  bindings, while the later audit supplies the per-artifact reconstruction;
- preserved the explicit limit that post-hoc equality cannot prove absence of
  transient/restored drift or privileged coherent rewrite.

Focused repair checks: `51 passed` before final rereview.

## Round 2

Fresh reviewer: `p4c_close_review_r2`, requested with
`fork_turns="none"`, read-only scope, and no execution authority.

The reviewer confirmed that the repair validates the old manifest's exact
inventory and every live per-artifact hash before mutation; targeted
unrelated-drift and one-shot controls cover the repaired boundary; the
historical audit is non-circularly bound to the old outer hash and preserves
its post-hoc limits; and Phase 4C and Phase 5A retain their non-promotion and
no-execution boundaries.

```text
No material findings.

VERDICT: AGREE
```

Review agreement is evidence only. It does not authorize Phase 5A model/task
execution or any product, benchmark, funding, or scientific claim.
