# REAL-SG300-137: Price Reset Coefficient Decomposition

Selected node: `CH-REAL-PRICE-RESET-FOC-DERIVATION-02`
Primary node: `REAL-SG300-CALVO-PRICE`
Operation type: `primitive_derivation_operation`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What coefficient decomposition is already documentable for the C.67 price Phillips curve?

## Decomposition

YAML defines:

```text
kappa = ((1-zeta_p)*(1-betabar*gamma*zeta_p)/zeta_p)/((lamb_p-1)*epsilon+1)
```

and C.67/YAML use the dynamic normalizer:

```text
1 + betabar*gamma*i_p.
```

Thus the documentable coefficient structure is:

```text
forward coefficient  = betabar*gamma / (1 + betabar*gamma*i_p)
lag coefficient      = i_p / (1 + betabar*gamma*i_p)
marginal-cost slope  = kappa / (1 + betabar*gamma*i_p)
```

## Admitted And Blocked Pieces

| Piece | Status |
| --- | --- |
| paper/YAML dynamic coefficient map | `admitted_local` |
| parafunc expression for `kappa` | `cited_witness` |
| primitive Calvo/Kimball reset-price proof | `blocked` |
| equivalence of rendered beta and YAML `betabar*gamma` | `candidate_convention` |

## Claim Delta

This operation converts C.67 from generic "standard Calvo" prose into a local coefficient ledger
that can be used by the real-side chapter. It does not prove the primitive reset-price FOC.
