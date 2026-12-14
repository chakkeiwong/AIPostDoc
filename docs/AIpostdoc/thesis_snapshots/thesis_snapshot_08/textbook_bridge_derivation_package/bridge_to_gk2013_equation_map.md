# Bridge To GK2013 Equation Map

Date: 2026-06-06

Rule:

```text
No bridge unit counts unless it attaches to a GK2013 equation, transition, or displayed chapter block.
```

| bridge_id | gap_id | GK2013 equation / transition | chapter bridge location after patch | answerability status | non-padding verdict |
| --- | --- | --- | --- | --- | --- |
| TB-BRIDGE-01 | TB-GAP-01 | eqs. (1)--(4), objective/budget to FOCs and SDF | "Textbook bridge: why an SDF prices payoffs" in household section | patched_in_this_round | This directly supports the safe Euler and later asset-pricing equations. |
| TB-BRIDGE-02 | TB-GAP-02 | eqs. (9), (11), (16), banker value and augmented SDF | "Textbook bridge: dynamic programming, envelope logic, and banker net worth" in bank solution section | patched_in_this_round | This explains the value-function/envelope logic used by the bank block. |
| TB-BRIDGE-03 | TB-GAP-03 | eqs. (10)--(13), incentive constraint to spread FOCs | "Textbook bridge: multipliers as wedges" in bank solution section | patched_in_this_round | This gives the economic meaning of the Lagrange multiplier in pricing. |
| TB-BRIDGE-04 | TB-GAP-04 | eqs. (14)--(18), adjusted leverage and aggregate net worth | "Predecessor bridge: financial accelerator logic" in bank solution / aggregation area | patched_in_this_round | This maps GK2013 net-worth scarcity to the predecessor financial-accelerator mechanism. |
| TB-BRIDGE-05 | TB-GAP-05 | eqs. (23)--(25), direct holdings and limiting cases | existing direct holdings FOC/limiting-case section plus bridge package verdict | answered_in_chapter | Existing derivation already answers the bridge question; no extra padding required. |
| TB-BRIDGE-06 | TB-GAP-06 | eqs. (26)--(28), consol price and yield | long-yield section bridge paragraphs and current coupon/yield derivation | patched_in_this_round | This supports the model-to-empirical-yield translation. |
| TB-BRIDGE-07 | TB-GAP-07 | eqs. (33)--(34), capital producer FOC | "Textbook bridge: Tobin's Q and investment adjustment costs" near capital producer objective | patched_in_this_round | This interprets a difficult dynamic FOC in reader-facing terms. |
| TB-BRIDGE-08 | TB-GAP-08 | eqs. (35)--(37), CES/Calvo block | "Textbook bridge: what the CES/Calvo module is doing" near retail firms | patched_in_this_round | This labels and motivates the existing derivation as a bridge module. |
| TB-BRIDGE-09 | TB-GAP-09 | eqs. (38)--(45), policy and closure | "Textbook bridge: New Keynesian closure" near policy/closure sections | patched_in_this_round | This explains what it means for the DSGE system to close. |
| TB-BRIDGE-10 | TB-GAP-10 | transition from GK2013 chapter to BGS handoff | Source QA / Handoff sections | patched_in_this_round | This prevents the bridge layer from being overclaimed as BGS derivation closure. |
