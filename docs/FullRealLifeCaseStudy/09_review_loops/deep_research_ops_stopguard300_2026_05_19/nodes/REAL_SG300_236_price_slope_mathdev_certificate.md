# REAL-SG300-236: Price Phillips Slope MathDev Certificate

Date: 2026-05-20
Operation id: `OP-236`
Selected node: `CH-REAL-CHAPTER-INTEGRATION-04`
Primary node: `REAL-SG300-CALVO-PRICE`
Operation type: `mathdev_proof_obligation_operation`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

Can the documented price Phillips slope coefficient be algebraically normalized?

## Certificate

MathDevMCP/SymPy certified:

```text
(((1-zeta)*(1-B*zeta)/zeta)/((Phi-1)*eps + 1))/(1+B*i)
= ((1-B*zeta)*(1-zeta))/((1+B*i)*zeta*((Phi-1)*eps + 1))
```

under nonzero denominator assumptions.

## Interpretation

This supports the coefficient-ledger form of the price Phillips candidate. It does not prove the
primitive Calvo/Kimball reset-price FOC.

## Claim Delta

C.67's local slope expression is algebraically stable as a documented coefficient target.
