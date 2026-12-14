# Environment Discovery

Date: 2026-06-13

Package:

```text
BGS_PARSER_PREPROCESSOR_ENTRY_AND_FIXABLE_SYNTAX_REPAIR_PACKAGE
```

## Discovery Summary

| route | command | result | use in this package |
| --- | --- | --- | --- |
| Dynare shell front end | `which dynare` | not found, exit 1 | not used |
| Octave | `which octave`; `octave --version` | `/usr/bin/octave`; GNU Octave 6.4.0 | available but not used |
| Matlab | `which matlab` | not found, exit 1 | not used |
| Dynare standalone preprocessor | `which dynare-preprocessor` | `/usr/bin/dynare-preprocessor` | selected |
| Dynare package evidence | `dpkg -S /usr/bin/dynare-preprocessor`; `apt-cache policy dynare` | package `dynare`; installed `5.0-1build1` | selected route provenance |

## Tool Behavior Notes

`dynare-preprocessor --version` and `dynare-preprocessor --help` both returned:

```text
ERROR: Could not open file: --version
ERROR: Could not open file: --help
```

This preprocessor build treats those flags as filenames. A bare invocation produced usage text and
listed parser/preprocessor options including:

```text
onlyjson
json=parse|check|transform|compute
notime
```

## Chosen Parser/Preprocessor Route

The selected command class is the standalone Dynare preprocessor:

```text
dynare-preprocessor <mod_file> onlyjson json=parse notime
```

This avoids an Octave or Matlab Dynare session and does not invoke steady state, residual checks,
solver, simulation, estimation, likelihood, posterior, MCMC/HMC, or empirical code.

## Boundary Check

The source draft was scanned for forbidden runtime commands before the run copy was created. The
only matches were comments:

```text
51:// These assignments are not a steady-state or runtime certificate.
430:// They are source/measurement anchors only, not data, likelihood, posterior, or empirical claims.
```

No active `steady`, `check`, `stoch_simul`, `perfect_foresight`, `estimation`, `posterior`,
`likelihood`, `MCMC/HMC`, or empirical command was present in the `.mod` file.

## Environment Verdict

```text
DYNARE_PREPROCESSOR_ROUTE_AVAILABLE_WITH_LIMITS
```

Limits:

- the installed route is parser/preprocessor-only evidence;
- the absent `dynare` shell front end is not a model failure;
- Octave availability is not used as runtime authorization;
- no runtime, steady-state, residual, solver, simulation, or empirical conclusion follows.
