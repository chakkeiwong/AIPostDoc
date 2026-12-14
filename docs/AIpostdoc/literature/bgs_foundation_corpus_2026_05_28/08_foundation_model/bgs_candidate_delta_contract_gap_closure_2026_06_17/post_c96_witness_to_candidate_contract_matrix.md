# Post-C.96 Witness-To-Candidate Contract Matrix

Date: 2026-06-17

## Purpose

Round 9 showed that BGS Appendix C.22-C.96 is not the full system. This matrix turns the
post-C.96 YAML witness families into explicit obligations for every candidate in the eight-member
finite family.

YAML witness status:

```text
TARGET_CODE_WITNESS_NOT_ORACLE
BYTE_IDENTICAL_LOCAL_AND_STORED_PUBLIC_YAML_COPIES
STATIC_WITNESS_FAMILY_MAP_ONLY
```

## Candidate Coverage Rule

Every row below applies to all candidates:

```text
cand_l64a_l68a_eq8a
cand_l64a_l68a_eq8b
cand_l64a_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8a
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8a
cand_l64b_l68b_eq8b
```

## Witness Matrix

| witness family | YAML lines | Appendix C relation | candidate contract obligation | candidate-specific branch interaction | debug failure if omitted |
| --- | ---: | --- | --- | --- | --- |
| declarations and constrained variable | 7-10 | not printed as equations | Declare full variable universe and constrained object `r`; preserve constrained-rate status separately from notional rate `rn`. | interacts with OBC/ZLB guard, not L64/L68/EQ8 branch. | A model may conflate notional and actual rate or hide the constraint. |
| sticky macro rows | 14-49 | mostly C.52-C.68 | Preserve SW/BGS sticky macro backbone and row-local BGS notation; carry EQ8 factor/no-factor branch. | directly interacts with EQ8 A/B and C62/effective-capital notation. | Debug may attribute capital-return failure to bank block instead of capital-law mismatch. |
| banking rows | 50-68 | C.69-C.77 | Preserve bank FOC, shadow values, SDF, net-worth, new-bank rows with L64/L68 metadata. | directly defines L64 A/B and L68 A/B. | Debug may silently choose source/code branch and lose finite-family honesty. |
| fiscal and market clearing | 70-77 | C.78-C.83 plus level rows | Preserve fiscal, long-bond return, and asset-market-clearing identities with coefficient caution. | interacts with L68 because total vs bank-held assets matter only when market-clearing/QE holdings are visible. | Candidate may pass local bank equations while violating portfolio accounting. |
| flex-price/flex-wage block | 79-107 | post-C.96 material | Add as common candidate requirement; output gap must be defined by frictionless comparison object `yf`. | interacts with EQ8 because flex capital law also carries factor/no-factor issue. | Policy rule output-gap term becomes undefined or arbitrary. |
| helper premia, leverage, growth, aggregate QE | 109-120 and 135-136 | mostly not printed as numbered C rows | Preserve derived diagnostic and measurement helper equations. | common to all candidates; branch effects can appear through return/spread definitions. | Observables such as GZ spread or leverage are not interpretable. |
| shock and QE/policy rows | 122-141 | C.86-C.96 and policy rows | Preserve notional rate `rn`, constrained actual rate `r`, QE rules, liquidity process, and shock rows. | common guard; liquidity/CBL convention remains open. | ZLB/QE policy dynamics become detached from source witness. |
| constraint surface | 143-144 | implementation-facing, not full max equation | Treat `r = rn` under constraint as an OBC implementation surface requiring method semantics. | common to all candidates. | A solver result could be overread as a mathematical ZLB proof. |
| observables | 146-157 | post-C.96 material | Preserve measurement rows as observables, not primitive structural equilibrium conditions. | branch effects can flow through returns, QE stocks, CBL, and `GZSpread`. | Empirical or measurement debug lacks target object. |
| steady-state/parafunc formulas | 159-218 | post-C.96 material | Classify as normalization/init/steady-state witnesses; decide copy/transform/no-proof status before debug. | branch pressure on L64/L68/liquidity shadow values and bank value coefficients. | Candidate may debug against arbitrary initialization or inconsistent ratios. |
| parameters, covariances, priors | 220-376 | outside structural appendix | Keep as numerical/estimation sidecar unless a later estimation contract is authorized. | no immediate L64/L68/EQ8 branch definition. | Later empirical claims may use wrong priors or scales; not a structural debug blocker now. |

## Candidate Contract Translation

For a future branch-preserving debug contract, each candidate row must include:

| contract field | required value |
| --- | --- |
| `branch_vector` | one of `L64 A/B`, `L68 A/B`, `EQ8 A/B` |
| `post_c96_flex_block_status` | copied, transformed with derivation note, or explicitly blocked |
| `post_c96_helper_status` | copied or transformed; observables depending on helpers named |
| `obc_constraint_surface_status` | method semantics stated; no max/ZLB proof inferred from YAML row alone |
| `observable_status` | measurement rows classified as observables with no empirical claim |
| `parafunc_status` | steady-state formulas copied/transformed/blocked with source witness label |
| `yaml_authority` | `TARGET_CODE_WITNESS_NOT_ORACLE` |

## Matrix Verdict

```text
POST_C96_WITNESS_FAMILIES_MAPPED_TO_ALL_EIGHT_CANDIDATES
FLEX_OUTPUT_GAP_OBLIGATION_BLOCKS_APPENDIX_C_ONLY_DEBUG
OBSERVABLE_AND_PARAFUNC_OBLIGATIONS_ADDED
YAML_AUTHORITY_BOUNDARY_RETAINED
NO_RUNTIME_READINESS_CLAIM
```

