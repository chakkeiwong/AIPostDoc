# Senior PI Readout: D143

Date: 2026-06-29

## Bottom Line

D143 made real progress, but the BGS package is still not committee-ready.

The best current claim is: the restricted B16 model has a defensible diagnostic
posterior parameter table, while broader Dynare matching, independent
counterfactual generation, synthetic correctness, active `lamb_cbl`, and the
committee report remain blocked.

## Main Results

1. The existing B16 chains support a restricted posterior parameter table.
   Worst split-Rhat-style diagnostic is about `1.007`; minimum conservative ESS
   is about `7195`.

2. The broader pydsge-Dynare bridge is blocked by a concrete support mismatch.
   Dynare requires `phi_y >= 0.001`, but about `12.85%` of B16 posterior draws
   are below that bound, and the backend-best point has `phi_y=-0.0037`.

3. Independent counterfactual generation is closer than before but not ready.
   B16-local extraction produced `pars/init/resid` for one draw with zero
   extraction flags, but baseline simulation from that extracted dictionary was
   nonfinite and raised one simulation flag.

## What To Do Next

Run D144: localize and repair the B16 extracted-simulation failure. The first
task is to dump the first nonfinite simulated state, date, variable, selected
parameter vector, extracted shock row, and OBC flag. If finite baseline
simulation is repaired, scale to a bounded B16-local result dictionary and only
then run the author counterfactual masks.

Do not send the report to a committee yet. The current evidence is useful, but
it still lacks independent counterfactuals and a synthetic/known-truth
correctness check.

