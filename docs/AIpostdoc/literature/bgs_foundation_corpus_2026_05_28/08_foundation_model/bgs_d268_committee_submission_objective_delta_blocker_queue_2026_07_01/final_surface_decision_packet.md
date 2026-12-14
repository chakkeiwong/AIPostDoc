# D268 Lane 4 Final-Surface Decision Packet

Date: 2026-07-01

## Question

Can the current evidence select a final full-BGS model surface, or only a
restricted committee-report surface?

## Decision

The current committee package can select a restricted surface of record:
D246 paper-shadow. It cannot select a final full-BGS surface.

D246 paper-shadow is a legitimate restricted report target because it passes a
bounded pydsge setup/log-likelihood preflight, has a one-point Dynare bridge,
improves the same-mode pydsge likelihood relative to limited B16, and has
bounded posterior-diagnostic and synthetic-code-bridge evidence. It is not a
final BGS model because the active central-bank-liquidity block remains a
source-backed model-design boundary.

## Evidence Compared

| evidence source | status | committee implication |
| --- | --- | --- |
| D242 active-CBL five-object contract | validated with `PASS`; all five CBL objects have source/code anchors; seven hypothesis nodes classified | active liquidity/full-BGS cannot be restored by a blind optimizer or sampler tweak |
| D246 paper-shadow runtime preflight | pydsge likelihood `-943.1353458414603`; Dynare-implied likelihood `-943.1857861069525`; absolute residual `0.05044026549217051` | restricted paper-shadow surface is mechanically eligible as a validation target |
| D247 candidate comparison | D246 improves same-mode pydsge likelihood by `9.655754053272403` log units versus limited B16; Dynare-implied gain `9.658800000000156` | D246 supersedes limited B16 as the restricted committee surface, with limited B16 retained as predecessor evidence |
| D255 accepted-equivalent synthetic standard | `PASS_WITH_LIMITS`; applies only to restricted D246 `0.15`-amplitude accepted-equivalent code bridge | synthetic blocker is narrowed for restricted D246, not full-BGS |
| D258 two-replicate posterior diagnostic | two finite moving D246 chains; acceptance fractions `0.2036` and `0.2021`; best-log-probability spread `0.475`; watched median spread `0.3442` pooled SD | posterior evidence supports restricted D246 with limits, not publication-grade convergence or active-liquidity validation |
| D260 committee scope pass | D176 report readable as restricted D246 committee candidate with nonclaims | report scope remains restricted unless full-BGS gates are rerun |

## Why Active Liquidity Remains Open

The source/code evidence makes active central-bank liquidity a five-object
contract, not a single scalar-parameter problem. A full-BGS candidate must say
what it does to:

1. the contemporaneous bank-incentive CBL term;
2. the lagged old-bank CBL cashflow;
3. the CBL AR(1) state process;
4. the CBL observable and measurement equation;
5. the `NU_CBL` recursion and the prior/support for `lamb_cbl`.

The implementation uses `lamb_cbl + NU_CBL` in the contemporaneous incentive
coefficient. Under the audited calibration cited by D242, setting
`lamb_cbl = 0` leaves a total implemented CBL coefficient of about `1.3149`;
the value that would zero the total coefficient is about `-1.3007`, outside
the nonnegative gamma-prior support. Therefore a positive-liquidity or
zero-liquidity full-BGS model requires a written model-design decision before
runtime can be treated as scientific evidence.

## Current Surface Hierarchy

1. Restricted committee surface of record: D246 paper-shadow.
2. Predecessor bridge evidence: limited B16/D139A.
3. Full-BGS candidate: not selected.
4. Active-liquidity/full-BGS branch: blocked pending a source-backed
   five-object CBL candidate and rerun gates.
5. No-CBL or removed-observable branches: robustness or model-change targets,
   not main Section 5 BGS targets unless the estimand is explicitly changed.

## Required Evidence To Supersede D246

A future full-BGS surface can supersede D246 only after it supplies:

1. a five-object CBL node card with source/code/equation support;
2. package-local pydsge and Dynare implementations of the same declared
   surface;
3. setup/log-likelihood and objective-accounting diagnostics;
4. posterior diagnostics for that surface;
5. exact OBC validation or a reviewed approximation standard for official
   masks;
6. structural effect-size validation;
7. independent regeneration from inputs to quantities;
8. synthetic-data or known-truth validation appropriate to the final claim.

## Nonclaims

This packet does not claim final BGS recovery, active-CBL repair, posterior
convergence, exact OBC validation, proof that liquidity effects are zero, or
that the published paper is wrong. It only settles the current scope: D246 is
the restricted committee-package surface; full-BGS remains open.
