# HH-SG300-216: C.52 Labor Coefficient Map V4

Date: 2026-05-20
Operation id: `OP-216`
Selected node: `CH-HH-C52-MULTIPLIER-LABOR-BRIDGE-04`
Primary node: `HH-SG300-C52`
Operation type: `primitive_derivation_operation`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

How do the paper and YAML represent the C.52 labor-gap coefficient?

## Paper Coefficient

Rendered C.52 has labor-gap coefficient:

```text
((sigma_c - 1)*(W^h L/C))/(sigma_c*(1+h/gamma)).
```

## YAML Coefficient

YAML C.52 has:

```text
((sig_c-1)*c_2)/(sig_c*(1+h/gamma))
```

and defines:

```text
c_2 : (1/lamb_w)*(1-alpha)/alpha*MPK*K_Y/C_Y
```

## Interpretation

The local candidate can identify `c_2` as the YAML steady labor/consumption scaling object
corresponding to the paper's `W^h L/C` term. The exact equality requires steady-state markup,
labor-demand, and wage convention evidence.

## Claim Delta

The C.52 blocker is now narrower: not the whole labor term, but the exact source bridge between
`W^h L/C` and YAML `c_2`.
