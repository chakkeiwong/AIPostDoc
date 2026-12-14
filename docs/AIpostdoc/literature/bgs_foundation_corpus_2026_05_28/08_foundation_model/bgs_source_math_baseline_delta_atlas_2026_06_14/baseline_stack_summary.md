# Baseline Stack Summary

Date: 2026-06-14

## Stack

The pre-debug baseline stack is:

```text
GK2013 two-asset LSAP constrained-bank mechanism
-> SW/Pfeifer medium-scale macro backbone
-> ZLB/OBC method layer
-> BGS target deltas and source ambiguities
```

## Layer 1: GK2013

GK2013 remains the primary economic foundation because it supplies the constrained-bank QE
mechanism: banker net worth, incentive constraint, bank-adjusted SDF, spreads, leverage, central
bank asset purchases, household direct holdings, and minimal DSGE closure.

Existing accepted substrate:

- `canonical_study_copy/canonical_equation_sequence.md`;
- `canonical_study_copy/annotated_source_equations.md`;
- `source_equation_inventory.md`;
- `source_grounded_notation_contract.md`;
- `derivation_obligation_ledger.md`;
- `model_reconstruction.md`.

Status:

```text
GK2013_BASELINE_LAYER_ALREADY_SUBSTANTIALLY_AVAILABLE
```

## Layer 2: SW/Pfeifer

SW/Pfeifer supplies the medium-scale macro backbone BGS borrows: habit, investment adjustment,
utilization, price and wage rigidities, Taylor-rule/output-gap machinery, shocks, observables, and
an executable Dynare-style macro structure.

Existing substrate:

- `sw2007_mod_study_copy/sw2007_mod_equation_sequence.md`;
- `bgs_source_led_baseline_construction_2026_06_11/sw2007_pfeifer_equation_order_refresh.md`;
- `sw2007_ecbwp722_pi_reading_note.md`;
- `Smets_Wouters_2007_45.mod`.

Main warning:

```text
EQ8_BRANCH_REMAINS_DORMANT_BUT_LIVE
```

The SW/Pfeifer code witness is a real executable comparator for the macro backbone, not BGS
runtime readiness.

## Layer 3: ZLB/OBC

The ZLB/OBC layer is a method layer, not an economic baseline. It explains why BGS cannot be treated
as an ordinary linearized SW+GK model when the policy-rate constraint binds.

Existing substrate:

- `gi2015_occbin_pi_reading_note.md`;
- `boehl_strobel_2020_zlb_pi_reading_note.md`;
- `boehl_2021_obc_pi_reading_note.md`;
- `dynare_occbin_example.mod`;
- BGS YAML constrained-rate witness.

Status:

```text
ZLB_OBC_METHOD_LAYER_STATIC_ONLY_NO_RUN
```

## Layer 4: BGS Delta

BGS is the target model. It combines SW and GK, adds liquidity injections, QE observables,
ZLB/OBC estimation machinery, shock/observable extensions, and source/code ambiguities.

Current live ambiguity families:

- line 64;
- line 68;
- EQ8 capital law;
- CBL convention;
- OBC/ZLB semantics;
- QE observables and YAML authority.

Status:

```text
BGS_DELTA_LAYER_REQUIRES_ATLAS_BEFORE_DEBUG
```
