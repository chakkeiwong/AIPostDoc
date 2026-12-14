# HH-SG300-222: C.52 RANK/H2M Boundary

Date: 2026-05-20
Operation id: `OP-222`
Selected node: `CH-HH-C52-MULTIPLIER-LABOR-BRIDGE-04`
Primary node: `HH-SG300-C52`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Household block
Review target: `node_execution`

## Research Question

How does the saver C.52 row relate to H2M aggregation?

## Evidence

YAML distinguishes:

```text
c_r
c_h2m = w + l_h2m
l = lamda*l_h2m + (1-lamda)*l_r
c = lamda*c_h2m + (1-lamda)*c_r
```

## Boundary

C.52 is the saver/representative Euler row for `c_r`, not the full aggregate consumption block. The
H2M rows and aggregation equations are required before claiming full household block closure.

## Claim Delta

`DCM-HH-C52-LOCAL-EULER-HABIT-RATE-WORLD` should be scoped to the saver Euler component. It is not a
full RANK/H2M household model.
