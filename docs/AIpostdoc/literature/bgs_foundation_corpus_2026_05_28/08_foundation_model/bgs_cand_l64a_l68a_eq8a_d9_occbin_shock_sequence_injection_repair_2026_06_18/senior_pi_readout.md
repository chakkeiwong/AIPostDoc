# Senior PI Readout: D9 OccBin Shock Injection

Date: 2026-06-18

D9 fixed the immediate D8 problem.

In D8, Dynare ran but the saved OccBin shock sequence was zero. D9 traced this to a Dynare
5.0/Octave interface issue: a one-period surprise-shock matrix can cause `occbin.setup` to select
the wrong exogenous column. Adding a second zero period to the isolated D9 surprise-shock block
made the shock matrix two rows tall and restored the intended column selection.

The D9 run saved:

```text
exo_pos = 5
exo_names = e_r
shocks_sequence = [-2; 0]
```

With that diagnostic monetary-policy shock, `rn` fell below `x_bar` and the constrained rate `r`
was clamped at `x_bar` for the binding spell. This is the first Dynare OccBin evidence that the
adapter's ZLB surface actually binds when fed the intended shock.

What this does not say: it is not a final BGS model, not branch truth, not a policy IRF, not QE
transmission validation, and not pydsge validation. The right next move is a small shock-size
regime sanity ladder, not a scientific victory lap.

