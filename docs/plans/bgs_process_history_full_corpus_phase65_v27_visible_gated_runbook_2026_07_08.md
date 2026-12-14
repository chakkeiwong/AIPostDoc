# Phase 65 Visible Gated Runbook: V27 Failure-Mode Design Rewrite

Date: 2026-07-08

## Objective

Run Phase 65 as a visible gated repair. The supervisor/executor is Codex. The
goal is a V27 checkpoint whose design mechanisms are grounded in recorded BGS
failure modes and specified enough to implement, validate, and test.

## Gate Sequence

1. Confirm mission-control validators pass.
2. Patch the master program with Phase 65.
3. Write the Phase 65 subplan and local skeptical review.
4. Write `failure_mode_register.md`.
5. Write `v27_failure_mode_preflight.md`.
6. Rewrite the V27 TeX design part.
7. Build PDF and extract text.
8. Run design traceability audit.
9. Run objective-delta audit.
10. Run rendered readback.
11. Run focused tests and mission-control validators.
12. Update checkpoint/state only if gates pass with honest limits.

## Repair Loop

If a check finds a fixable issue:

```text
record issue -> patch same artifact -> rerun focused check
```

Stop only for a true senior-PI decision boundary, a non-fixable gate failure
that requires a new phase, or accepted Phase 65 closure.

## Forbidden Shortcut

Do not allow:

```text
failure register exists -> declare design repaired
```

The design repair must appear in the rendered V27 artifact.
