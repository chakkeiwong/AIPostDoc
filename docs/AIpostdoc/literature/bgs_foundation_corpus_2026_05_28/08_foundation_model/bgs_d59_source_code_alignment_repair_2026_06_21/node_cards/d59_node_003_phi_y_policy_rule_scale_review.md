# D59 Node 003: Phi-Y Policy Rule Scale Review

Date: 2026-06-21

## Classification

```text
RECORD_AND_EXPAND_AFTER_NODE_001
```

## Source/Code Evidence

The source policy rule is:

```text
rn = rho*rn(-1)
  + (1-rho)*(phi_pi*Pi + phi_y*y_gap
  + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1)))
  + eps_r
```

The source calibration and prior agree on the center:

```text
phi_y = 0.125
phi_y prior = [normal,0.125,0.05]
```

D58 active `phi_y` runs returned to the Dynare lower bound around `0.001` and
produced nonfinite Hessians. A fixed source-calibration replacement
`phi_y=0.125` also failed the reduced W48 covariance gate.

## Ambiguity

The live ambiguity is not simply the prior mean. It is whether the output-gap
scale, policy-rule units, ZLB shadow-rate construction, or Dynare/pydsge prior
support creates a policy-rule curvature problem. D59 has not yet found a
specific code-generation mismatch for `phi_y` comparable to the D58 spread-row
mistake.

## D59 Status

Do not blindly rerun active `phi_y`. After Node 001, a legitimate successor
would inspect policy-rule units and output-gap scale against pydsge generated
state equations or source paper equations before runtime.

## Nonclaims

No claim is made that `phi_y=0.001` is economically meaningful or that the BGS
policy rule is repaired.

