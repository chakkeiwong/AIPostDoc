# Live Diagnostics Used In UCB150

Date: 2026-05-19

These diagnostics are safe, local, and bounded. They do not run pydsge, clone repositories, install
packages, or perform long numerical jobs.

## Static Source Diagnostics

| Diagnostic | Result | Artifact consequence |
| --- | --- | --- |
| CSV delimiter check | comma split gives 1 field; semicolon split gives 17 fields | Data contract must declare semicolon CSV. |
| CSV line count | 188 lines | Data contract has 187 data rows plus header. |
| YAML source length | 377 lines | YAML is compact enough for line-cited source mapping. |
| MATLAB script length | 241 lines | Data transform witness can be audited locally. |
| Candidate `.mod` count | 14 files | Portfolio remains diagnostic; no implementation-ready candidate. |
| Branch report count | 17 files | Portfolio has many branch witnesses but still no promotion badges. |

## MathDevMCP Diagnostics

| Check | Status | Evidence consequence |
| --- | --- | --- |
| `gamma*(h*gamma - h/gamma) = h*(gamma^2 - 1)` with `gamma != 0` | inconclusive due assumption encoding | Tool gap remains; use prior no-assumption simplified equality only as local algebra. |
| `theta/gamma*A = gamma*theta*A` | unverified with residual `A*theta*(1 - gamma**2)/gamma` | C.76 `gamma*theta` and `theta/gamma` worlds are not generically equivalent. |
| C.77 aggregate residual equals zero | unverified with nonzero residual expression | Aggregate YAML and bank-held paper worlds need extra restrictions for equivalence. |
| `(r-xbar)*(r-rn)=0` under `r=xbar` | unverified due assumption substitution limitation | OBC product-zero proof needs assumption-rewrite support or explicit substitution. |
| `(r-xbar)*(r-rn)=0` under `r=rn` | unverified due assumption substitution limitation | Same limitation; do not claim runtime certification. |

## Diagnostic Limit

All checks are local evidence. They support ranking, blocker precision, and tool-design
requirements. They do not certify the full model, Dynare solution, or final paper-error claims.

