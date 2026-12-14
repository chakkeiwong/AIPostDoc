# Branch Report: bgs-branch-iter05-a

Date: 2026-05-15T21:20:00+08:00

Status: surrounding-closure diagnostic branch, not a corrected model.

## Purpose

This branch tests whether the dominant C.69-C.77 banking block can be connected
to witnessed surrounding equations without inventing missing real-side closure.

The branch adds only witnessed closure equations for:

- household portfolio shares;
- fiscal budget and long-bond pricing;
- capital and bond market clearing;
- QE-to-GDP measurement transformations;
- divertibility/liquidity/QE shock processes;
- Fisher/deposit return and Taylor shadow-rate source equations.

## Explicit Reduction

The branch does not reconstruct the full real-side DSGE system. It explicitly
uses exogenous driver identities for q, rk, Pi, y_gap, u, and g. This makes the
branch a microscope for surrounding financial closure, not an equilibrium DSGE
model.

## Branch Choices

- C.75: primitive/YAML-minus banker SDF sign.
- C.76: visual/YAML old-banker law.
- C.77: paper-bank-held asset base.
- lamb_b: steady parafunc parameter, not endogenous.
- C.79: YAML/primitive long-bond return equation, derived from nonlinear C.47.
- QE processes: exogenous AR(2) world consistent with the exogenous-QE branch
  when phi_qeb=phi_qek=0.

## Expected Diagnostics

- Source parse should pass.
- Timing inspection should expose that this is a forward-looking diagnostic
  slice with exogenous real-side drivers.
- Zero-placeholder residual smoke should pass only as arithmetic consistency
  at a declared placeholder point.

## Claim Limits

Passing diagnostics does not imply:

- full Dynare readiness;
- paper or YAML correctness;
- OBC runtime support;
- data/likelihood readiness;
- TFP port readiness.
