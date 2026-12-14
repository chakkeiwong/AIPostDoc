# BGS Gaps 2--10 Audit-to-Owner Repair Matrix

Date: 2026-07-28

Parent program:
`docs/plans/bgs_gaps_2_10_section_repair_and_no_regression_program_2026_07_28.md`

Binding diagnosis:
`docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/section_by_section_gaps_2_10_and_language_audit_2026_07_28.md`

This matrix assigns every material diagnosis to an active TeX owner and a
reader-facing repair. Entries marked `preserve` include all child units for
which the audit explicitly reports no finding. They still require regression
checking; they must not be silently rewritten or lost while an adjacent defect
is repaired.

| ID | Audit unit or finding group | Active TeX owner | Required reader-facing repair | Protected/no-regression condition | Program step |
| --- | --- | --- | --- | --- | --- |
| M001 | Front matter: `How to continue` and `From the small economy to the published model` | `concept_first_frontmatter.tex` | Rewrite the route after final structure is fixed; promise only material actually before the verdict and identify appendices accurately. | Preserve the ordinary introduction and conceptual sequence; no alternate report. | R1, R10 |
| M002 | Front matter: productive services to inflation | `concept_first_frontmatter.tex` | Add exact forward route to the complete Calvo derivation and state that marginal cost needs a price-setting rule before it moves inflation. | Preserve physical capacity example and sign-chain motivation. | R1 |
| M003 | Front matter: literature table | `concept_first_frontmatter.tex` | Replace internal “must establish” language with each source block's scientific contribution. | Preserve source coverage and why each predecessor is needed. | R1, R8 |
| M004 | Front matter: equations to evidence | `concept_first_frontmatter.tex`, Chapters 11, 14, 17 | Pay the promise with predictive density/update, likelihood contribution, observation transformations, parameter transforms, priors/Jacobians, and posterior relation before Part VI. | Preserve the five-experiment distinction and claim limits. | R6, R9, R10 |
| M005 | Part I, Chapters 1--2 | `concept_first_part_i.tex` | Preserve; update only any final route/terminology made stale by later structure. | All 14 audited units retain their current teaching order and explicit next question. | Preserve regression |
| M006 | 3.7 yield duration limiting case | `parts_ii_iii_causal_reader_route.tex` | Add one explicit price/yield duration limiting case and connect it to lower-bound duration. | Preserve the complete bank-choice teaching sequence. | R3 |
| M007 | Part II restart wrappers and second guide | `part_ii_detailed_derivation_layer.tex`, active Part II slice of `bgs_domain_reader_rewrite.tex` | Fold unique notation orientation into Chapter 5 and remove wrapper/duplicate guide from rendered path. | Preserve every source-led equation, example, annotation, citation, and fill-in. | R2 |
| M008 | Chapter 5 reference-manual pacing and 5.1 language | active Part II slice of `bgs_domain_reader_rewrite.tex` | Carry the bank-capacity question through source order; replace paper-closed/reader-contract terms with direct learning purpose. | Source equation order and attribution remain intact. | R2, R3, R8 |
| M009 | 5.3.3 aggregation | active Part II slice | State homogeneity/identical-coefficient assumptions and show individual-to-aggregate summation. | Preserve net-worth and capacity equations and their source status. | R3 |
| M010 | 5.7.1 intermediate firms | active Part II slice | Derive labor and capital factor-price FOCs and capital payoff before interpretation. | Preserve source equations and capital clock. | R3 |
| M011 | 5.7.3 retail/Calvo compression | active Part II slice | Stage the reset-price relation locally or give exact forward dependency to full Chapter 6 derivation. | Do not imply self-containment from a role gloss. | R3, R4 |
| M012 | 5.7.4 government policy overload | active Part II slice | Separate fiscal/resource account, Fisher translation, Taylor rule, and purchase shares; read each in units. | Preserve all policy and fiscal equations. | R3 |
| M013 | 5.7.5 answerability and 5.8 self-review language | active Part II slice | Rename as equilibrium closure and convert self-check into an economic synthesis/specialist exercise. | Preserve substantive closure questions. | R2, R8 |
| M014 | Chapter 6 full household primitive | active Part II slice | Display intertemporal budget, capital law, full Lagrangian, multipliers, and consumption/labor/bond/capital/utilization/investment derivatives. | Preserve SW source scope; label source-compressed local fill-ins. | R4 |
| M015 | Chapter 6 linearization and coefficient normalization | active Part II slice | Derive general first-order expansion and steady-state coefficient normalization, then apply to SW/BGS coefficients. | Preserve equality/approximation status and units. | R4 |
| M016 | Chapter 6 risk-premium units | active Part II slice | Work one primitive-shock-to-Euler-coefficient conversion before alternative normalizations. | Preserve alternative source/code conventions as branches. | R4, R8 |
| M017 | 6.10 union wage problem and C.68 | active Part II slice | Derive labor demand, reset-wage objective/FOC, discounted recursion, wage index, real-wage conversion, coefficient collection, efficient-wage sign, and limits. | Preserve Calvo, indexation, strategic-complementarity, and markup meanings. | R4 |
| M018 | 6.11 potential output and observables | active Part II slice | Construct flexible-price/flexible-wage economy; derive output gap, growth, annualization, means, actual policy rate, wage, GDP, QE, liquidity, and spread observations with worked conversions. | Preserve structural/measurement distinction. | R4, R9 |
| M019 | Part III restart wrappers, duplicate guide, stale chapter numbers | `part_iii_detailed_derivation_layer.tex`, active Part III slice | Fold unique orientation into Chapter 9, remove wrappers, and correct all routes. | Preserve full OccBin/Boehl derivations. | R2, R14 |
| M020 | 8.2 deferred singularity motivation | `parts_ii_iii_causal_reader_route.tex` | Explain the rank/redundancy obstacle before pointing to QL preprocessing. | Preserve finite-duration derivation. | R5 |
| M021 | 9.3 matrix dimensions | active Part III slice | Define row/column dimensions and positions of states, controls, constants, innovations before display. | Preserve piecewise decision rules. | R5 |
| M022 | 9.8 NK-to-matrix notation jump | active Part III slice | Map each IS, Phillips, and policy equation row to the two-regime matrices before stacking. | Preserve the worked NK example. | R5, R8 |
| M023 | 10.1/10.3 formal burden and elimination | active Part III slice | Give scalar policy-rate row, define selectors/blocks, and work lead-lag elimination into state-control form on a small matrix. | Preserve source notation and finite spell solution. | R5 |
| M024 | 10.7 QL preprocessing | active Part III slice | Work singular/redundant example through rank/permutation, QL, premultiplication, transformed blocks, recursion, economic-variable recovery, and equilibrium-set proof. | Do not substitute a method description for algebra. | R5 |
| M025 | 11.3 and 14.1 filtering | `chapter_7_reader_route.tex`, `chapter_7_source_led_archive.tex` | Derive scalar and BGS predictive distributions, innovations, covariances, updates, and likelihood contribution before EnKF. | Distinguish exact linear-Gaussian and approximate nonlinear/ensemble steps. | R6 |
| M026 | 11.4 and 11.8 receiving-block language | `chapter_7_reader_route.tex` | Name household, firm, bank, policy, clearing, shock, and measurement mechanisms; retain row numbers only as addresses. | Preserve causal roadmap, but do not claim it is the full derivation. | R7, R8 |
| M027 | 11.8.1 C.1--C.21 | `chapter_7_reader_route.tex`, `chapter_7_source_led_archive.tex` | Expose FOCs, labor supply, capital timing, firm derivatives, pricing/wage recursions, and source-to-linear substitutions. | Preserve source order and anchors. | R7 |
| M028 | 11.8.2 C.22--C.38 | same | Motivate and derive bank asset/liquidity choices, incentive constraint, shadow fixed point, leverage, and limits. | Preserve the already strong liquidity fixed-point derivation. | R7 |
| M029 | 11.8.3 and 14.9 C.39--C.51 | same | Separate notional/actual rate, fiscal budget, tools, resource use, market clearing, purchase residuals, and measurements; read rows in units. | Preserve all policy branches and accounting identities. | R7 |
| M030 | 11.8.4 and 14.13 C.86--C.96 | same | Derive AR/ARMA/AR2 processes, stationarity, innovations, initialization, covariance ordering, purchase shock/residual distinction, and receiver equations. | Preserve every shock and policy-tool state. | R7 |
| M031 | Part IV wrapper sections | `part_iv_candidate_and_evidence_route.tex`, `part_iv_detailed_derivation_layer.tex` | Fold necessary transition into Chapter 14; remove production-oriented wrappers. | Preserve complete Chapters 14--16. | R2 |
| M032 | 14.6 composition/layer language | `chapter_7_source_led_archive.tex` | Recast as inherited economic mechanisms and BGS extensions. | Preserve source hierarchy. | R8 |
| M033 | 14.7.2--14.7.8 compressed C.1--C.21 | same | Add full household Lagrangian, labor derivative, firm derivative/timing, BGS investment-shock substitution, and exact dependencies to price/wage derivations. | Label local fill-ins and preserve source sequence. | R7 |
| M034 | 14.11 C.52--C.68 row catalogue | same | Reorganize by demand, capital formation, production cost, prices, wages; prove signs, hats, bars, lags, and coefficients from source/level equations. | Row numbers remain source anchors, not plot. | R7 |
| M035 | 14.12 C.69--C.85 | same | Derive asset-shadow FOCs, incentive row, value/SDF/net-worth laws, fiscal/bond/policy/liquidity/purchase/observable transformations and all ambiguity propagation. | Preserve alternatives rather than selecting them editorially. | R7 |
| M036 | 14.13 post-C.96 closure | same | Derive flexible allocation, spread helpers, leverage, balance-sheet aggregates, observations, steady states, and OBC closure in a connected sequence. | Preserve YAML/code as witness, not oracle. | R7 |
| M037 | 14.13.3 contents defect | same/preamble TOC formatting | Restore visible space before heading; verify contents and bookmark. | Heading meaning unchanged. | R14 |
| M038 | Chapter 15 routes, algorithm/surface language, 15.12 propagation | `part_iv_candidate_and_evidence_archive.tex` | Correct routes; recast candidate construction in economic language; write every substitution into downstream equations. | Preserve every live branch and coherence test. | R8 |
| M039 | Chapter 16 language and 16.12 overclaim | same | Replace claim/gate/upgrade vocabulary; compare claimed exact target with actual author/OccBin quantities and qualify “must be inexact” from checked inequalities/assumptions. | Preserve direct scientific verdict and approximation evidence. | R8, R13 |
| M040 | Part V guide and Chapter 17 terminology | `parts_v_vi_scientific_reader_route.tex` | Use questions/experiments rather than layers/surfaces/contracts; define exact restricted specification. | Preserve five distinct evidence questions. | R8 |
| M041 | 17.2 state-space derivation | same | Work transition, observation, predictive/update, and likelihood in BGS notation. | Preserve equality versus approximation status. | R6, R9 |
| M042 | 17.3 likelihood/prior decomposition | same | Derive observation covariance, normalizing constants, transformed parameter, Jacobian, and prior contribution. | Preserve multipoint parity result and its limited inference. | R9 |
| M043 | 17.4 synthetic definitions | same plus late technical source | Move valid definition and derivation before verdict; state accepted/full amplitude and recovery criterion. | Preserve failed definitions as concise technical history. | R9, R10 |
| M044 | 18.5 Appendix I--L premises | same plus late source | Move each appendix's defining missing relation, candidate, decisive result, and limit before verdict. | Retain exhaustive plots/traces later. | R10 |
| M045 | 18.6 evidence-state language | same | Rename as direct pre-verdict scientific synthesis. | Preserve all inferences and falsifiers. | R8 |
| M046 | Chapter 19 missing wage/observable/QL entries | `errors_and_gaps_reader_chapter.tex` | Add prose issue entries with What/Why/Where and exact derivation routes. | No dense issue matrix in reader chapter. | R11 |
| M047 | Chapter 19 transforms/prior/covariance/derived parity | same | Add complete issue entries and routes to pre-verdict derivations. | Preserve correct software/environment distinctions. | R11 |
| M048 | Chapter 19 synthetic amplitude/recovery | same | Add accepted/full-amplitude and recovery-criterion issue. | Preserve positive parity evidence. | R11 |
| M049 | Chapter 19 Appendix J/K/L gaps | same | Separate endpoint, posterior/ridge, scale/aggregation/debt/measurement/covariance issues. | Preserve Appendix I--L distinctions. | R11 |
| M050 | Chapter 19 C.52--C.85 and current/superseded models | same | Add receiver mapping and explicit model-result ownership. | Do not attribute results across specifications. | R11 |
| M051 | Chapter 19 obsolete routes | same | Replace Technical Evidence Archive/nonexistent title and verify every target. | All issue details remain accessible before verdict. | R11, R14 |
| M052 | Part VI premature verdict | `parts_v_vi_scientific_reader_route.tex` | Keep one verdict only after M041--M051 and all late premises are integrated. | Preserve affirmative mechanism, direct defects, limits, and falsifiers. | R10 |
| M053 | Chapters 20--21 transforms and mappings | active Part V slice of `bgs_domain_reader_rewrite.tex` | Put reader-needed derivations before verdict; retain implementation examples, exact YAML-to-MOD map, data, covariance, mode, and reproduction detail in technical appendix. | Software language remains where genuinely about software. | R9, R10, R12 |
| M054 | Post-verdict current numerical summary/dossier | active Part V slice | Move all unique premise/interpretation to Chapters 17--19, retain exhaustive records/figures, remove second decision. | Preserve exact values, tested points, models, and object classes. | R10, R12 |
| M055 | Late historical preface/earlier executive summary/read guide | late active master slice | Remove from reader PDF or reduce to concise scientific provenance after destinations verified. | Preserve any unique source/evidence fact in main text or technical appendix first. | R10--R12 |
| M056 | Long numerical chapter | late active master slice | Move ridge, valid synthetic, replay, OBC, restricted/full-model premises before verdict; retain exhaustive diagnostics and commands later in domain language. | Preserve all positive/negative numerical evidence and model ownership. | R9, R10, R12 |
| M057 | Published RES object chapter | late active master slice | Move object-class conclusions and lower-bound qualifications before verdict; retain official figures/tables and detailed comparisons. | Preserve figure/table images, inputs, and precision statements. | R10, R12 |
| M058 | Later consolidated issues chapter | late active master slice | Reconcile every unique issue to Chapter 19 before suppressing duplicated summary/verdict. | Preserve unique issue specificity and code/runtime distinctions. | R11, R12 |
| M059 | Later final surface/gate/reliance/verdict language | late active master slice | Remove governance exposition and all later reliance/final-verdict statements after unique content is relocated. | One Part VI verdict; historical source remains in durable baseline/sidecar. | R10, R12, R13 |
| M060 | Part VIII D-number provenance | late active master slice | Translate identifiers through named source/statistical evidence; remove gates/status/blockers and later current verdict; retain only date-specific historical change. | No current premise first appears here. | R10, R12 |
| M061 | Reference guide policy/QE/liquidity units | master backmatter | Add units and distinguish purchases, stocks, residuals, state process, and observable. | Preserve all notation maps and ambiguity summary. | R8, R14 |
| M062 | Reference guide limitation wording | master backmatter | Replace `does not certify` with direct missing-equation explanation. | Preserve scope boundary. | R13 |
| M063 | Bibliography/project fixture | master backmatter | Replace vague fixture entry with exact public citations and clearly labeled repository-data/source provenance. | Preserve all citations and source traceability. | R14 |
| M064 | Global notation consistency | all active TeX | Enforce one convention and translate source notation at entry/exit. | Preserve source symbols inside explicit comparisons. | R8 |
| M065 | Global domain register | all reader-facing TeX | Contextually replace project-control metaphors; retain real software/statistical/domain uses. | No mechanical banned-word rewrite. | R8 |
| M066 | Global limitations | all reader-facing TeX | Pair positive result, tempting inference, reason, error prevented, and deciding evidence locally. | Preserve direct scientific classifications. | R13 |
| M067 | Global typography/routes/math symbols | all active TeX/PDF | Proofread names, dates, signs, hats, bars, lags, primes, coefficients, references, punctuation, and agreement. | Mathematical/source meaning unchanged unless a checked correction is explained. | R14 |
| M068 | Global rendering | final PDF | Inspect every physical page in order at normal resolution and repair page/interface defects. | Contact sheets/logs are diagnostics only. | R14 |
| M069 | All 283 explicit no-finding entries | all owners | Re-audit after adjacent and structural changes. | No new prerequisite, derivation, notation, language, limitation, story, or rendering defect. | Preserve regression |
| M070 | Narrative spine and human tone | all reader-facing TeX | Record running QE question, belief update, next tension, recurrence, examples, analogies, callbacks, and useful humor at each chapter/Part boundary, then bind each item to an exact final TeX location and disposition (`repaired in body`, `relocated with explanation`, or `intentionally retired with reason`). | Do not convert the report into a dry reference manual or forced comedy; a ledger without a body repair does not close this row. | Narrative regression |

## Execution Rule

No row is closed by a plan, terminology-only edit, transition-only edit,
compilation, or a surviving section title. Closure requires an actual TeX/PDF
repair, protected-content reconciliation, and rendered readback. Rows M054--M060
must have their destinations instantiated and checked before the old rendered
occurrence is suppressed.
