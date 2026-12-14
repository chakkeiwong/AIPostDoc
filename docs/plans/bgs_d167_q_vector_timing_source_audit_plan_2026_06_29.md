# BGS D167 Q-Vector Timing Source Audit Plan

Date: 2026-06-29

## Objective

Audit the timing convention behind the D163 exported event vectors used by
D164--D165. The goal is to determine whether the exported `q` vector is the
same state-and-shock object that pydsge passes to the OBC selector
`find_lk`, or whether the event-level comparator might be inspecting a
shifted/timing-altered object.

## Evidence Contract

Question:

Are the D163 event-level `q` vectors source-faithful to pydsge's lower-bound
selector input?

Baseline:

- pydsge `tools.t_func` passes `state[-dimq + dimeps:]` and the current shock
  vector into `engine.t_func_jit`.
- `engine.t_func_jit` forms `s = np.hstack((state, shocks))` and sends `s` to
  `find_lk`.
- D153/D163 construct event `q` as
  `np.hstack((pre_state[-(mod.dimq - mod.dimeps):], eps_t))`.

Primary criterion:

D167 passes if:

- source-line witnesses show that D163's `q` construction matches the pydsge
  selector input construction;
- all 74 D163 exported `q` rows exactly match `pre_state` tail plus current
  shock under the pydsge dimensions;
- replaying `mod.t_func(pre_state, shock, return_k=True, linear=False)` for
  each exported event reproduces the D163 runtime `(l,k)` and flag fields;
- family-4 binding margins recomputed from the source matrices and exported
  `q` vectors match the D163 event rows.

Veto diagnostics:

- Any `q` reconstruction mismatch blocks source-timing acceptance.
- Any runtime `(l,k,flag)` replay mismatch blocks source-timing acceptance.
- Any family-4 margin mismatch blocks source-timing acceptance.
- A passing D167 does not validate effect sizes or full-path counterfactuals.

Nonclaims:

- no full-path Dynare/OccBin validation;
- no official effect-size validation;
- no paper-error accusation;
- no source YAML/data/model/package edits;
- no unbounded posterior/MCMC;
- no final committee-ready report.

## Skeptical Plan Audit

Wrong-baseline risk:

The event-level comparator could be strong only if it inspected the same object
used by the pydsge selector. D167 therefore audits pydsge source lines and
event-array reconstruction rather than just reusing D164's conclusion.

Proxy-metric risk:

Source-faithful event vectors strengthen the event-level exact-OBC blocker,
but they still do not provide a full counterfactual path comparator.

Artifact-answer mismatch risk:

A prose-only source reading would be too weak. D167 must produce source
witnesses plus all-event numerical checks.

Audit verdict:

```text
D167_PLAN_AUDIT_PASS_FOR_Q_VECTOR_TIMING_SOURCE_AUDIT
```

## Work Order

1. Create a package-local D167 audit script.
2. Record source-line witnesses from pydsge `tools.py`, pydsge `engine.py`,
   D153, and D163.
3. Load D163 arrays/index and replay each event's `q` construction.
4. Replay pydsge `t_func` on exported pre-state and shock vectors and compare
   runtime `(l,k,flag)`.
5. Recompute family-4 binding margins from source matrices and exported `q`.
6. Write event TSV, result JSON, source witness note, phase result, gap ledger,
   and senior-PI readout.
7. Stage D167 evidence.

## Close Criteria

```text
D167_Q_VECTOR_TIMING_SOURCE_AUDIT_PASS
```
