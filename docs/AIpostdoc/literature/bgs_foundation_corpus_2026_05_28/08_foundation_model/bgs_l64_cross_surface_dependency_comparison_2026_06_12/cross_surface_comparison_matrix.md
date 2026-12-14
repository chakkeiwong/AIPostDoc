# Cross-Surface Comparison Matrix

Date: 2026-06-12

## Compared Surfaces

| surface | selected L64 | dependency status | role |
| --- | --- | --- | --- |
| `SURFACE-L64A-V3-DEPENDENCY-ANNOTATED` | `L64-A_CODE_EULER_NEGATIVE_RD_LAG` | V3 dependency-annotated | first-expansion planning branch |
| `SURFACE-L64B-V2` | `L64-B_PRINTED_C75_POSITIVE_RD_LAG` | V2, no dependency annotations | printed-source stress branch |
| `SURFACE-BASE-C-V2` | `L64-C_C75_IDENTITY_TIMING_HAZARD` | V2, no dependency annotations | conservative unresolved fallback |

## Asymmetry Check

| issue | L64A-V3 | L64B-V2 | BASE-C-V2 | verdict |
| --- | --- | --- | --- | --- |
| bracket derivation anchor | explicit `PKG-L64A-BRACKET-REDERIVED` | absent | absent | asymmetry |
| NRP-012/013 shifted SDF dependence | explicit | selected L64B but no stress channel annotation | selected L64C but no placeholder channel annotation | asymmetry |
| NRP-014 timing interpretation | explicit strongest support for L64A | no stress note | no fallback note | asymmetry |
| NRP-016 old-bank timing context | explicit separate CBL flag | not included in V2 surface-specific rows | not included in V2 surface-specific rows | asymmetry |
| retained branch visibility | explicit | present but V2-level | present but V2-level | acceptable but lower resolution |
| future authoring safety | V3 is inspectable | may understate L64B stress | may understate fallback boundary | not yet balanced |

## Scientific Interpretation

The asymmetry is not a mathematical contradiction. It is a planning/control problem. L64A-V3 now
contains richer evidence than the stress and fallback surfaces. If a later authoring surface used
the portfolio as-is, L64A could look more "real" simply because it has more annotations, not because
the C.75 conflict has been resolved.

Therefore L64B and BASE-C need V3-style surfaces before any future no-runtime authoring plan relies
on the portfolio.

## Comparison Verdict

```text
CROSS_SURFACE_ASYMMETRY_FOUND
SYMMETRIC_V3_STRESS_AND_FALLBACK_SURFACES_REQUIRED
NO_MODEL_AUTHORING_OR_RUNTIME_AUTHORIZED
```
