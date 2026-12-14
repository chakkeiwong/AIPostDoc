# DATA-SG300-170: GZSpread Lead-Dependency Certificate

Date: 2026-05-20
Operation id: `OP-170`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Data and measurement
Review target: `node_execution`

## Research Question

Why does `GZSpread` remain a production observation-matrix blocker?

## Evidence

The YAML observable block defines:

```text
GZSpread : mean_spread + excessreturnkb
```

with witness `bgs_rnk_exo.yaml:146-157`. The helper block defines:

```text
excessreturnkb = rk(+1)-rb(+1)
```

with witness `bgs_rnk_exo.yaml:109-113`.

## Certificate

`GZSpread` is lead-dependent. A diagnostic documentation contract can record the formula, but a
production observation function must specify how `rk(+1)` and `rb(+1)` are supplied:

- as model-consistent expected next-period returns;
- as transition-function outputs;
- as linear-solution objects;
- or by another explicit pydsge convention.

## Rejected World

`GZSpread` cannot be treated as a pure current-state measurement unless a source/runtime witness
shows that pydsge transforms the lead terms into current state-space objects.

## Claim Delta

The lead-dependency blocker is now exact: it is not a generic "data problem" but a solved-state and
expectation-semantics requirement for a named observable.
