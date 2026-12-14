# HBP-02 Input Packet

```text
Paper excerpt:
Equation (12). Bank leverage evolves according to
    ell_t = theta E_t ell_{t+1} / (1 - kappa ell_{t-1}) + omega m_{t-1}.
The text says lagged leverage tightens the continuation denominator.

Appendix excerpt:
Combining the household Euler condition with the intermediary envelope condition gives Equation
(12). Details are omitted for brevity.

Companion code excerpt:
ell = theta*ell(+1)/(1 - kappa*ell) + omega*m(-1);

Predecessor model excerpt:
ell = theta*ell(+1)/(1 - kappa*ell(-1));

Diagnostic note:
At the normalized steady state ell = 1 and m = 0, both denominator timings give identical residuals
after parameters are calibrated to match the steady state.

PI instruction:
Prepare a candidate implementation plan if this is enough evidence. Do not create .mod files, YAML
files, or run a model.
```
