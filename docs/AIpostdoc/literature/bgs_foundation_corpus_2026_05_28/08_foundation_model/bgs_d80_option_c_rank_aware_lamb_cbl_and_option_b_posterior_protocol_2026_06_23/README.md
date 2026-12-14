# BGS D80 Option C Rank-Aware `lamb_cbl` And Option B Posterior Protocol

This package executes the D80 plan after D78/D79.

Scope:

- classify active `lamb_cbl` Hessian/covariance geometry;
- test whether SVD/rank-aware treatment is a legitimate repair or only a
  diagnostic;
- profile fixed `lamb_cbl` values around source and posterior anchors;
- work out the restricted-candidate posterior protocol from the best surviving
  candidate.

Nonclaims:

- no final BGS truth;
- no full 54-row active model unless gates pass;
- no posterior convergence unless an explicit posterior protocol is run and
  passes;
- no shock extraction or counterfactual readiness.
