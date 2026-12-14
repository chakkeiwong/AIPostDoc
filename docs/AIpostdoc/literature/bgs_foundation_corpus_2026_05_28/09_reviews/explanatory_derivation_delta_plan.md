# BGS Explanatory Derivation Delta Plan

Purpose: plan MS04-MS06 delta expansion after the BGS foundation-substrate block was accepted as
blocked. This artifact is non-authoritative. It cannot certify literature, foundation, benchmark,
thesis, Snapshot, executable, readiness, product-capability, or prose progress.

Prerequisite:

```text
09_reviews/reader_understanding_contract.md
```

No new source-equation, notation, or derivation-obligation rows may be added after the thin
substrate block until this plan passes its local diagnostic.

## Identity

| field | value |
| --- | --- |
| Case or paper | BGS foundation corpus rerun |
| Corpus directory | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Reader-understanding contract | `09_reviews/reader_understanding_contract.md` |
| Triggering gate | `foundation_substrate_block_gate` |
| Triggering blocker | `BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK` |
| Date | 2026-05-31 |
| Author/agent | Codex |
| Certification scope | `non_authoritative_delta_plan_only` |

## Required Delta Plan Rows

| row | answer | pass/fail |
| --- | --- | --- |
| starting substrate state | Current substrate has 68 source-grounded units, below the normal serious DSGE 100-200 unit target. The gate reports only 28/68 rows as fully reader-facing-derivable today. MS04/MS05/MS06 are accepted local prerequisites only. The aggregate gate verdict is `BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK`, so literature prose, foundation prose, model reconstruction, Snapshot authorization, executable validation, benchmark-completion claims, and product-capability claims remain denied. | PASS |
| target explanation gap | The target gap is not merely "need 32 more rows." The reader must be able to explain why GK2013 is the economic benchmark, how the banker incentive constraint produces spreads and limited arbitrage, how central-bank purchases enter the constrained bank/asset-market system, why private-security and government-bond purchases have different effects through `Delta`, what minimal macro closure is needed before SW enters, and why BGS/ZLB/method rows are extensions rather than substitutes for the primary mechanism. | PASS |
| proposed source-equation families | Proposed families are grouped in the ledger below. Priority 1 expands GK2013 summarized primary rows: banker value recursion, marginal net-worth value, household direct-holding modification, capital-producer objective/FOC, Calvo price setting, fiscal/policy/Fisher/resource/market-clearing closure. Priority 2 adds derivational transformations connecting existing GK2013 FOCs and constraints into explanatory mechanism steps. Priority 3 maps only necessary SW/BGS extension rows to future explanation paragraphs after the GK2013 primary mechanism is clear. Method/no-run rows are included only as boundary statements, not as count-building families. | PASS |
| not-padding justification | Each proposed family targets a named reader confusion or summarized obligation. The plan does not split a single equation into multiple rows unless the split corresponds to a distinct source-grounded derivation step, such as objective -> FOC -> aggregation -> mechanism implication. Rows that only restate existing identities, repeat notation, or expand method/OBC details without improving the GK2013/BGS mechanism must be rejected as `mechanical_row_count_expansion` or `audit_substrate_expanded_without_explanatory_payoff`. | PASS |
| source and appendix basis | Primary basis: GK2013 equations (9), (16), (25), and (33)-(45), plus source argument lines 841-873 for binding/slack LSAP effects. Extension basis: SW2007 equations (1)-(15) already inventoried where needed for the macro backbone; BGS Appendix C rows C.22-C.96 and YAML static alignment rows only for extension/code-no-run mapping. Method basis: GI2015, Boehl-Strobel 2020, Boehl 2021, and BGS estimation script only as no-run/method boundary evidence. | PASS |
| extension boundary | Primary foundation families must come from GK2013. SW families are macro-backbone extension only. BGS Appendix/YAML families are target-extension and static alignment only. GK2011 is lineage only. GI2015/Boehl/Boehl-Strobel/pydsge rows are method/no-run only. The delta must fail if method rows, BGS extension rows, or SW rows are used to fill the primary GK2013 mechanism gap. | PASS |
| expected MS04/MS05/MS06 delta | MS04 should add source-equation rows only for genuinely new source locations or explicit transformations now missing from the inventory. MS05 should add notation rows only for symbols introduced by those new rows or refine ambiguous tokens needed by the new derivations. MS06 should add derivation-obligation rows with source ID, source location, derivation role, notation linkage, code/no-run alignment, necessity, and explicit anti-padding verdict. Expected first delta should prioritize approximately 32-50 new primary-mechanism or closure units before considering extension rows. | PASS |
| stop condition | Stop if the current source corpus cannot support the proposed families without new paper access; if proposed rows would mostly be method/no-run or BGS extension rows; if the plain-language mechanism remains unclear; if algebra is being split just to reach 100; or if new rows would imply prose/model/Snapshot/executable readiness. In those cases, record the precise blocker instead of adding rows. | PASS |

## Proposed Unit Family Ledger

| family_id | mechanism/explanation role | source basis | expected artifact delta | extension boundary | not-padding reason | stop/veto condition |
| --- | --- | --- | --- | --- | --- | --- |
| `DELTA-GK-VALUE-01` | Expand banker objective and continuation-value recursion so the reader understands why net worth has franchise value and why the incentive constraint can bind. Supports future paragraphs on banker value, depositor participation, and the meaning of `V_t`. | GK2013 eq. (9); current `DER-DU-011`; notation `V`, `Lambda`, `n`, `sigma`. | Add MS04 row(s) if source eq. (9) needs decomposition; refine MS05 timing if needed; add MS06 obligations for objective recursion, survival/exit timing, and value-to-net-worth link. | Primary GK2013 foundation. | Current row is `summary_obligation_recorded_expand_before_prose`; expansion directly closes a named opacity gap. | Veto if it only restates "banker objective" without explaining continuation value or incentive compatibility. |
| `DELTA-GK-OMEGA-02` | Expand marginal value of net worth and augmented bank discount factor so excess-return FOCs have an economic discounting explanation. | GK2013 eqs. (11), (16); current `DER-DU-013`, `DER-DU-019`; alignment `ALIGN-009`. | Add or refine MS04/MS06 rows for `Omega`, `tilde Lambda`, and transformation from value recursion to bank SDF. | Primary GK2013 foundation. | Reader cannot understand spreads from FOCs without the bank SDF and net-worth shadow value. | Veto if the delta treats `Omega` as a notation definition only. |
| `DELTA-GK-FOC-SPREAD-03` | Make the private-security and government-bond excess-return FOCs teachable, including how comparing them yields weaker bond-purchase effects through `Delta`. | GK2013 eqs. (12)-(13), (22); current `DER-DU-014` to `DER-DU-016`, `DER-DU-026`. | Add MS06 transformation rows that distinguish private return FOC, bond return FOC, comparison/division step, and economic interpretation. | Primary GK2013 foundation. | This is the central "why QE asset type matters" mechanism, not padding. | Veto if rows merely duplicate existing FOCs without adding derivational or explanatory transformation. |
| `DELTA-GK-AGGREGATE-CONSTRAINT-04` | Connect individual balance sheet, incentive constraint, aggregate bank restriction, and net-worth law into the financial accelerator story. | GK2013 eqs. (7), (10), (14), (17), (18); current `DER-DU-009`, `DER-DU-012`, `DER-DU-017`, `DER-DU-020`, `DER-DU-021`. | Add MS06 derivation steps for aggregation, binding condition, net-worth tightening, and how spreads/investment respond. | Primary GK2013 foundation. | The current substrate has the equations but not enough explanatory steps tying them into one mechanism. | Veto if it creates generic "financial accelerator" prose without source-equation linkage. |
| `DELTA-GK-LSAP-EFFECT-05` | Derive and explain the purchase-effect inequality and binding-versus-slack distinction. This is the two-minute reader question. | GK2013 eqs. (19)-(21), lines 841-873; current `DER-DU-022` to `DER-DU-027`. | Add MS06 rows for central-bank balance sheet, market clearing substitution, purchase-effect inequality, slack neutrality claim, and binding constraint implication; add MS04 source-argument row only if needed. | Primary GK2013 foundation. | This directly explains how asset purchases matter rather than just swapping assets. | Veto if it counts the source argument as algebra or ignores slack/binding regimes. |
| `DELTA-GK-HOUSEHOLD-HOLDINGS-06` | Expand household direct security holdings and transaction-cost modification so the reader sees how incomplete arbitrage survives with non-bank holders. | GK2013 eqs. (23)-(25); current `DER-DU-028` to `DER-DU-030`; alignment `ALIGN-011`, `ALIGN-013`. | Add MS06 rows for household budget with transaction costs, FOCs for `S^h_t` and `B^h_t`, total market clearing, and modified bank constraint. | Primary GK2013 foundation, with later BGS household portfolio alignment. | Current `DER-DU-030` is summarized; this block is needed to avoid overclaiming bank-only asset markets. | Veto if household holdings are treated as BGS extension only or used to inflate count without explaining arbitrage limits. |
| `DELTA-GK-CAPITAL-PRODUCER-07` | Expand capital producer objective and Tobin's Q/investment FOC, connecting the financial spread to investment. | GK2013 eqs. (32)-(34); current `DER-DU-034` to `DER-DU-036`; alignment `ALIGN-015`, `ALIGN-016`. | Add MS04/MS06 rows for capital accumulation timing, adjustment-cost objective, Q FOC, and link to investment response. | Primary GK2013 closure before SW extension. | BGS disinflationary QE story depends on investment/capacity; this is explanatory, not decorative. | Veto if it becomes generic SW investment prose without GK source grounding. |
| `DELTA-GK-PRICE-FISCAL-POLICY-CLOSURE-08` | Expand minimal nominal/fiscal/policy closure so the benchmark is a DSGE model, not only a bank partial-equilibrium block. | GK2013 eqs. (35)-(42); current `DER-DU-037` to `DER-DU-042`; alignments `ALIGN-017` to `ALIGN-020`. | Add MS06 obligations for Calvo pricing objects, government budget timing, Taylor/Fisher relation, LSAP policy rule, and resource constraint. | Primary GK2013 closure; SW later replaces/enriches this macro block. | Current rows are summarized and would leave a reader without a model closure. | Veto if the delta tries to derive full SW price/wage blocks before the minimal GK closure is readable. |
| `DELTA-GK-MARKET-CLEARING-09` | Expand private-security supply, bond supply, and labor-market clearing so all GK asset and real-side quantities have equilibrium homes. | GK2013 eqs. (43)-(45); current `DER-DU-043` to `DER-DU-045`. | Add MS06 rows for private-security supply, fixed bond supply, and labor-market clearing with notation checks. | Primary GK2013 closure. | These summarized rows close the model accounting needed before exposition. | Veto if rows are just repeated market-clearing labels without source timing or role. |
| `DELTA-SW-BACKBONE-10` | Map only the SW equations needed to explain what BGS adds after the GK mechanism: habit, investment, utilization, price/wage rigidity, observables. | SW2007 eqs. (1)-(15); current `DER-DU-046` to `DER-DU-054`. | Add MS06 extension-mapping rows only after primary GK delta families are underway; add no primary-foundation claims. | SW macro-backbone extension only. | Needed for reader to understand "BGS = GK mechanism inside SW empirical chassis." | Veto if SW rows are used to replace missing GK mechanism rows. |
| `DELTA-BGS-APPENDIX-YAML-11` | Map BGS Appendix C/YAML rows only to show target extension, static code alignment, liquidity/ZLB/QE observables, and shock/process additions. | BGS Appendix C C.22-C.96; YAML alignments `ALIGN-003` to `ALIGN-025`; current `DER-DU-057` to `DER-DU-063`. | Add or refine extension-alignment obligations only where needed for future extension map or no-run alignment. | BGS target extension and static alignment only. | Needed to keep the proposal tied to BGS without making BGS the primary foundation. | Veto if BGS/YAML rows become the main way of reaching 100 units. |
| `DELTA-METHOD-BOUNDARY-12` | Preserve OBC/EnKF/pydsge rows as no-run/method boundaries, not as economic mechanism expansion. | GI2015, Boehl-Strobel 2020, Boehl 2021, `SEQ-CODE-001`; current `DER-DU-064` to `DER-DU-068`. | Usually no new MS04-MS06 rows; at most refine no-run certificate references if a later review needs them. | Method/no-run only. | Prevents method rows from laundering executable or economic foundation progress. | Veto if method rows are added for count, or if any posterior/MCMC/HMC/likelihood run is implied. |

## Expected First Delta Scope

The first MS04-MS06 explanatory delta should prioritize `DELTA-GK-VALUE-01` through
`DELTA-GK-MARKET-CLEARING-09`. A plausible first pass would add roughly 32-50 new rows, but the
number is subordinate to explanatory sufficiency. If the reviewer cannot retell the GK2013 bank-QE
mechanism after the delta, the delta fails even if the count reaches 100.

## Required Verdict

```text
EXPLANATORY_DERIVATION_DELTA_PLAN_READY_FOR_MS04_MS06_DELTA
```

## Next Frontier

```text
MS04-MS06 explanatory delta expansion
```

This next frontier remains substrate-only. It does not authorize thesis prose, foundation prose,
literature-review prose, model reconstruction, Snapshot material, executable validation, or
posterior/likelihood/MCMC/HMC jobs.
