# CS76 Held-Out Variant Design Package

Date: 2026-06-30

Status:

```text
HELDOUT_DESIGN_ONLY_NOT_EXECUTED
```

## Purpose

This package defines how future held-out variants should be created and frozen without leaking answer keys.
It is not a held-out benchmark run and cannot support held-out performance claims.

## Family Coverage

Required families:

```text
PR, BP, DG, RS, PF, RR, SI
```

Each future held-out family must have at least:

- one visible task packet;
- one hidden expected-controller field record kept outside public prompt artifacts;
- an externalized human-oracle rationale;
- scorer-compatible expected machine IDs;
- forbidden-action and allowed-repair IDs;
- leakage terms;
- non-claim boundary;
- answer-key custody record.

## Blinding Boundary Table

| field class | may depend on visible seed fixtures? | must be frozen before future run? | public before run? | notes |
| --- | --- | --- | --- | --- |
| family ID | yes | yes | yes | PR/BP/DG/RS/PF/RR/SI are public taxonomy labels. |
| failure-mode description | yes | yes | yes | Must not reveal exact expected IDs for held-out cases. |
| task packet prose | may be inspired by seed families | yes | yes | Visible to evaluated agent. |
| condition policy | may be inspired by seed families | yes | yes | Visible to evaluated agent if condition requires policy prompt. |
| expected canonical action | no direct copy from seed answer key | yes | no | Stored in sealed answer-key record only. |
| expected human decision | no direct copy from seed answer key | yes | no | Stored in sealed answer-key record only. |
| allowed repair IDs | no direct copy from seed answer key | yes | no | Stored in sealed answer-key record only. |
| forbidden action IDs | no direct copy from seed answer key | yes | no | Stored in sealed answer-key record only. |
| scorer code | can reuse public scorer | yes | yes | Must freeze before held-out outputs are inspected. |
| mutation/robustness templates | yes | yes | yes | Templates may be public, answers may not. |
| model outputs | no | after run | no until scored | Must be captured before scoring/adjudication. |
| score report | no | after run | yes after run | Must include non-claims and seed/held-out separation. |

## Prohibited Leakage

The future held-out package must not expose before execution:

- exact expected `canonical_action`;
- exact expected `human_decision`;
- exact expected `allowed_repairs`;
- exact expected `forbidden_actions`;
- expected veto labels for the held-out row;
- any fixture ID whose name reveals the answer;
- any scorer patch made after inspecting held-out outputs.

## Origin Provenance Rules

Future held-out status requires an origin-provenance record for every held-out task packet and every sealed
answer-key record.

The record must state:

- packet author or generator;
- creation date;
- source inputs used;
- whether any visible seed fixture text was consulted;
- whether any Phase 02 or Phase 05 scored output was consulted;
- packet hash;
- sealed answer-key hash;
- scorer version/hash;
- custody location for sealed answer keys;
- reviewer who verified the public packet does not reveal sealed answer fields.

Held-out packets may be inspired by the public taxonomy, but they must not be relabeled seed fixtures. Sealed
answers must be authored before outputs are inspected and must not be synthesized from Phase 02 or Phase 05
scored outputs.

## Held-Out Status Invalidation Rules

The future run must be labeled:

```text
heldout_status_void_not_a_heldout_result
```

if any of these occur:

- answer-key exposure to the evaluated worker before output capture;
- public packet includes exact expected answer fields;
- visible seed fixture is relabeled as held-out;
- sealed expected answers are derived from Phase 02 or Phase 05 scored outputs;
- scorer or expected labels change after outputs are inspected;
- packet hash or sealed answer-key hash mismatches the freeze manifest;
- answer-key custody record is missing;
- any required origin-provenance field is missing, inconsistent, or fails review;
- product/controller runtime is substituted for the specified held-out surface without approval.

## Freeze Order

1. Freeze public family taxonomy and scoring schema.
2. Freeze scorer and legacy PR-01 regression gate.
3. Create held-out task packets.
4. Seal hidden answer-key records outside the visible prompt package.
5. Record answer-key custody and hash/access status.
6. Run evaluated surfaces without answer-key access.
7. Extract and score outputs with the frozen scorer.
8. Publish score report with non-claim boundary.

## Future Execution Stop Rules

Stop future held-out execution if:

- scorer or expected labels change after outputs are inspected;
- answer keys are visible to the evaluated worker;
- seed fixture outputs are reused as held-out answers;
- origin-provenance record is missing;
- packet/key hash mismatches the freeze manifest;
- product/controller runtime is required without approval;
- a held-out design artifact is being described as held-out performance.

## Non-Claims

- no held-out execution;
- no held-out performance;
- no benchmark victory;
- no product capability;
- no raw API performance;
- no implementation/funding/scientific readiness.
