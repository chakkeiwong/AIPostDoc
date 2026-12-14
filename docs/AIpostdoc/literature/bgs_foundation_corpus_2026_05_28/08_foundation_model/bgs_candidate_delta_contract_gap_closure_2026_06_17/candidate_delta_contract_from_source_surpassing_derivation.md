# BGS Candidate-Delta Contract From Source-Surpassing Derivation

Date: 2026-06-17

## Plain-English Contract

We do not yet have the final BGS model.

We do have a finite candidate family and a much better mathematical baseline than before. The
source-led derivation chapter now explains the GK/SW/OccBin/Boehl/BGS stack, and Round 9 showed
that the printed BGS appendix is not the full implemented system. The YAML witness adds a flex
system, measurement equations, helper premia/leverage/growth rows, OBC constraint surface, and
steady-state/parafunc formulas.

That changes the next frontier. The right next object is not another broad search and not immediate
debugging. It is a contract that says what every surviving candidate must carry before any later
runtime/debug result can be interpreted.

## Board State Consumed

| item | current status |
| --- | --- |
| source-led derivation chapter | 85-page PDF exists with GK, SW/Pfeifer, OccBin, Boehl/OBC, and BGS delta material |
| live per-node derivation package | C75, C77/L68, C79, EQ8/C59, liquidity level/log, C62, and post-C.96 YAML boundary nodes exist |
| finite candidate family | 8 candidates from `L64 A/B x L68 A/B x EQ8 A/B` |
| planning-leading candidate | `cand_l64a_l68a_eq8a` |
| first ladder | all 8 pass parser, `resid(1)`, `steady`, `check`, and `model_diagnostics` |
| branch truth | not certified |
| `L64-C` | source-boundary item only, not an executable candidate |
| post-C.96 witness map | static YAML witness-family audit complete with limits |

## Candidate Family Contract

The finite executable candidate set remains:

| candidate | L64 branch | L68 branch | EQ8 branch | contract status |
| --- | --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | `L64-A` official-code/Euler negative deposit-return branch | `L68-A` bank-held asset base | `EQ8-A` BGS/YAML capital-law factor | planning-leading, not truth-certified |
| `cand_l64a_l68a_eq8b` | `L64-A` | `L68-A` | `EQ8-B` SW/Pfeifer no-factor comparator | retained high-rank comparator |
| `cand_l64a_l68b_eq8a` | `L64-A` | `L68-B` YAML total-asset comparator | `EQ8-A` | retained high-rank comparator |
| `cand_l64a_l68b_eq8b` | `L64-A` | `L68-B` | `EQ8-B` | retained comparator |
| `cand_l64b_l68a_eq8a` | `L64-B` printed positive/source-stress branch | `L68-A` | `EQ8-A` | retained high-rank comparator |
| `cand_l64b_l68a_eq8b` | `L64-B` | `L68-A` | `EQ8-B` | retained comparator |
| `cand_l64b_l68b_eq8a` | `L64-B` | `L68-B` | `EQ8-A` | retained comparator |
| `cand_l64b_l68b_eq8b` | `L64-B` | `L68-B` | `EQ8-B` | retained comparator |

The source-boundary item remains:

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
```

It is not a ninth executable candidate unless a precise source equation or explicitly authorized
parameterized branch contract is produced.

## Branch Dimension Contract

| dimension | human issue | leading branch | retained alternative | candidate impact | closure before stronger claim |
| --- | --- | --- | --- | --- | --- |
| L64 / C.75 banker SDF | Deposit-return timing/sign differs between printed source stress and public YAML/code witness. | `L64-A` because official/public YAML and Euler/timing evidence support the negative lagged `rd(-1)` row. | `L64-B` printed positive branch; `L64-C` source/timing boundary. | Changes banker SDF and downstream shadow-value rows C.72-C.74. | Keep A/B candidates; carry C as non-executable boundary; do not certify branch truth without source adjudication or debug evidence contract. |
| L68 / C.77 new-bank net worth | New bankers may enter with bank-held assets or total economy-wide asset stocks. | `L68-A` because C.25/C.77 source-static reading favors bank-held `kb,bb`. | `L68-B` because YAML line 68 uses total `k,b`. | Changes entrant net worth and whether household/central-bank portfolio composition enters the bank block. | Keep A/B candidates; check future debug results against asset-market-clearing and QE holdings. |
| EQ8 / C.59 capital law | BGS/YAML include the investment-shock factor; SW/Pfeifer executable comparator omits it. | `EQ8-A` because target BGS source/YAML use the factor. | `EQ8-B` SW/Pfeifer no-factor comparator. | Changes installed capital, marginal product, return on capital, and bank shadow values. | Keep A/B candidates; separate primitive investment shock from divided Euler-shock normalization before final claim. |

## Common Full-System Obligations Added By Round 9

These obligations apply to every candidate. They are not new branches by themselves.

| obligation | source witness | why every candidate must carry it | later debug implication |
| --- | --- | --- | --- |
| flex-price/flex-wage block | YAML lines 79-107 | The output gap is `y - yf`, so a sticky-only Appendix C copy cannot define the policy rule's output-gap term. | Candidate contract must include or explicitly transform the flex block before policy-rule debug claims. |
| helper premia, leverage, growth, aggregate-QE rows | YAML lines 109-120 and 135-136 | Observables and diagnostics depend on derived loan/bond spreads, leverage, growth, and aggregate QE. | Debug logs must not treat helper rows as harmless names; they determine measurement objects. |
| OBC constraint surface | YAML lines 143-144 plus OccBin/Boehl method layer | `r = rn` under a constraint is an implementation surface, not the whole mathematical ZLB max relation. | Runtime work must state solver/method semantics before interpreting ZLB results. |
| observables | YAML lines 146-157 | BGS empirical objects, FFR, QE stocks, CBL, and GZ spread are outside printed structural Appendix C. | Empirical or measurement claims require separate observable/data contract. |
| steady-state/parafunc normalizations | YAML lines 159-218 | Normalizations define bank value coefficients, ratios, liquidity shadow values, and QE root mappings. | Debug contracts must decide which formulas are copied, transformed, or treated as initialization witnesses. |
| parameters, covariances, priors | YAML lines 220-376 | Numerical choices affect later estimation and shock scales. | Sidecar only for now; not a structural correctness proof. |

## Debug-Precondition Contract

A later debug contract may start from `cand_l64a_l68a_eq8a` only if it states all of the following:

| precondition | required content |
| --- | --- |
| branch carry-forward | list all 8 candidates and explain why only one is debugged first |
| fallback policy | specify when a failure returns to `L64-B`, `L68-B`, or `EQ8-B` rather than ad hoc edits |
| `L64-C` policy | keep as source-boundary, not executable, unless a precise source equation is found |
| post-C.96 common obligations | preserve or explicitly transform flex block, helpers, constraint surface, observables, and parafuncs |
| CBL convention | state level/GDP-ratio/old-bank scaling convention and diagnostic |
| OBC/ZLB method semantics | state constrained object, bind/relax semantics, and method source |
| YAML witness boundary | label YAML as target/code witness, not oracle |
| non-claims | no branch truth, singleton model, BGS correctness, executable readiness, or runtime readiness from contract existence |

## What This Contract Closes

This contract closes the gap:

```text
The source-surpassing derivation and Round 9 YAML audit had not yet been folded into the finite
candidate family.
```

It does not close:

```text
which candidate is the final BGS model
whether the planning-leading candidate is correct
whether the OBC/ZLB implementation works
whether observables match data
whether a runtime model is debugged
```

## Contract Verdict

```text
BGS_CANDIDATE_DELTA_CONTRACT_CREATED_WITH_LIMITS
EIGHT_CANDIDATES_RETAINED
PLANNING_LEADING_CANDIDATE_RETAINED_WITH_LIMITS
POST_C96_FULL_SYSTEM_WITNESSES_ADDED_AS_COMMON_CONTRACT_REQUIREMENTS
L64C_RETAINED_AS_SOURCE_BOUNDARY
NOT_FINAL_BGS_MODEL
NO_RUNTIME_OR_YAML_OR_MOD_AUTHORIZATION
```

