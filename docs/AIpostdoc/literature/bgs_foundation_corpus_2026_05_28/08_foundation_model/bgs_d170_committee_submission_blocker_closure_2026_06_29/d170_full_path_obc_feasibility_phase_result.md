# D170-C Full-Path OBC Comparator Feasibility Result

Date: 2026-06-29

## Verdict

```text
D170_C_FULL_PATH_OBC_FEASIBILITY_PYDSGE_INTERNAL_REPLAY_NOMINATED
```

D170-C does not close the full-path exact-OBC blocker. It chooses the next
legitimate route.

## Evidence

The current strongest exact-OBC evidence remains event-level:

- D164/D165/D167 check `74` source-timing-faithful official-mask binding
  events;
- all `74` have zero exact candidates under the event-level independent scan;
- D167 verifies the exported `q` vector timing exactly matches the pydsge
  selector timing;
- D165 explains the residual full-vector mismatch as inactive family-1 entries
  at `l=0`, not an active/binding-sign mismatch.

D157's full-path horizon table has:

- `60` finite horizon rows;
- `164` flag events across the horizon rows;
- `164` zero-exact-candidate flag events.

The repository contains historical BGS-like Dynare/OccBin candidate `.mod`
files, but none is an accepted comparator:

- BGS-like Dynare/OccBin candidate count: `175`;
- accepted BGS Dynare/OccBin comparator count: `0`;
- generic Dynare OccBin examples: `1`.

## Route Decision

The next source-backed route is a pydsge-internal full-path official-mask replay
with a transition-by-transition exactness ledger. This route builds directly on
the D153-D167 evidence and avoids reviving a historical Dynare/OccBin candidate
family before we know the pydsge full-path ledger.

Dynare/OccBin remains a possible later independent comparator, but it requires a
separate revival/audit plan that maps the candidate `.mod` file to the current
B16 source equations, shocks, policy masks, observables, and effect-size
targets.

## Next Source-Backed Node

```text
D171/D172 pydsge-internal full-path official-mask replay
```

Required output:

- every transition's state/shock selector vector;
- returned `(l,k,flag)`;
- whether an exact candidate exists;
- best violation margin;
- mask identity and date;
- effect-size eligibility flag.

No official effect-size validation may be claimed unless the whole path passes
the declared lower-bound exactness gate.

## Nonclaims

- No full-path exact-OBC validation yet.
- No official effect-size validation.
- No committee-submission readiness.
- No paper-error accusation.
- No source YAML/data/model edit.
