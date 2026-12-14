# Predecessor Source Findings

Date: 2026-06-06

## Mechanism Findings

| finding_id | source witness | finding | bridge consequence | non-claim |
| --- | --- | --- | --- | --- |
| `PFIND-01` | GK2011 lines 318-380 | The intermediary incentive constraint gives a formal route from moral hazard to an endogenous leverage/capital constraint. | Supports Snapshot 08's multiplier-as-wedge and banker-net-worth bridge. | Does not prove every GK2013 two-asset spread equation, because GK2013 adds long government bonds and the `Delta` divertibility distinction. |
| `PFIND-02` | GK2011 lines 431-486 | Central-bank credit intermediation matters because the public intermediary is not balance-sheet constrained in the same way as private intermediaries, though it may be less efficient. | Supports the intuition that public balance-sheet policy can matter when private intermediation capacity binds. | Does not close GK2013 government-bond LSAP potency or BGS liquidity-injection derivations. |
| `PFIND-03` | GK2011 lines 1074-1088 and 1287-1310 | A hit to intermediary net worth can force deleveraging, depress asset prices, and amplify recessionary dynamics; credit policy can dampen spreads. | Supports the financial-accelerator explanation attached to `TB-GAP-04`. | Does not validate BGS empirical counterfactual magnitudes. |
| `PFIND-04` | SW2007 lines 316-329, 421-450, 519-653 | The SW medium-scale block supplies habit, investment adjustment costs, capital utilization, price and wage stickiness, and policy/measurement structure. | Supports the claim that BGS imports a medium-scale macro backbone around the GK mechanism. | Does not make SW the primary foundation for QE/banking. |
| `PFIND-05` | CEE2005 lines 45-50, 511-530, 805-821, 1763-1765 | CEE is a predecessor for nominal rigidities, habit, investment adjustment costs, and utilization as propagation mechanisms. | Supports the bridge intuition for why investment adjustment and nominal rigidity are standard medium-scale DSGE modules. | Not accepted as a counted MS01 source; use only as limited inspected predecessor witness until a formal source-row review exists. |
| `PFIND-06` | Curdia-Woodford lines 31-43, 438-531, 712-775 | Credit spreads can affect aggregate demand and cost-push wedges, and policy responses to spreads are not automatically one-for-one. | Supports the bridge warning that spread feedback and credit conditions need model-specific derivation. | Does not derive BGS bank balance-sheet or liquidity-injection equations. |
| `PFIND-07` | BGS lines 323-460 and Appendix C.3 lines 2671-2853 | BGS extends the GK bank block by adding liquidity injections to the balance sheet and incentive constraint, then deriving value-function coefficients and FOCs. | Requires a separate BGS extension derivation package rather than treating Snapshot 08's GK bridge as complete. | No primitive-to-linearized derivation or runtime validation is closed by source inspection alone. |
| `PFIND-08` | BGS YAML lines 51-68, 131-141, 146-157, 168-204 | The local YAML statically witnesses bank FOCs, net worth, liquidity, QE processes/scaling, observables, and steady-state parameters. | Supports source-to-code alignment rows in the BGS extension package. | Static YAML alignment is not pydsge/OBC/likelihood/posterior validation. |
| `PFIND-09` | BGG PDF metadata and unusable text extract | BGG1999 is locally present but the extracted text is unusable for technical inspection. | BGG can remain a named predecessor family only with an explicit blocker. | No BGG equation or section can be cited as inspected in this round. |

## Practical Consequence For Snapshot 08

The bridge layer can now say that several predecessor and extension paper witnesses were inspected
locally. It still cannot say that the chapter has a fully inspected first-year textbook source stack.
That stronger claim would require at least one tractable macro/asset-pricing/NK textbook or course
note source for the SDF, recursive value, CES/Calvo, and closure bridges, plus OCR/page inspection
or replacement text for BGG1999 if that lineage is used at equation level.

Verdict:

```text
PREDECESSOR_SOURCE_INSPECTION_SUPPORTS_CURRENT_BRIDGE_LAYER
FULL_TEXTBOOK_SOURCE_CLOSURE_NOT_DONE
```

