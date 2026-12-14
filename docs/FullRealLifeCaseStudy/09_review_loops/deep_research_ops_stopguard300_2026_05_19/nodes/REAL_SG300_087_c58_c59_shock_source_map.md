# REAL-SG300-087: C.58-C.59 Shock Source Map

Date: 2026-05-19
Operation id: `OP-087`
Selected node: `REAL-C58-C59-JOINT-SHOCK-PLACEMENT-03`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

How do YAML C.58 and C.59 place the investment shock?

## Source Map

YAML C.58:

```text
i = (1/(1+betabar*gamma))*(i(-1)+betabar*gamma*i(1)+(1/(gamma^2*phiss))*q) + eps_i
```

YAML C.59/C.64 capital accumulation:

```text
k = (1-k_1)*k(-1)+k_1*i + (1+betabar*gamma)*k_1*gamma^2*phiss*eps_i
```

Shock process:

```text
eps_i = rho_i*eps_i(-1) + e_i
```

Parafunc:

```text
k_1 = 1-(1-delta)/gamma
```

## Claim Delta

The real-side branch now has a joint C.58-C.59 shock-placement source map. The shock enters both
the investment Euler and capital accumulation, so a full primitive proof must derive the joint
normalization, not just the C.58 q-loading.
