# Trial-2 Real-Side C.58-C.68 Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence/proof | Remaining limitation |
| --- | --- | --- | --- | --- |
| `REAL-P1` | Effective capital is physical capital plus utilization in log deviations. | `proved_loglinear_identity` | if `Keff_t = U_t K_{t-1}`, then `keff_t = u_t + k_{t-1}`; rendered C.63 and YAML `keff = k(-1)+cap` | assumes YAML `cap` equals utilization |
| `REAL-P2` | Cobb-Douglas production gives C.65/YAML production form. | `proved_under_standard_primitive` | log-linearization of `Y=A*Keff^alpha*L^(1-alpha)` | paper includes fixed-cost/markup factor `Phi_p`; steady-state proof not full |
| `REAL-P3` | C.60/C.61 are source-aligned static factor-pricing/marginal-cost targets. | `candidate_derivation` | rendered C.60-C.61 and YAML lines 15, 18-19 | full cost-minimization normalization not completed |
| `REAL-P4` | C.59/YAML capital law uses the steady investment share `1-(1-delta)/gamma`. | `proved_local_identity` | MathDevMCP certified `1-(1-delta)/gamma = (gamma-1+delta)/gamma` | full shock coefficient route still partial |
| `REAL-P5` | C.58 investment equation has the standard lag/lead/q adjustment-cost structure. | `standard_template_candidate` | rendered C.58, YAML line 23, MathDevMCP certified algebraic expansion of the YAML grouping | full primitive coefficient derivation not complete |
| `REAL-P6` | C.66 resource constraint maps to YAML after steady-share aliases. | `candidate_derivation` | rendered C.66 and YAML line 37; hand alias `rkky=MPK*K_Y` | MathDevMCP did not consume textual substitution assumptions automatically |
| `REAL-P7` | C.67 price Phillips curve is a standard Calvo/indexation object. | `citation_or_template_debt` | rendered C.67 and YAML line 41 | coefficient-level Calvo derivation/citation packet needed |
| `REAL-P8` | C.68 wage Phillips curve is a standard Calvo wage object. | `citation_or_template_debt` | YAML line 43 and atlas row; rendered crop truncates page before full C.68 | coefficient-level Calvo wage derivation/citation packet needed |
| `REAL-B1` | Full real-side chapter admission. | `blocked_from_final_claim_but_candidate_worlds_remain` | local C.59-C.66 propositions and branch tree | C.58 coefficient proof, C.67/C.68 Calvo packets, and closure tests remain open |
| `REAL-B2` | Implementation-ready real-side Dynare block. | `blocked_by_tool_or_gate_absence` | branch iter07-b source parse/timing/equation count | no steady-state/determinacy/global closure promotion |

## MathDevMCP Diagnostics

Certified:

```text
1-(1-delta)/gamma = (gamma-1+delta)/gamma
```

Certified:

```text
(1/(1+B))*(i_lag + B*i_lead + (1/(gamma**2*S))*q)
= (1/(1+B))*i_lag + (B/(1+B))*i_lead
  + (1/((1+B)*gamma**2*S))*q
```

Unverified because textual substitutions were not applied automatically:

```text
cap = (1-psi)/psi*mpk
given mpk = psi/(1-psi)*cap
```

Unverified because textual substitutions were not applied automatically:

```text
YshareC*c + YshareI*i + Gshare*g + MPK*Kshare*cap
= C_Y*c + I_Y*i + G_Y*g + rkky*cap
```

Tool requirement:

```text
MathDevMCP should support explicit substitution maps and nonzero-domain assumptions for
simple DSGE notation conversions.
```
