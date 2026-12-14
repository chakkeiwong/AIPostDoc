# BGS Reader-Understanding Contract

Purpose: steer MS04-MS06 delta expansion after the BGS foundation-substrate block was accepted as
blocked. This artifact is non-authoritative. It cannot certify literature, foundation, benchmark,
thesis, Snapshot, executable, readiness, product-capability, or prose progress.

## Identity

| field | value |
| --- | --- |
| Case or paper | BGS foundation corpus rerun |
| Corpus directory | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Triggering gate | `foundation_substrate_block_gate` |
| Triggering blocker | `BLOCKED_BENCHMARK_MODEL_TOO_THIN_FOR_DOWNSTREAM_WORK` |
| Date | 2026-05-31 |
| Author/agent | Codex |
| Certification scope | `non_authoritative_steering_only` |

## Required Contract Rows

| row | answer | pass/fail |
| --- | --- | --- |
| plain-language benchmark mechanism | GK2013 is the benchmark because it gives a compact model where QE works through bank balance sheets rather than through a generic demand shock. Households save through short-term deposits; banks use net worth and deposits to hold private securities and long-term government bonds. Bankers can divert assets, so depositors only lend when banker continuation value is high enough. When this incentive constraint binds, banks cannot freely arbitrage away excess returns, so risky private securities and long-term bonds carry spreads over the safe rate. Central-bank purchases matter in that constrained state because they remove assets from the constrained intermediary sector and relax the effective demand pressure on private balance sheets. Private-security purchases are more powerful than government-bond purchases when government bonds are easier for banks to pledge or arbitrage. The reader must see that BGS extends this mechanism rather than inventing QE from scratch: SW supplies empirical macro frictions, BGS adds ZLB/OBC estimation, liquidity injections, balance-sheet observables, and an empirical decomposition. | PASS |
| reader prerequisites | A macro-finance/DSGE reader must understand: household SDF and safe-rate pricing; bank balance sheet and net worth timing; incentive constraint and divertibility parameters `theta`/`Delta`; private-security and long-bond return definitions; excess-return FOCs and their relative spread implication; aggregate bank leverage/portfolio restriction; central-bank private-security and government-bond purchases; market clearing with constrained banks and, where relevant, household direct holdings; minimal GK macro closure before SW/BGS extensions; the difference between economic mechanism rows and OBC/EnKF/posterior method rows. | PASS |
| essential equation families | Essential families are: GK household/SDF block (`SEQ-GK2013-001` to `SEQ-GK2013-004`); bank returns, balance sheet, net worth, and banker value (`SEQ-GK2013-005` to `SEQ-GK2013-009`, especially summary rows `DER-DU-011` and `DER-DU-019`); incentive constraint and excess-return FOCs (`SEQ-GK2013-010` to `SEQ-GK2013-014`); leverage/portfolio restriction and aggregate net worth (`SEQ-GK2013-015` to `SEQ-GK2013-019`); central-bank LSAP market-clearing and purchase-effect equation (`SEQ-GK2013-020` to `SEQ-GK2013-025`); household direct holdings (`SEQ-GK2013-026` to `SEQ-GK2013-028`, especially `DER-DU-030`); minimal macro closure (`SEQ-GK2013-029` to `SEQ-GK2013-043`, especially summarized rows `DER-DU-035` to `DER-DU-045`); SW/BGS extension mapping (`SEQ-SW2007-*`, `SEQ-BGS-*`); method/no-run rows only as boundaries (`SEQ-GI2015-*`, `SEQ-BS2020-*`, `SEQ-BOEHL2021-*`, `SEQ-CODE-001`). | PASS |
| current opacity map | The current 68-unit substrate is useful but uneven. `DER-DU-003` through `DER-DU-010`, `DER-DU-012` through `DER-DU-018`, `DER-DU-020` through `DER-DU-026`, `DER-DU-028` through `DER-DU-029`, and `DER-DU-031` through `DER-DU-034` are mostly Step-0 derivation-ready for the primary GK2013 mechanism. `DER-DU-011`, `DER-DU-019`, `DER-DU-030`, and `DER-DU-035` through `DER-DU-045` are summary obligations that would leave a reader guessing about banker value recursion, marginal net-worth value, household-holding modification, capital-producer FOCs, price setting, fiscal/policy timing, resource constraint, asset supplies, and labor-market clearing. `DER-DU-046` through `DER-DU-063` are extension or code-alignment mappings and must not be counted as primary GK2013 mechanism derivations. `DER-DU-064` through `DER-DU-068` are method/no-run rows and are audit boundaries, not economic foundation. | PASS |
| future explanation paragraph map | Future foundation explanation should have paragraphs for: why BGS needs GK2013 rather than BGS itself as first benchmark; household SDF and safe-rate pricing; bank balance sheet/net-worth propagation; banker value and incentive constraint; excess-return FOCs and why government-bond QE is scaled by `Delta`; binding aggregate portfolio restriction and how net worth tightens asset demand; central-bank purchase-effect equation and binding-versus-slack logic; household direct holdings and transaction costs; minimal macro closure needed before SW is introduced; SW as macro backbone, not QE mechanism; BGS Appendix C/YAML as target extension and static alignment witness; OBC/EnKF/pydsge rows as method/no-run boundary. | PASS |
| extension boundary | Primary foundation is GK2013: bank balance sheet, agency/incentive constraint, two-asset LSAP mechanism, relative private-security/government-bond purchase effects, and minimal macro closure. SW2007 is the macro backbone extension: habit, investment adjustment, utilization, price/wage rigidity, shocks, and observables. BGS is the target extension: SW+GK composition, ZLB/OBC, liquidity injection, Fed balance-sheet observables, and empirical Bayesian estimation. GK2011 is lineage only. GI2015/Boehl-Strobel/Boehl/pydsge are method/no-run layers. No method row, BGS Appendix row, or SW row can substitute for explaining the GK2013 primary mechanism. | PASS |
| educated-outsider two-minute question | After two minutes, a fresh educated reader would still ask: "Exactly how does a central-bank purchase show up in the constrained bank balance sheet, and why does that lower spreads or investment costs rather than just swap one asset for another?" The reader would also ask why BGS's claimed disinflationary QE channel follows from the model rather than from a later empirical decomposition. | PASS |
| row-count risk | The obvious risk is to add 32 or more rows by splitting existing equations, expanding method/OBC rows, or mapping more BGS YAML lines without making the bank-QE mechanism clearer. That would satisfy the numeric floor while repeating the earlier failure: the substrate would grow but the reader would still not be able to retell the mechanism. | PASS |
| veto criterion | Veto the delta if the unit count rises but a reviewer still cannot retell, without audit IDs, how GK2013 turns constrained bank balance sheets into QE effects, what SW contributes, what BGS extends, and why method/no-run rows are separate. Also veto if new rows mostly come from OBC/EnKF/MCMC or BGS extension rows while GK2013 summary obligations remain unexplained. | PASS |
| non-claim boundary | This contract is not thesis prose, foundation prose, model reconstruction, executable validation, benchmark completion, literature-review completion, Snapshot authorization, or AI-PostDoc product capability. It only constrains the next explanatory derivation delta plan and any later MS04-MS06 row additions. | PASS |

## Required Verdict

```text
READER_UNDERSTANDING_CONTRACT_READY_FOR_DELTA_PLAN
```

## Next Frontier

```text
explanatory_derivation_delta_plan
```

No new MS04-MS06 rows should be added until the explanatory derivation delta plan exists and passes
its local diagnostic.
