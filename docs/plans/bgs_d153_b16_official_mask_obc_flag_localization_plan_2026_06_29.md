# BGS D153 B16 Official Mask OBC Flag Localization Plan

Date: 2026-06-29

## Objective

Continue from D152 by localizing the OBC solver flags that appear when the
official cumulative counterfactual masks are simulated on the D151
source-faithful B16 extracted shock paths.

D152 established a narrow but important fact: the author-style package
`simulate` call returns finite arrays for the tested official cumulative masks.
It also returns OBC flags for 16 of 20 rank-mask rows. D153 asks what those
flags mean mechanically: which date, which flag code, which returned `(l,k)`,
which constraint-family margins, and whether a bounded longer-horizon diagnostic
changes the classification.

## Evidence Contract

Question: Are the D152 official cumulative mask flags localized enough to decide
whether they are a horizon/search artifact, a persistent OBC no-solution
problem, or merely a package-author approximation behavior that still needs
explicit defense before any counterfactual claim?

Baseline and comparators:

- D151 accepted default TEnKF/NPAS extracted paths for ranks 0-3;
- D152 official cumulative mask sequence:
  baseline, no `e_r` from `2007Q4`, no `e_cbl`,
  no `e_cbl+e_qe_b`, and no `e_cbl+e_qe_b+e_qe_k`;
- source-default pydsge estimation/transition horizon from `prep_estim`:
  `l_max=3`, `k_max=16`;
- bounded diagnostic longer horizons, explicitly not promoted as model fixes:
  `l_max=3,k_max=24` and `l_max=4,k_max=32`.

Primary diagnostic criterion:

- for every D152 flagged official mask row, D153 records first flag date,
  per-period flag code, returned `(l,k)`, exact-solution candidate count,
  returned-regime constraint-family margins, and finite status under the
  source-default horizon.

Scientific veto diagnostics:

- flag code `2`, because pydsge documents this as no solution with `k_max`
  reached;
- persistent flag code `1` under bounded longer-horizon diagnostics, unless a
  source-backed reason later defends pydsge's approximation behavior for the
  specific counterfactual path;
- any nonfinite state path;
- treating package finite arrays as final counterfactual replication when flags
  remain.

Explanatory diagnostics:

- exact `(l,k)` candidate count under the search conditions used by
  `find_lk`;
- closest-regime violation score over candidate `(l,k)` pairs;
- state and shock context at the first flag;
- whether the first flag aligns with `2007Q4` mask onset or with another
  later state-space event.

Nonclaims:

- no final counterfactual replication;
- no economic effect-size interpretation;
- no posterior validity claim;
- no committee readiness;
- no paper-error claim;
- no permanent change to pydsge, YAML, data, or model files.

Result artifact:

- package-local D153 runner and outputs under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d153_b16_official_mask_obc_flag_localization_2026_06_29/`.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| ranks 0-3 | D151 accepted ranked paths and D152 tested set | keeps continuity with the accepted source-faithful extraction evidence | a larger posterior sample may reveal additional behavior | exact rank and path manifest | baseline diagnostic |
| official cumulative masks | author counterfactual script captured in `projectlib_counterfactuals_raw.py` | matches the paper-code counterfactual sequence rather than single-shock probes | mask construction error would create artificial flags | D152 mask table plus D153 date/shock manifest | reviewed baseline |
| `l_max=3,k_max=16` | pydsge `prep_estim` defaults and author estimation script | source-default transition horizon | too short for severe counterfactual paths | compare to bounded longer horizons | source-default baseline |
| `l_max=3,k_max=24`, `l_max=4,k_max=32` | pydsge documented horizon semantics | tests whether flags are horizon/search artifacts | could be mistaken for an authorized model change | label as diagnostic only and preserve source-default result | hypothesis diagnostic |
| exact candidate count via `find_lk` conditions | pydsge `engine.py` search logic | explains flag mechanism without editing package code | local reimplementation could differ from package logic | compare flag code and returned `(l,k)` from `t_func` | explanatory diagnostic |

## Skeptical Plan Audit

Wrong-baseline risk: The plan starts from D151/D152 accepted source-faithful
paths and official cumulative masks, not earlier Kalman or strict stop-only
diagnostics.

Proxy-metric risk: Finite arrays are not treated as success. OBC flags veto
scientific counterfactual claims unless separately defended.

Hidden-assumption risk: The author script ignores the returned flag object.
D153 makes that behavior explicit but does not infer it is scientifically valid.

Environment mismatch risk: Local pydsge and numba behavior may differ from the
author environment. The run manifest records executable, commit, and package
paths; results are local evidence.

Artifact-answer mismatch risk: A table that only repeats flag sums would not
answer the question. D153 must record flag code, date, `(l,k)`, and constraint
family margins.

Audit verdict:

```text
D153_PLAN_AUDIT_PASS_FOR_SOURCE_DEFAULT_OBC_FLAG_LOCALIZATION_WITH_BOUNDED_HORIZON_DIAGNOSTICS
```

## Work Order

1. Create package-local D153 output directory and runner.
2. Load D151 rank 0-3 default TEnKF/NPAS extracted paths.
3. Reconstruct the B16 pydsge model through the D149 nonlinear setup wrapper.
4. Build the official cumulative masks exactly as in D152.
5. For source-default `l_max=3,k_max=16`, run a manual continue-through loop
   that records every OBC flag event, not just the first flag.
6. For rows flagged under source defaults, rerun bounded diagnostic horizons
   `l_max=3,k_max=24` and `l_max=4,k_max=32`.
7. Record summary, flag-event, horizon-sensitivity, and manifest tables.
8. Write D153 result JSON, phase result, gap ledger update, node card, and
   senior-PI readout.
9. If D153 resolves all flags under a source-defensible route, define the next
   counterfactual evidence node. If flags persist or are hard no-solution flags,
   define the next source-backed OBC repair/defense node without final
   counterfactual claims.

## Allowed

- package-local scripts, outputs, node cards, and readouts;
- bounded pydsge diagnostics;
- read-only source/code inspection;
- bounded horizon diagnostics clearly labeled as non-source-default.

## Forbidden

- source YAML/data/model/package edits;
- branch deletion;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, committee-readiness, or counterfactual
  effect-size claims;
- treating a diagnostic longer horizon as a permanent model fix without a
  separate source-backed decision.

## Close Criteria

Localized and still blocked:

```text
D153_OBC_FLAGS_LOCALIZED_BUT_COUNTERFACTUAL_CLAIMS_STILL_BLOCKED
```

Localized and source-default clean:

```text
D153_SOURCE_DEFAULT_OFFICIAL_MASKS_OBC_FLAG_PREFLIGHT_PASS
```

Localized with diagnostic horizon nomination only:

```text
D153_DIAGNOSTIC_HORIZON_REDUCES_FLAGS_BUT_NEEDS_SOURCE_BACKING
```

Blocked:

```text
D153_OBC_FLAG_LOCALIZATION_BLOCKED_WITH_EXACT_NEXT_NODES
```
