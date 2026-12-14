# REAL-SG300-142: Wage Reset Coefficient Decomposition

Selected node: `CH-REAL-WAGE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-WAGE`
Operation type: `primitive_derivation_operation`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What coefficient decomposition is already documentable for the C.68 wage Phillips curve?

## Decomposition

The local dynamic normalizer is:

```text
1 + betabar*gamma.
```

The documentable coefficient ledger from YAML is:

```text
w(-1) coefficient      = 1/(1+betabar*gamma)
w(+1) coefficient      = betabar*gamma/(1+betabar*gamma)
Pi(-1) coefficient     = i_w/(1+betabar*gamma)
Pi coefficient         = -(1+betabar*gamma*i_w)/(1+betabar*gamma)
Pi(+1) coefficient     = betabar*gamma/(1+betabar*gamma)
wage markup slope      = kappa_w
markup gap             = wh - w
```

YAML defines:

```text
kappa_w = (1-zeta_w)*(1-betabar*gamma*zeta_w)/((1+betabar*gamma)*zeta_w)
          * (1/((lamb_w-1)*epsilon+1))
```

## Admitted And Blocked Pieces

| Piece | Status |
| --- | --- |
| dynamic wage/inflation coefficient ledger | `admitted_local` |
| `wh-w` markup-gap target | `admitted_local_with_C57_dependency` |
| primitive wage reset FOC | `blocked` |
| final C.57 normalization adjudication | `blocked` |

## Claim Delta

The wage Phillips curve is now documentable as a local coefficient candidate. It remains more
dependent on household normalization than the price Phillips curve because `wh` inherits the C.57
efficient-wage branch.
