# HH-SG300-218: C.52 Rate-Wedge Certificate V2

Date: 2026-05-20
Operation id: `OP-218`
Selected node: `CH-HH-C52-MULTIPLIER-LABOR-BRIDGE-04`
Primary node: `HH-SG300-C52`
Operation type: `primitive_derivation_operation`
Target chapter: Household and banking bridge
Review target: `chapter_package`

## Research Question

How does the C.52 rate term connect to YAML rate definitions?

## Evidence

Rendered C.52 uses:

```text
r_t - E_t[pi_{t+1}] + v_u,t
```

Rendered C.53-C.54 define:

```text
r_t^d = rr_t + v_u,t
rr_t = rn_t - E_t[pi_{t+1}]
```

YAML implements:

```text
rr = r - Pi(+1)
rd = rr + u
```

## Claim Delta

The C.52 rate-wedge term maps cleanly to the real deposit return object `rd`. This strengthens the
household/banking bridge because `rd` also appears in C.74-C.76 and the C.75 SDF fork.

## Claim Limit

This does not solve C.75 settlement or full household multiplier normalization.
