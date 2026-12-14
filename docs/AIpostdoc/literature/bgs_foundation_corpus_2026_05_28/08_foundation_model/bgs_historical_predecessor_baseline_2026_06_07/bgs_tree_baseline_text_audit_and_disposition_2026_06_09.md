# BGS Tree Baseline-Text Audit And Disposition

Date: 2026-06-09

Plan:

```text
docs/plans/bgs_tree_baseline_text_audit_and_disposition_plan_2026_06_09.md
```

## Verdict

```text
TREE_BASELINE_TEXT_AUDIT_AND_DISPOSITION_PASS_REPAIRED_AFTER_CLAUDE_REJECT_R1
NODE_BASELINE_TEXT_GROUNDING_PASS_SUPERSEDED_BY_DISPOSITION_FIRST_AUDIT
NO_CLAUDE_ACCEPT_CLAIM
```

The first node registry was a useful routing surface, but it mixed three different objects:

```text
real unresolved model ambiguities
baseline/predecessor blocks that should not be hypothesis nodes
method/runtime/measurement/extension boundaries that should guard work rather than drive model choice
```

This pass disposes every provisional seed before any child-node expansion. A surviving node is a
finite decision over source-consistent worlds. A demoted block can still be important evidence, but
it is no longer an active hypothesis node.

## Evidence Sources Inspected

| evidence_id | local source | role |
| --- | --- | --- |
| `BGS-PDFTXT-C1-C6` | `04_text_extracts/bgs_qe_primary_pdftotext.txt`, lines 2235-2327 | BGS household, deposit timing, direct holdings, and Euler/no-arbitrage source text |
| `BGS-PDFTXT-C22-C38` | same, lines 2671-2853 | BGS bank balance sheet, net worth, incentive constraint, SDF, and shadow-value source text |
| `BGS-PDFTXT-C41-C96` | same, lines 2897-3323 | BGS liquidity/QE, market clearing, linearized equilibrium, observables, and delegated-YAML note |
| `BGS-YAML-L1-L180` | `03_code_and_replication_sources/bgs_rnk_exo.yaml`, lines 1-180 | local author-code/static YAML witness |
| `SW-STUDY-COPY` | `sw2007_mod_study_copy/sw2007_mod_to_bgs_macro_alignment.md` | closest executable macro-backbone mapping |
| `GK-GRAFT` | `gk_bank_qe_graft_derivation/gk_to_bgs_bank_qe_equation_sequence.md` and `bank_balance_sheet_incentive_shadow_value_graft.md` | GK2011/GK2013 bank/QE predecessor mapping |
| `L64-LAYOUT` | `line64_c75_pdf_layout_reinspection_2026_06_08.md` | rendered-PDF evidence for C.75 sign conflict |
| `L68-DIAG` | `bgs_controlled_candidate_worlds/static_residual_diagnostics_2026_06_07/diag_003_line68_new_banker_holdings.md` | static line-68 paper/YAML mismatch diagnostic |
| `CBL-NOTE` | `liquidity_cbl_scaling_source_static_note.md` | source-static liquidity pass with executable-convention flag |
| `HH-DIRECT` | `household_direct_holdings_market_clearing_mini_derivation.md` | source-static direct-holdings and market-clearing pass |

## Decisive Baseline-Text Packet

This packet carries the local text needed to justify the dispositions. Equation text is compact and
attributed to exact local source locations; it is not a substitute for the full source files.

| evidence_id | exact local anchor | decisive text or equation content | disposition use |
| --- | --- | --- | --- |
| `BGS-COMP-CLAIM` | `bgs_qe_primary_pdftotext.txt:2235-2240` | BGS says it extends a Smets-Wouters medium-scale model with Gertler-Karadi financial intermediaries and SW nominal/macro frictions. | SW macro is baseline substrate, not a broad hypothesis node. |
| `BGS-HH-ASSETS` | `bgs_qe_primary_pdftotext.txt:2271-2280` | Households save in deposits, government bonds `Bh,t`, and capital assets `Kh,t`; bonds and capital are long-term assets with end-of-period stock notation. | Direct holdings are target-source primitives, not optional local invention. |
| `BGS-HH-FOC` | `bgs_qe_primary_pdftotext.txt:2321-2326`; YAML `bgs_rnk_exo.yaml:33-35` | BGS C.5-C.6: expected capital/bond returns equal the deposit return times portfolio-cost wedges. YAML lines 34-35 map this as `pac*KH*kh = (RK/R)*(rk(+1)-rd)` and `pac*BH*bh = (RB/R)*(rb(+1)-rd)`. | Household direct holdings can be demoted to source-static baseline unless these FOCs later conflict with a candidate. |
| `BGS-BANK-BALANCE` | `bgs_qe_primary_pdftotext.txt:2671-2684` | Banks use deposits and net worth to buy bank-held capital securities `Kb,t` and government bonds `Bb,t`; BGS C.22 is `Qt Kb,t + Qbt Bb,t = Nt + Dt + Ltq`. | Bank-held quantities are distinct from total asset stocks; supports line-68 node. |
| `BGS-C24-TIMING` | `bgs_qe_primary_pdftotext.txt:2713-2727` | Old banks' net worth C.24 includes `-R^d_{t-1} D_{t-1}`; source note says deposit interest raised in `t-1` is determined in that same period while risky asset returns realize at `t`. | Supports lagged deposit-rate timing evidence for line 64, without resolving C.75 sign. |
| `BGS-C25-C77` | `bgs_qe_primary_pdftotext.txt:2728-2735` and `3220-3224`; YAML `bgs_rnk_exo.yaml:68` | C.25 says new bankers start with a share of last period banking-sector asset holdings; C.77 uses `Kb` and `Qb Bb`; YAML line 68 instead uses total `k(-1)` and `b(-1)`. | Keeps line 68 as a real source/YAML hypothesis node. |
| `BGS-C27-C71-CBL` | `bgs_qe_primary_pdftotext.txt:2742-2752`, `3165-3173`; YAML `bgs_rnk_exo.yaml:56` | C.27 adds liquidity as `-lambda_cbl L^q_t` in the incentive constraint; C.71/YAML line 56 carry the liquidity-support term in the bank FOC/loan-supply row. | Liquidity changes the bank constraint, but the source-static state role is already mapped. |
| `BGS-C34-C75` | `bgs_qe_primary_pdftotext.txt:2810-2819`, `3199-3206`; YAML `bgs_rnk_exo.yaml:64` | C.34 defines the banker SDF from the household multiplier ratio; C.75 prints a lagged deposit-rate term with positive sign in the rendered PDF note, while YAML line 64 is `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)`. | Keeps line 64 as the active sign/timing branch. |
| `BGS-C41-C81-C96-CBL` | `bgs_qe_primary_pdftotext.txt:2897-2917`, `3249-3259`, `3305-3313`; YAML `bgs_rnk_exo.yaml:133,136,155` | BGS defines liquidity as a GDP-scaled process/observable; YAML has `cbl = rho_cbl*cbl(-1)+e_cbl`, `qe_all = ... + cbl`, and observable `CBL: 0 + cbl`. | Remaining CBL issue is scaling/measurement/executable convention unless a later candidate shows state-definition inconsistency. |
| `BGS-MC-QE` | `bgs_qe_primary_pdftotext.txt:2966-2969`, `3260-3280`; YAML `bgs_rnk_exo.yaml:76-77,131-132,154-156` | C.50-C.51 split total `K,B` into bank, household, and central-bank holdings; C.82-C.85 convert central-bank purchases to GDP-scaled observables; YAML market clearing and observable rows mirror this structure. | QE observable scaling is demoted to measurement flag; line 68 remains live because it violates the holder distinction. |
| `BGS-OBC-METHOD` | `bgs_qe_primary_pdftotext.txt:3244-3247`; YAML `bgs_rnk_exo.yaml:143-145` | BGS C.80 writes the constrained nominal rate as `rtn = max{0,rts}`; YAML records a constraint `r = rn`. | OBC/ZLB is a solver/method guard until source-static economic rows are stable. |
| `BGS-CODE-DELEGATION` | `bgs_qe_primary_pdftotext.txt:3318-3323` | BGS says flex-price/flex-wage equilibrium, premia, leverage, notional rate, and observables are delegated to GitHub YAML files. | YAML is an audit witness and code-completion source, not conceptual baseline. |

## Disposition Table

| node_seed | disposition | baseline-text judgment | downstream action |
| --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | `EXPAND_AS_NEXT_NODE` | Real unresolved ambiguity. BGS C.34 defines the banker SDF using the household multiplier ratio; C.24/C.76 put deposit repayment on lagged deposits; C.75 visibly prints a positive lagged deposit-rate term, while YAML line 64 uses `-rd(-1)`. The conflict is source/code/derivation material, not merely a topic label. | Expand as a bounded branch package with no YAML edit or runtime: printed-positive world, YAML/Euler-negative world, and C.75 identity/timing-hazard record. |
| `BGS-NODE-L68-C77-ASSET-BASE` | `KEEP_AS_HYPOTHESIS_NODE` | Real localized paper/code mismatch. BGS C.25 says entrant bankers start from prior banking-sector asset holdings and C.77 uses bank-held `Kb,Bb`; YAML line 68 uses total `k,b`. Market clearing rows distinguish total, bank-held, household-held, and central-bank holdings. | Keep live as high-priority sibling. Do not expand before line 64 unless line-64 evidence stalls or candidate authoring requires line-68 branch packaging. |
| `BGS-NODE-CBL-SCALING` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG` | Not a current model-identity hypothesis. BGS C.27/C.71, C.41/C.81/C.96, and YAML lines 56/66/133/136/155 are source-static coherent after the liquidity note. Remaining uncertainty is level/GDP-ratio/parser scaling in executable or observable conventions. | Carry as `CBL_EXECUTABLE_CONVENTION_FLAG`; no hypothesis expansion and no runtime until model-spine authorization. |
| `BGS-NODE-OBC-ZLB` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | Not an economic model hypothesis at this stage. BGS C.80 gives a max/ZLB row and YAML has constrained-rate machinery, but OccBin/pydsge semantics are solver/method choices. | Keep as `OBC_ZLB_NO_RUN_GUARD`; it can veto runtime drift but should not compete with economic source nodes. |
| `BGS-NODE-SW-MACRO-BLOCK` | `DEMOTE_TO_BASELINE_BLOCK` | Too broad for a node. The BGS front matter and C.52-C.68 explicitly inherit the SW-style macro block, and the SW/Pfeifer study-copy already supplies the baseline substrate. The only real branch inside this block is the narrower capital-law coefficient issue. | Demote to `BASELINE_SW_MACRO_SUBSTRATE`; annotation rows may point to it as baseline, not as active ambiguity. |
| `BGS-NODE-EQ8-CAPITAL-LAW` | `KEEP_AS_HYPOTHESIS_NODE` | Real but not current blocker. The SW/Pfeifer code warning and BGS C.59/YAML capital-law row create a source/code coefficient branch for capital accumulation. It is narrow enough to be a node, but it is inherited macro-backbone evidence rather than the active BGS bank/QE blocker. | Keep as `LOW_PRIORITY_SOURCE_CODE_BRANCH`; expand only if macro residual planning depends on the coefficient branch. |
| `BGS-NODE-HH-DIRECT-HOLDINGS` | `DEMOTE_TO_BASELINE_BLOCK` | Solved for source-static planning. BGS C.2, C.55-C.56, C.50-C.51, C.82-C.85 and YAML lines 34-35/76-77 are coherently mapped in the direct-holdings mini-derivation. | Demote to `BASELINE_DIRECT_HOLDINGS_AND_MARKET_CLEARING_BLOCK`; retain as evidence explaining why line 68's total-vs-bank distinction matters. |
| `BGS-NODE-HOUSEHOLD-HABIT-MRS` | `SPLIT_INTO_SMALLER_NODES` | The seed is too broad and partly baseline. C.52-C.57 contains SW-style habit, rate, direct-holdings, and efficient-wage rows. The only plausible unresolved pieces are narrow notation/normalization questions such as habit growth notation in C.57 or H2M/Ricardian split mapping in YAML. | Replace with dormant child seeds only if later rows depend on them: `BGS-SEED-C57-HABIT-GROWTH-NORMALIZATION` and `BGS-SEED-H2M-RICARDIAN-MRS-MAPPING`. No active node now. |
| `BGS-NODE-QE-SCALING-OBSERVABLES` | `DEMOTE_TO_MEASUREMENT_OR_EXECUTABLE_CONVENTION_FLAG` | Not a core model-identity hypothesis. BGS C.82-C.85 and C.94-C.96 define QE/GDP observable scaling; YAML lines 131-132 and 154-156 witness the mapping. The unresolved part is measurement/parser/data convention. | Carry as `QE_OBSERVABLE_MEASUREMENT_FLAG`; no empirical, likelihood, or parser-scaling claim. |
| `BGS-NODE-EMPIRICAL-METHOD-LAYER` | `DEMOTE_TO_BOUNDARY_OR_NO_RUN_GUARD` | Not a BGS model hypothesis. EnKF/MCMC/OBC/posterior content is a paper/method claim and code witness area, not source-static reconstruction evidence. | Keep as `EMPIRICAL_METHOD_NO_RUN_GUARD`; it blocks pydsge/posterior restarts until an explicit runtime plan exists. |
| `BGS-NODE-ENDOGENOUS-QE-APPENDIX-I` | `DEFER_AS_EXTENSION_NODE` | Real extension family, not benchmark core. Appendix I changes QE policy feedback and nests the exogenous-QE benchmark under zero feedback coefficients. It should not compete with benchmark reconstruction nodes. | Park as `DEFERRED_EXTENSION_NODE`; revisit only after benchmark BGS spine is stable. |

## Disposition Tests

### State-Definition Versus Measurement/Executable Convention

Demote a scaling seed to a flag only when all three conditions hold:

```text
1. the economic state or constraint role is identified in BGS source text;
2. the YAML/code witness preserves that role and sign at source-static level;
3. the remaining uncertainty concerns units, parser scaling, observable normalization, or runtime
   convention rather than which economic stock, holder, payoff, or constraint exists.
```

Application:

| item | state-definition test | result |
| --- | --- | --- |
| `CBL` | C.27/C.71 identify liquidity as incentive-constraint relaxation; C.41/C.81/C.96 identify its process/observable; YAML lines 56/66/133/136/155 preserve the sign/role. Remaining question is level vs GDP-ratio/parser scaling. | demote to executable/measurement flag |
| `QE observables` | C.50-C.51 and C.82-C.85 define holder-specific market clearing and GDP-scaled central-bank purchase observables; YAML lines 76-77/131-132/154-156 preserve the state distinction. Remaining question is measurement/data/parser convention. | demote to measurement flag |
| `line 68` | fails condition 2: BGS source and YAML disagree on total versus bank-held holdings. | keep as live hypothesis node |
| `line 64` | fails condition 2: BGS printed C.75 and YAML/Euler branch disagree on sign. | expand as next live node |

### Benchmark-Scope Rule For Method And Empirical Layers

The current benchmark-spine task is source-static reconstruction of the BGS economic model blocks
borrowed from SW/GK plus BGS deltas. A method or empirical seed can compete with economic nodes only
if it changes a source-static economic equation, state definition, timing convention, or market
clearing identity. Otherwise it is a guard.

Application:

```text
OBC/ZLB: C.80 and YAML constraints define a constrained-rate method boundary, but the solver
semantics do not decide C.75, C.77, C.59, or holder-specific balance-sheet equations.

Empirical/method layer: EnKF/MCMC/posterior/data claims cannot choose between source-static
economic worlds before an executable candidate exists.
```

### Reopen Criteria For Demoted Baseline Blocks

| demoted item | reopen as live node only if |
| --- | --- |
| `BASELINE_SW_MACRO_SUBSTRATE` | a candidate residual, source/code row, or predecessor comparison identifies a specific SW/BGS macro equation conflict beyond the already-live C.59 capital-law branch |
| `BASELINE_DIRECT_HOLDINGS_AND_MARKET_CLEARING_BLOCK` | a later source-static candidate cannot reconcile C.2/C.55-C.56/C.50-C.51/C.82-C.85 with YAML rows 34-35/76-77, or a new source/code witness contradicts holder-specific market clearing |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | a candidate shows that `cbl` level/GDP scaling changes the economic state or constraint sign, not merely units/observable normalization |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | measurement scaling feeds back into state definitions or market clearing rather than only observable/data conventions |
| `OBC_ZLB_NO_RUN_GUARD` | the source-static economic candidate is complete enough that constrained-solver semantics become the smallest remaining blocker |
| `EMPIRICAL_METHOD_NO_RUN_GUARD` | a separate authorized runtime/replication plan exists with an executable candidate and no unresolved source-static economic rows |

## Surviving Live Node Set

| node_id | live role | priority | reason |
| --- | --- | --- | --- |
| `BGS-NODE-L64-C75-SIGN` | active next branch | 1 | hard unresolved source/code/sign conflict in banker SDF; blocks clean no-run model-spine policy |
| `BGS-NODE-L68-C77-ASSET-BASE` | active sibling branch | 2 | localized entrant-net-worth paper/YAML mismatch; strong source-static evidence exists but YAML comparator remains live |
| `BGS-NODE-EQ8-CAPITAL-LAW` | dormant source/code branch | 3 | real SW/Pfeifer source/code discrepancy, but not the current BGS bank/QE blocker |

## Pairwise Priority: Line 64 Versus Line 68

Both line 64 and line 68 are real bank-block source/YAML conflicts. The next node is line 64 because
it is the smaller blocker for choosing any clean no-run bank-spine policy:

| comparison | line 64 | line 68 |
| --- | --- | --- |
| equation family | banker SDF/discount factor entering shadow values and continuation-value logic | entrant new-bankers' starting net-worth base |
| current evidence status | unresolved sign conflict between printed C.75 and YAML/Euler branch | source-static evidence already favors bank-held `kb,bb`, with YAML `k,b` retained as comparator |
| ability to carry forward without branch expansion | low: a future no-run spine must decide whether to write the SDF with positive printed term, negative Euler/YAML term, or an explicit unresolved placeholder | medium: a future no-run spine can carry source-favored `kb,bb` plus YAML comparator, because the branch is localized and already has a static-difference formula |
| downstream role | affects discounting/shadow-value equations C.72-C.75 and the interpretation of bank FOCs | affects entrant net worth C.77 and aggregate net worth, important but localized |
| next package value | converts the only still-unresolved source/code/sign conflict into explicit worlds | would mostly package an already-source-favored mismatch unless new author-code evidence appears |

Therefore line 68 is not demoted or solved; it is a live sibling. It waits because it is already
branch-preservable, while line 64 is not yet branch-preservable enough for clean candidate-spine
authoring.

## Demoted Guards And Baseline Blocks

| item | new role | consequence |
| --- | --- | --- |
| `SW macro block` | `BASELINE_SW_MACRO_SUBSTRATE` | use as predecessor baseline and notation/equation source, not as a hypothesis node |
| `household direct holdings` | `BASELINE_DIRECT_HOLDINGS_AND_MARKET_CLEARING_BLOCK` | use as source-static evidence and line-68 support |
| `cbl liquidity scaling` | `CBL_EXECUTABLE_CONVENTION_FLAG` | source-static pass stands; runtime/parser scaling deferred |
| `OBC/ZLB` | `OBC_ZLB_NO_RUN_GUARD` | solver semantics cannot drive source-static candidate choice |
| `QE scaling/observables` | `QE_OBSERVABLE_MEASUREMENT_FLAG` | measurement layer deferred |
| `empirical/method layer` | `EMPIRICAL_METHOD_NO_RUN_GUARD` | prevents runtime/posterior restarts |
| `Appendix I endogenous QE` | `DEFERRED_EXTENSION_NODE` | outside benchmark until selected as extension |

## Next Authorized Action

```text
NEXT_ACTION: EXPAND BGS-NODE-L64-C75-SIGN AS A SOURCE-GROUNDED BRANCH PACKAGE
```

The expansion is authorized only as a no-run source/derivation/code-witness package. It may inspect
author repository records, source errata, predecessor SDF derivations, and local YAML generation
context if available. It may not create or edit a `.mod`, edit YAML, run pydsge/Dynare, or claim a
corrected BGS model.

## What Changed Relative To The First Registry

```text
node count fell from 11 provisional seeds to 3 live model-ambiguity nodes
line 64 remains first, but now by disposition audit rather than old intuitive score
line 68 remains a real sibling node
liquidity, OBC, QE observables, and empirical method became guards/flags, not model hypotheses
SW macro and household direct holdings became baseline substrate, not ambiguity nodes
```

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
