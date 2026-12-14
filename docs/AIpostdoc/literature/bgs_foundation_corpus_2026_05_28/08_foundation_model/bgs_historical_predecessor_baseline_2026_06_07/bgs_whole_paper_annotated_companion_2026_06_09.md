# BGS Whole-Paper Annotated Companion

Date: 2026-06-09

Controller:

```text
BGS_WHOLE_PAPER_ANNOTATION_AND_HYPOTHESIS_TREE_GATE
```

## Scope And Boundary

This is a first-pass whole-paper source-forensic companion for BGS. It consumes the useful prior
artifacts by typed role and turns unresolved paper/code/source ambiguities into hypothesis-node
work. It is not a BGS model, not a `.mod` file, not a YAML edit, not pydsge/Dynare evidence, not
empirical replication, and not thesis or final-PDF progress.

Prefill boundary:

```text
Prior PI reading notes, extension maps, row tables, and branch ledgers prefill this companion. They
do not complete source grounding by themselves. A row is complete only for this first-pass companion
when it has a source location, plain-language role, predecessor anchor, witness status, ambiguity
status, and a linked node when ambiguous.
```

## Evidence Contract

| field | value |
| --- | --- |
| question | What does the BGS paper contain, block by block, and where do ambiguities become finite hypothesis nodes rather than intuitive fixes? |
| baseline/comparator | SW2007/Pfeifer macro backbone plus GK2011/GK2013 bank/QE graft; BGS YAML is target audit witness only |
| primary criterion | a whole-paper annotation surface covering front matter, Appendix C.1-C.5, Appendix I, method/empirical layers, and known paper/code conflicts |
| veto diagnostics | line-64-only work before paper map; candidate `.mod`; YAML edit; pydsge/Dynare run; claiming BGS correctness; treating prior AI-Postdoc controls as scientific evidence |
| explanatory diagnostics | BGS PI reading note, project extension map, predecessor baseline package, row-level planning table, line-64 layout pass, liquidity note, old hypothesis-tree machinery |
| not concluded | no singleton BGS model, no corrected BGS equation, no executable BGS `.mod`, no runtime validation, no empirical replication, no thesis/final-PDF progress |

## Prior Artifact Consumption

| artifact | role in this companion |
| --- | --- |
| `05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md` | section scaffold and technical-reading seed |
| `08_foundation_model/project_extension_map.md` | layer map: GK mechanism, SW macro backbone, BGS extension, OBC/method, empirical/no-run |
| `bgs_historical_predecessor_baseline_2026_06_07/README.md` | live state/non-claims and predecessor-spine status |
| `row_level_source_static_candidate_spine_model_planning_table.md` | row-level planning witness for Appendix C.5 and YAML mapping |
| `line64_c75_pdf_layout_reinspection_2026_06_08.md` | line-64 branch evidence |
| `liquidity_cbl_scaling_source_static_note.md` | liquidity `cbl` source-static status |
| old `FullRealLifeCaseStudy` hypothesis trees and scorecards | branch schema and negative-control warnings, not model truth |
| Trial A Workbench restart block | forbidden restart boundary: do not resume from pydsge/runtime/debugging |

## Whole-Paper Annotation Rows

| annotation_id | source location | plain role | predecessor / baseline anchor | code or artifact witness | ambiguity status | linked node | next safe action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ANN-BGS-001` | introduction and model statement; extract around lines 208-233 and Appendix C opening lines 2235-2240 | BGS claims a medium-scale model combining SW2007 macro structure, GK-style intermediaries, unconventional policy, ZLB, and estimation | SW2007/Pfeifer macro; GK2011/GK2013 bank/QE; Boehl/OBC method layer | BGS YAML and estimation script as static witnesses | `source-certified-as-composition-claim` | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-OBC-ZLB` | keep layer separation visible in every downstream artifact |
| `ANN-BGS-002` | main text QE/disinflation claim; method discussion; figures/tables not exhaustively audited here | headline empirical claim: QE can lower inflation through investment, production capacity, marginal cost, and ZLB dynamics | requires combined GK bank constraint plus SW production/pricing plus BGS inference layer | no-run BGS estimation script witness; no posterior execution | `paper-claim-not-replicated` | `BGS-NODE-EMPIRICAL-METHOD-LAYER` | annotate as paper claim only; no empirical claim until authorized replication |
| `ANN-BGS-003` | Appendix C.1, C.1-C.2, lines 2241-2299 | household utility, habit, budget, deposits, direct capital/bond holdings, adjustment costs | SW household/habit; GK direct holdings and portfolio costs | YAML saver/H2M/direct-holding rows; MS00C3I direct-holdings mini-derivation | `source-led-static-pass-with-bridge-needs` | `BGS-NODE-HH-DIRECT-HOLDINGS`; `BGS-NODE-HOUSEHOLD-HABIT-MRS` | use source-led bridge notes; do not derive from YAML token names |
| `ANN-BGS-004` | Appendix C.1, C.3-C.6, lines 2303-2327 | Euler equation, labor supply, and no-arbitrage conditions for capital and bonds | SW/GK household SDF and asset-pricing logic | YAML rate rows and direct-holding rows | `derivation-plausible-source-compressed` | `BGS-NODE-HOUSEHOLD-HABIT-MRS`; `BGS-NODE-L64-C75-SIGN` | carry household SDF/Euler identity as derivation evidence, not source override |
| `ANN-BGS-005` | Appendix C.2, C.7-C.11, lines 2329-2411 | production, capital services, utilization, capital return, investment adjustment | SW2007/Pfeifer and CEE macro backbone | SW study-copy; BGS YAML macro rows | `predecessor-grounded` | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-EQ8-CAPITAL-LAW` | preserve SW/GK return timing interface |
| `ANN-BGS-006` | Appendix C.2, C.12-C.21, lines 2517-2667 | Kimball/Calvo price and wage blocks, retailer/labor packer structure | SW2007/CEE/Gali nominal rigidity lineage | SW study-copy and BGS YAML price/wage Phillips rows | `source-certified-high-level-predecessor-grounded` | `BGS-NODE-SW-MACRO-BLOCK` | annotate coefficients and indexation without inventing missing derivation |
| `ANN-BGS-007` | Appendix C.3, C.22-C.24, lines 2671-2723 | bank balance sheet, banker terminal value, old-bank net worth timing | GK bank balance sheet and net-worth recursion | YAML bank rows; GK graft package | `predecessor-grounded-with-timing-hazard` | `BGS-NODE-L64-C75-SIGN`; `BGS-NODE-CBL-SCALING` | use C.24 timing for line-64 and liquidity nodes; no runtime |
| `ANN-BGS-008` | Appendix C.3, C.25-C.26, lines 2735-2740 | new bankers and aggregate net worth | GK new-bankers net-worth logic | YAML line 68 uses total `k,b`; source C.25/C.77 uses bank-held `Kb,Bb` in text/equation family | `paper-code-mismatch` | `BGS-NODE-L68-C77-ASSET-BASE` | retain source-favored and YAML-faithful branches |
| `ANN-BGS-009` | Appendix C.3, C.27-C.33, lines 2752-2808 | incentive constraint, liquidity relaxation, FOCs, loan-supply relation, reduced value function | GK2013 bank constraint; GK2011 credit/liquidity lineage | liquidity note; YAML line 56 | `source-static-pass-with-executable-flag` | `BGS-NODE-CBL-SCALING` | carry `cbl` as source-static plannable but runtime scaling unvalidated |
| `ANN-BGS-010` | Appendix C.3, C.34-C.38, lines 2816-2846 | banker SDF and shadow values for assets, bonds, net worth, liquidity | GK bank SDF/shadow-value system | YAML lines 58, 60, 62, 64; line-64 timing package | `source-compressed-with-line64-conflict` | `BGS-NODE-L64-C75-SIGN` | do not choose C.75 sign without child-node evidence |
| `ANN-BGS-011` | Appendix C.4, C.39-C.40, lines 2854-2887 | notional/shadow Taylor rule and ZLB max operator | SW Taylor rule plus GI/OccBin/Boehl method layer | YAML notional/constrained rate rows; OccBin example | `method-boundary-not-runtime-evidence` | `BGS-NODE-OBC-ZLB` | keep economics and solver semantics separate |
| `ANN-BGS-012` | Appendix C.4, C.41-C.43, lines 2898-2924 | liquidity and QE policy processes as GDP-scaled unconventional policy tools | GK/QE lineage; BGS-specific liquidity extension | liquidity note; YAML `cbl`, `qe_all`, QE process rows | `source-static-pass-with-measurement-flag` | `BGS-NODE-CBL-SCALING`; `BGS-NODE-QE-SCALING-OBSERVABLES` | map source scaling; no empirical or parser-scaling claim |
| `ANN-BGS-013` | Appendix C.4, C.44-C.51, lines 2933-2971 | government spending/taxes, long-bond return, resource constraint, capital/bond market clearing | SW resource/fiscal support; GK LSAP market clearing | household direct-holdings mini-derivation; YAML market-clearing rows | `source-static-plannable` | `BGS-NODE-HH-DIRECT-HOLDINGS`; `BGS-NODE-QE-SCALING-OBSERVABLES` | keep total, household, bank, and central-bank holdings distinct |
| `ANN-BGS-014` | Appendix C.5, C.52-C.57, lines 2973-3031 | linearized household/habit, deposit/real/nominal rates, direct holdings, efficient wage | SW household block; GK direct holdings; textbook bridge | row table RSP-004/RSP-005/RSP-010 | `source-compressed-with-notation-risk` | `BGS-NODE-HOUSEHOLD-HABIT-MRS`; `BGS-NODE-HH-DIRECT-HOLDINGS` | check habit-growth notation and rate taxonomy in later derivation |
| `ANN-BGS-015` | Appendix C.5, C.58-C.66, lines 3033-3115 | investment, capital accumulation, marginal cost, production, utilization, resource | SW2007/Pfeifer macro backbone | SW study-copy; row table RSP-001-RSP-009 | `predecessor-grounded-with-eq8-branch` | `BGS-NODE-EQ8-CAPITAL-LAW`; `BGS-NODE-SW-MACRO-BLOCK` | carry SW paper/code coefficient warning explicitly |
| `ANN-BGS-016` | Appendix C.5, C.67-C.68, lines 3119-3151 | price and wage Phillips curves with Kimball curvature/indexation | SW/CEE/Gali nominal frictions | BGS YAML price/wage rows | `predecessor-grounded-source-compressed` | `BGS-NODE-SW-MACRO-BLOCK` | annotate as SW macro block; no independent coefficient invention |
| `ANN-BGS-017` | Appendix C.5, C.69-C.71, lines 3162-3170 | linearized bank FOCs and incentive-constraint multiplier equation | GK constrained-bank mechanism | GK graft package; YAML line 56 | `source-static-plannable-with-cbl-flag` | `BGS-NODE-CBL-SCALING` | continue as source-static unless runtime/parser scaling is authorized |
| `ANN-BGS-018` | Appendix C.5, C.72-C.75, lines 3187-3206 | shadow values and banker SDF linearization | GK bank SDF/shadow values plus household Euler timing | YAML lines 58, 60, 62, 64; rendered C.75 screenshot | `active-paper-code-sign-conflict` | `BGS-NODE-L64-C75-SIGN` | highest-value child node candidate after this package |
| `ANN-BGS-019` | Appendix C.5, C.76-C.77, lines 3218-3224 | old-bank net worth and new-bank starting net worth | GK net-worth recursion and new-bank wealth | YAML lines 66 and 68; static line-68 diagnostic | `line68-paper-code-branch` | `BGS-NODE-L68-C77-ASSET-BASE`; `BGS-NODE-CBL-SCALING` | preserve source-favored `kb,bb` and YAML comparator `k,b` |
| `ANN-BGS-020` | Appendix C.5, C.78-C.85, lines 3231-3280 | fiscal/long-bond, notional policy, liquidity, QE quantities and GDP-scaled observables | GK long-bond/QE plus SW policy; BGS-specific measurement | YAML fiscal/QE/observable rows | `source-static-plannable-with-method-and-scaling-flags` | `BGS-NODE-OBC-ZLB`; `BGS-NODE-QE-SCALING-OBSERVABLES` | keep measurement map separate from empirical validation |
| `ANN-BGS-021` | Appendix C.5, C.86-C.96, lines 3288-3313 | eleven exogenous shock processes, including QE and liquidity shocks | SW shocks plus BGS financial/QE shocks | YAML shock rows and calibration witness | `static-shock-map-only` | `BGS-NODE-EMPIRICAL-METHOD-LAYER`; `BGS-NODE-QE-SCALING-OBSERVABLES` | no posterior/shock-decomposition claim |
| `ANN-BGS-022` | Appendix C.5 additional-equations note, lines 3317-3335 | full YAML files, flex-price/flex-wage block, premia, leverage, observables are delegated to GitHub | SW flex-output-gap logic; BGS/projectlib code witness | local `bgs_rnk_exo.yaml`, projectlib listing and estimation script | `code-witness-required-not-source-complete` | `BGS-NODE-SW-MACRO-BLOCK`; `BGS-NODE-EMPIRICAL-METHOD-LAYER` | use YAML as witness; do not promote it to conceptual baseline |
| `ANN-BGS-023` | Appendix I, I.1-I.2, lines 3808-3865 | endogenous QE extension active at ZLB and nested benchmark when feedback coefficients are zero | Sims-Wu QE-rule analogue; BGS extension only | no runtime; policy rows in YAML are static target witness | `extension-node-not-benchmark-core` | `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I`; `BGS-NODE-OBC-ZLB` | keep outside current benchmark spine unless selected as extension branch |
| `ANN-BGS-024` | empirical method and data layer across paper, estimation script, and data witness | nonlinear Bayesian/ZLB/EnKF/MCMC claims and observables | Boehl-Strobel/Boehl method sources, not economic baseline | `projectlib_bgs_estimation_script_raw.py`, `BGS_est_data.csv`, Trial A restart block | `hard-no-run-boundary` | `BGS-NODE-EMPIRICAL-METHOD-LAYER` | do not resume from likelihood/posterior/runtime debugging |

## Coverage Flags

| coverage item | first-pass status | consequence |
| --- | --- | --- |
| Appendix C model blocks | `covered_by_annotation_rows` | sufficient to seed node registry, not sufficient for final derivation |
| Appendix I endogenous QE | `covered_as_extension` | not part of current baseline unless selected later |
| parameter/posterior tables | `not_exhaustively_annotated` | empirical layer remains no-run/no-claim |
| figures/counterfactuals | `paper_claim_only` | no replication or mechanism magnitude claim |
| GitHub/projectlib delegated equations | `local_static_witness_only` | source/code alignment needed before runtime |

## Immediate Node-Expansion Recommendation

After this companion and the node registry exist, the highest-value safe child expansion is:

```text
BGS-NODE-L64-C75-SIGN
```

Reason: line 64 is now a paper-print/code-Euler sign conflict and remains the hard source-static
blocker for clean model-file planning. This recommendation is valid only because the whole-paper
map now preserves the surrounding BGS blocks, line 68, liquidity, OBC, observables, and empirical
method nodes. It is not a return to line-64-only reconstruction.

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
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
