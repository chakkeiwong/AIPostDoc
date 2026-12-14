# BGS D155 B16 Official Mask Exact-Regime Approximation Diagnostic Plan

Date: 2026-06-29

## Objective

Continue from D154 by testing whether the official cumulative mask OBC flags are
minor approximation near-misses or material no-exact-regime failures.

D154 concluded that finite flagged pydsge arrays may be preserved only as
author-code approximation reproduction unless a source-backed validation node
passes. D155 is that next bounded node. It does not try to prove the full BGS
paper. It asks whether a closest-regime diagnostic can justify any stronger
counterfactual label than "finite but flagged."

## Evidence Contract

Question: When pydsge falls back on official cumulative masks, are the flagged
events close enough to exact OBC regime conditions and path-stable enough to
support a narrow approximation-defense label, or do they remain material
counterfactual blockers?

Baseline and comparators:

- source-default pydsge endogenous-regime simulation from D153;
- per-flag closest `(l,k)` candidate from D153's exact-regime search audit;
- a package-local forced-closest-regime simulation at flagged periods, using
  pydsge `t_func(..., set_k=(l,k))`;
- baseline unmasked paths as the control case.

Primary diagnostic criterion:

- Compare endogenous pydsge fallback paths with forced-closest-regime paths for
  official cumulative masks over the variables the author plots: `y`, `c`, `i`,
  `excess_return_b`, `Pi`, and `excessreturnkb`.

Veto diagnostics:

- any nonfinite forced path;
- large path divergence between endogenous fallback and forced-closest path;
- best-violation scores that are not uniformly small;
- any attempt to treat a forced closest-regime path as exact OBC validation.

Explanatory diagnostics:

- distribution of best-violation scores;
- max and RMS path deltas by plotted variable and mask;
- count of flagged rows that are small near-misses under stated tolerances;
- whether the baseline unmasked paths remain stable under the same comparison.

Nonclaims:

- no final counterfactual replication;
- no publication-grade effect-size interpretation;
- no paper-error claim;
- no source/package/model/data edits;
- no permanent solver-policy change.

Result artifact:

- package-local D155 output under
  `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29/`.

## Skeptical Plan Audit

Wrong-baseline risk: D155 uses D153/D154 source-default flagged official masks,
not old Kalman/single-mask diagnostics.

Proxy-metric risk: Similar paths do not prove exact OBC validity. They can only
support a bounded approximation-defense label.

Hidden-assumption risk: Forcing the closest `(l,k)` pair is not a pydsge or
paper default. It is diagnostic only.

Artifact-answer mismatch risk: A table of violation scores alone would not
answer path materiality. D155 must compare plotted/economic path variables.

Audit verdict:

```text
D155_PLAN_AUDIT_PASS_FOR_BOUNDED_APPROXIMATION_MATERIALITY_DIAGNOSTIC
```

## Work Order

1. Create package-local D155 output directory and runner.
2. Load D151 extracted paths and D153 flagged event table.
3. Reconstruct the B16 model through the D149 nonlinear setup wrapper.
4. For each rank and official mask, run the source-default endogenous pydsge
   path and a forced-closest-regime path at flagged periods.
5. Record finite status, variable-level max/RMS deltas, and event-level
   violation-score summaries.
6. Write D155 result, gap ledger, node card, and senior-PI readout.

## Allowed

- package-local scripts and outputs;
- bounded pydsge transition diagnostics;
- source/code inspection.

## Forbidden

- source YAML/data/model/package edits;
- unbounded posterior/MCMC;
- final BGS truth, paper-error, committee-readiness, or effect-size claims;
- treating forced closest-regime diagnostics as exact OBC validation.

## Close Criteria

Approximation materiality remains blocker:

```text
D155_APPROXIMATION_MATERIALITY_BLOCKS_COUNTERFACTUAL_EFFECT_SIZE_CLAIMS
```

Approximation defense nominated only:

```text
D155_FORCED_CLOSEST_REGIME_PATHS_SUPPORT_NARROW_APPROXIMATION_LABEL_ONLY
```

Blocked:

```text
D155_EXACT_REGIME_APPROXIMATION_DIAGNOSTIC_BLOCKED_WITH_NEXT_NODES
```
