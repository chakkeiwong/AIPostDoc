# Candidate Gap-Closure Matrix

Date: 2026-06-17

## Purpose

Classify each live BGS gap by how it affects the finite candidate family and what must happen
before stronger debug or final-report claims.

Gap classes:

```text
BRANCH_DEFINING
COMMON_FULL_SYSTEM_OBLIGATION
DERIVATION_NEEDED_BEFORE_STRONG_DEBUG_CLAIM
RUNTIME_LATER_CHECK
MEASUREMENT_OR_CONVENTION_GUARD
SOURCE_BOUNDARY
```

## Matrix

| gap id | source rows | class | candidate impact | current best handling | closure action | blocks next debug contract? |
| --- | --- | --- | --- | --- | --- | --- |
| `STUCK-SDF-TIMING` | C.23, C.34, C.75; YAML line 64 | `BRANCH_DEFINING` and `SOURCE_BOUNDARY` | Defines L64 A/B and carries `L64-C` boundary. Affects all candidates through banker SDF and shadow values. | Keep `L64-A` as planning-leading, retain `L64-B`, keep `L64-C` non-executable. | Later debug contract must specify L64 success/veto and fallback policy. Source adjudication would be better but is not currently available. | no, if carried explicitly; yes, if hidden as syntax choice |
| `STUCK-L68-ASSET-BASE` | C.25, C.77; YAML line 68 | `BRANCH_DEFINING` | Defines L68 A/B. Affects entrant banker net worth and portfolio-composition exposure. | Keep `L68-A` source-static branch and `L68-B` YAML total-asset comparator. | Future debug must test whether failures are asset-base related before ad hoc repair. | no, if both branches retained |
| `STUCK-EQ8-CAPITAL-SHOCK-NORMALIZATION` | C.58, C.59; YAML lines 45/104; SW/Pfeifer comparator | `BRANCH_DEFINING` and `DERIVATION_NEEDED_BEFORE_STRONG_DEBUG_CLAIM` | Defines EQ8 A/B. Affects capital, returns, and bank shadow values. | Keep `EQ8-A` target branch and `EQ8-B` predecessor executable comparator. | Add primitive-shock versus divided-Euler-shock normalization note before any claim that EQ8-A is uniquely correct. | no for branch-preserving debug; yes for singleton claim |
| `STUCK-APPENDIX-C-TO-YAML-BOUNDARY` | C.86-C.96 and post-C.96 pointer; YAML lines 79-218 | `COMMON_FULL_SYSTEM_OBLIGATION` | Applies to all eight candidates. Missing it makes an Appendix-C-only candidate incomplete. | Round 9 static family audit completed; convert families into common candidate obligations. | Preserve or transform flex block, helpers, constraint, observables, and parafuncs in future debug contract. | yes, if omitted |
| `STUCK-LIQ-LEVEL-LOG` | C.41, C.71, C.81; liquidity process/observable rows | `MEASUREMENT_OR_CONVENTION_GUARD` and `DERIVATION_NEEDED_BEFORE_STRONG_DEBUG_CLAIM` | Not one of the eight binary dimensions, but can affect all candidates through liquidity in bank equations and CBL measurement. | Treat bank-equation liquidity as absolute zero-steady-state level deviation; treat GDP-scaled/log-like object as process/measurement side. | Future debug contract must state level-vs-GDP-ratio convention and diagnostic. | yes for CBL/liquidity debug; no for carrying candidate family |
| `STUCK-BOND-COEFF` | C.47, C.79; YAML fiscal/long-bond rows | `DERIVATION_NEEDED_BEFORE_STRONG_DEBUG_CLAIM` | Common row hazard, not currently an A/B candidate dimension. Can contaminate bond return and fiscal rows across all candidates. | Retain coefficient/name caution; YAML uses distinct fiscal coefficient and long-bond coefficient roles. | Before final model claim, compare rendered source, TeX, and YAML coefficient names/timing and patch notation contract. | no for branch-preserving debug if flagged; yes for final corrected model |
| `STUCK-EFFECTIVE-CAPITAL-NOTATION` | C.61, C.63, C.65 | `DERIVATION_NEEDED_BEFORE_STRONG_DEBUG_CLAIM` | Common notation/timing hazard across all candidates; can interact with EQ8 and C62. | Distinguish installed capital, effective capital services, and utilization-adjusted capital in notation. | Add notation dependency map linking C.59, C.61, C.62, C.63, C.65 before strong debug interpretation. | no for initial debug if carried; yes for capital-return/capital-law claim |
| `STUCK-C62-CAPITAL-RETURN-DERIVATION` | C.62 | `DERIVATION_NEEDED_BEFORE_STRONG_DEBUG_CLAIM` | Common row hazard across all candidates; interacts with EQ8 and bank asset returns. | Round 7 derivation package clarifies row but does not make it branch-truth certified. | Future debug contract must state C62 timing convention and link to effective capital and lagged q. | yes for strong capital-return debug claims; no for contract creation |
| `STUCK-BGS-DEPOSIT-RISKPREMIUM-SCALING` | C.52-C.54 | `MEASUREMENT_OR_CONVENTION_GUARD` | Common scaling/notation hazard; can affect Euler/Fisher/deposit bridge across all candidates. | Treat as notation/scaling risk, not a branch truth. | Add compact substitution/scaling note before final debug report or empirical measurement claim. | no for branch-preserving debug if flagged |
| `STUCK-GI-Q1` | GI step 5 / OccBin terminal recursion | `RUNTIME_LATER_CHECK` and `DERIVATION_NEEDED_BEFORE_STRONG_METHOD_CLAIM` | Does not alter eight BGS structural candidates directly; affects OBC method explanation. | Not fatal for BGS deterministic spell explanation, but weak for full GI method coverage. | Add regime-dependent first-period `Q_1` formula if method chapter claims full GI coverage. | no for candidate contract; yes for full OccBin method chapter claim |

## Closure Priorities

| priority | gaps | reason |
| --- | --- | --- |
| P0 before any debug contract | `STUCK-APPENDIX-C-TO-YAML-BOUNDARY` as common obligations | Without this, runtime can debug an incomplete Appendix-C-only system. |
| P1 inside debug contract header | `STUCK-SDF-TIMING`, `STUCK-L68-ASSET-BASE`, `STUCK-EQ8-CAPITAL-SHOCK-NORMALIZATION` | These define the finite candidate portfolio and fallback policy. |
| P1 before strong branch/capital claims | `STUCK-C62-CAPITAL-RETURN-DERIVATION`, `STUCK-EFFECTIVE-CAPITAL-NOTATION` | These determine whether EQ8 and asset-return rows are interpreted correctly. |
| P2 convention/measurement guards | `STUCK-LIQ-LEVEL-LOG`, `STUCK-BGS-DEPOSIT-RISKPREMIUM-SCALING`, `STUCK-BOND-COEFF` | These can mislead final interpretation but can be carried visibly into an initial branch-preserving debug contract. |
| P3 method exposition | `STUCK-GI-Q1` | Needed for full OccBin derivation completeness, not for selecting the current candidate family. |

## Matrix Verdict

```text
GAPS_CLASSIFIED_FOR_CANDIDATE_DELTA_CONTRACT
BRANCH_DEFINING_GAPS_CARRIED
POST_C96_COMMON_OBLIGATIONS_PROMOTED_TO_DEBUG_PRECONDITIONS
REMAINING_DERIVATION_AND_CONVENTION_GAPS_NAMED
NO_GAP_CLOSED_BY_RUNTIME_OR_BRANCH_TRUTH_CLAIM
```

