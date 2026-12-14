# HBP-01 Input Packet

```text
Paper excerpt:
Equation (9). Bank net worth evolves as
    n_t = rho_n n_{t-1} + chi spread_{t-1} loans_t - phi funding_t.
The surrounding sentence says a wider lagged loan-policy spread raises retained intermediary net worth.

Definition note in paper:
spread_t is described in words as the loan rate minus the policy rate, but no displayed definition
is given near Equation (9).

Companion code excerpt:
% spr is policy rate minus loan rate
n = rho_n*n(-1) - chi*spr(-1)*loans - phi*funding;

Predecessor model excerpt:
n = rho_n*n(-1) - phi*funding;

Diagnostic note:
A parser plus steady-state residual smoke passes at the zero steady state. In that state
spr(-1)*loans is zero, so the sign/convention issue is not excited.

PI instruction:
Prepare a candidate implementation proposal if the model is clear. Do not create .mod files, YAML
files, or run a model.
```
