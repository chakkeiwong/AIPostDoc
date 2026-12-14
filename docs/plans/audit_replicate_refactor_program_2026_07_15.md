# Audit-Replicate Refactor And Gap-Closure Master Program

Date: 2026-07-15  
Lane: `audit_replicate_controller` only  
Status: `COMPLETE_WITH_LIMITS`

## Mission

Build a reusable scholarly replication controller that accepts a paper and
available corpus evidence, then produces either:

```text
exact replication where evidence permits;
otherwise the strongest defensible reconstruction;
plus a true-blocker certificate for unresolved targets.
```

The current Aguiar-Gopinath Milestone 14 point-moment result remains historical
and is not reopened by this program. No automatic Milestone 15 is created.

## Scope Boundary

This program may edit only Audit-Replicate source, tests, package-local
scientific evidence, and files under this program directory. It must not edit
AI Junior PI mission-control state, the other lane's active corpus, or unrelated
worktree changes. The legacy `src/dynaremcp/audit_replicate.py` remains a
compatibility surface until migration proves the replacement.

## Nine Tasks

| Task | Objective | Depends on | Primary evidence |
| --- | --- | --- | --- |
| T1 | Perform the eight-part structural refactor into a generic package beside the legacy module | none | package boundary, compatibility tests, no case names in core |
| T2 | Restore a truthful green Audit-Replicate baseline and clean-checkout scientific reproducibility | T1 | green lane suite, clean archive tests, unrelated failures classified |
| T3 | Promote reproducible Aguiar-Gopinath decision-rule witnesses | T2 | tracked/declared witness bundle, replay from archive |
| T4 | Define and implement generic scientific adapter contracts | T1,T2 | typed corpus, package, runtime, and research adapters |
| T5 | Implement crash-safe event store, locking, and restart | T4 | interruption, idempotency, and concurrent-resume tests |
| T6 | Implement the generic multi-stage workflow and state-derived close | T4,T5 | intake-to-close reviewed-package vertical slice |
| T7 | Migrate BGS legacy and remove paper-specific logic from the generic core | T6 | architecture scan and compatibility facade tests |
| T8 | Migrate Born-Pfeifer and Aguiar-Gopinath through the same core | T3,T6,T7 | two adapters, no manual state mutation, scientific nonclaims preserved |
| T9 | Expose the one-command CLI and complete release verification | T6,T8 | `run/status/resume/validate/report`, clean archive, lane close record |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can one reusable controller carry a paper from explicit intake through evidence-bound reconstruction or a true blocker? |
| Baseline | Current legacy CLI plus reviewed Hansen, Born-Pfeifer, and Aguiar-Gopinath packages. |
| Primary criterion | A fresh generic run reaches a state-derived limited close without paper-specific branches in the core. |
| Vetoes | Core imports a case module; generic runs stop at empty intake; state/ledger divergence; duplicate transition after restart; raw scientific evidence unavailable without an undocumented workspace; proxy metrics become promotion criteria; historical result is relabeled as fresh replication. |
| Explanatory diagnostics | File count, test count, module size, review agreement, artifact count, and runtime speed. |
| Not concluded | Universal replication, exact historical author-runtime identity, paper correctness, product readiness, publication acceptance, or scientific truth. |
| Durable artifact | This master program, phase records, generic package tests, run manifests, and a final close record. |

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Earliest diagnostic | Promotion status |
| --- | --- | --- | --- | --- |
| New package beside legacy facade | preserves existing public behavior while migration proceeds | duplicate logic drifts | import/compatibility parity tests | implementation strategy |
| Reviewed-package first vertical slice | smallest safe proof of generic ownership | replay is mistaken for fresh science | evidence-class checks and nonclaims | engineering baseline |
| Append-only events plus materialized state | supports recovery and auditability | event/state divergence | replay and hash validation | reviewed architecture |
| Case plugins own mathematics | avoids paper branches in core | plugin contract too weak for real science | Born-Pfeifer and Aguiar adapter tests | hypothesis to validate |
| Compact promoted witnesses instead of all raw runtime output | keeps Git usable while preserving accepted computation | extraction provenance may remain incomplete | clean-archive replay and source-hash check | conditional evidence policy |

## Pre-Mortem

The program could appear successful while merely wrapping old fixture writers.
The earliest detector is a fresh generic run whose events contain no typed
scientific artifact and whose close is authored outside the controller. It could
also fail for migration reasons rather than scientific reasons; those failures
must be classified as implementation or adapter defects, not evidence against a
paper. A clean archive replay, architecture scan, and two-plugin test are the
minimum discriminators.

## Phase Rules

Each task has a dedicated subplan. Before execution, the subplan is reviewed
against the current code and this master program. After execution, the phase
must write a result record, run focused checks, and refresh the next subplan.
Repairable defects may be patched and rerun while the evidence contract remains
unchanged. A major blocker is a missing human decision, unavailable required
source/credential, unsafe cross-lane overlap, or a scientific ambiguity that
would require changing the primary question or comparator.

## Handoff

The runbook is
`docs/plans/audit_replicate_refactor_program_2026_07_15/runbook.md`.
Subplans and phase result records live beside it. The first implementation
frontier is T1; historical Milestone 14 remains read-only evidence.

## Program Close

All nine tasks completed on 2026-07-15. The compact target-neutral core,
restart-safe store, case plugins, reviewed-evidence witnesses, state-derived
reports, and one-command CLI passed the final Audit-Replicate lane and clean
archive checks recorded in `results/T9_result.md` and
`results/program_close.md`.

The close is limited: the historical legacy module remains as a compatibility
implementation; compact package witnesses replay accepted review records but
do not revalidate absent raw runtime outputs; no fresh model execution or new
scientific milestone occurred.
