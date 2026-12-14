# Dynare `.mod` Candidate Portfolio

Date: 2026-05-16T11:11:58+08:00
Status: diagnostic portfolio; no implementation-ready candidate

## Inventory

- Branch reports: 17.
- Generated `diagnostic_candidate_mod.mod` files: 14.
- Branches without `.mod` files: 3.
- Implementation-ready `.mod` files: 0.

## Candidate Groups

1. Static/pruned first-iteration branches:
   `bgs-branch-iter01-a`, `bgs-branch-iter01-b`, `bgs-branch-iter01-c`.
   These record early hypotheses and pruning logic. No `.mod` files were generated because doing so
   would have hidden OBC, banking, and closure assumptions.

2. Banking sub-block candidates:
   `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`,
   `bgs-branch-iter03-b`, `bgs-branch-iter03-c`.
   These test C.75 sign, C.76 leading factor, and C.77 bank-held versus aggregate entry choices.
   They are useful for branch ranking, not full-model readiness.

3. Surrounding financial closure slice:
   `bgs-branch-iter05-a`.
   This extends the dominant banking branch with witnessed portfolio, market, QE, shock, and policy
   source equations while exogenizing unresolved real-side drivers.

4. Real-side frontier candidates:
   `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`,
   `bgs-branch-iter07-a`, `bgs-branch-iter07-b`.
   These demonstrate source/timing/equation-count progress up to a 75-equation/75-variable
   source-parity branch. They still lack thesis-grade primitive derivations and implementation
   gates.

5. OBC fixtures:
   `bgs-branch-iter09-obc-max`, `bgs-branch-iter09-obc-product`,
   `bgs-branch-iter09-obc-placeholder`.
   These prove that literal max, arithmetic product-zero, and pydsge placeholder semantics are
   distinct diagnostic objects.

## Forbidden Claims

- Do not call any candidate the corrected BGS model.
- Do not call source parity implementation readiness.
- Do not infer TFP readiness from `.mod` existence.
- Do not infer likelihood readiness from residual smoke tests.
- Do not treat product-zero arithmetic as full OBC semantics without inequalities.
- Do not treat `r=rn` as ordinary unconstrained policy behavior when pydsge OBC runtime semantics
  are the intended source context.

## Next Tests

1. Page-crop and primitive derivation pass for C.71, full C.76, C.57, and C.75 sign witness.
2. Typed OBC/complementarity inspection and, if approved, runtime fixture.
3. Reduced mechanism branch with paper-bank-held C.77 and explicit exclusions.
4. Parallel shortcut branch with YAML aggregate C.77 and explicit shortcut/alias hypotheses.
5. Steady-state and determinacy diagnostics only after closure assumptions are explicit.
6. State-space and data-contract checks only after model state/observable ordering is fixed.
