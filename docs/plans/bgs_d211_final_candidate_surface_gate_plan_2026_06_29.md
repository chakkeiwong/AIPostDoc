# BGS D211 Final Candidate Surface Gate Plan

## Objective

Decide whether the current limited B16 package-local pydsge/Dynare bridge can
be promoted to the selected final BGS candidate surface for committee
submission, or whether it must remain a limited bridge while the remaining
scientific gates are pursued.

## Skeptical Plan Audit

Audit verdict: pass for a bounded promotion gate.

The main risk is promotion-by-accumulated-artifacts: because many code and
synthetic checks now pass in a limited sense, it is tempting to call the
surface "final." D211 prevents that by evaluating the current surface against
the six committee blocker families and preserving the distinction between
limited executable evidence and final model certification.

Material risks checked:

- wrong baseline: use D204 as current code-surface map and D210 as the latest
  synthetic preflight status;
- proxy metric drift: same-surface likelihood and deterministic synthetic
  preflight can support a limited bridge, not posterior/counterfactual/final
  truth;
- missing stop condition: stop after promotion classification;
- hidden assumption: active-liquidity/full-54/posterior/OBC/synthetic gates
  are not automatically waived by code existence;
- artifact mismatch: write a promotion matrix and senior-PI readout.

## Evidence Contract

Question: Is the current limited B16 bridge promotable to the final BGS
candidate surface for committee submission?

Baseline: D204 decision
`limited_b16_code_surface_real_but_not_final_bgs_model`.

Primary criterion:

- Promotion to selected final candidate requires all six committee blocker
  families to be either passed or explicitly waived by an accepted scientific
  infeasibility/approximation standard. D211 itself cannot waive them.

Veto diagnostics:

- current code-surface memo says not final;
- posterior convergence/economic posterior evidence remains absent;
- exact OBC structural validation remains open or approximation-only;
- independent synthetic validation remains open;
- final report would still need nonclaims around active liquidity/full-54.

Nonclaims:

- no final BGS truth;
- no posterior/MCMC validity;
- no committee submission readiness;
- no paper-error claim.

## Required Artifacts

- final-candidate promotion matrix TSV;
- result JSON;
- phase result, gap ledger, senior-PI readout, node card;
- master-program update;
- report refresh if the gate materially changes reader-facing claims.
