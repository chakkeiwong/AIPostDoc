# D23 Adapter Transfer Contract

Date: 2026-06-18

D23 transfers the D17-D21 isolated OccBin adapter pattern:

```text
NRP-028 constrained rate placeholder
-> relax equation: r = rn
-> bind equation:  r = x_bar
-> occbin constraint: bind rn < x_bar; relax rn >= x_bar
-> occbin_solver(simul_periods=32, simul_check_ahead_periods=32)
```

The adapter is diagnostic. It is used to classify constrained-rate path
behavior under a bounded policy shock ladder. It does not validate BGS policy
IRFs, QE/CBL transmission, empirical fit, or final model correctness.

Allowed transformations:

```text
copy selected isolated base `.mod` files into D23 package;
insert D23 OccBin bind/relax tags and constraint block;
replace final diagnostic command tail with D23 shock and OccBin solver block;
write generated files under the D23 package only.
```

Forbidden transformations:

```text
source `.mod` edit
YAML edit
candidate equation edit outside the adapter block
candidate-family pruning
hidden branch repair
policy/QE/CBL validation claim
```
