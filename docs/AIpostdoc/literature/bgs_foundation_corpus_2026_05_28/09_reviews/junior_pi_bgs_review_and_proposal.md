# Junior-PI BGS Review And Proposal Memo

Date: 2026-05-29
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`
Status: `source_grounded_step0_review_proposal`

This is a Step 0 junior-PI research memo. It is not thesis prose, not Snapshot 08, not empirical replication, and not a claim of thesis progress.

## Executive Judgment

BGS is a plausible and interesting macro-finance DSGE paper because it asks a sharp question: can QE lower inflation by easing financing conditions, raising investment and capacity, and lowering marginal costs enough to dominate demand stimulus? The answer is not settled by the BGS abstract or by local code. It requires a foundation spine:

```text
GK2013 two-asset LSAP banking mechanism
-> SW2007 medium-scale macro frictions
-> BGS ZLB/OBC nonlinear estimation and balance-sheet observables
```

The Step 0 result is that the agent now has a tractable scholarly basis for a BGS review/proposal. The primary benchmark should be `GK2013_IJCB_QE123`, not BGS itself. SW2007 is the macro chassis, GK2011 is mechanism lineage, and GI2015/Boehl-Strobel/Boehl are method layers.

## What BGS Is Trying To Do

BGS estimates a large-scale macro-finance DSGE model through the ZLB period using Fed balance sheet observables. It combines SW-style empirical DSGE frictions with GK-style financial intermediaries and QE tools. The model has households, banks, firms, fiscal and monetary authorities, real rigidities, nominal price/wage rigidities, long-term government bonds, private capital assets, a ZLB-constrained policy rate, private-asset QE, government-bond QE, and liquidity injections.

The main BGS claim is not just "QE expands demand." It is a supply-demand composition claim: QE eases financing constraints, stimulates investment, expands productive capacity, lowers marginal costs, and can lower inflation while also affecting consumption through real-rate/ZLB channels.

## Foundation Reading Result

`GK2013_IJCB_QE123` gives the central economic benchmark:

- Banks hold private securities and long-term government bonds.
- Bankers face a moral-hazard/incentive constraint.
- When the constraint binds, bank asset demand is limited by net worth.
- Private and government-bond excess returns arise from limits to arbitrage.
- Central bank asset purchases matter only when private arbitrage is limited.
- Private-security purchases are stronger than government-bond purchases when government-bond arbitrage frictions are weaker.

`SW2007_ECBWP722` supplies the empirical DSGE block:

- habit formation;
- investment adjustment;
- utilization;
- sticky prices and wages;
- price and wage markup shocks;
- risk-premium, investment, spending, productivity, and policy shocks;
- measurement equations for macro observables.

`GK2011_JME_UNCONVENTIONAL_POLICY` supplies the mechanism ancestor:

- bank net worth and leverage;
- central bank credit intermediation;
- enhanced policy gains at the ZLB.

`GI2015_OCCBIN`, `BOEHL_STROBEL_2020_ZLB`, and `BOEHL_2021_OBC` supply method context:

- OBC/ZLB regimes must be solved as nonlinear/piecewise objects, not as ordinary linear policy rules;
- Boehl-style closed-form spell-duration methods and EnKF likelihood make BGS-style estimation computationally plausible;
- posterior/MCMC claims remain unchecked here and require a separate authorized replication plan.

## Benchmark Model To Reconstruct First

The first benchmark model should be:

```text
GK2013 two-asset LSAP benchmark with SW/BGS extension map
```

Minimum derivation blocks:

1. Household utility, budget, labor FOC, and SDF.
2. Bank private-security and long-bond returns.
3. Bank balance sheet and net worth.
4. Incentive constraint and excess-return FOCs.
5. Binding leverage/portfolio restriction.
6. Central-bank private-security and government-bond purchases.
7. Direct household asset holdings with transaction costs.
8. Minimal production, capital, price-setting, resource, Taylor/Fisher, and market clearing closure.
9. BGS extension map: SW frictions, ZLB/OBC method, liquidity injections, QE observables, and empirical estimation.

The current Step 0 derivation package records 68 non-padding units. That is enough for the proposal memo and benchmark choice. It is not enough for a full foundation chapter package; the full foundation target remains 100-200 displayed source-grounded equation/derivation units when the work moves to foundation authorship.

## Strengths Of The BGS Research Design

BGS has a real structural mechanism: QE can affect credit spreads and asset returns when bank balance sheets constrain arbitrage. This is grounded in GK2011/GK2013 rather than a purely reduced-form balance-sheet correlation.

The paper uses a relevant empirical period: the ZLB and Fed balance-sheet expansion are part of the data, which is exactly where ordinary pre-ZLB linear DSGE estimation is least convincing.

The model distinguishes private-asset purchases, government-bond purchases, and liquidity injections. That gives the proposal a useful decomposition rather than a one-dimensional QE shock.

The method layer is credible enough to take seriously: Boehl/Boehl-Strobel provide a reason BGS can estimate an OBC model without collapsing under computation. That does not prove the posterior, but it makes the research program sensible.

## Main Risks And Checks

1. Identification risk:
QE shocks, liquidity injections, and endogenous crisis responses may be hard to separate. The proposal should require explicit shock timing, observable mapping, and prior-sensitivity checks before believing the decomposition.

2. Supply-channel risk:
The disinflationary result depends on the investment/capacity/marginal-cost channel dominating demand. A review should trace this through the model equations, not just cite impulse responses.

3. ZLB/OBC method risk:
The closed-form spell method has equilibrium-selection and no-solution assumptions. A proposal should require diagnostics for spell durations, no-solution cases, and sensitivity to OBC method choices.

4. EnKF/posterior risk:
The EnKF and DE-MCMC machinery is sophisticated but not verified here. Posterior claims need a separate reproduction budget, run manifest, and diagnostics.

5. Comparator risk:
BGS needs comparison against Chen-Curdia-Ferrero, Carlstrom-Fuerst-Paustian, Sims-Wu/endogenous QE, and possibly BGG/CW once source quality allows. The current Step 0 closure deferred some exact comparator work.

6. Code alignment risk:
The YAML statically maps to the paper blocks, but static alignment is not executable validation. The estimation script contains forbidden posterior/MCMC paths and exact replication needs packages and large files.

## Proposed Research Program

Phase 1: Foundation completion

Expand the current 68-unit derivation ledger to a full 100-200 source-grounded unit package. Prioritize GK2013 equations first, then SW equations used by BGS, then BGS Appendix C/YAML alignment. Do not pad; each added equation must reconstruct a benchmark mechanism, map a BGS extension, or align to code.

Phase 2: Reader-facing literature review

Write a proper review around mechanism families:

- medium-scale DSGE backbone: SW/CEE;
- bank balance-sheet constraints and unconventional policy: GK2011/GK2013/BGG as available;
- LSAP/QE comparators: Chen-Curdia-Ferrero, Carlstrom-Fuerst-Paustian, Sims-Wu;
- OBC/ZLB solution and estimation: GI2015, Boehl 2021, Boehl-Strobel 2020;
- BGS's distinctive contribution: estimated macro-finance QE at ZLB with balance-sheet observables and disinflationary supply channel.

Phase 3: Static-to-executable bridge

Prepare an executable plan, but do not run it until authorized. The plan should specify environment, package versions, data files, large posterior artifacts, exact no-run blockers cleared, small smoke tests, and veto diagnostics. It should start with static YAML parsing or a minimal non-posterior model load before any likelihood or sampling.

Phase 4: Empirical replication or stress test

Only after authorization, test the smallest safe executable frontier:

- parse/load YAML;
- validate observables and constraints;
- run tiny deterministic/static checks if available;
- no MCMC until a separate evidence contract and budget are accepted.

Phase 5: BGS proposal

Use the foundation to propose a focused extension or critique. Good candidate questions:

- Is the disinflationary QE result robust to endogenous QE rules rather than exogenous AR(2) balance-sheet shocks?
- How sensitive is the supply-channel dominance to household direct holdings and portfolio adjustment costs?
- Does separating private-asset purchases, Treasury purchases, and liquidity injections materially change the historical decomposition?
- How much of the result is driven by OBC/ZLB spell assumptions and EnKF approximation choices?

## Junior-PI Recommendation

Proceed with BGS as a benchmark lane, but only on the foundation-first path. The next executable scholarly action is not thesis prose and not posterior computation. It is:

```text
expand derivation_unit_ledger.md toward 100-200 source-grounded units
-> build a reader-facing DSGE/QE literature review from the accepted notes
-> create an executable replication plan with no-run blockers and diagnostics
```

The BGS idea is worth pursuing, but it has to be made legible from the canonical model upward. The patched controller has now forced that starting point.
