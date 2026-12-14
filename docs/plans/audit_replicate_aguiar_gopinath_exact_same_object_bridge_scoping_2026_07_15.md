# Aguiar-Gopinath Exact-Same-Object Bridge Scoping Plan

Date: 2026-07-15

Status: `PLANNED_SCOPING_ONLY_NO_IMPLEMENTATION_OR_EXECUTION`

Milestone: `arc_milestone_12_aguiar_gopinath_exact_same_object_bridge_scoping`

## Objective

Determine the smallest source-faithful route from the accepted finite-simulation
reconstruction to the theoretical-moment object reported in Aguiar and
Gopinath (2007), Table 5 panel A, specification 1. Rank the feasible bridges
and freeze a future evidence contract without implementing or executing one.

## Entry Conditions

- milestone 11 is closed with verdict
  `NUMERICALLY_VALID_FINITE_SIMULATION_RECONSTRUCTION_WITH_MIXED_COMPATIBILITY`;
- package manifest and validation remain accepted at SHA-256
  `77459bcd5caef6c7d8a96caa2df81bfaa72534721fbdddf685bd7aac91191b09`
  and `1cca3c7b436c3e0d98af24034b3e0f981cf6f654e11f485ef541fdf7510782b6`;
- the generic `v2` replay remains a no-model, limited integration result;
- `full_v1`, `full_v2`, and `full_v3` remain immutable evidence; and
- all prior model-process authorizations remain consumed and disabled.

## Skeptical Plan And Default Audit

The wrong baseline would be another finite-simulation seed: it could narrow
Monte Carlo uncertainty but would not recover the paper's theoretical-moment
object. Printed-target proximity, compatible-row counts, package acceptance,
and reviewer agreement are therefore explanatory only and cannot select or
promote a bridge.

The leading candidate is a source-faithful theoretical-moment implementation.
Its provenance is the paper's description of Table 5 as theoretical moments
and the existing source/equation alignment. It is a hypothesis, not a default:
the paper may omit computational details needed to reproduce its moment
operator. The earliest diagnostic is a complete map from each reported row to
state-space solution objects, transformations, filters, and unconditional or
population moment formulas before code is authored.

Historical author code/runtime is the second candidate. It could provide the
strongest same-object witness, but current evidence has a filename and
lineage ambiguity and no recovered author runtime. The earliest diagnostic is
source provenance and output-object inspection; public code cannot be treated
as author code merely because it reproduces related variables.

An empirical/GMM package is third. It is scientifically important but targets
a different object, requires data provenance and estimator reconstruction,
and cannot close the theoretical-moment gap. It should become a separate
future lane only if the PI chooses empirical replication after this scope is
resolved.

The plan passes skeptical preflight because it uses the theoretical-moment
object as the exact comparator, keeps every proxy subordinate, includes a
no-execution stop, and produces artifacts that can decide whether an
implementation would answer the stated question.

## Candidate Ranking

| Rank | Bridge | Source support | Same-object potential | Main blocker | Scoping decision |
| --- | --- | --- | --- | --- | --- |
| 1 | Source-faithful theoretical/analytical moment implementation | High for the target object; computational details may be compressed | Highest available local route if every reported transformation is derived | Moment operator, detrending/filtering, and solution-order details may be underspecified | Audit equation-to-moment closure first |
| 2 | Recover historical author code and compatible runtime | Potentially decisive but currently unresolved | Highest if provenance and Table 5 output identity are established | No verified author runtime; public third-party model is not author code | Maintain as a provenance branch, not assumed baseline |
| 3 | Reconstruct empirical data and GMM estimation | High relevance to the broader paper | Low for closing this theoretical-moment gap; it answers a different question | Data vintage, transformations, instruments, weighting, and estimator details | Defer to a separately authorized empirical lane |

## Evidence Contract

| Item | Contract |
| --- | --- |
| Scientific question | Which bridge can reproduce the paper's theoretical-moment object with source and code lineage strong enough to justify a bounded implementation test? |
| Exact comparator | Published Table 5 panel A, specification 1 theoretical moments and the paper's stated model/solution/moment definitions; `full_v3` is a diagnostic comparator only |
| Primary scoping criterion | Every target row has a source-grounded computational definition and an implementable dependency path, or a precise blocker; the selected bridge dominates alternatives on same-object fidelity and evidentiary feasibility |
| Vetoes | finite-simulation proximity used as same-object proof; fitted rows counted as validation; public third-party code called author code; hidden filter/timing/solution defaults; empirical results substituted for theoretical moments; implementation or runtime during this phase |
| Explanatory only | compatible-row count, reviewer agreement, artifact count, runtime speed, and generic replay acceptance |
| Not concluded | exact replication, paper correctness, implementability, numerical agreement, GMM/data replication, author-runtime identity, publication readiness, or product readiness |
| Durable result | source-to-moment operator map, candidate evidence matrix, default/assumption ledger, selected-or-blocked bridge decision, and a hashable future execution contract if justified |

## Required Artifacts

1. A row-complete theoretical-moment operator map covering model solution,
   stationarization, observables, filter/detrending, scaling, and each Table 5
   statistic.
2. A candidate evidence matrix separating paper facts, source-grounded
   inferences, third-party code evidence, and conjectural repairs.
3. A default and assumption ledger with provenance, justification, failure
   mode, early diagnostic, and promotion status for every computational choice.
4. A selected-bridge or true-blocker decision with falsifiers and explicit
   reasons the other candidates rank lower.
5. Only if the bridge is fully specified, a future implementation/runtime
   evidence contract and exact authorization surface. Creating it does not
   authorize execution.

## Checks And Review

- verify all milestone-11 package and result hashes before scoping;
- trace every theoretical-moment definition to exact paper, appendix, or
  captured code locations;
- inspect relevant public source or author-code records if bounded retrieval is
  needed, with durable provenance capture;
- test the operator map for row completeness and hidden defaults;
- obtain independent read-only material review only if the selected bridge
  requires a mathematical inference not explicit in the sources; and
- rerun the lane validator and focused tests after the scoping result is bound.

## Forbidden Actions

- authoring or modifying a model, moment implementation, or empirical dataset;
- any Dynare, Octave, model, seed, branch, retry, estimation, or scientific
  runtime;
- mutation of retrieved originals or preserved run evidence;
- install, GPU, private/paywalled access, broad download, or unbounded network
  activity;
- a fourth-paper pilot, publication, commit/push, destructive action, or
  claim/default/product promotion; and
- treating this plan or its review as implementation authority.

## Handoff And Stop Conditions

Stop at the first genuine decision boundary:

- `bridge_ready_for_separate_authorization` if one source-grounded route has a
  row-complete operator map, explicit defaults, discriminating test, budget,
  and exact artifact/command surface;
- `source_detail_blocked` if a material theoretical-moment definition cannot be
  recovered or defensibly derived;
- `author_runtime_provenance_blocked` if historical code remains the leading
  route but provenance or compatible execution cannot be established; or
- `empirical_lane_requires_new_scope` if the remaining question is GMM/data
  replication rather than theoretical moments.

No outcome of this scoping phase authorizes implementation or execution. A
separate explicit human decision is required before crossing that boundary.

