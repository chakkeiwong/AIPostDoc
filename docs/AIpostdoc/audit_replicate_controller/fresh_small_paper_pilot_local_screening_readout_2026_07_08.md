# Fresh Small-Paper Pilot Local Screening Readout

Date: 2026-07-08

Lane:

```text
audit_replicate_controller
```

Milestone:

```text
arc_milestone_05_fresh_small_paper_pilot
```

## Verdict

```text
LOCAL_SCREENING_PREPARED_NOT_LAUNCHED
```

The fresh small-paper pilot now has a local screening form and a ledger
template. These artifacts make the next launch decision concrete, but they do
not select a target, fetch sources, run code, run models, or claim product
readiness.

## What Exists

The launch packet states why a fresh small-paper pilot is needed after BGS
replay and lists the protected actions a real launch may require.

The candidate-criteria JSON records the required candidate properties:

- public paper or stable access record;
- public code/data or precise no-run route;
- small enough scope;
- tractable foundation;
- bounded runtime surface when runtime is relevant;
- human-readable report target.

The screening form turns those properties into a candidate-by-candidate
worksheet. It also forces the reviewer to state which protected actions would
be needed and whether the current authority permits them.

The ledger template gives a machine-readable row structure for future
candidate screening. It includes source, code, no-run, foundation, runtime,
report, protected-action, launch-verdict, falsifier, and nonclaim fields.

## Exact Next Authorization Choices

There are two legitimate next choices.

1. Authorize bounded public retrieval for candidate screening and source
   capture under the Phase 27 packet. This would permit a real fresh pilot
   target search, durable corpus creation, and only the bounded retrieval
   described in the packet.

2. Do not authorize retrieval or runtime yet. In that case, the controller can
   only continue local no-run preparation, improve templates, or inspect
   already-local public artifacts. It cannot claim a pilot has started.

Runtime remains a later decision. Even if bounded retrieval is authorized,
Dynare, pydsge, small deterministic scripts, broad MCMC, source edits,
publication, product-readiness claims, and final scientific-truth claims remain
separate protected actions unless explicitly covered.

## Evidence Contract Check

| Check | Status | Comment |
| --- | --- | --- |
| Screening form exists | pass | The form records candidate identity, veto criteria, preferred criteria, protected actions, evidence gates, no-run fallback, verdict, and nonclaims. |
| Ledger template exists | pass | The TSV template provides one row per candidate and includes authority and no-run fields. |
| Criteria cover source/code/foundation/report gates | pass | The JSON criteria and form both require these gates. |
| Protected actions remain blocked | pass | The form and readout state that retrieval and runtime require explicit authorization. |
| Target selected | not claimed | No target has been selected. |
| Pilot launched | not claimed | No public retrieval, runtime, or scientific diagnostic has been run. |

## Nonclaims

This readout does not claim:

- a pilot target has been selected;
- public retrieval is authorized;
- runtime is authorized;
- exact replication is possible for any candidate;
- product readiness;
- universal paper replication;
- final scientific truth;
- publication acceptance.

## Handoff

The next agent can either request the exact bounded launch authorization from
the Phase 27 packet or continue local-only preparation. It should not rediscover
the candidate criteria from scratch, and it should not treat local screening
prep as a fresh pilot result.
