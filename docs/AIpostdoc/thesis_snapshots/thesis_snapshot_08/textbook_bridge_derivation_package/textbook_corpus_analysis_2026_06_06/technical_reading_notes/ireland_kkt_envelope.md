# Technical Reading Note: Ireland KKT And Envelope

Source ID: `TB-CORP-052`

Local source:

```text
.localsources/textbooks/optimization/Kuhn-Tucker and Envelope Theorems Lecture Notes Ireland(24).pdf
```

Extract:

```text
/tmp/dynaremcp_tb_ireland_kkt.txt
```

## Inspected Anchors

| anchor_id | line window | content inspected | gap support |
| --- | --- | --- | --- |
| `TB-ANCH-003` | lines 56-164 | KKT theorem, FOC, feasibility, nonnegative multiplier, complementary slackness | `TB-GAP-03`; `BGS-EXT-GAP-06` background |
| `TB-ANCH-004` | lines 398-423 | envelope theorem for a constrained maximum-value function | `TB-GAP-02`; `TB-GAP-03`; `BGS-EXT-GAP-07` background |

## Technical Takeaway

The note gives a compact source-grounded way to explain why a multiplier measures the shadow
value of a binding constraint and why value-function derivatives can ignore the dependence of
optimal choices on a parameter under envelope conditions. Those are exactly the hidden
optimization steps behind the GK2013 banker value and incentive-constraint bridge.

## What It Can Support

- Interpreting a positive incentive-constraint multiplier as a wedge in pricing equations.
- Explaining complementary slackness before mapping to a binding bank constraint.
- Explaining why a derivative of a continuation value can enter a state price.

## What It Cannot Support

- It does not supply the economic content of the GK2013 diversion/incentive constraint.
- It does not explain the BGS liquidity-relaxation term by itself.
- It does not close any linearization or code-alignment obligation.

Status:

```text
usable_provisional_line_anchor_pending_page_verification
```
