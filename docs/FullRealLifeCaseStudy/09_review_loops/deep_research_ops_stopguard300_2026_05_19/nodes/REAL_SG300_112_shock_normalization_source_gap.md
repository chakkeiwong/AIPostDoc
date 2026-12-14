# REAL-SG300-112: Shock Normalization Source Gap

Date: 2026-05-20
Operation id: `OP-112`
Selected node: `REAL-CAPITAL-PRODUCER-SHOCK-NORMALIZATION-04`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What source definition is missing before the investment-efficiency shock can be fully primitive
derived?

## Gap

C.11 includes `v_{i,t}` multiplying the investment-adjustment object, and YAML uses `eps_i` in C.58,
C.59, and the AR(1) shock process. What remains missing is the explicit loglinear mapping:

```text
log(v_{i,t}) -> eps_i
```

and its simultaneous contribution to the FOC and accumulation equation.

## Claim Delta

The blocker is no longer "derive investment FOC" in general. It is specifically
`v_i` shock normalization across C.58 and C.59.
