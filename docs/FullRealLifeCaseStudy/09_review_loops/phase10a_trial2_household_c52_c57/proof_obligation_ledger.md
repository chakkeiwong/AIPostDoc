# Trial-2 Household C.52-C.57 Proof Obligation Ledger

Date: 2026-05-17
Target class: `chapter_package_candidate`

| ID | Claim | Status | Evidence/proof | Remaining limitation |
| --- | --- | --- | --- | --- |
| `HH-P1` | Balanced-growth normalization of lagged habit gives an `h/gamma` object when current variables are trend-normalized. | `proved_under_assumptions` | hand derivation in `chapter_package_candidate.md` | assumes current-trend normalization |
| `HH-P2` | C.52 paper witness and YAML line 27 agree on the `h/gamma` habit convention. | `cited_witness_alignment` | rendered C.52 crop; YAML line 27; diagnostic branch lines 32-35 | does not prove the full C.52 Euler coefficient system |
| `HH-P3` | C.57 paper `h gamma` and YAML/branch `h/gamma` are not generically equivalent under the same variable definition. | `proved_local_non_equivalence` | hand algebra; witnesses W-PDF-C57, W-YAML-HH, W-MOD-ITER07B | final typo claim still blocked by possible hidden normalization or source-TeX witness |
| `HH-P4` | C.55-C.56 have a primitive-compatible quadratic portfolio-adjustment-cost route. | `candidate_derivation` | FOC derivation in `chapter_package_candidate.md`; paper/YAML/branch alignment | complete household budget and discounting normalization not fully derived |
| `HH-P5` | The old claim "C.56 has no YAML counterpart" is rejected under the portfolio-cost mapping. | `proved_by_witness_mapping` | YAML line 35 and paper C.56 have same mapped residual | mapping remains local, not full household admission |
| `HH-B1` | Full C.52 Euler equation from household utility and budget. | `blocked_after_research_attempt` | habit object partly derived; prior packets attempted FOC route | labor term, RANK/H2M aggregation, and full budget multiplier normalization remain open |
| `HH-B2` | Full C.57 admission as typo or corrected equation. | `blocked_after_research_attempt` | source survey strengthens `h/gamma` world | author TeX/source confirmation or stronger variable-definition exclusion needed |
| `HH-B3` | Full household C.52-C.57 chapter admission. | `blocked_after_research_attempt` | local propositions proved/cited | full utility/budget/FOC and RANK/H2M mapping not complete |

## MathDevMCP Diagnostic Attempt

MathDevMCP was asked to check simple equalities for:

- `h*gamma - h/gamma = h*(gamma^2 - 1)/gamma`;
- the C.57 coefficient-difference identity;
- the C.56 residual-zero mapping under a stated equality assumption.

Observed result:

- the equality backend returned `inconclusive` or `unverified` because it could not encode the
  obligations or simplify under the supplied assumptions;
- this is a tool-design gap, not a mathematical admission failure for the hand algebra;
- the chapter package therefore records transparent hand derivations rather than claiming MCP
  certification.

Tool requirement:

```text
MathDevMCP should support assumption-aware rational simplification and residual-zero checks for
simple DSGE notation identities without failing on nonzero-domain assumptions.
```

