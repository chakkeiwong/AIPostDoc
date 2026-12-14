# D34 Senior PI Readout

Date: 2026-06-18

## Bottom Line

D34 found that our existing D21-D24 evidence is useful, but only for a narrow
debugging layer.

What is now covered:

1. Direct exogenous QE shocks move the intended QE observable and `qe_all` with
   the intended sign across all eight finite candidates, without contaminating
   the other QE component or CBL.
2. Direct CBL shocks move `cbl` and `qe_all` with the intended sign across all
   eight finite candidates, without contaminating the QE components.
3. The predeclared internal financial proxies under direct CBL shocks have the
   expected signs in D21.
4. The D23/D24 ZLB adapter diagnostics show the intended nonbinding,
   one-period-binding, and three-period-binding patterns with negligible clamp
   error for covered diagnostic shocks.

What is still not covered:

1. Endogenous QE feedback is not tested because the stored benchmark has
   `phi_qeb = phi_qek = 0`.
2. The headline BGS QE result remains untested because it requires executable
   model semantics and posterior/counterfactual replication, not local
   small-shock diagnostics.
3. We still do not have a final BGS model or branch truth. All eight finite
   candidates remain retained; `cand_l64a_l68a_eq8a` remains only the
   planning-leading candidate.

## Recommended Next Move

Run D35 as an activated endogenous-QE feedback diagnostic or, if that cannot be
done honestly without pydsge/posterior semantics, close it as an executable
semantics blocker. This is the next real debugging boundary rather than another
governance pass.

