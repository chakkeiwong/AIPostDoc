# D64 Node 005: Integrated Candidate Mechanics

Date: 2026-06-22

## Question

Does the D64-H integrated candidate, which estimates active `pac` and active
`theta` while fixing `phi_y`, `LEV`, and `lamb_cbl`, survive the same bounded
40-draw Dynare mechanics gate used for D63?

## Candidate

```text
d64h_pac_theta_phiy_levfix
```

Active newly repaired dimensions:

```text
pac, theta
```

Fixed diagnostic dimensions:

```text
phi_y = D63 mode value
LEV = D63 mode value
lamb_cbl = 2
```

## Pass/Block Criterion

Pass if parser exits 0, Dynare exits 0, the Metropolis chain exists, `x2` is
finite, and `logpo2` is finite. This is a mechanics-only gate.

## Nonclaims

No posterior validity, convergence, pydsge-Dynare equivalence, shock readiness,
or final BGS truth claim follows from this node.
