# HH-SG300-108: C.52 Labor-Gap Coefficient Boundary

Date: 2026-05-20
Operation id: `OP-108`
Selected node: `CH-HH-C52-MULTIPLIER-DERIVATION-03`
Primary node: `HH-SG300-C52`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

What remains missing in the C.52 labor-gap coefficient?

## Boundary

C.52 contains a labor-gap term:

```text
((sigma_c-1)*(W^h L/C))/(sigma_c*(1+h/gamma)) * (l_t - E_t l_{t+1})
```

YAML represents the steady labor/consumption scaling through `c_2`:

```text
c_2 : (1/lamb_w)*(1-alpha)/alpha*MPK*K_Y/C_Y
```

The coefficient is source-mapped, but this run has not fully derived:

- the mapping from the primitive exponential labor disutility term to the linear labor gap;
- the role of `W^h L/C` versus YAML `c_2`;
- RANK/H2M aggregation effects on the representative labor object.

## Claim Delta

C.52 is stronger than a citation-only object but still not a full primitive derivation. The blocked
piece is now localized to labor/multiplier normalization rather than habit normalization.
