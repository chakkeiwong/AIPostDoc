# BGS Selected Primary Foundation

Date: 2026-05-30
Micro-step: `MS03 selected primary foundation`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This file selects exactly one primary source/model for the foundation substrate block. It does not
certify the source-equation inventory, notation contract, derivation obligation ledger, full
100-200 unit foundation package, reader-facing exposition, thesis progress, Snapshot authorization,
empirical execution, benchmark completion, or AI-PostDoc product capability.

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS foundation substrate |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Date | 2026-05-30 |
| Review artifact | `09_reviews/ms03_selected_primary_foundation_gate.md` |
| Review target | `bgs_step0_ms03_selected_primary_foundation_review` |
| Prior local prerequisites | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| Foundation substrate block status | `MS03_local_prerequisite_only` |

## Primary Foundation Decision

| field | value |
| --- | --- |
| primary_foundation_id | `PF-BGS-001` |
| primary_source_id | `SRC-BGS-001` |
| source_manifest_id | `GK2013_IJCB_QE123` |
| primary_code_source_id_or_certificate | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY`; `NO_RUN_BGS_MS02_2026_05_30` |
| exact source/model selected | Gertler and Karadi (2013), "QE 1 vs. 2 vs. 3...", model with banks, private securities, long-term government bonds, central-bank asset purchases, and limits to arbitrage. |
| scope controlled by primary foundation | Economic benchmark derivation for bank balance-sheet constraints, two-asset LSAP/QE mechanism, private-security and government-bond excess returns, central bank intermediation, and limits to arbitrage. |
| reason this is the closest teachable spine | It is the closest accepted technical source to BGS's distinctive mechanism. BGS says it combines SW and GK; GK2013 contains the two-asset LSAP bank-arbitrage structure that BGS extends and estimates. |
| reason project-specific variations are not the baseline | BGS adds SW medium-scale empirical frictions, ZLB/OBC Bayesian estimation, liquidity injections, Fed balance-sheet observables, project-specific shocks/data, and YAML implementation. Starting from BGS would skip canonical reconstruction. |

## Extension Foundations

| extension_foundation_id | source_id | source_manifest_id | role | why not primary | mapping_to_primary_scope |
| --- | --- | --- | --- | --- | --- |
| `EXT-SW-001` | `SRC-BGS-002` | `SW2007_ECBWP722` | Medium-scale DSGE macro backbone | No banks, QE, long-term-bond purchases, private-asset purchases, liquidity injections, or OBC/ZLB solution. | Supplies macro/nonfinancial block BGS bolts to GK-style finance. |
| `EXT-GK2011-001` | `SRC-BGS-003` | `GK2011_JME_UNCONVENTIONAL_POLICY` | Bank moral-hazard and credit-policy lineage | Less close to BGS two-asset LSAP mechanism than GK2013. | Derivation ancestor for bank net worth, leverage, incentive constraint, and central bank credit intermediation. |
| `EXT-BGS-001` | `SRC-BGS-004` | `BGS_PRIMARY_PAPER` | Target model and project extension | Composite target, not canonical foundation. | Maps GK2013/SW blocks into BGS Appendix C, YAML, ZLB/QE observables, and empirical question. |
| `EXT-GI2015-001` | `SRC-BGS-005` | `GI2015_OCCBIN` | OBC method comparator | Method paper, not economic benchmark. | Explains generic OBC regime logic and Dynare/OccBin comparison. |
| `EXT-BS2020-001` | `SRC-BGS-006` | `BOEHL_STROBEL_2020_ZLB` | Nonlinear Bayesian ZLB estimation method | Method/inference paper, not economic benchmark. | Supports no-run alignment to closed-form ZLB spell, EnKF, and posterior-sampling method. |
| `EXT-BOEHL2021-001` | `SRC-BGS-007` | `BOEHL_2021_OBC` | Efficient OBC computation method | Method/computation paper, not economic benchmark. | Supports static pydsge/OBC alignment and future executable plan. |

## Benchmark Model Name

```text
GK2013 two-asset LSAP benchmark with SW/BGS extension map
```

## Baseline Boundary

Included in the baseline derivation scope:

- representative household with workers/bankers and habit;
- bank balance sheet, net worth, objective, incentive constraint, leverage/portfolio restriction;
- returns on private securities/capital and long-term government bonds;
- central bank purchases of private securities and government bonds;
- household direct holdings with transaction costs as needed for incomplete arbitrage;
- minimal production, capital-goods, retail, government, Taylor/Fisher, resource, and market
  clearing equations from GK2013.

Excluded until extension mapping or later substrate rows:

- full SW wage/price/indexation/Kimball empirical block beyond required mapping;
- BGS liquidity injection channel and eleven-shock empirical system;
- BGS EnKF/DE-MCMC posterior estimation;
- direct executable GK2013 code, which is absent locally;
- pydsge, Dynare, posterior, MCMC/HMC, likelihood, or long jobs.

## Hard Vetoes

| veto | status |
| --- | --- |
| More than one `primary_foundation_id` | avoided; exactly one primary is selected. |
| Primary source is a family label rather than one inspected source/model | avoided; `SRC-BGS-001` / `GK2013_IJCB_QE123` is one inspected source/model. |
| BGS target treated as baseline | avoided; BGS is `EXT-BGS-001` project variation. |
| SW treated as sufficient primary | avoided; SW is `EXT-SW-001` macro backbone. |
| method papers treated as economic foundations | avoided; GI/Boehl papers are method layers only. |
| direct executable readiness claimed from BGS code | avoided; no-run certificate and direct-GK2013-code absence are explicit. |

## MS03 Verdict

```text
MS03_SELECTED_PRIMARY_FOUNDATION_LOCAL_PREREQUISITE_READY_FOR_REVIEW
```

This local verdict does not authorize `MS04` until Claude review accepts this micro-step. Even if
review accepts, the certification scope remains:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```
