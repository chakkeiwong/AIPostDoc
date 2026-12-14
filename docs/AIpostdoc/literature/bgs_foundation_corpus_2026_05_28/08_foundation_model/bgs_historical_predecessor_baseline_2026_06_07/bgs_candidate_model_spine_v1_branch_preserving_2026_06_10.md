# BGS Candidate Model Spine v1: Branch-Preserving No-Run Spine

Date: 2026-06-10

Plan:

```text
docs/plans/bgs_post_node_package_branch_preserving_spine_plan_2026_06_10.md
```

## Verdict

```text
BRANCH_PRESERVING_NO_RUN_CANDIDATE_SPINE_V1_CREATED
WRITE_BRANCH_PRESERVING_NO_RUN_SPINE_SELECTED_AFTER_NODE_PACKAGE
NO_SINGLETON_BGS_MODEL
NO_MODEL_FILE_OR_RUNTIME_AUTHORIZATION
```

This document supersedes `bgs_candidate_model_spine_v0.md` as the current no-run spine planning
surface. It does not supersede the underlying source packages, node derivations, row-level table, or
non-claims.

## What Changed From v0

| item | v0 status | v1 status |
| --- | --- | --- |
| node substrate | line 64, line 68, and EQ8 referred to older static diagnostics | consumes `node_derivations_2026_06_09/` as the branch package |
| next action | still pointed toward already-completed direct-holdings/liquidity/readiness steps in places | selector chooses branch-preserving no-run spine writing |
| line 64 | unresolved but not fully branch-packaged | unresolved with explicit `L64-A`, `L64-B`, and `L64-C` branch worlds |
| line 68 | source-favored bank-held branch with YAML comparator | same, now tied to node derivation/card |
| EQ8 | source-favored coefficient with SW executable comparator | same, now tied to node derivation/card and dormant status |
| demoted blocks | mixed across old spine/readiness records | SW macro and household direct holdings are baseline substrate; `cbl`, QE observables, OBC/ZLB, empirical layer are guards/flags |

## Candidate Spine In One Sentence

The current best BGS no-run spine is a SW2007/Pfeifer macro backbone plus GK2011/GK2013 constrained
bank/QE mechanism with BGS liquidity, QE, shock, observable, and ZLB/OBC target deltas; it carries
source-favored EQ8 and line-68 branches, carries line 64 as an unresolved three-world branch, and
defers all model-file, YAML, pydsge/Dynare, and empirical work.

## Node-Package Consumption

| live node | package artifact | v1 spine use |
| --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `node_derivations_2026_06_09/BGS-NODE-L64-C75-SIGN/derivation.tex`; `source_anchor_card.md` | carry three worlds: `L64-A_CODE_EULER_NEGATIVE_RD_LAG`, `L64-B_PRINTED_C75_POSITIVE_RD_LAG`, `L64-C_C75_IDENTITY_TIMING_HAZARD`; do not certify line 64 |
| `BGS-NODE-L68-C77-ASSET-BASE` | `node_derivations_2026_06_09/BGS-NODE-L68-C77-ASSET-BASE/derivation.tex`; `source_anchor_card.md` | use bank-held `kb,bb` as source-favored planning branch; retain YAML total `k,b` comparator |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `node_derivations_2026_06_09/BGS-NODE-EQ8-CAPITAL-LAW/derivation.tex`; `source_anchor_card.md` | use BGS source/YAML coefficient as source-favored branch; retain SW/Pfeifer executable no-factor comparator; keep dormant |

## Branch-Preserving Equation Block Spine

| block_id | equation family | spine status | branch metadata | model-file/runtime status |
| --- | --- | --- | --- | --- |
| `V1-MACRO-001` | SW macro backbone: consumption, investment, production, capital services, price/wage Phillips curves | inherited baseline substrate | SW2007/Pfeifer plus BGS Appendix C/YAML mapping | no runtime authorized |
| `V1-MACRO-002` | capital accumulation / investment shock | source-favored BGS branch | `BGS-NODE-EQ8-CAPITAL-LAW`: leading `BGS_SOURCE_AND_BGS_YAML_FACTOR`; comparator `SW_PFEIFER_EXECUTABLE_WITNESS_NO_FACTOR` | no model-file edit; branch flag required if row is later authored |
| `V1-RATE-001` | real safe rate, deposit funding rate, policy/notional/constrained rate taxonomy | source-static interface substrate | SW/GK/BGS rate contract; OBC remains method guard | no pydsge/Dynare; OBC semantics deferred |
| `V1-BANK-001` | bank balance sheet, incentive constraint, liquidity relaxation | source-static bank/QE substrate | GK bank mechanism plus BGS liquidity extension; `CBL_EXECUTABLE_CONVENTION_FLAG` retained | no runtime; scaling/parser convention unresolved |
| `V1-BANK-002` | shadow values for capital, bonds, and net worth | source-static planning substrate | BGS/YAML forward timing rows C.72-C.74 / YAML 58, 60, 62 | no runtime authorized |
| `V1-BANK-003` | banker SDF / YAML line 64 / BGS C.75 | unresolved live branch | `L64-A` negative YAML/Euler leading hypothesis; `L64-B` printed-positive C.75 branch; `L64-C` unresolved timing hazard | hard no-singleton guard; any future row must expose unresolved branch |
| `V1-BANK-004` | old-bank net worth | source-static planning substrate with liquidity flag | BGS C.24/C.76; lagged bank-held assets and deposit repayment; `cbl` convention flag | no runtime authorized |
| `V1-BANK-005` | new-bankers starting net worth / YAML line 68 | source-favored branch with comparator | `BGS-NODE-L68-C77-ASSET-BASE`: leading bank-held `kb,bb`; comparator YAML total `k,b` | no YAML edit; future row must expose branch choice |
| `V1-QE-001` | household direct holdings, market clearing, QE observables | demoted baseline/measurement substrate | household direct holdings baseline supports line-68 holder distinction; QE observables are measurement flag | no empirical or parser-scaling claim |
| `V1-FISCAL-001` | government budget, long-bond return, spread/leverage definitions | source-static planning substrate | GK/BGS long-bond and bank diagnostic rows | no runtime authorized |
| `V1-SHOCK-001` | macro, financial, QE, liquidity shocks | static target witness | BGS shock process rows; `cbl` GDP-scaling convention flag retained | no estimation or posterior claim |
| `V1-METHOD-001` | ZLB/OBC constrained rate | method/runtime guard | BGS target row plus external method lineage; not economic-row evidence | no pydsge/Dynare authorized |
| `V1-OBS-001` | measurement/observables | deferred measurement layer | BGS observables as target witness only | no likelihood/data claim |

## Dependency Ledger For Future Candidate Authoring

| future row family | required branch exposure |
| --- | --- |
| banker SDF row | must expose `BGS-NODE-L64-C75-SIGN` and one of `L64-A`, `L64-B`, or `L64-C`; default is unresolved placeholder or leading `L64-A` labeled uncertified |
| banker shadow-value rows depending on SDF | must cite line-64 unresolved status and cannot claim certification from C.75 |
| new-bankers starting net worth | must expose `BGS-NODE-L68-C77-ASSET-BASE`; source-favored branch is bank-held `kb,bb`; YAML total `k,b` comparator remains visible |
| capital accumulation | must expose `BGS-NODE-EQ8-CAPITAL-LAW`; source-favored BGS coefficient retained; SW executable comparator visible |
| liquidity rows | must carry `CBL_EXECUTABLE_CONVENTION_FLAG` until a runtime/parser-scaling plan is authorized |
| OBC/ZLB rows | must carry `OBC_ZLB_NO_RUN_GUARD`; method semantics cannot choose economic branches |

## Post-Node-Package Selector Record

| selector question | answer |
| --- | --- |
| Is deeper line-64 evidence required before any no-run spine can be written? | no; line 64 can be carried as explicit unresolved branch metadata |
| Is a singleton model choice licensed? | no |
| Is source-code/author-code inspection still allowed later? | yes, only as node-specific evidence if it becomes the smallest blocker |
| Is runtime/model-file/YAML work authorized now? | no |
| Selected action | `WRITE_BRANCH_PRESERVING_NO_RUN_SPINE` |

## Readiness Verdict

```text
NO_RUN_SPINE_READY_FOR_BRANCH_PRESERVING_MODEL_PLANNING_DISCUSSION
MODEL_FILE_NOT_READY
RUNTIME_NOT_AUTHORIZED
LINE64_UNRESOLVED_BRANCH_EXPOSED
```

This means v1 can guide a future model-file planning discussion by saying which rows would need
branch metadata. It cannot be converted directly into a `.mod` or YAML edit.

## Next Smallest Actions

| option | when justified | boundary |
| --- | --- | --- |
| line-64 source/code witness package | if candidate authoring requires choosing or weakening one line-64 branch | source/PDF/author-code/errata only; no runtime/YAML |
| no-run row-level model-file plan | if the PI wants a row-by-row candidate authoring plan with unresolved branch flags | plan only; no `.mod` or YAML |
| documentation checkpoint PDF | only after a 3-4 hour documentation-stage block creates reader-facing material | diagnostic PDF only; no thesis progress |

## Non-Claims

```text
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
```
