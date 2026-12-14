# Textbook Gap To Candidate Source Map

Date: 2026-06-06

This map reopens the stale "no local textbook copy found" blocker. It does not delete the
historical blocker. It records which local sources now exist and what they can support.

| gap_id | bridge topic | strongest local textbook/course-note anchors | support verdict | remaining blocker |
| --- | --- | --- | --- | --- |
| `TB-GAP-01` | household Euler, SDF pricing, safe/risky payoff intuition | Ireland Euler notes `TB-ANCH-001` and `TB-ANCH-002`; Handbook Expectations asset-pricing chapter `TB-ANCH-013`; Wickens asset-pricing background `TB-ANCH-011` | `usable_textbook_anchor_found` | convert anchors to page/equation citations; keep GK2013 equation order |
| `TB-GAP-02` | dynamic programming, banker value, envelope logic | Heer dynamic-programming note `TB-ANCH-005`; Ireland envelope theorem `TB-ANCH-004` | `usable_textbook_anchor_found` | adapt to banker net-worth state without claiming textbook derives GK bank block |
| `TB-GAP-03` | multiplier as shadow price/wedge | Ireland KKT note `TB-ANCH-003`; Ireland envelope note `TB-ANCH-004` | `usable_textbook_anchor_found` | map KKT sign convention carefully to GK/BGS incentive constraints |
| `TB-GAP-04` | financial accelerator and net-worth amplification | no new textbook anchor stronger than predecessor GK2011/BGG family in this pass | `textbook_background_not_decisive` | still needs predecessor-paper/OCR work for BGG if equation-level lineage is desired |
| `TB-GAP-05` | LSAP/direct holdings and arbitrage limits | Wickens asset-pricing background `TB-ANCH-011`; Handbook Expectations SDF pricing `TB-ANCH-013` | `supporting_background_found` | textbook background does not replace GK2013 direct-holdings derivation |
| `TB-GAP-06` | consol pricing and yield conversion | Ljungqvist-Sargent term-structure model `TB-ANCH-012`; Wickens asset-pricing background `TB-ANCH-011`; Handbook Expectations SDF pricing `TB-ANCH-013` | `usable_textbook_anchor_found` | verify page anchors and decide whether to use Ljungqvist or Handbook term-structure source as main citation |
| `TB-GAP-07` | Tobin's q and investment adjustment costs | Wickens q theory `TB-ANCH-010`; Heer habit/q/adjustment-cost block `TB-ANCH-006` | `usable_textbook_anchor_found` | BGS/SW primitive linearization remains separate |
| `TB-GAP-08` | CES demand, monopolistic competition, Calvo pricing | Gali CES/Calvo anchors `TB-ANCH-007`; Villaverde stylized NK DSGE `TB-ANCH-014`; Romer backup `TB-ANCH-017` | `usable_textbook_anchor_found` | Gali should control textbook bridge; SW/BGS parameter mapping remains separate |
| `TB-GAP-09` | NK closure, Taylor/Fisher/resource/market clearing | Gali nonpolicy block and Taylor-rule anchor `TB-ANCH-008`; Villaverde stylized NK closure `TB-ANCH-014` | `usable_textbook_anchor_found` | do not promote generic NK closure to GK/BGS executable alignment |
| `TB-GAP-10` | BGS handoff and extension boundary | Gali ZLB `TB-ANCH-009`; Villaverde method notes `TB-ANCH-015`; Herbst method note `TB-ANCH-016`; Romer ZLB/QE background `TB-ANCH-018` | `boundary_support_found_background_only` | BGS primitive equations, OBC runtime, and empirical validation remain blocked |

Gap-map verdict:

```text
OLD_TEXTBOOK_COPY_BLOCKER_REOPENED_BY_VISIBLE_LOCAL_CORPUS
USABLE_TEXTBOOK_ANCHORS_FOUND_FOR_MOST_TEXTBOOK_BRIDGE_GAPS
TB_GAP_04_STILL_PRIMARILY_PREDECESSOR_PAPER_LINEAGE_NOT_TEXTBOOK
BGS_HANDOFF_SUPPORTED_ONLY_AS_BOUNDARY_BACKGROUND
```
