# D446 Phase 01 Surface Authority Decision

Date: 2026-07-06 HKT

## Verdict

```text
D446_PHASE01_FINAL_SURFACE_AUTHORITY_TRUE_BLOCKED_FOR_FULL_BGS_WITH_RESTRICTED_SURFACE_RETAINED
```

## Decision

The final full-BGS surface authority gap is not positively closed under current
evidence. It is true-blocked as a full-BGS claim by the unresolved five-object
CBL contract. The defensible surface for subsequent D446 posterior, synthetic,
regeneration, and dossier work is the restricted active-lambda paper-shadow
surface, with explicit nonclaims.

## Positive Restricted Claim

The restricted active-lambda paper-shadow surface is retained as the D446 scoped
surface because:

1. it restores a positive `lamb_cbl` parameter and source gamma prior;
2. it sets `NU_CBL=0` explicitly as a paper-shadow restriction;
3. it retains lagged old-bank CBL cashflow, the CBL AR(1) state/shock, the CBL
   observable, and the zero-nominal-liquidity-rate convention;
4. D285 gives bounded multipoint pydsge-Dynare likelihood evidence on four
   active-lambda points, with worst absolute likelihood residual about
   `0.3258014818303536` log units under the inherited tolerance.

## Full-BGS True Blocker

The full active-CBL/full-54 BGS surface is not selected because current evidence
does not resolve all five coupled CBL objects:

1. direct `lambda_CBL` effect;
2. `NU_CBL` propagation / total liquidity coefficient;
3. lagged old-bank CBL cashflow;
4. CBL AR(1) state and shock;
5. CBL observable, zero-steady-state/level convention, and prior/support
   treatment.

The mathematical reason is that the total implemented liquidity effect is not
generally the direct lambda parameter alone. D83 shows that fuller logic can
make the contemporaneous coefficient `lamb_cbl + NU_CBL`, so setting only
`lamb_cbl=0` does not implement the prose claim that liquidity has no effect.
Conversely, setting `NU_CBL=0` and retaining direct `lamb_cbl*cbl` is a coherent
restricted surface, but it is not proven equivalent to the full intended BGS
surface.

## Hypotheses Preserved

| Hypothesis | Status | Reason |
| --- | --- | --- |
| Restricted active-lambda paper-shadow | retained for scoped D446 work | Coherent restricted surface with D285 bridge evidence. |
| Full active-CBL/full-54 | true-blocked under current evidence | Needs source-backed five-object CBL repair and matched code. |
| Total-CBL/liquidity-coefficient reparameterization | extension hypothesis | Needs equivalence or model-change proof and prior/support contract. |
| No-CBL/zero-liquidity-effect branch | robustness/no-go hypothesis | Not source-faithful final BGS without narrowing decision. |

## Phase 02/03 Handoff

Posterior and synthetic validation work must be scoped to:

```text
restricted active-lambda paper-shadow surface
```

unless a future source-backed active-CBL/full-54 repair appears. Any posterior
or synthetic evidence from D246, limited B16, no-CBL, or total-CBL
reparameterization must be labeled predecessor, robustness, or extension
evidence and cannot be transferred to final full-BGS.

## Nonclaims

- No final full-BGS model recovery.
- No publication-grade posterior convergence.
- No exact structural OBC/QE/CBL effect-size validation.
- No exact Appendix I--L same-object replication.
- No proof that the published paper is wrong.

## Falsifiers / Upgrade Paths

This blocker would be reopened by:

1. a source-backed active-CBL/full-54 derivation resolving all five CBL objects;
2. package-local pydsge and Dynare implementations of that exact surface;
3. matched parameter, observable, prior, and data-window contracts;
4. bounded setup/loglike diagnostics and then posterior/synthetic gates on that
   exact selected surface.
