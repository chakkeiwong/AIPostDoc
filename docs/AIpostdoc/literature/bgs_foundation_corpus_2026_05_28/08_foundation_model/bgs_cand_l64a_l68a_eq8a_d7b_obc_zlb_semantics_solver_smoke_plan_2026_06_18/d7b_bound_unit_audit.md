# D7b Bound And Unit Audit

## Question

Is the D7 adapter's binding row

```text
r = x_bar
```

in the same units as the candidate's `r` variable?

## YAML Unit Contract

The YAML observable row is:

```text
FFR = (PI/((beta)*(gamma)^(-sig_c))-1)*100 + r
```

Define:

```text
conster = (RN - 1)*100
RN = PI/(beta*gamma^(-sig_c))
```

Then:

```text
FFR = conster + r
```

The YAML parameter row is:

```text
x_bar = -conster + elb_level
```

Therefore, when the adapter imposes `r = x_bar`,

```text
FFR = conster + x_bar
    = conster - conster + elb_level
    = elb_level.
```

So `x_bar` is not supposed to be zero in the candidate's deviation units. It is the lower-bound
level translated into the `r` deviation variable used by the YAML measurement row.

## Numeric Audit

Computed from YAML calibration values:

| item | value |
| --- | ---: |
| `gamma` | `1.004123000000` |
| `PI` | `1.005475000000` |
| `beta` | `0.997506234414` |
| `RN` | `1.014229014728` |
| `conster` | `1.422901472785` |
| `elb_level` | `0.050000000000` |
| `x_bar` | `-1.372901472785` |
| `FFR` at `r=0` | `1.422901472785` |
| `FFR` at `r=x_bar` | `0.050000000000` |

## Verdict

```text
D7B_X_BAR_UNIT_AUDIT_PASS
```

The negative value of `x_bar` is expected. It is the 0.05 quarterly lower bound expressed as a
deviation from the candidate's steady-state policy-rate measurement intercept.

Non-claim: this does not validate a solved OBC path, QE feedback, estimation behavior, or BGS
correctness.

