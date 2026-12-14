# REAL-SG300-088: C.58-C.59 Shock Coefficient Algebra

Date: 2026-05-19
Operation id: `OP-088`
Selected node: `REAL-C58-C59-JOINT-SHOCK-PLACEMENT-03`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What algebraic shock coefficient follows from substituting YAML `k_1` into C.59?

## Algebra

YAML gives:

```text
k_1 = 1 - (1-delta)/gamma = (gamma - 1 + delta)/gamma.
```

The C.59 shock coefficient is:

```text
(1+betabar*gamma)*k_1*gamma^2*phiss.
```

Substituting `k_1` gives:

```text
(1+betabar*gamma)*(gamma - 1 + delta)*gamma*phiss.
```

Using the baseline YAML values `trend=0.4123`, `tpr_beta=0.25`, `sig_c=1.5`, `delta=0.025`,
and `phiss=6`, the trace has:

```text
gamma = 1.004123
betabar = 0.9913687987616909
k_1 = 0.02900341890385949
```

## Claim Delta

The C.59 shock coefficient is algebraically pinned down by YAML definitions. This still does not
prove the primitive stochastic investment-efficiency derivation, but it makes the target coefficient
explicit for future linearization.
