# D91 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D91_AUTHOR_STYLE_PYDSGE_DIME_MECHANICS_READY_FOR_BOUNDED_PROTOCOL
D91_AUTHOR_STYLE_PYDSGE_DIME_BLOCKED_WITH_EXACT_ENV_OR_RUNTIME_BLOCKER
```

D91 established that the historical pydsge/DIME author lane can run for the
D75-D restricted surface in the known local py38 environment. It did not
establish posterior convergence or validity.

## What Changed

D91 repaired the local package-local data reader so that the copied estimation
CSV is parsed correctly even though the local copy is comma-separated and uses
quarter strings like `1973Q1`. This was a package-local runtime mismatch, not a
source-model edit.

D91 also restored the historical pydsge/DIME mechanics path using the existing
compatibility shims. The run:

- loaded the D75-D restricted YAML/data/mode copies;
- confirmed the 45-dimensional pydsge surface;
- mapped the D76 Dynare mode onto the pydsge priors with the established
  `e_* -> sig_*` shock alias convention;
- produced a finite projected-mode log probability;
- collected 16 finite starts; and
- wrote a finite HDF backend from an 8-step bounded DIMEMove probe.

## Main Evidence

| item | result |
| --- | --- |
| setup | OK |
| dimension gate | pass (`45/45`) |
| observable gate | pass |
| projected mode | complete and finite |
| finite starts | `16/16` |
| DIME probe | bounded mechanics pass |
| HDF backend | finite and readable |

HDF summary:

```text
chain_shape = [8, 16, 45]
log_prob_shape = [8, 16]
log_prob_finite_count = 128/128
accepted_moves = 13
```

## Closest Remaining Gap

The pydsge object in this local build does not expose native `bptrans`, so the
official author-script prior-transform path cannot be reproduced literally
inside this package without additional source/package changes. That is a real
boundary, but it is now an explicit one.

The next source-backed frontier is a reconstructed prior-coordinate diagnostic
using installed transform primitives, or a source-justified Dynare fallback.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No exact native author-script bptrans replication.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No final BGS truth.
```
