# MS00D Foundation Candidate Comparison

Date: 2026-05-29
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`
Gate: `foundation_candidate_comparison_gate`
Verdict: `PASS_PENDING_D_MS00F_REVIEW`

This comparison uses accepted MS00C technical reading notes. It is not thesis prose and not final literature review prose. Its job is to decide which source controls the first derivation-based benchmark model.

## Objective-Output Contract

Progress for MS00D means a source-grounded comparison that selects one canonical primary foundation candidate and prevents composite-model evasion. The intended reader is a junior PI deciding what benchmark model to reconstruct before writing a BGS review/proposal. Fake progress modes are: choosing BGS itself because it is local, choosing SW because it is famous but lacks QE/banks, treating method papers as economic foundations, or naming a source family rather than a model.

## Candidates

| candidate_id | source_id | role | technical fit to BGS | limits | verdict |
| --- | --- | --- | --- | --- | --- |
| `CAND-BGS` | `BGS_PRIMARY_PAPER` | target paper / composite model | Highest direct match to the empirical application, Appendix C, YAML, QE observables, and BGS claim. | Too composite and project-specific; using it as the first foundation would skip the canonical model reconstruction step. | `not_primary_target_extension` |
| `CAND-SW2007` | `SW2007_ECBWP722` | macro backbone | Supplies medium-scale DSGE frictions: habit, investment adjustment, utilization, price/wage Phillips curves, seven shocks, observables. BGS explicitly says its nonfinancial block is SW-like. | No banks, QE, long-term bond purchases, private-asset purchases, liquidity injections, or ZLB solution/inference. | `extension_backbone_not_primary` |
| `CAND-GK2011` | `GK2011_JME_UNCONVENTIONAL_POLICY` | mechanism ancestor | Cleanest source for bank moral hazard, leverage, net worth, credit policy, and central bank intermediation during crisis/ZLB. | Primarily private credit intermediation, not the two-asset LSAP/private-security/government-bond QE structure that BGS needs. | `lineage_not_primary` |
| `CAND-GK2013` | `GK2013_IJCB_QE123` | primary economic foundation candidate | Contains New Keynesian macro-finance model with banks, private securities, long-term government bonds, agency constraints, central bank purchases of private and government securities, limits-to-arbitrage logic, and ZLB-relevant QE policy comparisons. This is the closest canonical spine for BGS's distinctive economic mechanism. | Less empirically rich than BGS; abstracts from some SW medium-scale frictions and does not supply BGS nonlinear Bayesian/OBC estimation. | `primary_benchmark_recommended` |
| `CAND-GI2015` | `GI2015_OCCBIN` | OBC method comparator | Explains piecewise-linear OBC solution and Dynare/OccBin regime logic. | No BGS economic mechanism; method source only. | `method_layer_only` |
| `CAND-BS2020` | `BOEHL_STROBEL_2020_ZLB` | BGS method lineage | Supplies closed-form ZLB spell method, EnKF likelihood, smoothing/path adjustment, and DE-MCMC description. | Method/inference layer only; not a QE/banking economic benchmark. | `method_layer_only` |
| `CAND-BOEHL2021` | `BOEHL_2021_OBC` | BGS computation lineage | Supplies fast closed-form OBC computation and pydsge relation. | Method/computation layer only; not a DSGE/QE economic foundation. | `method_layer_only` |

## Source-Grounded Decision Logic

1. BGS states that its model combines SW2007 and GK2013; the accepted BGS reading note points to extract lines 208-233 and Appendix C lines 2235-2240.
2. The distinctive BGS economics are not generic medium-scale DSGE frictions. They are bank constraints, risk premia, long-term government bonds, private asset purchases, central-bank liquidity/QE, and ZLB interaction.
3. SW2007 is necessary for the macro block but cannot explain QE through bank balance sheets.
4. GK2011 gives the bank-leverage/credit-policy ancestor but is less close to BGS than GK2013 because BGS uses separate private-asset and government-bond QE channels.
5. GK2013 explicitly models LSAPs across private securities and long-term government bonds under limits to bank arbitrage. It is the closest teachable economic model to reconstruct first.
6. GI2015/Boehl-Strobel/Boehl are methods papers. They must support the no-run/executable alignment and proposal's method section, not the primary economic benchmark.

## Candidate Ranking

| rank | source_id | justification |
| ---: | --- | --- |
| 1 | `GK2013_IJCB_QE123` | Closest canonical economic benchmark: banks, LSAP/QE, private securities, long-term bonds, limits to arbitrage, ZLB relevance. |
| 2 | `SW2007_ECBWP722` | Essential macro backbone to embed the GK mechanism in an empirically credible medium-scale DSGE. |
| 3 | `GK2011_JME_UNCONVENTIONAL_POLICY` | Mechanism lineage for bank net worth, moral hazard, credit policy, and ZLB-enhanced policy benefits. |
| 4 | `BGS_PRIMARY_PAPER` | Target extension and empirical application, not first foundation. |
| 5 | `BOEHL_STROBEL_2020_ZLB` | Estimation/OBC method layer. |
| 6 | `BOEHL_2021_OBC` | Computation/OBC method layer. |
| 7 | `GI2015_OCCBIN` | OBC comparator/method layer. |

## Anti-Evasion Checks

| evasion mode | gate result |
| --- | --- |
| Choose BGS as primary because it is the target | blocked; BGS is target/extension. |
| Choose SW as primary because it is canonical DSGE | blocked; SW lacks banks and QE. |
| Choose a composite "SW+GK+BGS" as primary | blocked; exactly one primary foundation is required. |
| Choose method papers as foundation | blocked; method-layer only. |
| Skip derivation because GK2013 is selected | blocked; MS00E must derive the benchmark. |
| Claim literature review from this comparison | blocked; this is candidate comparison only. |

## Next Frontier

Proceed to `MS00D2 primary_benchmark_model_choice_gate` selecting `GK2013_IJCB_QE123` as the primary economic benchmark, with SW2007, GK2011, BGS, and Boehl/OBC papers mapped as extensions or method layers.
