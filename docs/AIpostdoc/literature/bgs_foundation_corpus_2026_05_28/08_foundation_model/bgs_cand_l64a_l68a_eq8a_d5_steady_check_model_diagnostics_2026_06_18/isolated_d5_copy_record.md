# Isolated D5 Copy Record

Date: 2026-06-18

## Copy Operation

Source:

```text
../bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/cand_l64a_l68a_eq8a.mod
```

Destination:

```text
run/cand_l64a_l68a_eq8a_d5.mod
```

## Integrity Result

```text
ISOLATED_D5_COPY_HASH_MATCH
```

Both source and destination have sha256:

```text
a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c
```

`diff -q` reported no difference.

## Active Command Scan

Allowed active diagnostic commands found:

```text
542:resid(1);
543:steady;
544:check;
545:model_diagnostics;
```

Forbidden active command scan for simulation, estimation, perfect-foresight, `stoch_simul`,
`occbin`, `forecast`, `ramsey_model`, and `osr` returned no matches.

## Copy Non-Claim

This record proves only that the D5 run used the intended isolated candidate copy. It does not prove
branch truth, BGS correctness, or dynamic economic validity.

