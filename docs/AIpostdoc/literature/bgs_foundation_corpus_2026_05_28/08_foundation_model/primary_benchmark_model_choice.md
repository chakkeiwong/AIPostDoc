# MS00D2 Primary Benchmark Model Choice

Date: 2026-05-29
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`
Gate: `primary_benchmark_model_choice_gate`
Verdict: `PASS_PENDING_D_MS00F_REVIEW`

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS Step 0 foundation experiment |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/` |
| Date | 2026-05-29 |
| Review artifact | `09_reviews/ms00d_ms00f_review_state.md` |
| Review target | `ai_postdoc_bgs_step0_ms00d_ms00f_review` |

## Primary Foundation Decision

| field | value |
| --- | --- |
| primary_foundation_id | `PF-BGS-001` |
| primary_source_id | `GK2013_IJCB_QE123` |
| primary_code_source_id_or_certificate | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` |
| exact source/model selected | Gertler and Karadi (2013), "QE 1 vs. 2 vs. 3...", model with banks, private securities, long-term government bonds, central-bank asset purchases, and limits to arbitrage. |
| scope controlled by primary foundation | Economic benchmark derivation for bank balance-sheet constraints, two-asset LSAP/QE mechanism, relative effects of private-security and government-bond purchases, and central bank intermediation under limits to arbitrage. |
| reason this is the closest teachable spine | It is the closest inspected canonical source to BGS's distinctive mechanism: BGS says it combines SW and GK; GK2013 contains the QE/LSAP bank-arbitrage structure that BGS extends and estimates. |
| reason project-specific variations are not the baseline | BGS adds SW medium-scale empirical frictions, ZLB/OBC Bayesian estimation, liquidity injections, Fed balance-sheet observables, and project-specific data. Starting from BGS would skip canonical reconstruction. |

## Extension Foundations

| extension_foundation_id | source_id | role | why not primary | mapping_to_primary_scope |
| --- | --- | --- | --- | --- |
| `EXT-SW-001` | `SW2007_ECBWP722` | Medium-scale DSGE macro backbone | No banks/QE/LSAP mechanism. | Supplies the macro/nonfinancial block BGS bolts to GK-style finance. |
| `EXT-GK2011-001` | `GK2011_JME_UNCONVENTIONAL_POLICY` | Bank moral-hazard and credit-policy lineage | Less close to BGS two-asset LSAP mechanism. | Derivation ancestor for bank net worth, leverage, and central bank credit intermediation. |
| `EXT-BGS-001` | `BGS_PRIMARY_PAPER` | Target model and project extension | Composite target, not canonical foundation. | Maps GK2013/SW blocks into BGS Appendix C/YAML and empirical QE question. |
| `EXT-GI2015-001` | `GI2015_OCCBIN` | OBC method comparator | Method paper, not economic benchmark. | Explains generic OBC regime logic and OccBin comparison. |
| `EXT-BS2020-001` | `BOEHL_STROBEL_2020_ZLB` | Nonlinear Bayesian ZLB estimation method | Method/inference paper, not economic benchmark. | Supports no-run alignment to closed-form ZLB spell, EnKF, and posterior-sampling method. |
| `EXT-BOEHL2021-001` | `BOEHL_2021_OBC` | Efficient OBC computation method | Method/computation paper, not economic benchmark. | Supports static pydsge/OBC alignment and future executable plan. |

## Benchmark Model Name

```text
GK2013 two-asset LSAP benchmark with SW/BGS extension map
```

## Baseline Boundary

Included in baseline derivation:

- representative household with workers/bankers and habit;
- bank balance sheet, net worth, incentive constraint, leverage/portfolio restriction;
- returns on private securities/capital and long-term government bonds;
- central bank purchases of private securities and government bonds;
- household direct holdings with transaction costs as needed for incomplete arbitrage;
- simple production, capital-goods, retail, government, Taylor/Fisher, resource, and market clearing equations.

Excluded until extension map:

- full SW wage/price/indexation/Kimball empirical block beyond minimal mapping;
- BGS liquidity injection channel;
- BGS eleven-shock empirical system;
- BGS EnKF/DE-MCMC posterior estimation;
- pydsge execution, MCMC/HMC/posterior, or long likelihood jobs.

## Choice Verdict

```text
primary_benchmark_model_choice_passed_GK2013
```

This choice does not certify the derivation, executable alignment, literature review prose, proposal memo, thesis progress, or Snapshot 08.
