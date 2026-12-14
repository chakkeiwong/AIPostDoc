# D63 Node 001: Bounded MH Mechanics Confirmation

Date: 2026-06-22

## Node Decision

```text
EXPAND_NOW
```

## Rationale

D62 produced a real finite/PD mode/covariance for
`d62i_phiy_lev_lcblsrc_zwsrc`. Prior project practice allows a short Dynare
mechanics confirmation only after that gate passes. D63 therefore creates a
package-local `mh_replic=40` mechanics variant using the D62 mode file with
`mode_compute=0`.

## Gate

Pass only if the run writes finite chain and finite log-kernel artifacts.

## Nonclaim

This is not posterior validity, convergence, a parameter estimate, final BGS
truth, pydsge-Dynare equivalence, shock extraction, or counterfactual evidence.

