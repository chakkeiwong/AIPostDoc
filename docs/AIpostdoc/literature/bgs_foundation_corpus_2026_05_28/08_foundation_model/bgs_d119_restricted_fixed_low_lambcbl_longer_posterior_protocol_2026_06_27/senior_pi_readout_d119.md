# D119 Senior PI Readout

Date: 2026-06-27

D119 ran the longer restricted fixed-low-`lamb_cbl` posterior diagnostic:
two independent `64 x 2048` DIME ensembles on the 45-dimensional current-best
restricted surface.

The result is useful but not a pass. The model surface itself behaved well:
both chains were finite and moving, acceptance was about `0.23` and `0.22`,
the two runs agreed closely on watched parameters, and the best log-probability
spread was only `1.37`.

The blocker is the tau budget. The predeclared report gate required
`nsteps/(50*tau) >= 0.50`; the two runs achieved only about `0.16` and `0.14`.
The worst bottleneck is `rho_lk`, with rough tau about `301`.

So D119 should not be read as "the restricted model failed." It should be read
as "the restricted model is runnable and coherent, but the posterior diagnostic
run was too short for the declared evidence standard."

Recommended next debugging block:

```text
D121_RESTRICTED_POSTERIOR_TAU_BUDGET_CONTINUATION_OR_MIXING_REPAIR_PROTOCOL
```

This should stay on the restricted fixed-low-`lamb_cbl` lane unless a new
source-backed bug appears. Active `lamb_cbl` remains separate after D120; no
full-54, shock/counterfactual, QE/CBL headline, or final BGS truth claim is
supported yet.
