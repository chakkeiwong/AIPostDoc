# D446 Phase 02 Posterior Target Manifest

Date: 2026-07-06 HKT

## Target Surface

The Phase 02 posterior target is the restricted active-lambda paper-shadow
surface selected for scoped D446 work by Phase 01.

This means:

1. `lamb_cbl` is active and positive under the source gamma prior.
2. `NU_CBL=0` is imposed as an explicit paper-shadow restriction.
3. The CBL AR(1) state/shock, lagged old-bank CBL cashflow, CBL observable,
   and zero nominal liquidity-rate convention are retained.
4. D285 pydsge-Dynare likelihood parity is available only for this restricted
   surface and cannot be transferred to the unresolved full active-CBL/full-54
   surface.

## Claim Levels Considered Before Runtime

| Claim level | D446 decision | Reason |
| --- | --- | --- |
| Publication-grade posterior convergence | true-blocked under current evidence | D289 and D386 veto this level: the captured author sampler has adverse split-chain diagnostics, and ridge-spread chains do not collapse along the active-lambda ridge. |
| Bounded posterior diagnostic | supported with limits | D282 gives two finite moving active-lambda replicates and D289/D386 give bounded sampler/ridge diagnostics. |
| Ridge-aware posterior-functional standard | accepted as the D446 report standard | Posterior statements may be made only as ridge-aware diagnostics or candidate-surface functional evidence, with explicit nonclaims about full convergence and final full-BGS truth. |

## Evidence Boundary

D446 Phase 02 does not run a new long chain. The evidence contract already
contains a veto against promoting short or wrong-surface chains. D383-D386 show
that the right next scientific object is the ridge/nonidentification standard,
not another unbounded sampler.

## Nonclaims

- No publication-grade posterior convergence.
- No final full-BGS posterior.
- No proof that the published paper is wrong.
- No transfer of posterior evidence to the unresolved full active-CBL/full-54
  surface.
