# Same-Chapter Bridge Answerability Map

Date: 2026-06-06

This map is updated after the table/anchor polish pass. The chapter now uses
compact stable bridge IDs (`TB1`--`TB5`) in the reader-facing tables; detailed
question rows stay here so the main chapter does not become an audit slab.

| question_id | compact_id | gap_id | answer location in chapter | status | residual blocker |
| --- | --- | --- | --- | --- |
| TB-Q-01 | TB1 | TB-GAP-01 | Household section, "Textbook bridge: why an SDF prices payoffs" plus household FOC fill-in | patched_in_this_round | no local textbook source inspected |
| TB-Q-02 | TB1 | TB-GAP-01 | Household section, payoff-pricing explanation after safe Euler derivation | patched_in_this_round | no local textbook source inspected |
| TB-Q-03 | TB2 | TB-GAP-02 | Bank solution, "Textbook bridge: dynamic programming, envelope logic, and banker net worth" | patched_in_this_round | no full recursive textbook source inspected |
| TB-Q-04 | TB2 | TB-GAP-02 | Bank solution, bank state/envelope bridge | patched_in_this_round | no full recursive textbook source inspected |
| TB-Q-05 | TB3 | TB-GAP-03 | Bank solution, "Textbook bridge: multipliers as wedges" plus spread FOC fill-in | patched_in_this_round | none for GK2013 bridge layer |
| TB-Q-06 | TB3 | TB-GAP-03 | Bank solution, one-unit asset logic and spread equations | answered_in_chapter | none for GK2013 bridge layer |
| TB-Q-07 | TB3 | TB-GAP-04 | Bank solution/aggregation, predecessor bridge and aggregate net-worth explanation | patched_in_this_round | predecessor sources under inspection in current round |
| TB-Q-08 | TB4 | TB-GAP-05 | Direct household holdings section, household-arbitrage limiting cases | answered_in_chapter | none for GK2013 bridge layer |
| TB-Q-09 | TB4 | TB-GAP-06 | Long-yield section, consol/coupon stream and constant-yield bridge | patched_in_this_round | no asset-pricing textbook source inspected |
| TB-Q-10 | TB4 | TB-GAP-06 | Long-yield section, why `Psi` is the QE object | answered_in_chapter | none for GK2013 bridge layer |
| TB-Q-11 | TB5 | TB-GAP-07 | Capital-producer section, "Textbook bridge: Tobin's Q and adjustment costs" | patched_in_this_round | no DSGE course-note source inspected |
| TB-Q-12 | TB5 | TB-GAP-07 | Capital-producer section, capital-producer FOC fill-in | answered_in_chapter | none for GK2013 bridge layer |
| TB-Q-13 | TB5 | TB-GAP-08 | Retail-firm section, CES demand and price-index fill-in | answered_in_chapter | no NK textbook source inspected |
| TB-Q-14 | TB5 | TB-GAP-08 | Retail-firm section, Calvo bridge paragraph | patched_in_this_round | no NK textbook source inspected |
| TB-Q-15 | TB5 | TB-GAP-09 | Equilibrium closure section, closure map and bridge paragraph | patched_in_this_round | no NK textbook source inspected |
| TB-Q-16 | TB5 | TB-GAP-10 | Source Question-Answer Coverage Check and BGS Handoff | patched_in_this_round | BGS extension derivations remain open |

## Compact IDs Used In Chapter

| compact_id | chapter role | detailed questions covered |
| --- | --- | --- |
| TB1 | household SDF/Euler bridge | TB-Q-01, TB-Q-02 |
| TB2 | recursive banker value/envelope bridge | TB-Q-03, TB-Q-04 |
| TB3 | multiplier, spread, leverage, and financial accelerator bridge | TB-Q-05, TB-Q-06, TB-Q-07 |
| TB4 | LSAP arbitrage and long-yield bridge | TB-Q-08, TB-Q-09, TB-Q-10 |
| TB5 | Tobin-Q, CES/Calvo, policy, and closure bridge | TB-Q-11 through TB-Q-16 |

Close verdict:

```text
BRIDGE_ANSWERABILITY_INSTALLED_FOR_GK2013_ROUND_01
NOT_A_FULL_FIRST_YEAR_SELF_CONTAINED_CLOSE
```
