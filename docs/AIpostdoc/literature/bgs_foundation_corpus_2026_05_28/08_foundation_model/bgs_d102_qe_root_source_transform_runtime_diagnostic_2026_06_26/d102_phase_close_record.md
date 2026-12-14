# D102 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D102_SOURCE_TRANSFORM_RUNTIME_NOMINATED_FOR_FURTHER_PROTOCOL
```

D102 ran a bounded runtime diagnostic in the historical pydsge environment and
kept the model fixed. The implementation used the source-transform Jacobian as
a weighted root-pair diagnostic over the existing transformed root-label
surface. It did not yet replace the sampler coordinates with a fully reparameterized
source-coordinate system.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| backend finite log probs | `8192/8192` |
| accepted moves | `2701` |
| mean abs step delta | `0.008930481337322908` |
| source-transform root smoke R-hat max | `1.5325202596764829` |
| primitive-label D99 root smoke R-hat max | `1.7781596336808045` |
| source-transform rootb1 R-hat | `1.5096109888721019` |
| source-transform rootb2 R-hat | `1.5325202596764829` |

## Interpretation

D102 is useful but not final. It shows the source-transform weighted diagnostic
is materially better than the primitive-label D99 baseline, but the root block
still is not clean enough to stop.

Required next frontier:

```text
D103_SOURCE_TRANSFORM_VS_SORTED_ROOT_RUNTIME_COMPARISON
```

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No source YAML/data/model edit.
No final BGS truth.
No final code/doc gate pass.
No overall project completion.
```
