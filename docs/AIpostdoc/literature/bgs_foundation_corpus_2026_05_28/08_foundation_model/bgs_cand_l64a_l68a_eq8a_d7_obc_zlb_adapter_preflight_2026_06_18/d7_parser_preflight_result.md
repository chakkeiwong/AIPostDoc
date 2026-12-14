# D7 Parser Preflight Result

Date: 2026-06-18

## Command

Run directory:

```text
run/
```

Command:

```text
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a_d7_obc_adapter.mod onlyjson json=parse notime
```

## Exit Status

```text
PARSER_EXIT_0
```

Stdout:

```text
Starting preprocessing of the model file ...
JSON written after Parsing step.
```

Stderr:

```text
empty
```

Generated parse artifact:

```text
run/cand_l64a_l68a_eq8a_d7_obc_adapter/model/json/modfile.json
```

## Adapter Evidence

The parsed JSON contains:

```text
occbin_ZLB_bind
```

and the transformed D7 rows:

```text
(r-rn)*(1-occbin_ZLB_bind) = 0
occbin_ZLB_bind*(r-x_bar) = 0
```

It also records:

```text
occbin_constraints: name ZLB, bind rn<x_bar, relax rn>=x_bar
```

## Interpretation

D7 passes as a parser-only adapter preflight. The isolated adapter surface is syntactically
accepted by the Dynare preprocessor and carries an explicit slack/binding representation of the
BGS notional/actual policy-rate distinction.

This is not an OBC/ZLB solution. It does not run `occbin_solver`, pydsge, simulation, estimation,
likelihood/posterior code, or any policy experiment.

## Verdict

```text
D7_OBC_ZLB_ADAPTER_PREFLIGHT_PASS_WITH_LIMITS
PARSER_EXIT_0
OCCBIN_BIND_RELAX_SURFACE_PARSES
NO_OCCBIN_SOLVER_RUN
NO_OBC_ZLB_VALIDATION
NO_BGS_CORRECTNESS_CLAIM
```

