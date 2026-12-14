# Canonical Foundation Choice

Date: 2026-05-23
Objective-output contract: `foundation_layer`

## Chosen Foundation

The BGS foundation is a teachable composite:

1. a New Keynesian DSGE core with households, firms, investment, sticky prices/wages, and a Taylor
   rule;
2. a ZLB/OBC policy layer represented by a max or regime-switching monetary rule;
3. a financial-intermediary extension with bank net worth, incentive constraints, and excess
   returns;
4. BGS QE and liquidity instruments as project-specific variations.

## Why This Is The Closest Foundation

BGS is not a small perturbation of a single textbook three-equation NK model. The paper combines a
Smets-Wouters-style real/nominal block, a Gertler-Karadi-style intermediary channel, and a nonlinear
ZLB/OBC estimation problem. The closest honest foundation is therefore a layered foundation:
baseline NK first, constraint semantics second, intermediary/QE extension third.

## Why BGS Is Not The Baseline

BGS itself contains the project-specific objects under investigation: QE purchases of government
bonds and capital claims, central-bank liquidity injections, banking balance-sheet details, and
nonlinear Bayesian inference at the ZLB. Treating BGS as the baseline would repeat Snapshot 06's
failure: local project facts would precede the canonical model.

## Baseline Model Artifact

This package provides:

```text
baseline_model.mod
```

It is an instructional no-QE NK-ZLB baseline written for notation/code alignment. It is not run,
not calibrated for estimation, and not certified as implementation-ready.

## Project Variation

BGS-specific claims enter only through:

```text
project_extension_map.md
source_latex_code_alignment_matrix.md
```

They are classified as extensions, deviations, blockers, rejected shortcuts, or diagnostic
implementation witnesses.

