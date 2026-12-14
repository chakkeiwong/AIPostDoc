# D170-NODE-002 Synthetic Known-Truth Preflight

## Question

Can the selected restricted B16 candidate generate a finite synthetic observable
dataset at a known parameter vector, and can the same synthetic data surface be
evaluated by both pydsge and Dynare without changing source model files?

## Recommendation

`EXPAND_NOW`

Start with the smallest defensible known-truth object:

- B16 restricted candidate surface;
- D115/D139A mode vector as the known parameter vector;
- zero initial state in the model's 85-variable simulation state ordering;
- zero shocks over the D139A 186-observation window;
- pydsge-generated observables in the exact 11-observable order used by D139A;
- pydsge likelihood evaluation after loading the synthetic CSV;
- Dynare objective replay after patching only package-local datafile/modefile
  names.

This is a preflight, not a posterior-recovery result.

## Promotion Boundary

Passing this node can only establish that a known-truth synthetic-data
evaluation/replay path is feasible. It does not establish parameter recovery,
posterior convergence, economic moment validity, or final BGS truth.

## Vetoes

- pydsge simulation nonfinite or OBC flag nonzero;
- generated observables nonfinite;
- pydsge cannot reload and evaluate the synthetic data at the true vector;
- Dynare parser/objective cannot ingest the synthetic data surface;
- pydsge/Dynare likelihood accounting changes because of hidden data-window or
  observable mismatch.
