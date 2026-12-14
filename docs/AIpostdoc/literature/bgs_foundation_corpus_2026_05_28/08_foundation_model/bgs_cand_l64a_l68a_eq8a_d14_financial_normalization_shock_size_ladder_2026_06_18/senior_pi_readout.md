# Senior PI Readout: D14

Date: 2026-06-18

D14 answers the immediate question after D13: the big financial variables are
not wandering unpredictably. In the nonbinding shock ladder, they scale exactly
with the diagnostic monetary shock. For example, `max_abs(mu)/abs(shock)` is
`75.6319962956` for every nonbinding D10 shock from `-0.25` to `-1.25`.

Once the lower bound binds, the ratios taper smoothly because the actual rate
is clamped. That is expected OccBin behavior, not a new sign of branch failure.

So the next move is not model repair. It is to write a scaling contract and a
reader table so future diagnostics do not mistake raw normalized shadow-value
variables under 4-6 sigma lower-bound shocks for policy IRFs.

No BGS correctness or branch truth is claimed.

