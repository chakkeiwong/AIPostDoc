# GK2013 To BGS Bank/QE Delta Map

Date: 2026-06-07

Purpose:

```text
separate inherited GK2013 bank/QE mechanism from BGS-specific extension deltas
```

## Delta Matrix

| delta_id | mechanism | GK2013 baseline | BGS target change | static witness | status before candidate search |
| --- | --- | --- | --- | --- | --- |
| `GK-BGS-DELTA-001` | asset universe | private securities and long government bonds | capital claims `Kb`, government bonds `Bb`, plus SW macro capital and output gap environment | YAML lines 56, 66, 68, 72-77 | `interface_contract_needed_for_asset_names` |
| `GK-BGS-DELTA-002` | bank balance sheet | assets equal net worth plus deposits | adds emergency liquidity `L^q_t` / `cbl` as funding/liquidity term | YAML line 56 liquidity term; line 66 liquidity term; line 133 process | `bgs_liquidity_delta_source_derived_static_only` |
| `GK-BGS-DELTA-003` | incentive constraint | continuation value exceeds divertible private securities and bonds | subtracts liquidity-relaxation term from diversion side | BGS C.27; YAML line 56 | `source_algebra_partial_pass` |
| `GK-BGS-DELTA-004` | banker SDF / shadow values | augmented discount factor and excess-return shadow values | adds liquidity shadow value `nu_L` / `NU_CBL` and liquidity persistence term | BGS C.34-C.38; YAML lines 58-64, 204 | `static_derivation_partial_pass` |
| `GK-BGS-DELTA-005` | net worth | old/new bankers and retained earnings | includes liquidity return term and growth-normalized scaling | YAML lines 66, 193-195 | `static_scaling_partial_pass` |
| `GK-BGS-DELTA-006` | new banker net worth | entrants receive share of banking-sector asset holdings | BGS source C.77 uses bank holdings; YAML line 68 uses total `k,b` tokens | YAML line 68 | `candidate_source_code_mismatch_recorded_no_edit` |
| `GK-BGS-DELTA-007` | QE policy quantities | LSAP fractions and central-bank holdings | exogenous QE shocks and GDP-scaled QE observables | YAML lines 131-136, 140-141, 154-156 | `observable_policy_delta_static_only` |
| `GK-BGS-DELTA-008` | direct household holdings | convex transaction-cost household holdings | BGS rows for `kh`, `bh`, and portfolio adjustment cost | YAML lines 33-35, 75-77 | `needs_source_foC_and_interface_mapping` |
| `GK-BGS-DELTA-009` | macro environment | compact GK2013 NK model | SW2007 medium-scale habit/investment/utilization/price-wage block | accepted SW study-copy package | `requires_SW_GK_interface_contract` |
| `GK-BGS-DELTA-010` | OBC/ZLB/inference | GK2013 crisis simulations and ZLB motivation | BGS pydsge/OBC nonlinear Bayesian estimation layer | YAML constraint lines 143-144; script no-run witness | `runtime_deferred` |

## Delta Admission Rule

A future BGS candidate world may only alter a bank/QE row if it records:

| required field | example |
| --- | --- |
| inherited source row | `SEQ-GK2013-010`, `SEQ-BGS-003`, or `BGS C.27` |
| delta ID | e.g. `GK-BGS-DELTA-002` |
| target witness | e.g. `bgs_rnk_exo.yaml` line 56 |
| break type | source extension, paper/code mismatch, timing/scaling ambiguity, or runtime parser issue |
| smallest diagnostic | source derivation, static alignment, or later isolated runtime test |
| non-claim | no corrected BGS model; no empirical validation |

## Delta Verdict

```text
GK_TO_BGS_BANK_QE_DELTAS_SEPARATED
LIQUIDITY_AND_LINE68_ARE_CONTROLLED_DELTAS
SW_MEDIUM_SCALE_MACRO_GRAFT_REQUIRES_INTERFACE_CONTRACT
RUNTIME_LAYER_REMAINS_BLOCKED
```

