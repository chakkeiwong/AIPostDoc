# Audit-Replicate V39 Phase 0-1 Local Codex Fallback Review R1

Date: 2026-07-11

Status: `REVISE_FINDINGS_PATCHED_PENDING_ROUND_2`

Evidence class: fresh local Codex read-only fallback. This is weaker than the
requested Claude Opus material review and is not scientific or execution
authority.

## Why Fallback Was Used

The user explicitly approved the bounded Claude disclosure. The trusted Claude
review command was nevertheless rejected by hard external-data policy before
process creation. No probe ran and no repository content was sent. Retrying
through another wrapper would violate the policy, so a fresh local Codex agent
reviewed the same bounded surface read-only.

## Verdict

```text
VERDICT: REVISE
```

## Material Findings And Repairs

| Blocker ID | Finding | Repair |
| --- | --- | --- |
| `V39-PLAN-B01` | Detached command named the source path despite relying on namespace copy isolation, leaving an ambiguous containment claim. | Changed the proposed Codex working root to `$LAUNCH_ROOT`, added distinct-root assertions, and required a source-write containment sentinel before any future detached execution. Detached execution remains unapproved. |
| `V39-PLAN-B02` | Transition rows bound gate IDs but not full node/gate definitions, so mutation, deletion, insertion, or reordering could change authority under stable IDs. | Added a canonical ordered definition/gate integrity anchor, transition hash bindings, revalidation, and adversarial mutation/deletion/insertion/reordering tests. |
| `V39-PLAN-B03` | Pre-V39 runs lacked deterministic load, validation, and migration semantics for the new ledger/gates. | Added fail-closed diagnostic legacy projection and explicit idempotent `frontier-migrate-v39` semantics using a persisted pre-V39 fixture with no invented closure. |
| `V39-PLAN-B04` | Caller-supplied `declared_endpoint_passed` could bypass open or unverified frontier state. | Required fail-closed endpoint passage until a reviewed endpoint-evidence schema exists and added adversarial stop tests. |

## Local Repair Checks

- V39 `git diff --check`: passed.
- Decision Kernel validation: accepted, no errors or warnings.
- Targeted contract scan: all four blocker concepts are now explicit in the
  subplan/review/authorization artifacts.
- Phase 2 remains a hard stop.

No implementation or lane mission-control file changed during this repair.

## Nonclaims

Round 1 repair does not establish plan convergence, implementation correctness,
detached containment in practice, scientific correctness, worker safety,
generic paper support, or product readiness.

## Next Action

Run a fresh bounded local Codex read-only review of the repaired package. If it
returns `REVISE`, patch the same artifacts and continue the blocker-specific
repair loop. If it returns `AGREE`, record the lower review evidence class and
start visible Phase 0 only.

## Round 2 Addendum

Round 2 accepted repairs B02-B04 but kept B01 open because the exact command
did not perform the required containment canary before Codex startup. The exact
optional detached command now performs the canonical-path and copy-only canary
checks inside `--copy-cmd`, before namespace handoff, and requires the resulting
status record before `codex exec`. Round 3 must decide B01; detached execution
remains unapproved regardless of the result.
