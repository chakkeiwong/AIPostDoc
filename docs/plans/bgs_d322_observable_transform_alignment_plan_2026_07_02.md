# BGS D322 Observable Transform Alignment Plan

Date: 2026-07-02

## Phase Objective

Test whether D321's material pydsge-Dynare path mismatch is primarily a
coordinate-system error: raw pydsge y-space states were compared directly to
Dynare endogenous paths, even though pydsge exposes `o_func` to transform
states into model observables.

This is a comparator diagnostic. It cannot certify final BGS replication,
published-paper correctness, structural QE/CBL effects, or posterior-grade
convergence.

## Entry Conditions

- D321 accepted alias coverage for the six pydsge-generated `_lag` states.
- D321 found broad material differences between raw pydsge state paths and
  D319 Dynare nonzero-init paths.
- pydsge source shows `o_func` computes observables as
  `state[:dimp] @ hx[0].T + state[dimp:] @ hx[1].T + hx[2]`.
- The active YAML declares observables that overlap with Dynare endogenous
  names such as `GDP`, `Cons`, `Inv`, `Infl`, `GZSpread`, and `CBL`.

## Evidence Contract

Question: Does using pydsge's observable transform reduce D321's mismatch
enough to reopen an exact or accepted-approximation pydsge-Dynare comparator?

Baseline/comparator:

- pydsge simulation from D286 `init`, `resid`, and `pars`;
- pydsge observable paths from `mod.o_func`;
- D319 nonzero exact-name and lag-aware Dynare/OccBin piecewise paths.

Primary pass criterion:

- pydsge simulation is finite;
- pydsge observables are finite and overlap with Dynare endogenous names;
- observable max/RMS path differences are recorded for each overlap;
- raw-variable constant-offset diagnostics are recorded to separate level
  offsets from dynamic mismatch;
- verdict distinguishes observable-transform repair, partial repair, or
  persistent material mismatch.

Veto diagnostics:

- pydsge simulation or `o_func` fails;
- D319 `.mat` files cannot be read;
- no observable overlap with Dynare endogenous names.

Explanatory diagnostics:

- observable-level max/RMS differences;
- dynamic max difference after removing each variable's mean difference;
- raw-variable constant-offset-improved count;
- comparison of exact-name and lag-aware D319 branches.

Nonclaims:

- no final BGS replication;
- no paper-error claim;
- no structural QE/CBL effect-size validation;
- no proof of general pydsge-Dynare OBC equivalence;
- no posterior/convergence claim.

## Skeptical Plan Audit

Wrong-baseline risk: an observable match would not prove raw state or OBC
algorithm equivalence. Repair: D322 only tests whether D321 compared the wrong
coordinate system.

Proxy-metric risk: observable agreement on a few series cannot close the final
replication goal. Repair: D322 reports overlap count and keeps nonclaims.

Hidden assumption: Dynare observable endogenous variables may be constructed
with the same formulas as pydsge observables. Repair: D322 records the active
YAML observable names and compares only shared names.

Environment mismatch: pydsge still requires historical Python/cache handling.
Repair: use the same package-local cache setup as D321.

Audit verdict: passed. This is the smallest next test after D321's broad
coordinate-like mismatch.

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d322_observable_transform_alignment_2026_07_02/run/d322_observable_transform_alignment.py
```

## Stop Conditions

- Stop with blocker if pydsge simulation or observable transform fails.
- Stop with blocker if no observable overlap exists.
- Otherwise write a resolved-or-blocked D322 result and next comparator target.
