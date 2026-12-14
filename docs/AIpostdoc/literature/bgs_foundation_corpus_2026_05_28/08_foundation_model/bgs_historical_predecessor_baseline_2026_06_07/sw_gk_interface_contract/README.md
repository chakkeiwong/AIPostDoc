# SW-GK Interface Contract Package

Date: 2026-06-07

Block ID:

```text
MS00C3D_SW_GK_INTERFACE_CONTRACT
```

Parent package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/
```

## Purpose

Convert the accepted predecessor stack into interface rules before any BGS candidate world is
opened:

```text
SW2007/Pfeifer .mod macro backbone
+ GK2013/GK2011 bank/QE graft
+ BGS Appendix C/YAML target deltas
```

The interface problem is not whether BGS is correct. The interface problem is whether symbols such
as `q`, `k`, `rk`, `r`, `rd`, `b`, `yf`, and observables are carrying SW macro meanings, GK asset
pricing meanings, BGS linearized meanings, or target-code witness meanings.

## Skeptical Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | preserves SW2007 as macro executable witness and GK2013 as bank/QE mechanism, with BGS only as target extension witness |
| proxy metrics | contract count and file count do not certify a BGS model |
| missing stop condition | stops before candidate generation, pydsge/Dynare runtime, PDF generation, or empirical claims |
| unfair comparison | source-faithful and code-faithful breaks are recorded as candidate splits rather than silently resolved |
| hidden assumptions | single-price `q`, capital-stock allocation, and rate timing are provisional conventions with diagnostics |
| stale context | uses the accepted SW study-copy package, GK graft package, BGS extension derivation slices, and local YAML witness |
| artifact answerability | each contract row has source anchors, target anchors, convention or split, smallest diagnostic, and non-claim |

Audit verdict:

```text
PLAN_PASSES_FOR_INTERFACE_CONTRACT_SUBSTRATE_ONLY
NO_CANDIDATE_MODEL_OR_RUNTIME_AUTHORIZED
```

## Evidence Contract

| field | value |
| --- | --- |
| question | What symbol, timing, stock-flow, policy, observable, and known-break conventions must be fixed before controlled BGS candidate worlds can be opened? |
| baseline/comparator | accepted SW2007 `.mod` study copy plus GK bank/QE graft package and BGS Appendix C/YAML target witnesses |
| primary criterion | produce interface contracts that cover q/asset prices, rates/timing/risk premium, capital stock/holdings/services, resource/output-gap/observables, and known candidate breaks |
| veto diagnostics | token matching substitutes for source meaning; line 68 mismatch ignored; SW eq. (8) warning ignored; BGS YAML treated as model truth; runtime or candidate model starts |
| explanatory diagnostics | SW `.mod` line anchors, BGS YAML line anchors, BGS extension slice pointers, GK source-row IDs |
| non-claims | no singleton BGS model, no executable BGS `.mod`, no Dynare/pydsge validation, no posterior/empirical replication, no thesis/PDF progress |
| preserving artifacts | files in this directory and the parent package status files |

## Artifacts

| artifact | role |
| --- | --- |
| `q_and_capital_asset_price_contract.md` | binds SW `pk`, BGS/GK `q`, long-bond `qb`, and risky capital-claim returns |
| `rate_taxonomy_and_timing_contract.md` | separates policy, real safe, deposit, risky asset, bond, and risk-premium objects |
| `capital_stock_holdings_services_contract.md` | separates total capital stock, capital services, bank/household holdings, and CB purchases |
| `resource_output_gap_observable_contract.md` | separates SW resource and output-gap spine from BGS QE/spread observable extensions |
| `candidate_breaks_eq8_and_line68_contract.md` | records active candidate splits and timing breaks: SW eq. (8), BGS C.75/YAML line 64, and BGS C.77/YAML line 68 |
| `interface_contract_verdict.md` | narrow pass/block verdict and next frontier |

## ID Authority Rule

When a contract row cites both canonical source rows and explanatory-delta rows, the canonical row is
the primary authority and the delta row is a support note:

```text
canonical authority: SEQ-GK2013-*, SEQ-GK2011-*, SEQ-BGS-*, SWMOD-SEQ-*
supporting derivation/detail: SEQ-GK2013-D*, BGS extension derivation slices, YAML static witnesses
```

Future candidate-world rows must name at least one canonical authority ID before citing a delta ID.

## Package Verdict

```text
SW_GK_INTERFACE_CONTRACT_PACKAGE_CREATED
TOKEN_MATCHING_FORBIDDEN
Q_CAPITAL_RATE_RESOURCE_OBSERVABLE_INTERFACES_RECORDED
EQ8_LINE64_AND_LINE68_CANDIDATE_BREAKS_RECORDED
CANDIDATE_WORLD_GENERATION_STILL_BLOCKED_PENDING_REVIEW
PYDSGE_RUNTIME_REMAINS_DEFERRED
```
