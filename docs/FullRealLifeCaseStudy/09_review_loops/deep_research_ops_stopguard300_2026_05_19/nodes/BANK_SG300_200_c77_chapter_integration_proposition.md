# BANK-SG300-200: C.77 Chapter Integration Proposition

Date: 2026-05-20
Operation id: `OP-200`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `chapter_writing_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Integrable Proposition

**Proposition (C.77 domain fork).** The paper/rendered C.77 and the current iter07-b diagnostic
branch describe new bankers entering with bank-held capital and bond positions. The projectlib YAML
uses aggregate positions. These worlds are generically distinct; they coincide only when the
aggregate-minus-bank-held residual vanishes under household/QE clearing restrictions.

## Proof Sketch

Rendered C.77 and iter07-b use `kb,bb`, while YAML uses `k,b`. Market clearing defines aggregate
`k,b` as weighted household/bank holdings plus QE wedges. Substitution yields the residual certified
in OP-190. Unless that residual is zero, the aggregate and bank-held worlds differ.

## Claim Limit

This proposition is suitable for a partial banking chapter. It is not a final bug claim and not
runtime evidence.
