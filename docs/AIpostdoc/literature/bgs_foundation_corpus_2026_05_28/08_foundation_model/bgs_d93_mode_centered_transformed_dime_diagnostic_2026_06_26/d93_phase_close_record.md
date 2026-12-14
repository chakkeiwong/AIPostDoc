# D93 Phase Close Record

Date: 2026-06-26

## Verdict

```text
D93_LOCAL_TRANSFORMED_GEOMETRY_STILL_BLOCKED_WITH_EVIDENCE
```

D93 answered why D92 should not have been treated as a natural stop. D92 only
showed that reconstructed transformed-coordinate DIME can run from broad finite
prior starts. D93 changed the start geometry to mode-centered transformed starts
and showed that broad starts were part of the problem, but not the whole
posterior-geometry blocker.

This is a phase close only. It is not overall BGS completion.

## Main Evidence

| item | result |
| --- | --- |
| Python executable | `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python` |
| active dimensions | 45 |
| native `bptrans` | absent |
| reconstructed transform round trip | max abs error about `1.1e-16` |
| mode-centered radius preflight | all tested radii produced finite starts; wider radii rapidly lower target log probability |
| DIME variants | 3 |
| backend shape | `[64, 48, 45]` for each variant |
| finite log probabilities | `3072/3072` for each variant |
| movement | all variants moved; accepted moves `1305`, `1338`, `1055` |
| best smoke max R-hat | `1.6377` for medium-radius Jacobian variant |
| worst smoke max R-hat | `1.8549` for tight no-Jacobian variant |
| smoke R-hat above 1.1 | `45/45` in every variant |

## Interpretation

D93 sharply improves the D92 broad-start result. D92 broad starts had wild raw
ranges, including huge `pac`, and smoke R-hats reaching about `5.88`. D93
mode-centered transformed starts keep the chain local, finite, and moving, with
max smoke R-hat around `1.64-1.85`.

That improvement is not enough to certify posterior validity. Every active
dimension still exceeds the `1.1` smoke threshold in these short chains, and the
local transformed covariance remains ill-conditioned, with condition numbers of
about `1.5e4-2.4e4`. The next move should therefore be a longer single-target
mode-centered Jacobian transformed-DIME preflight, not a final posterior claim.

## Why We Stopped Before

The earlier stop was a controller mistake: D92 wrote a valid phase-close
artifact, and the agent treated that local artifact as a pause point even though
the project-level final code/doc gates were still open. D93 repairs the behavior
by immediately continuing from the phase close to the next source-backed node.

## Required Next Frontier

```text
D94_LONGER_MODE_CENTERED_JACOBIAN_TRANSFORMED_DIME_PREFLIGHT
```

D94 should run one bounded longer transformed-coordinate diagnostic using the
best D93 branch: Jacobian-adjusted target, medium mode-centered radius, larger
walker set, and longer chain length. It should test whether the local transformed
DIME lane trends toward acceptable diagnostics before any final posterior or
economic-analysis protocol.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No exact native author bptrans replication.
No pydsge-Dynare equivalence.
No full active 54-row BGS model.
No active lamb_cbl posterior.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final BGS truth.
No overall project completion.
```
