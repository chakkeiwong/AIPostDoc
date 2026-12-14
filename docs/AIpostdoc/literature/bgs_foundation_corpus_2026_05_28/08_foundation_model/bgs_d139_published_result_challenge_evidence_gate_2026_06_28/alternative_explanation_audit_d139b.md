# D139B Alternative-Explanation Audit

Date: 2026-06-28

Question: can any current mismatch or non-replication be promoted to "the
published BGS result is wrong"?

Answer: no. Several local and claim-class explanations still survive.

| explanation class | current status | evidence | consequence |
| --- | --- | --- | --- |
| Local implementation bug | reduced but not eliminated | D139A passes pydsge-Dynare likelihood consistency for the B16 raw/mode surface with likelihood residual `0.05348621221992289`. | This supports the local bridge for one surface; it does not rule out bugs for active-CBL, full-54, transformed backend-best, shock, or counterfactual surfaces. |
| Data-window mismatch | reduced for D139A only | D139A records B16 pydsge using 186 observations and Dynare replay using `first_obs=2,nobs=186`. | Sufficient for D139A raw/mode bridge; not sufficient for author full replication or Section 5 counterfactual claims. |
| Prior/normalization mismatch | survives as accounting difference | D139A objective gap `1.8231292417925715` decomposes mostly into prior-normalization residual `1.7696430295727268`. | Not a likelihood mismatch, but still prevents exact objective identity claims. |
| Transform/support mismatch | survives for stronger surface | D139A backend-best transformed point `d139a_b` did not produce usable Dynare initial objective. | A challenge requiring posterior center or backend-best surface must first open a stronger-surface bridge. |
| Sampler/posterior mismatch | survives | D136 is a strong tau diagnostic with limits; D137 explicitly denies publication-grade posterior convergence and posterior economic interpretation. | Cannot challenge posterior moments or Section 5 counterfactual magnitudes. |
| Measurement/observable mismatch | reduced for raw/mode bridge only | D139A matched 11 observables and a D76-style measurement/accounting route. | Does not certify all author-code observables, shock extraction, or counterfactual state mapping. |
| Active `lamb_cbl`/CBL model design | survives | D118 rejects active `lamb_cbl` in the next main posterior lane and keeps it as a separate model-design frontier. | Any headline CBL/liquidity claim remains blocked before a paper challenge. |
| Full-54/full Section 5 truth | survives | D137/D138 certify only B16 strong-tau-with-limits endpoint, not full Section 5 truth. | Cannot compare local restricted/limited endpoint against published full headline as if same object. |
| Shock extraction/counterfactual absence | survives | D132/D136/D137/D138 nonclaims all deny shock extraction and counterfactual readiness. | Quantitative published claims about inflation, investment, and consumption cannot be replicated or refuted. |
| Source ambiguity | survives | Earlier BGS tree work retained ambiguity for paper/YAML branches and model-design choices; D139A settles only the B16 raw/mode bridge. | Ambiguity must be isolated to a minimal contradiction before any published-error claim. |

## Verdict

The strongest current statement is:

```text
published_claim_unverified_under_current_reconstruction
```

The current evidence does not justify:

```text
published_claim_likely_wrong_with_evidence
published_claim_wrong_high_confidence
```
