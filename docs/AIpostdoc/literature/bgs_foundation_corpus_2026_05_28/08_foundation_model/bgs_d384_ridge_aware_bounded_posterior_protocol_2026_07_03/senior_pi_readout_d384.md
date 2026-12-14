# Senior PI Readout: D384

Date: 2026-07-03 HKT

D384 gives us the protocol we were missing. If we later run posterior
diagnostics, they must be ridge-aware. The monitored direction is:

```text
theta up, sig_i down, sig_r down
unit vector = (0.4041, -0.5317, -0.7443)
```

This does not close posterior convergence. It says what a legitimate bounded
posterior run must prove. A generic long chain is not enough, because it may
simply wander or stick along the ridge.
