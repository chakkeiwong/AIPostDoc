# HH-SG300-057: C.57 Normalization Bridge Packet

Date: 2026-05-19
Operation id: `OP-057`
Selected node: `CH-HH-C57-PRIMITIVE-NORMALIZATION-PROOF-04`
Primary node: `HH-SG300-C57`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

Can the primitive habit object explain why YAML uses `h/gamma` in C.57?

## Source Witnesses

The primitive utility object in C.1 contains:

```text
C_{i,t} - h C_{t-1}.
```

The rendered C.52 consumption Euler uses `h/gamma` in lagged-consumption coefficients. YAML and
iter07-b use the same convention in C.52 and C.57:

```text
c_r = (h/gamma)/(1+h/gamma)*c_r(-1) + ...
wh = 1/(1-h/gamma)*(c_r - h/gamma*c_r(-1)) + sig_l*l_r
```

The rendered C.57 witness instead displays the MRS term as if the lagged habit term were `h*gamma`.

## Bridge Logic

If consumption is scaled by the current trend level `A_t`, then:

```text
C_t/A_t - h C_{t-1}/A_t
= c_t - h (A_{t-1}/A_t) c_{t-1}
= c_t - (h/gamma) c_{t-1}.
```

This bridges the primitive utility object to the YAML C.57 convention under current-trend
normalization.

## Remaining Gap

The rendered C.57 plus-growth world can survive only if its `c_t` variable is normalized using a
different trend convention from C.52/YAML, or if the rendered expression is a source/rendering
mistake. No local source witness has yet established the different-normalization convention.
