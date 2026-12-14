# Senior PI Readout: D7b

D7b answers the question we had to answer before touching a solver:

```text
Is the D7 OccBin adapter using the right lower-bound threshold and inequality direction?
```

The answer is yes, with limits.

The apparently strange number is actually the point. The YAML measurement row is:

```text
FFR = conster + r
```

where the calibration gives `conster = 1.422901472785`. The empirical lower-bound parameter is
`elb_level = 0.05`. Therefore the lower bound in the model's `r` deviation units is:

```text
x_bar = 0.05 - 1.422901472785 = -1.372901472785.
```

So the binding adapter equation should be:

```text
r = x_bar
```

not `r=0`.

The D7 bind/relax rows also have the right direction for the source-supported max rule:

```text
r = max(x_bar, rn)
```

Slack/interior means `rn >= x_bar`, so `r = rn`. Binding means `rn < x_bar`, so `r = x_bar`.

The recommended next debug block is D8: a tiny Dynare OccBin solver smoke on a fresh isolated copy,
with a deliberately large negative monetary-policy shock and an 8-period horizon. This should be
treated as a runtime plumbing smoke only. It cannot validate QE transmission, the BGS model, branch
truth, estimation, or pydsge behavior.

