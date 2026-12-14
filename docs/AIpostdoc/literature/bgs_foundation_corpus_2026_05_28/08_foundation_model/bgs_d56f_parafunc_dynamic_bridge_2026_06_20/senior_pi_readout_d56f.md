# Senior PI Readout: D56F Dynamic Bridge Debug

Date: 2026-06-20

## Bottom Line

D56F did not produce the final fully working BGS Dynare/pydsge-aligned model.
It did make real progress: the suspected pydsge `parafunc` versus Dynare
fixed-derived-parameter mismatch was repaired in a package-local dynamic bridge,
and that bridge is parser-clean and likelihood-executable.

The remaining blocker is sharper now. The problem is not merely "no usable
mode file" or "covariance failed after mode." Even the reduced 50-parameter
dynamic surface, with `rho_g` and `lamb_cbl` frozen and initialized from actual
partial optimizer logs, does not finish the Dynare optimizer and save an
optimized `_mode.mat` under bounded runs. Repeated singular-matrix warnings show
a slow near-singular optimizer/identification geometry.

## Key Evidence

| diagnostic | result |
| --- | --- |
| Dynamic likelihood smoke | Passed, Dynare exit 0, initial log likelihood/posterior `-151029.7918`. |
| Full 52 dynamic mode5 | Timed out, no `_mode.mat`, partial `FVAL 1018.6804`. |
| Reduced freeze-both cold mode5 | Timed out, no `_mode.mat`, partial `FVAL 1067.3541`. |
| Reduced freeze-both warm mode5 | Timed out after `2500.107` seconds, no `_mode.mat`, partial `FVAL 1066.9172`. |
| Reduced freeze-both warm cova0 | Timed out after `1662.202` seconds, no `_mode.mat`, partial `FVAL 1066.9344`. |

## Decision

Do not claim final BGS model readiness. Do not run shock extraction,
counterfactuals, posterior interpretation, or QE/CBL quantitative claims from
this branch.

The next block should be D56G: optimizer-geometry and identification
reparameterization triage. The goal should be to decide whether this candidate
surface can be made mode/covariance-ready through legitimate parameterization
and optimizer route changes, or whether the current BGS candidate family must be
reported as empirically blocked.

## Next Work

The next plan should test geometry-changing repairs, not another same-route
mode5 restart:

- bounded transformed-parameter or tighter-start diagnostics for the remaining
  near-singular directions;
- a short optimizer ladder with explicit pass/fail gates;
- identification/flat-direction report using the latest logs;
- only if an optimized `_mode.mat` is written, finite/PD covariance inspection
  and then a tiny MH mechanics confirmation.
