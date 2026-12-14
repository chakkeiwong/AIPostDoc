# D24 Adapter Transfer Contract

Date: 2026-06-18

D24 transfers the D23 isolated OccBin adapter pattern to the four reserve
combined-corner candidates only:

```text
relax equation: r = rn
bind equation:  r = x_bar
occbin constraint: bind rn < x_bar; relax rn >= x_bar
occbin_solver(simul_periods=32, simul_check_ahead_periods=32)
```

D24 is an obligation check for combined-corner interactions. It is not a policy
IRF validation or final-model test.

Forbidden transformations:

```text
source `.mod` edit
YAML edit
candidate equation edit outside the adapter block
candidate-family pruning
hidden branch repair
policy/QE/CBL validation claim
```
