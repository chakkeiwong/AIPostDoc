# Trial-2 Policy/QE/OBC C.80 Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence/proof | Remaining limitation |
| --- | --- | --- | --- | --- |
| `OBC-P1` | `r=max(x_bar,rn)` is equivalent to two inequalities plus product-zero. | `proved_by_hand` | proof in `chapter_package_candidate.md` and prior proposition packet | MathDevMCP cannot encode inequalities/max in current arithmetic expression schema |
| `OBC-P2` | Product-zero alone is insufficient for lower-bound semantics. | `proved_by_counterexample` | counterexample in `chapter_package_candidate.md`; iter09 product branch | does not test full runtime solver |
| `OBC-P3` | Literal `max` is preserved by DynareMCP as a fail-closed unsupported translation gap. | `diagnostic_evidence` | iter09 max branch report | not runtime validation |
| `OBC-P4` | YAML `r=rn` should be tagged as source-level OBC placeholder, not ordinary unconstrained equality. | `candidate_semantics` | YAML constraint block, placeholder branch constrained-regime residual failure | pydsge runtime unvalidated |
| `OBC-P5` | Product-zero branch can satisfy residuals in both interior and constrained assignments while still being incomplete. | `diagnostic_evidence` | iter09 product branch report; MathDevMCP regime product checks | lacks inequalities |
| `OBC-B1` | Full policy/QE/OBC runtime admission. | `blocked_by_tool_or_gate_absence` | semantics package and diagnostic fixtures exist | no typed OBC inspector and no pydsge/runtime fixture |
| `OBC-B2` | Dynare/TFP likelihood-ready policy block. | `blocked_from_final_claim_but_candidate_worlds_remain` | candidate semantics worlds ranked | no solved model, data contract, likelihood, or runtime OBC proof |

## MathDevMCP Diagnostics

Inconclusive:

```text
r = max(xbar,rn)
<=> r >= xbar and r >= rn and (r-xbar)*(r-rn)=0
```

Reason: the current backend schema accepts arithmetic expressions but not max/inequality logic.

Certified product-zero regimes:

```text
(xbar-xbar)*(xbar-rn) = 0
(rn-xbar)*(rn-rn) = 0
```

Interpretation: MathDevMCP can certify arithmetic regime pieces but cannot yet certify the typed
complementarity theorem. This is exactly the tool gap the OBC package should expose.

Tool requirement:

```text
MathDevMCP and DynareMCP need a shared typed complementarity schema:
lower_bound, upper_bound, shadow_variable, constrained_variable, product_zero_gap, inequality_set,
runtime_placeholder, and diagnostic_residual_status.
```
