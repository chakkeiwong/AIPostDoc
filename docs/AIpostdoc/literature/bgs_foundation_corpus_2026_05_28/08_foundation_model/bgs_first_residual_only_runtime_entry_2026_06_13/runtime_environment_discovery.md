# Runtime Environment Discovery

Date: 2026-06-13

## Discovery Summary

| route | command | result | use in this package |
| --- | --- | --- | --- |
| shell `dynare` | `which dynare` | not found, exit 1 | not used |
| Octave | `which octave` | `/usr/bin/octave` | selected runtime host |
| Dynare Octave/MATLAB path | `addpath('/usr/lib/dynare/matlab'); which('dynare')` | `/usr/lib/dynare/matlab/dynare.m` | selected Dynare entry point |
| Dynare version | `dynare_version` inside Octave | `5.0` | selected runtime version |

## Environment Warnings

The runtime route produced warnings that were not residual/model failures:

```text
QStandardPaths: error creating runtime directory '/run/user/1000/' (Permission denied)
warning: function /usr/lib/dynare/matlab/dynare.m shadows a core library function
warning: X13 binary is not available.
```

The X13 warning is irrelevant here because no seasonal adjustment, data processing, estimation, or
empirical workflow was run. The QStandardPaths warning appears before Dynare execution and did not
prevent the residual-only gate from completing.

## Selected Runtime Command Class

The selected route was:

```text
timeout 90 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-resid-runtime'); addpath('/usr/lib/dynare/matlab'); dynare bgs_resid.mod noclearall nograph nointeractive"
```

The `.mod` file itself contains only:

```text
resid(1);
```

as the active diagnostic command after the model block and explicit zero initvals/shocks.

## Verdict

```text
OCTAVE_DYNARE_5_RUNTIME_ROUTE_AVAILABLE_WITH_WARNINGS
```

This is residual-entry environment evidence only. It does not certify solver, steady-state,
simulation, estimation, likelihood, posterior, MCMC/HMC, empirical, or runtime-readiness capability.
