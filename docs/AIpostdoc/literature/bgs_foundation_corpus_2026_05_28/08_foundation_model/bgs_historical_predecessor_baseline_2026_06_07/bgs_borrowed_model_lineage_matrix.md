# BGS Borrowed-Model Lineage Matrix

Date: 2026-06-07

Scope:

```text
major BGS equation-family lineage before candidate search
```

This matrix consolidates existing accepted source rows and local static code alignment. It is a
frontier-setting artifact, not a complete derivation.

## Lineage Matrix

| lineage_id | BGS equation family or model layer | closest predecessor/source | executable/code witness | current status | implication for reconstruction |
| --- | --- | --- | --- | --- | --- |
| `LIN-BGS-001` | model-composition claim: SW + GK + BGS empirical/ZLB layer | BGS primary paper; `SRC-BGS-002` SW2007; `SRC-BGS-001` GK2013 | BGS YAML static witness | `source_claim_inspected` | reconstruct SW and GK predecessors separately before BGS deltas |
| `LIN-BGS-002` | medium-scale macro backbone: habit, investment adjustment, utilization, resource, price/wage Phillips curves, shocks, observables | SW2007, with CEE lineage | Pfeifer `Smets_Wouters_2007_45.mod` stored locally and study-copied; BGS YAML has analogous static target rows | `source_and_code_witness_ready_not_run` | use SW2007 `.mod` study copy as macro backbone; do not run or treat as singleton BGS model |
| `LIN-BGS-003` | household Euler/SDF, habit, labor supply, H2M/Ricardian split in BGS | SW2007/Gali/Romer/Ljungqvist textbook support; BGS Appendix C | BGS YAML lines for `c_r`, `c_h2m`, `wh`, labor/consumption aggregation | `requires_source_led_derivation` | derive SW household block and BGS split delta, not from YAML alone |
| `LIN-BGS-004` | investment, Tobin's Q, capital accumulation, utilization, return on capital | SW2007/CEE; textbook bridge sources | BGS YAML investment/q/capital/utilization rows | `source_ready` | SW study-copy and code alignment before BGS candidate equations |
| `LIN-BGS-005` | Calvo/Kimball price and wage nominal rigidity | SW2007/CEE/Gali | BGS YAML price/wage Phillips rows | `source_ready` | use SW/Gali derivation notes; do not invent coefficients from BGS YAML |
| `LIN-BGS-006` | bank balance sheet, incentive constraint, leverage, shadow values, net worth | GK2011/GK2013 | BGS YAML bank rows and static alignment `ALIGN-002` through `ALIGN-010` | `primary_mechanism_source_ready` | derive GK bank/QE block source-led, then map to BGS C.69-C.77 |
| `LIN-BGS-007` | private-security and long-term government-bond LSAP/QE mechanism | GK2013 | BGS YAML market clearing/QE rows | `primary_mechanism_source_ready` | GK2013 controls economic mechanism; BGS changes are deltas |
| `LIN-BGS-008` | household direct holdings and portfolio adjustment costs | GK2013 and textbook optimization support | BGS YAML `kh`, `bh`, `pac` rows | `source_ready_with_bridge_needed` | derive FOCs and adjustment-cost terms before candidate search |
| `LIN-BGS-009` | long bond/consol pricing and return relation | GK2013 plus asset-pricing/textbook support | BGS YAML fiscal/long-bond return rows | `source_ready_with_bridge_needed` | source-led bond/yield derivation before BGS extension closure |
| `LIN-BGS-010` | central bank liquidity injection `cbl` and QE observables | BGS-specific extension | BGS YAML `cbl`, QE scaling, observables | `target_delta` | cannot be baseline; becomes controlled BGS delta after SW/GK baseline |
| `LIN-BGS-011` | ZLB/OBC constrained policy rate | GI2015 OccBin; Boehl-Strobel; Boehl 2021 | local Dynare OccBin example and BGS YAML `constrained: [r]` | `method_layer_only` | keep separate from economic baseline; no pydsge runtime yet |
| `LIN-BGS-012` | EnKF, posterior/MCMC, shock extraction, empirical replication | Boehl-Strobel/BGS replication docs | BGS estimation script static no-run blocker | `deferred_runtime_inference_layer` | outside current reconstruction; no likelihood/posterior claims |
| `LIN-BGS-013` | BGS C.77 / YAML line-68 new-bankers mismatch | BGS Appendix C and BGS YAML | static diagnostic result already recorded | `controlled_delta_test_later` | carry into BGS delta contract; no YAML bug claim yet |
| `LIN-BGS-014` | old diagnostic branch candidates | Stopguard300 portfolio | branch-local `.mod` files | `diagnostic_history_only` | use as warning and later hypothesis comparison, not starting baseline |

## Immediate Reconstruction Rule

```text
Do not construct a BGS candidate from the BGS YAML or old diagnostic branches. First derive and
align the SW2007 macro backbone and GK2011/GK2013 bank/QE mechanism, then introduce BGS-specific
liquidity, OBC, observable, shock, and paper/code mismatch deltas.
```

## Matrix Verdict

```text
PREDECESSOR_LINEAGE_MATRIX_MAJOR_BLOCKS_STARTED
SW_GK_BGS_METHOD_LAYER_SEPARATION_INSTALLED
SW2007_MOD_STUDY_COPY_COMPLETED_FOR_MACRO_BACKBONE
CANDIDATE_SEARCH_BLOCKED_UNTIL_PREDECESSOR_DERIVATIONS_AND_BASELINE_ALIGNMENT
```
