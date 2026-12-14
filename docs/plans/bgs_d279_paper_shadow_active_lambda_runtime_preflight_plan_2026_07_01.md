# BGS D279 Paper-Shadow Active-Lambda Runtime Preflight Plan

Date: 2026-07-01

## Objective

Test the closest paper-faithful active-CBL candidate after D278:

```text
paper-shadow equations from D246
+ source gamma prior restored for lambda_CBL
+ package-local pydsge/Dynare one-point bridge and lambda profile
```

D279 is not a posterior or final-replication run.  It asks whether the D246
paper-shadow surface can be promoted from fixed `lambda_CBL=0.149` to an
estimated `lambda_CBL` candidate without breaking the pydsge/Dynare bridge or
showing immediate boundary collapse.

The endpoint is one of:

```text
D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_PASS_CANDIDATE_NOMINATED
D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_BOUNDARY_OR_BRIDGE
D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the paper-shadow reading of the BGS CBL block support an active estimated `lambda_CBL` surface, or does the best paper-faithful active lane immediately collapse to fixed/boundary behavior? |
| baseline/comparator | D246 fixed `lambda_CBL=0.149` paper-shadow bridge; D258 restricted posterior diagnostic; D278 prior/support contract. |
| primary pass criterion | Package-local pydsge setup/loglike finite, Dynare parser and one-point objective finite, pydsge-Dynare likelihood residual under the inherited D246 tolerance at the fixed-low point, and a finite lambda profile that does not dominate at the smallest profiled boundary point. |
| veto diagnostics | Missing prior/mode mapping after reactivating `lambda_CBL`; pydsge nonfinite log probability; Dynare parser/objective failure; bridge residual larger than tolerance; profile optimum at the smallest lambda point by more than 1 log unit over the fixed-low point. |
| explanatory diagnostics | Raw log probability, likelihood, prior, lambda-profile table, prior dimension change relative to D246, hashes of package-local YAML/MOD/MAT artifacts. |
| what will not be concluded | No posterior convergence, no final BGS truth, no exact OBC validation, no headline QE/CBL replication, no paper-error claim, and no source-code edit. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d279_paper_shadow_active_lambda_runtime_preflight_2026_07_01/`. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| `NU_CBL=0` and incentive row `lambda_CBL*cbl` | D244/D246 paper-shadow reading | Closest paper-faithful repair that does not invent a total-coefficient model change | Paper-shadow reading could still be too weak or wrong | Contract validation checks exact YAML/MOD deltas | reviewed hypothesis |
| Restore source `lambda_CBL` gamma prior `[gamma,3.0,3.0]` | original author YAML | Tests active lambda under the source prior rather than a new total-coefficient prior | Gamma prior has no boundary mass and may be inappropriate if likelihood wants zero | lambda profile and boundary veto | baseline/hypothesis |
| Start at D246 fixed-low value `0.149` | BGS reported low value and D246 bridge | Keeps one-point bridge comparable to the restricted surface | A pass at one point may hide posterior collapse | profile includes near-boundary and larger values | warm start |
| D246 likelihood residual tolerance `1.0` | D246 same-surface bridge contract | Maintains the established bridge threshold | Tolerance may be too loose for final science | residual reported, not used as final replication proof | inherited diagnostic |
| Bounded no-optimizer/no-MCMC Dynare run | D246 runtime preflight | Prevents an optimization artifact from masquerading as model validity | No posterior or mode evidence | nonclaims and follow-up gates | diagnostic only |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D279 starts from D246, the only passed paper-shadow pydsge/Dynare bridge. |
| proxy metric drift | PASS: finite one-point/profile diagnostics can nominate only a candidate surface, not final replication. |
| missing stop conditions | PASS: close verdicts distinguish bridge, boundary, and implementation blockers. |
| unfair comparison | PASS: D246 fixed-low remains the explicit comparator; active lambda is not compared to unrelated surfaces. |
| hidden assumption | PASS: source gamma prior is stated as a hypothesis, not as a reviewed final posterior contract. |
| stale context | PASS: D276-D278 blockers are incorporated. |
| irrelevant artifacts | PASS: outputs directly answer whether an active paper-shadow lambda surface is runtime eligible. |

Audit verdict:

```text
D279_PLAN_AUDIT_PASS_BOUND_ACTIVE_LAMBDA_BEFORE_POSTERIOR
```

## Work Order

1. Create package-local copies of D246 YAML/data and D246 runtime `.mod`.
2. Patch the YAML to restore `lamb_cbl: [gamma,3.0,3.0]` in the prior while
   retaining `NU_CBL=0` and `lambda_CBL*cbl`.
3. Patch the Dynare `.mod` to restore the source `lamb_cbl` prior row and
   write a matching mode file with `lambda_CBL=0.149`.
4. Run pydsge setup/loglike and a bounded lambda profile.
5. Run Dynare parser, one-point objective, and prior decomposition.
6. Classify the result and write phase result, node card, gap ledger, and
   senior-PI readout.

## Forbidden

- Source YAML/data/model edits.
- Optimizer or posterior/MCMC.
- Treating active-lambda preflight as final BGS replication.
- OBC/effect-size/headline replication claims.
- Paper-error claims.

## Close Conditions

```text
D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_PASS_CANDIDATE_NOMINATED
D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_BOUNDARY_OR_BRIDGE
D279_PAPER_SHADOW_ACTIVE_LAMBDA_PREFLIGHT_BLOCKED_IMPLEMENTATION
```
