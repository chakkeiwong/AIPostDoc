# Technical Reading Note: Gali New Keynesian Calvo And ZLB

Source ID: `TB-CORP-002`

Local source:

```text
.localsources/textbooks/An Introduction to the New Keynesian Framework and Its applications 2nd Edition Gali(15).pdf
```

Extract:

```text
/tmp/dynaremcp_tb_gali.txt
```

## Inspected Anchors

| anchor_id | line window | content inspected | gap support |
| --- | --- | --- | --- |
| `TB-ANCH-007` | lines 2220-2360 | Chapter 3 basic NK setup, differentiated goods, CES consumption index, demand equations, aggregate price index, Calvo reset probability | `TB-GAP-08`; `TB-GAP-09`; `BGS-EXT-GAP-04` background |
| `TB-ANCH-008` | lines 2588-2675 | NKPC, dynamic IS equation, nonpolicy block, Taylor-rule closure | `TB-GAP-09`; `BGS-EXT-GAP-04`; `BGS-EXT-GAP-10` background |
| `TB-ANCH-009` | lines 5350-5380 | ZLB as nominal-rate inequality constraint | `BGS-EXT-GAP-10` background |

## Technical Takeaway

Gali is the best local textbook anchor for the New Keynesian bridge layer. It explains the
same conceptual family that GK2013 compresses in its retail-firm and closure blocks:
differentiated goods, CES demand, sticky prices, NKPC, dynamic IS, and policy closure.

## What It Can Support

- A citation-backed bridge for CES demand and Calvo price setting.
- A compact explanation that NK closure combines a nonpolicy block with a monetary-policy rule.
- A ZLB boundary note for the later BGS/OBC method discussion.

## What It Cannot Support

- It does not derive GK2013's exact retail equations.
- It does not map BGS/SW price and wage Phillips-curve coefficients to YAML.
- Its ZLB material is economic background, not pydsge/OBC executable semantics.

Status:

```text
usable_provisional_line_anchor_pending_page_verification
```
