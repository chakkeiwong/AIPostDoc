# BGS D391 Appendix L Source-Led Model Construction Plan

Date: 2026-07-03 HKT

## Phase Objective

D391 continues the Appendix I--L same-object frontier after D389 by working on
the live Appendix L blocker.  It does not run pydsge or Dynare.  Its job is to
turn the D307 no-run constructibility certificate into a constructive
source-led model-building contract for the borrowing-household/private-loan
extension.

The endpoint is one of:

```text
D391_APPENDIX_L_D392_SEED_AUTHORIZED_BY_SOURCE_CONTRACTS
D391_APPENDIX_L_SOURCE_CONTRACTS_PARTIAL_STEADY_STATE_OR_OBSERVABLE_BLOCKER
D391_APPENDIX_L_SOURCE_CONTRACTS_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Does official Appendix L, combined with the captured benchmark YAML, contain enough information to authorize a package-local Appendix L executable seed in D392? |
| baseline/comparator | Official RES Appendix L text, D307 Appendix L equation inventory and missing-contract ledger, captured `bgs_rnk_exo.yaml`, and the D389 Appendix I--L route consolidation. |
| primary criterion | Produce source-led contracts for variables/states/controls, equation blocks, steady-state/parafunc additions, observables/data, priors/test vectors, and a runtime gate.  D392 runtime is authorized only if all hard contracts are closed without invented equations or measurement data. |
| veto diagnostics | Inventing borrower debt scale, private-loan balance-sheet shares, a BAA/mortgage observable column, or pydsge priors without source/code evidence; treating Appendix L posterior table prose as equations; running pydsge/Dynare before the contracts close; treating a local seed as same-object posterior or Figure L.21 replication. |
| explanatory diagnostics | Which Appendix L equations map to benchmark YAML replacements/additions; which steady-state algebra follows from Appendix L plus benchmark bank algebra; which contracts remain source-omitted; and whether the next phase is executable seed authoring or deeper source/literature inspection. |
| not concluded | No Appendix L posterior replication, Table L estimates replication, Figure L.21 replication, BGS paper-error claim, structural QE/CBL effect-size validation, or final full-BGS truth claim. |
| preserved artifact | D391 package with TSV contracts, runtime gate, node cards, phase result, senior-PI readout, and master-program entry. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Appendix L source controls the construction | Official RES Appendix L and D307 verdict | Prevents blind model authoring from benchmark-only code | Source may omit needed level objects | Contract rows must distinguish source-derived, benchmark-derived, and missing | reviewed default |
| Captured `bgs_rnk_exo.yaml` is the executable comparator | D307/D389 public-code route | It is the closest captured running object and exposes bank steady-state algebra | It may not be the private Appendix L implementation | Every mapping is labeled comparator-only, not author-code truth | baseline comparator |
| Bank steady-state extension may use benchmark algebra | Appendix L L.7--L.23 structurally extend benchmark bank block | This is the closest delta move from an executable model | Could overfit if Appendix L used hidden author normalizations | Flag every added share and leverage identity that lacks direct source text | hypothesis |
| Observable contract is hard-gated | Appendix L says Moody's BAA spread, while benchmark YAML has `GZSpread` from existing spread object | Measurement mismatch can invalidate posterior replication | A local seed may parse but not estimate the same object | Separate measurement-equation status from model-equation status | reviewed default |
| Runtime is not attempted in D391 | D307 no-run result and source-led construction objective | Keeps this phase from producing a pseudo-model | Could delay a feasible seed | Runtime gate must say exactly what would authorize D392 | reviewed safety default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from official Appendix L plus D307, not stale candidate trees. |
| proxy promotion | PASS: contract closure can authorize only D392 package-local seed authoring, not posterior or figure replication. |
| missing stop condition | PASS: close with explicit D392 authorization or exact blocker rows. |
| hidden assumptions | PASS: source-derived, benchmark-derived, and local-hypothesis rows must be labeled. |
| artifact irrelevance | PASS: every output table targets one D307 missing contract. |
| premature runtime | PASS: runtime commands are forbidden in this phase. |

Audit verdict:

```text
D391_PLAN_AUDIT_PASS_APPENDIX_L_SOURCE_LED_CONSTRUCTION
```

## Work Order

1. Read D307 equation inventory, source-to-code delta, missing-contract ledger,
   Table L parameter map, official Appendix L text, and captured benchmark YAML.
2. Build a variable/state/control contract for borrower and private-loan
   objects, including aggregate split implications.
3. Build an equation-block contract for L.1--L.23, specifying YAML add/replace
   targets and whether linearized rows are source-present or must be derived.
4. Build a steady-state/parafunc contract that separates source-given
   parameters, benchmark-derived algebra, and missing normalization/data needs.
5. Build an observable/data contract for the Moody's BAA/private-loan spread
   statement and the existing `GZSpread` observable.
6. Build a prior/test-vector contract for `chi`, `ppremium`, `xi`, `kappa_p`,
   and any needed derived objects.
7. Build a runtime gate that either authorizes D392 package-local seed drafting
   or blocks it with precise source-backed missing objects.
8. Write a node card, phase result, senior-PI readout, and master-program patch.

## Allowed

- Package-local scripts and contract artifacts.
- Source/code inspection of existing project-local files.
- Master-program/report patches if the Appendix L status materially changes.

## Forbidden

- Source YAML/data/model edits.
- pydsge/Dynare runtime, MCMC, posterior sampling, or counterfactuals.
- Blind local equations not traced to Appendix L, benchmark algebra, or an
  explicitly labeled hypothesis.
- Final BGS truth, paper-error, exact Appendix L posterior/table/figure,
  structural QE effect-size, or publication-grade claims.
