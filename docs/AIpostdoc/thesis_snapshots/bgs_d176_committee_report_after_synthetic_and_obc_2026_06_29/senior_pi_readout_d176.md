# Senior PI Readout D176

Current status: improved reading draft, still not committee-ready.

What changed: the 204-page monograph now incorporates the synthetic-data and OBC evidence from the latest run. It explains that pydsge and Dynare agree on the same synthetic likelihood object once the measurement covariance is fixed, including two bounded nonzero-shock paths. It also adds the recovery preflight: the true-vector likelihoods reproduce exactly, but the two finite synthetic samples have local posterior optima about `36` log units away from the generating vector, so this is a recovery-design blocker rather than a likelihood-matching blocker. It also explains that the official policy-mask counterfactual still fails exact lower-bound validation: every flagged full-path and official-mask event has zero exact candidate spells.

Committee blockers remaining:

1. final candidate model and matched pydsge/Dynare code surface;
2. publication-grade posterior evidence;
3. full-path exact OBC comparator;
4. official effect-size validation;
5. independent regeneration from model, data, posterior objects, shocks, policy masks, and code;
6. publication-grade synthetic known-truth recovery or accepted equivalent validation.

Recommended next work: either open a longer/multi-seed publication-grade synthetic recovery/posterior protocol using the fixed-measurement-covariance contract from D172-D177, or move to another blocker family such as final candidate/code-surface decision. The OBC effect-size lane should not be treated as solved unless a separate exact comparator build is authorized and passes.
