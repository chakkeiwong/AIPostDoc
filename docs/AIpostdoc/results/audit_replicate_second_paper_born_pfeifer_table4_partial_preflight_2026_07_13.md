# Born-Pfeifer Table 4 Partial Preflight Result

Date: 2026-07-13

Status: `STOPPED_ON_FIRST_PREFLIGHT_VETO_COMPATIBILITY_REPAIR_UNEXECUTED`

Lane: `audit_replicate_controller`

## Outcome

The authorized CPU-only ladder stopped after 3 of the planned 12 preflight
processes. Both price-control cases completed and passed every runtime veto.
The third process, `same_slope__ehl_calvo__strict__wage`, exited after Dynare
preprocessing because Octave could not dispatch the newly generated
`Born_Pfeifer_2018_welfare.driver` package entry point. No wage or composite
scientific payload was produced.

The harness stopped immediately. Nine preflight processes and all 14
conditional expansion cases were not launched. No preflight certificate or
Table 4 result exists.

## Evidence Contract Disposition

| Field | Result |
| --- | --- |
| price-control attribution pair | both processes pass; payloads identical |
| wage-control pair | incomplete; first wage process failed before driver execution |
| composite pair | not attempted |
| repeat determinism | not evaluable |
| selected same-slope Table 4 cells | not evaluable |
| preflight acceptance | fail closed; no certificate |
| conditional expansion | correctly not started |

The two accepted price payloads match exactly on both result vectors, all root
residuals, root and solver codes, flags, return code, and case-flags status.
This supports only the inactive-definition control for price targeting under
the first repetition.

## Failure Classification

This is currently an implementation/runtime-compatibility failure, not a
numerical failure and not evidence against either scientific definition.

- Dynare preprocessing completed and generated the package driver.
- The failed process exited with `Octave:undefined-function` for
  `Born_Pfeifer_2018_welfare` at Dynare's package-dispatch call.
- The preserved generated driver is readable and directly resolves when
  Dynare support functions are on the Octave path.
- No model solution, welfare root, or scientific payload was reached in the
  failed case.

## Run Manifest

| Field | Value |
| --- | --- |
| git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| executed harness SHA-256 | `ef375a8e42ddd814aa94b4806d377c696f90a4009a19b86d5e3f1c390456af10` |
| executed focused-test SHA-256 | `460598004d5eb6ea083ccba8dc53f36193c939e2d59cdf71c8340e2590594a7f` |
| environment | Octave `6.4.0`, Dynare `5.0`, CPU-only, `CUDA_VISIBLE_DEVICES=-1` |
| attempted processes | 3 |
| accepted runtime payloads | 2 |
| failed process | 1 |
| summed process wall time | `10.192823309917003` seconds |
| seeds | N/A; deterministic theoretical moments |
| partial manifest | `.../preflight/partial_preflight_manifest.json` |
| full expansion directory | absent |

## Repair Candidate

A minimal same-process compatibility fallback is implemented but unexecuted.
It activates only when all three conditions hold:

1. the error identifier is exactly `Octave:undefined-function`;
2. the message is exactly the observed generated-package dispatch error; and
3. the generated driver file exists.

Only then does the same Octave process call the generated driver directly.
All other errors rethrow. The fallback does not retry solver, root, numerical,
or scientific failures and cannot override runtime veto validation. The first
fallback-only static candidate, implementation SHA-256
`11eb48d02ff6f88be1de19c850d8e5e2ffee74f28efd9a1198fc56586a38b55a`
with `35 passed`, is a superseded intermediate: it did not expose a bounded
single-case CLI probe.

The authorization-facing unexecuted candidate is `static_v6`. It adds the
fixed one-process `dispatch-probe` surface and is bound to implementation
SHA-256 `6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81`,
focused-test SHA-256
`165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca`,
and `38 passed`. Neither repair candidate has executed a model, and neither
inherits runtime acceptance from the two historical price cases.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| stop original ladder | incomplete | process-exit veto triggered | Octave dispatch intermittency | preserve partial evidence | Table 4 failure |
| retain price controls | explanatory only | both cases valid | no repeat yet | include in restart evidence, not certificate | full attribution proof |
| test repair narrowly | not run | static tests pass | fallback behavior in a real process | one fresh wage-case probe | scientific result |

## Post-Run Red Team

The strongest alternative explanation is not an intermittent package-cache
problem but an unknown difference between the wage-generated package and the
price package. The direct driver probe and generated-file inspection weaken
that explanation but do not eliminate it. One fresh wage-case process using
the exact-error fallback is the smallest discriminating runtime artifact.

## Authorization Boundary

The original 12-process authorization cannot produce its planned certificate:
one of its process attempts failed and the harness changed afterward. A new
authorization is required for one fresh CPU-only wage-case compatibility
probe. If that probe passes every runtime veto, the full paired preflight must
restart in a new directory under a separately stated process budget before any
14-case expansion can be considered.
