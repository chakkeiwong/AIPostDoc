# BANK-SG300-209: C.77 MathDev Limitation Note

Date: 2026-05-20
Operation id: `OP-209`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `mathdev_proof_obligation_operation`
Target chapter: Banking and tool design
Review target: `postdoc_substance`

## Research Question

What did the in-run proof tooling certify or fail to certify?

## Result

MathDevMCP/SymPy certified the residual expansion in OP-190. A separate attempt to certify
`KB*(k-kb)+QB*BB*(b-bb)=0` under textual assumptions `k = kb`, `b = bb` was diagnostic-only because
the backend did not rewrite those assumptions.

## Tool Lesson

The proof tool can certify algebraic expansions when expressions are explicit. It needs a more
robust assumption-substitution layer for equalities supplied as assumptions.

## Claim Delta

C.77 residual expansion is certified. Residual-zero special cases remain human-readable restrictions
unless encoded directly into the expression or a stronger assumption handler is implemented.
