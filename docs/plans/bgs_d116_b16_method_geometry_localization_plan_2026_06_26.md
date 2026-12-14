# BGS D116 B16 Method-Geometry Localization Plan

Date: 2026-06-26

## Phase Objective

D116 follows the D115 phase close:

```text
D115_DUAL_LANE_CLOSED_WITH_POSTERIOR_METHOD_GEOMETRY_BLOCKER
```

D115 did not reach final code or final document gates. The best finite D115
Lane-B artifact is the diagnostic-only B16 recentered DIME backend:

```text
run/output/d115_lane_b16_b11_best_recenter_dime_64w256.h5
```

D116 asks whether B16's remaining R-hat failure is a localized method-geometry
problem that can justify a bounded follow-up, or whether the current supervised
debugging lane should stop with an honest posterior-geometry blocker.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the B16 best finite backend blocked by early-window behavior, root-label quotient geometry, raw-parameter geometry, source-coordinate geometry, or a broadly persistent posterior/method geometry failure? |
| baseline/comparator | D115 B16 recentered backend, D115 B17 sorted-root quotient audit, and B8/B11 comparator diagnostics. |
| primary criterion | No-new-MCMC window localization across raw sorted parameters, original DIME coordinates, canonical sorted-root coordinates, and source root/coefficient coordinates. |
| veto diagnostics | missing D115 artifacts, setup dimension mismatch, nonfinite B16 backend, failure to reconstruct wrapper transforms, source YAML/data/model edits, or treating post-hoc localization as posterior validity. |
| explanatory diagnostics | full/drop25/drop50/last25/first50 R-hat tables, top offenders by representation, source-root R-hat, canonical-vs-original coordinate comparison, log-probability window summaries. |
| not concluded | No posterior validity, no final BGS code/doc, no active `lamb_cbl` repair, no full-54 model truth, no shock extraction, and no counterfactual readiness. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| treating D115 phase close as overall goal completion | PASS: D116 is a continuation of the active 8-hour supervised goal, not final completion. |
| blind sampler tuning | PASS: D116-A1 is no-new-MCMC localization before any runtime method change. |
| overclaiming B16 best log probability | PASS: B16 remains mixing-blocked; best log probability is explanatory only. |
| ignoring B17 transform result | PASS: D116 explicitly includes original and canonical coordinates after B17 cleared quotient accounting. |
| source/model edits | PASS: D116 consumes package-local artifacts only and forbids source YAML/data/model edits. |

Audit verdict:

```text
D116_PLAN_AUDITED_B16_METHOD_GEOMETRY_LOCALIZATION_ONLY
```

## D116-A1 Work Order

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the B16 recentered backend's R-hat failure disappear or materially change under late windows, source-root coordinates, or canonical sorted-root coordinates? |
| baseline/comparator | D115-B16 result and D115-B17 transform quotient audit. |
| primary criterion | Classify B16 as early-window artifact, root-coordinate artifact, canonical-coordinate artifact, localized offender block, or persistent method-geometry blocker. |
| veto diagnostics | missing B16 backend/result, missing B17 result, setup dimension mismatch, nonfinite backend, or inability to reconstruct transforms. |
| explanatory diagnostics | window summary TSV, raw top offender TSV, original/canonical coordinate TSV, source-coordinate TSV, and direct representation comparison. |
| not concluded | No posterior validity, final model, final code/doc, active `lamb_cbl` repair, full-54 truth, shock extraction, or counterfactual readiness. |

Skeptical audit:

```text
D116_A1_AUDIT_PASS_NO_NEW_MCMC
```

## Stop And Continue Rules

If D116-A1 finds persistent failure across all windows and representations,
close D116 as:

```text
D116_METHOD_GEOMETRY_BLOCKED_NO_SAFE_LOCAL_NEXT_NODE
```

If D116-A1 localizes a concrete method bug, patch this plan with the next
bounded D116 node before runtime. Any new runtime node must be diagnostic-only
unless its own evidence contract declares and passes posterior gates.

## D116-A2 Terminal Cluster And Drift Decomposition

D116-A1 found that B16's R-hat failure gets worse in later windows:

```text
full raw max R-hat: 1.4101998942246547
drop50 raw max R-hat: 1.9330082991300548
last25 raw max R-hat: 2.611407885758942
last25 source-coordinate max R-hat: 2.5543904103411337
```

This does not nominate a longer chain. The next safe diagnostic is to ask
whether the late drift/separation is concentrated in a small economic block or
is broad sampler/model geometry.

Evidence contract:

| field | contract |
| --- | --- |
| question | Is B16 late-window drift/separation explained by a small parameter/source-coordinate block, or by broad posterior/method geometry across many dimensions? |
| baseline/comparator | D116-A1 B16 window localization, D115-B16 backend, D115-B17 quotient audit. |
| primary criterion | No-new-MCMC terminal high/low log-probability group comparison, per-walker terminal drift, parameter standardized differences, terminal log-prob correlations, and source-root coordinate separation. |
| veto diagnostics | missing B16 backend/result, setup dimension mismatch, nonfinite chains, fewer than two high/low groups, or treating cluster analysis as posterior validity. |
| explanatory diagnostics | high/low group sizes, top standardized parameter differences, top log-prob correlations, per-walker drift table, source-coordinate separation table, and localized-vs-broad classification. |
| not concluded | No posterior validity, final model, final code/doc, active `lamb_cbl` repair, full-54 truth, shock extraction, or counterfactual readiness. |

Skeptical audit:

```text
D116_A2_AUDIT_PASS_NO_NEW_MCMC_CLUSTER_DECOMPOSITION
```

If A2 identifies a small stable block, patch a source-backed node before any
runtime. If A2 finds broad high-dimensional separation, close D116 as a
method-geometry blocker unless a bounded sampler-method protocol is explicitly
authorized by a new plan section.

## D116-A3 Bounded Sampler-Geometry Preflight

D116-A2 did not nominate a small source-backed block:

```text
high-minus-low terminal log probability mean: 9.387772348859698
parameters with abs standardized high-low difference >= 1: 0
parameters with abs terminal log-prob correlation >= 0.55: 0
source coordinates with abs standardized high-low difference >= 1: 0
```

That evidence points away from another model-parameter node. The next bounded
question is whether B16's method geometry is sensitive to initialization radius
or the DIME/AIMH mixture. A3 is a preflight only: short bounded chains can
nominate a confirmatory method protocol, but cannot establish posterior
validity.

Evidence contract:

| field | contract |
| --- | --- |
| question | Does a small predeclared sampler/start-radius ladder around the best B16 sampled point materially improve or worsen the finite/moving R-hat/ESS diagnostics? |
| baseline/comparator | D115-B16 64x256 recentered DIME backend and D116-A1/A2 localization results. |
| primary criterion | Four package-local 64-walker x 128-step DIME diagnostics centered at the B16 best sampled point, varying only start radius and AIMH probability; compare finite status, movement, acceptance, max R-hat, rough ESS, and late-window R-hat. |
| veto diagnostics | missing B16 backend/result, setup dimension mismatch, nonfinite reconstructed center, artifact overwrite ambiguity, source YAML/data/model edits, zero movement, or treating 128-step chains as convergence. |
| explanatory diagnostics | per-config summary TSV, R-hat/ESS tables, start diagnostics, log-probability window summaries, and comparison with B16. |
| not concluded | No posterior validity, no final BGS code/doc, no active `lamb_cbl` repair, no full-54 model truth, no shock extraction, and no counterfactual readiness. |

Predeclared configs:

| config | walkers | steps | radius | AIMH probability | role |
| --- | ---: | ---: | ---: | ---: | --- |
| `baseline_short` | 64 | 128 | 0.04 | 0.10 | short reproduction of B16 geometry |
| `tight_radius` | 64 | 128 | 0.015 | 0.10 | tests whether local linearization/start spread is too wide |
| `wide_radius` | 64 | 128 | 0.08 | 0.10 | tests whether the chain needs broader initial support |
| `high_aimh` | 64 | 128 | 0.04 | 0.30 | tests whether more independence proposals help the ensemble geometry |

Skeptical audit:

```text
D116_A3_AUDIT_PASS_BOUNDED_METHOD_PREFLIGHT_NOT_POSTERIOR_CLAIM
```

If one config materially improves full max R-hat by at least `0.10` relative
to B16 and does not worsen late-window behavior, it may nominate a later
confirmatory method protocol. Otherwise D116 should close as a method-geometry
blocker requiring a deliberate sampler/method redesign decision.
