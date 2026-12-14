# BANK-SG300-127: C.71 Global Admission Boundary

Selected node: `CH-BANK-C71-REWRITE-PROOF-02`
Primary node: `BANK-SG300-C71-C76`
Operation type: `hypothesis_world_pruning_operation`
Target chapter: Banking mechanism
Review target: `node_execution`

## Research Question

What remains missing before the locally certified C.71 incentive-constraint expansion can be admitted
as part of a full banking chapter package?

## Admitted Local Claim

C.71 is locally coefficient-derived under the stated first-order expansion convention:

- asset price and quantity variables are log deviations around nonzero steady states;
- central-bank liquidity `L_t^q` is an absolute deviation because its steady state is zero;
- hatted value coefficients multiply level steady-state coefficients;
- output-normalized YAML objects are used after the local expansion.

## Boundary Table

| Gate | Status | Why it still matters |
| --- | --- | --- |
| primitive FOC source | `admitted_local` | C.27-C.33 support the FOC objects. |
| coefficient grouping | `proved_local` | OP-126 re-certified the algebraic grouping. |
| timing consistency with branch `.mod` files | `blocked` | local proof does not prove every branch uses identical state timing. |
| CBL scaling convention | `blocked` | `L_t^q`, `cbl`, output normalization, and `Y` scaling must be checked across paper/YAML/branch files. |
| interaction with C.75 settlement | `blocked` | C.71 can hold locally while C.75 sign/source remains branch-dependent. |
| interaction with C.77 new-banker entry law | `blocked` | local C.71 does not decide paper bank-held versus YAML aggregate entry assets. |

## Pruned Shortcut

The shortcut world `C71_LOCAL_STATIC_FOC_IMPLIES_GLOBAL_BANKING_ACCEPTANCE` is pruned. It is too
strong because it ignores CBL scaling, state timing, and adjacent C.75/C.77 branch dependencies.

## Chapter Readiness Delta

The banking chapter can cite C.71 as a refreshed local proposition. A full banking chapter remains
partial until the blocked gates are either closed or explicitly parked in the final synthesis.
