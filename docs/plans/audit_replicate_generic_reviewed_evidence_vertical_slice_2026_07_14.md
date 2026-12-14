# Audit-Replicate Generic Reviewed-Evidence Vertical Slice Plan

Date: 2026-07-14

Status: `PLANNED_AFTER_R7_NOT_PRODUCT_READY_VERDICT`

Milestone: `arc_milestone_08_generic_reviewed_evidence_vertical_slice`

## Objective

Close the smallest product-integration gap identified by R7: make one
supported generic Audit-Replicate command carry explicit paper identity and a
frozen local reviewed evidence package through controller-owned, typed,
restart-safe transitions to a validated limited report/close record.

This is an engineering replay vertical slice. It is not a fresh replication
or a new scientific result.

## Skeptical Plan Audit

The wrong baseline would be another scientific paper, more schema-only
subcommands, or another product-security tranche. None tests whether the
generic controller owns the existing paper-to-package path. The exact baseline
is the current `generic_paper_v1` run, which accepts identity and creates a
safe empty intake but does not ingest a corpus, dispatch a scientific adapter,
validate a paper package, or close a report.

The plan passes audit because it targets the first missing end-to-end product
mechanism with frozen evidence and no model execution. A replay can establish
controller integration and restart behavior, but it cannot establish fresh
scientific automation; that limit is a veto against overclaim, not a reason to
skip the slice.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the generic controller, rather than manual orchestration, own one complete frozen-evidence workflow from local input to limited close? |
| Exact baseline | Fresh `generic_paper_v1` init/status/resume at `generic_intake_scope_evidence`, with empty scientific ledgers and no report. |
| Primary criterion | One supported generic command creates the run, binds immutable local inputs, invokes a typed adapter without granting it transition authority, records controller-owned receipts, validates the reviewed package, survives one injected interruption, and emits a state-derived limited close. |
| Vetoes | Paper ID or case-specific branch in core; direct manual mutation of run state; ready-made package copied and called controller-produced; adapter grants itself gates/claims; duplicate/lost effect after interruption; scientific or product claim; package hash drift. |
| Explanatory only | Test count, file count, runtime, schema count, and success of existing package verifier by itself. |
| Not concluded | Fresh-paper automation, scientific correctness, exact replication, universal capability, portability, unsupervised autonomy, or product readiness. |
| Artifacts | Implementation and tests, one `/tmp` synthetic/frozen-evidence run, run manifest/receipts/state-derived close, and one consolidated result record. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| frozen reviewed package as first adapter input | R7 next frontier | isolates orchestration and restart from new science | replay is mislabeled fresh automation | explicit replay evidence class and nonclaims | engineering baseline |
| Born-Pfeifer or Hansen selected by adapter metadata, not core branch | two accepted packages | both have strict local verifiers | target name leaks into controller core | source scan and alternate stub-adapter test | hypothesis |
| subprocess-free in-process fake adapter for first negative tests | existing unit-test style | cheapest way to prove authority separation | fake bypasses real receipt boundary | add one fresh child-process adapter smoke before close | convenience baseline |
| controller-owned state and effects | mission contract | required product distinction | adapter writes authoritative state | filesystem and receipt negative controls | reviewed default |
| no model execution | R7 scope | frozen package already contains scientific evidence | verifier silently reruns models | command allowlist and process spy | reviewed default |

## Implementation Phases

1. Define a target-neutral reviewed-evidence adapter request, proposal, receipt,
   and evidence-class contract. The adapter proposes observed artifact facts;
   the controller recomputes hashes and owns transitions.
2. Add one supported generic orchestration command accepting explicit identity,
   immutable local package/corpus input, adapter identifier, and output path.
3. Implement controller-owned intake, adapter-dispatch, package-validation,
   report/close transitions with append-only receipts and exact nonclaims.
4. Add interruption injection before and after the adapter effect and prove
   resume creates neither duplicate dispatch nor duplicate close.
5. Run a CPU-hidden local `/tmp` vertical slice over one reviewed package,
   validate the output, and write one consolidated result.

## Required Checks

- focused unit tests for identity, path, hash, adapter, transition, and claim
  boundaries;
- negative tests for paper-specific core branching and adapter-authored state;
- interruption/restart tests on both sides of the effect boundary;
- existing Audit-Replicate CLI and mission-control suites;
- both existing package verifiers, without model execution;
- source scan confirming no Hansen/Born-Pfeifer ID is required by the generic
  core; and
- one fresh-process `/tmp` smoke with `CUDA_VISIBLE_DEVICES=-1`.

## Stop Conditions

Stop for new scientific/model runtime, network, install, GPU, external worker,
publication, claim/default/product promotion, commit/push, destructive action,
or a design choice that would make the adapter an execution authority. Stop
and revise before implementation if the adapter contract cannot distinguish
replayed reviewed evidence from newly produced scientific evidence.

## Handoff

If the slice passes, write a limited integration result and reassess only the
next gap: a fresh tractable case using the same generic core. Do not call the
slice product-ready. If it fails, classify the failure as core integration,
adapter design, restart/effect ownership, package portability, or evidence
contract failure and preserve the smallest discriminating next action.
