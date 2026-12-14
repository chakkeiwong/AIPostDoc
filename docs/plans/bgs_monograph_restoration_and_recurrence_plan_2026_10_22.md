# BGS monograph: restoration and purposeful recurrence

## Current continuation — 2026-10-24, v114

The 632-page working draft explains source equations and local research
records for readers without project history. C.75 is identified as the
published BGS bank discount-factor approximation; C.20 is explained as the
union's labor-demand constraint. Existing display sequences, labels, citations
and decimal tokens are preserved against the committed v105 checkpoint.
The build has 825 valid internal links, 367 outlines, no LaTeX warnings or
overfull boxes and 17 underfull diagnostics. See R/revisions/
reader_references_2026_10_24/plan_and_result.md for rendered review and limits.

The user's identifier feedback temporarily superseded the Chapter 7 household
frontier. That review remains queued at physical page 159 / printed page 143,
equation 7.11 onward. Whole-book source/version/errata work, continuous reading,
independent review and human acceptance remain pending. Protected v105 and v15
files are unchanged. Next tag: v115. Historical entries below retain their
original meaning and are not the live frontier.

Current continuation: v84 (2026-10-24),607 pages, Chapter4 review/repair complete at author level. Chapter5 is next; next build tag v85. See ch4_v84_result_and_reading.md in the recurrence directory and the live execution-plan opening. Earlier dated status below is historical. Human/release acceptance remains open.

Date: 2026-10-24. Status: provisional recurrence and exposition repairs
through v81; whole-book and human acceptance remain pending.

## Current execution state

Latest verified working candidate: recurrence_exec_v81, 605 pages, SHA256
0f0779f68414c6e359550b298c087ed699886cb92dca68f49a173aeff606ecce.
The latest manuscript changes decompress Chapters 2–3: asset values versus
quantities, variance propagation, the Gaussian integral, two uses of Bayes'
rule, the downstream effect of a wrong return denominator, and the bank's
binding/slack capacity cases. All old numbered displays, labels, citations
and useful examples survive, with 23 new semantic dispositions. Chapter 1's
prior 74-display review and exact reading carry remain documented separately.

Current frontier: Chapter 4 equation/source review, then the remaining
universal/source/errata obligations, cumulative regressions and final continuous
reading. The execution plan controls the current state. The protected v15
package below keeps its historical identity. No accepted release or human
acceptance is claimed. Next unused build: recurrence_exec_v82. Detailed result:
R/revisions/recurrence_2026_10_22/ch2_ch3_v81_result_and_reading.md.

The protected historical review candidate is `recurrence_exec_v15`: 531 pages,
SHA256 `429c9fd09e83639dad51c05df90cd80304c1c369cf1463ab4511eb2e868a889f`.
Its source remained unchanged during the build. The final log has no undefined
references, multiply defined labels, overfull boxes or LaTeX warnings; sixteen
underfull-box diagnostics remain. This is build evidence, not acceptance.

R01–R15's scoped additions are in the manuscript. R16's Chapter28 model/sample
reminders are included; the continuous read has additionally required an
actual equation-to-code example in Chapter24 and corrections to historical
model descriptions. Source-disposition reports for the foundation, central
and tail chapters identify the retained destinations of removed teaching.
The distributed ordered review of frozen v10 is complete, with part of the
tail reviewed as extracted text plus selected page images. It is not a complete
rendered read. V15 additionally repairs contradictory descriptions of the
historical generator and evaluation reference, preserving the numbers and
useful repeated summaries. All 23 latest changed/reflowed pages were inspected
with context; 508 unchanged pages match v14 in full text and 72-dpi raster.
The clean source-package rebuild matches all 531 page texts and renderings,
navigation and compiled inputs. Records are in
`R/revisions/recurrence_2026_10_22/`. The execution plan records intermediate
builds and concrete repairs; its latest state supersedes earlier pilot limits
without upgrading model review to human acceptance.

Current delivery: `R/bgs_monograph_candidate_2026_10_23_v15.pdf` and
`R/bgs_monograph_source_recurrence_2026_10_23_v15.tar.gz`, identified by
`R/recurrence_manifest_2026_10_23_v15.json`. The refreshed execution plan
records completed author-level deletion reconciliation and queues equation/source review,
remaining literature checks, pacing repair and fresh whole-book review.

The requested outcome is a self-contained monograph that teaches cumulatively.
Readers should meet the same important relations several times, with enough
local explanation to use them without recovering an argument from a distant
chapter. Repetition can earn its place by helping readers remember; it need not
introduce another mathematical result.

The previous consolidation preserved many equations and qualifications but
applied too weak a test to explanatory repetition. Preserving a statement
somewhere is not the same as preserving the reader's access to it where it is
needed. The policy review and label accounting do not settle that question.
This plan reopens the pedagogical decisions while protecting the mathematical
repairs and useful additions already made.

This plan is now being executed at the user's instruction. No page-count
target applies, and the work does not claim release readiness.

## 1. Comparators, reader, and evidence

All paths below are relative to `/home/chakwong/python/DynareMCP` unless stated
otherwise. Define:

- `R = docs/AIpostdoc/finalBGS/release_2026_10_21`.
- `V = R/revisions/monograph_2026_10_22`.
- Protected pre-consolidation source: `R/build_evidence/integrated_v16/source`.
- Pre-execution frozen source: `R/build_evidence/monograph_v7/source`.
- Working source before the recurrence execution: `R/source`; its files then
  matched the v7 manifest. The staged source delta is recorded in
  `docs/plans/bgs_monograph_recurrence_execution_plan_2026_10_22.md`.

| Comparator | PDF | SHA256 | Extent |
|---|---|---|---|
| Before consolidation | `R/build_evidence/integrated_v16/bgs_release_candidate_2026_10_21.pdf` | `b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0` | 554 pages |
| Before recurrence execution | `R/build_evidence/monograph_v7/bgs_release_candidate_2026_10_21.pdf` | `75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578` | 529 pages |

The earlier delivered PDF is `R/bgs_monograph_candidate_2026_10_22.pdf`.
The reduction of 25 pages identifies a change to investigate, not an amount to
restore. Additions elsewhere also conceal larger reductions within particular
chapters. The August document remains a historical source for the user's
original examples; it is not the immediate comparator for the October cuts.

**Page convention:** locations below refer to current v7. `238 [253]` means
printed page 238, physical PDF page 253. In the numbered body, physical page
equals printed page plus 15. Headings and source-equation anchors should remain
the edit targets after pagination changes. BGS C.52, for example, is a source
equation number, not the monograph's changing display number.

The assumed reader is a junior macro-finance researcher familiar with calculus,
basic probability and elementary macroeconomics, but not fluent in every
GK/SW/BGS convention, matrix solution method or inference implementation. The
reader should be able to explain the economic mechanism, reconstruct the
important algebra, identify the actual discrepancy, state the required change,
and distinguish a proposed correction from a historically computed result.

This plan uses the frozen source comparison, the earlier consolidation records,
current PDF text and targeted rendered-page inspection. Current physical pages
253, 259, 325, 341, 347 and 355 were inspected visually for the central density
problems. This is not a new continuous read of all 529 pages. Earlier complete
chapter/Part reviews supply leads, not renewed pedagogical acceptance. Fine
dispositions outside the inspected passages remain to be checked in execution.

Policy anchors:

- `/home/chakwong/python/claudecodex/policies/global-scientific-coding-agent-policy.md`,
  “Genre-Appropriate Narrative” and “Review And Acceptance”: recurrence for
  recognition; investigate substantive deletions; shortening does not establish
  readability.
- `/home/chakwong/.codex/skills/write-linear-scholarly-narrative/references/teaching-contract.md`,
  “Purposeful Recurrence”: retrieval, re-expression, deepening and callbacks.
- `/home/chakwong/.codex/skills/repair-scholarly-readability/SKILL.md`: local
  prerequisites, equation exposition and rendered-document verification.

The scholarly-readability mission-control validator passed structural
consistency only. This BGS plan does not change the separate industry-DSGE
survey's milestones, protected artifacts or scientific no-build boundary.

## 2. Editorial decisions

Use five dispositions when reviewing a cut:

| Disposition | Criterion | Treatment |
|---|---|---|
| Restore | A useful explanation, intermediate inference, example or reminder was removed and is needed at this point. | Return its teaching function at the point of use, updating notation and corrections. |
| Recast | The idea is useful but the old table, diagram, prose or placement teaches it poorly. | Preserve the idea in a clearer representation or sequence. |
| Retain current | The explanation survives locally, often with improved algebra. | Protect it; add only the connection that is missing. |
| Keep omitted | The passage repeats adjacent exposition without helping retrieval, interpretation or a new application, or is obsolete authoring scaffolding. | Record the specific surviving counterpart and why the local reader loses nothing. |
| Unresolved | The actual old/current passages have not been compared closely enough. | Inspect before deciding; do not label “redundant” by topic or string similarity. |

A repeated equation is useful when it saves a long backward search, supports a
different inference, restores forgotten timing, or connects two representations.
It may be displayed again with “recall” and the original reference. A distant
cross-reference alone is not a substitute for the needed statement. Conversely,
two adjacent full derivations of the same scalar sum need not both remain when
the steps, example and limiting cases already survive together.

Keep formal derivations in the main teaching sequence. Do not decompress the
introduction while pushing the difficult reasoning into a reference appendix.
Use ordinary economics prose between displays; do not impose a recurring
question–warning–equation–caveat–recap template.

## 3. Specific restoration decisions

The rows distinguish actual restoration from new decompression. A proposed
addition is not evidence that its entire subject is currently absent.

| ID / current location | Evidence and decision | Concrete work | Reader test |
|---|---|---|---|
| R01 — Ch. 1, original 1.23→1.24 issue; 14–15 [29–30] | **Retain current.** The product-rule and price-setting steps are now expanded. | Protect the weights, substitutions, expectations and price-aggregation argument. Reuse the simple price-setting result before the SW extensions in Ch. 7. | Can the reader derive the next expression without supplying the missing derivative? |
| R02 — Ch. 7, production and resource accounting; 113–116 [128–131] | **Retain current.** The productivity shock is exponentiated; hats are locally defined. | Preserve `exp(epsilon)` and the detrended log-deviation definition. Repeat the relevant unit convention at later applications, especially C.66 and the financial block. | Can the reader move from the level equation to the first-order row and say which variables cannot be logged? |
| R03 — Ch. 9, duration map; 156–160 [171–175] | **Retain current; do not restore the deleted scene wholesale.** The scalar recursion, 1/1.8/2.44 arithmetic, geometric sum, limiting cases, matrix proof, terminal rule and inequality examples survive in `parts_ii_iii_causal_reader_route.tex`. | Add explicit callbacks at Chs. 10–11 that identify the same inherited state, forcing term, duration and terminal condition in source notation. | Does the matrix calculation feel like a generalization of the familiar path? |
| R04 — Ch. 14, C.52–C.68 opening; 237–239 [252–254] | **Restore/recast economic orientation.** The old “Original-Paper First Guide To The Nonfinancial Linear Rows” explained the Euler terms and a dependency graph. The current opening retains the block's purpose but moves quickly from a row catalogue to multiplier algebra. | Before C.52, recall consumption smoothing, habit and the real funding return. Restore a small, dated dependency diagram; explain the arrows as dependencies, not a solved causal ordering. Interpret the collected Euler row after deriving it. Retain all new habit and substitution steps. | Can the reader say why yesterday's consumption, expected consumption and the real return appear before decoding their coefficients? |
| R05 — Ch. 14, C.55–C.68; approximately 239–242 [254–257] | **Expand current explanations.** Household absorption and the investment-to-capital chain already appear. | Add a conditional holdings example beside C.55–C.56; recall whose assets clearing assigns to banks. Revisit installed capital versus services before C.59–C.65. Connect the price/wage rows to marginal cost and the household wage just derived. | Can the reader carry a spread change through household holdings, investment and next-period services without jumping chapters? |
| R06 — Ch. 14, C.69–C.77; 243–250 [258–265] | **Restore differentiated interpretation; retain all algebra.** Source/corrected rows, hats, weights and product rules survive, but several distinct scales and shadow values arrive in close succession. | Restate the balance sheet and incentive constraint in economic terms. Recall the local meanings of lambda, nu and mu, then show one proportional-to-absolute conversion before C.69/C.71. Interpret C.72–C.74 as discounted excess returns and continuation value. Recall the entrant base before C.77. | Can the reader explain why a proportional change in a shadow value must be multiplied by its steady value? |
| R07 — Ch. 14, C.78–C.85; 251–253 [266–268] | **Recast orientation as one dated calculation.** The fiscal, payoff, clearing and observation equations already survive. | Follow one inherited bond through purchase price, current coupon/continuation value, fiscal payment and measured purchase amount. Place unit arithmetic beside C.84–C.85. | Can the reader distinguish a realized holding return from an expected next-period return and a purchase quantity from its GDP-scaled observation? |
| R08 — Ch. 14, C.86–C.96; 254–259 [269–274] | **Add a differentiated recurrence.** AR(1), ARMA and AR(2) equations, companion forms and receiver explanations survive. | Add one same-innovation memory comparison before the companion-state discussion. Then return to the source's actual minus-MA sign and two-lag purchase processes. | Can the reader state what must be remembered tomorrow for each process, and why eleven innovations need not mean eleven state coordinates? |
| R09 — Ch. 14, post-C.96 closure; 259–264 [274–279] | **Recast the lost overview as a concrete observation chain.** Flexible allocation, output gap, helpers and observation equations remain. | Trace output and its flexible-price counterpart to the gap used in policy; separately trace the model quantity to the recorded growth/rate/purchase series. Recall trend and quarterly/annualized units locally. | Can the reader identify what the database records and what must still be inferred? |
| R10 — Ch. 16, joint effects; 288–300 [303–315] | **Retain current and expand consequences.** The three entrant laws, conditional Euler at adjacent dates, current/future bond effects, current/lagged liquidity and capital timeline survive. | Return to the existing 170-total/100-bank entrant example, add the twenty-unit holder swap, and connect its next-period entrant effect to aggregate wealth and capacity. Add a short local timeline and retrieve notation before its use, even though reference tables follow. | Can the reader distinguish source bank-held entry, the historical hybrid and the full-total comparator, including dates and financing assumptions? |
| R11 — Ch. 18, problem/remedy exposition; 310–325 [325–340] | **Keep precise findings; decompress their introduction.** The correction table and timelines already exist. | Ground the opening in one familiar discrepancy before the summary table. At each correction, reconnect the economic relation to the printed formula, derived correction, inspected code and implementation status. Do this in prose, without repeating five subheadings for every issue. | Can the reader state what is wrong, what changes, why, and whether the corrected model has actually been run? |
| R12 — Ch. 19, posterior and liquidity; 329–330 [344–345] | **Retain current numerical explanations.** Likelihood/prior decomposition and the positive-liquidity anchor are already explicit. | Make the transitions explain why the comparison now moves from model equations to software, densities and recomputation. Preserve the reported 1.8231292 = 0.0534862 + 1.7696430 decomposition and the actual liquidity anchor. | Can the reader separate a different prior, a filter discrepancy and a changed economic model? |
| R13 — Ch. 19, transforms and covariance; 331–332 [346–347] | **New decompression beyond restoration.** Logistic/Jacobian arithmetic and full scalar/multivariate Hessian rules already exist; the curvature page is dense. | Insert a scalar Gaussian width example before inverse curvature is used as covariance. Explain steady-state recomputation separately, then return to the existing logistic example and finally the multivariate rule. Keep every chain-rule term. | Can the reader distinguish uncertainty, coordinate scaling, stale coefficients and a numerically invalid covariance? |
| R14 — Ch. 20, scalar filtering and four uses; 338–346 [353–361] | **Retain current; do not restore the removed tail wholesale.** The square-completion derivation, four uses and product-ridge example survive. | Preserve the corrected callback to Chapter 2's 0.8/1.4/1.1 filter example, then use the distinct 8/10/9 bank-net-worth case locally before carrying it into vector notation. Recall state uncertainty versus observation noise before the likelihood. Name the model/data/path in each subsequent comparison. | Can the reader explain why the filter update and the likelihood answer different questions about the same observation, and which example is being recalled? |
| R15 — Ch. 21; 351–375 [366–390] | **Retain relocated examples; add factual reminders.** The capital clock, saved-class compatibility, excluded-root and signed-margin examples now sit beside their consequences. The ridge illustration still lacks the BGS bank-capacity and installation channels that give its axes economic meaning. | Precede each result with its model/sample/path identity and immediately recall the earlier mechanism it tests. Connect BGS banker survival/continuation $\theta$ to the bank value, surviving net worth and capacity equations; connect investment-shock scale $\sigma_i$ to C.58--C.59 and the capital-return path. Label the toy relation as an illustration, not a structural BGS equation; rename the figure axis from “bank amplification” to banker survival. | Can the reader say how the two parameters reach overlapping observables through different channels, and what the local ridge evidence does not establish? |
| R16 — Ch. 22 and technical record, 377–491 [392–506] | **Local recurrence, not a fresh general exposition.** The conclusion and technical chapters have different reading uses. | In Ch. 22 return to the purchase and its three signs. In Chs. 23–30 recall only the quantities, units, candidate and evidence needed for the result being inspected. Preserve substantive reference content. | Can a reader entering a technical result identify the exact calculation and its connection to the main argument? |

The most urgent restoration is R04–R09. The most urgent decompression that
cannot be solved by pasting old prose is R10–R13.

### Source locations for execution

Use these files under `R/source`, with the stable headings/labels as boundaries.
Line numbers refer to the current source and will move after edits.

| Work | Active source and anchor |
|---|---|
| Chs. 1–3 | `concept_first_frontmatter.tex`, `concept_first_part_i.tex`, `statistical_object_handoff.tex`; follow their included teaching scenes. |
| Chs. 4–5, 8–9 | `parts_ii_iii_causal_reader_route.tex`; the retained duration lesson begins near line 2056, “Build the duration map one period at a time.” |
| Chs. 6–7, 11 | Marker-selected foundation sections of `bgs_mathematical_economic_teaching_reconstruction.tex`; confirm active entry through `bgs_domain_reader_rewrite.tex` and the Part include files. |
| Chs. 12–13 | `chapter_7_reader_route.tex`, `sme_scene_bgs_candidate.tex` and `mathematical_teaching_bridge.tex`; existing entrant-base example `eq:sme-bgs-candidate-entrant-base`. |
| R04–R09 | `chapter_7_source_led_archive.tex`: nonfinancial section 1586; financial section 2031; fiscal/bond subsection 2675; shock section 2841; policy/measurement completion 3306. Exact equation anchors include `eq:bgs-c52-level-sdf-start`, `eq:bgs-c71-left-expansion`, `eq:bgs-c79-level-ladder` and `eq:bgs-c94-c95-qe-processes-expanded`. |
| Old economic orientation to harvest | The same Chapter 14 filename in frozen v16, especially “Original-Paper First Guide To The Nonfinancial Linear Rows,” its consumption/direct-holding explanations and “A beginner's dependency graph after restating the paper.” Use `V/central_consolidation.md` to locate the financial, fiscal, shock and closure passages; do not execute its old deletion instructions again. |
| Chs. 15–17 | `part_iv_candidate_and_evidence_route.tex`; the active Ch. 16 block is the first guarded block in `part_iv_candidate_and_evidence_archive.tex`, beginning “One Return Across Dated Contracts.” Entrant laws: `eq:branch-l68a`, `eq:branch-l68b`, `eq:branch-entrant-historical-hybrid`. |
| Ch. 18 | `paper_appendix_mathematical_issues_reader_chapter.tex`, including its correction table and “The Capital Clock Comes First.” |
| Ch. 19 | Active pydsge chapter in `bgs_mathematical_economic_teaching_reconstruction.tex`: posterior discussion near 8484, transformations near 8601; `eq:repair-density-transform` and `eq:repair-hessian-transform`. |
| Chs. 20–22 | `parts_v_vi_scientific_reader_route.tex`, `sme_scene_computation.tex`, `errors_and_gaps_linear_synthesis.tex`. The surviving four-use/ridge explanation is near lines 470–530 of the first file. |

The main wrapper is `R/bgs_release_candidate_2026_10_21.tex`; dispatch is
controlled through `bgs_forensic_opening_repaired_main.tex`. Several large
files contain inactive or alternatively selected bodies. A search hit alone
must never be counted as a passage retained in the PDF. Resolve the technical
record's selected inputs through this wrapper before editing Chs. 23–30.

### Material that should remain omitted

1. A second adjacent scalar/geometric-series lesson in Ch. 9 when the current
   lesson already includes its algebra, numbers and limiting cases. The later
   source-coordinate callback has a different purpose and should be added.
2. Repeated complete C.52–C.68 or C.69–C.77 tours that duplicate nearby final
   equations without supplying additional interpretation. Harvest their useful
   prose, examples and orientations; retain a second display where distance or
   a new inference justifies it.
3. Multiple complete lists of all eleven shock laws, and repeated full helper/
   observable lists immediately before the surviving individual derivations.
4. The old Ch. 16 candidate-tree restarts, repeated “complete model” checklists,
   and repeated source-dispute introductions. A settled error must not become
   an equally valid modeling choice merely because it occupies a branch.
5. The removed Ch. 20 tail that repeats the four uses and ridge already taught
   later in that chapter. Retain the later passage and improve the connection.
6. Ch. 21's repeated five-premise/four-world/roadmap openings. Keep their useful
   examples at the consequence they explain, with local reminders where needed.
7. Repeated declarations that a passage is source-led, reviewed, complete or
   about to proceed. Keep exact citations and real uncertainty; remove repeated
   descriptions of the authoring process from the narrative.
8. Superseded mistakes: the non-exponentiated productivity shock, undefined
   hats, the missing 1.23→1.24 steps, omitted steady weights, or the wrong bond
   derivative. Literal source errors remain visible where compared with their
   corrections; they must never return as endorsed equations.

These are passage-specific decisions, not permission to remove every recap,
every repeated equation, every overview or every qualification.

## 4. Recurrence map across the monograph

The central recurrence is the purchase: **who sells, whose balance sheet
changes, which return changes, when production responds, what is observed, and
what the computation establishes**. Auxiliary recurring examples should remain
stable within their own threads; not every mathematical concept needs to be
forced into the purchase example.

| Chapter / current entry page | What to retrieve at the actual point of use | Form and new purpose |
|---|---|---|
| 1 — 2 [17] | Household budget, Euler tradeoff, firm pricing, market clearing. | Establish the simple relations fully. Retain the worked arithmetic and intermediate derivatives that later chapters can recall. |
| 2 — 28 [43] | The same household/firm equation from Ch. 1. | Read it successively as a dated decision, level relation and local movement. Before hidden states, separate the economic quantity from its recorded measurement. |
| 3 — 36 [51] | A corrected equation versus a complete economy. | Reuse one familiar timing or unit example to distinguish deriving a relation, reconstructing a model and reproducing a reported number. |
| 4 — 43 [58] | Household valuation and the asset's dated payoff. | Return to the purchase as a balance-sheet transfer. Retain the distinct ten-unit local constraint illustration and label its different assumptions. |
| 5 — 54 [69] | Required return, asset price, household saving and bank capacity. | Follow the purchase into q, investment and future capital services, then inflation and consumption. Reintroduce each prior relation when its arrow is used. |
| 6 — 71 [86] | The bank mechanism of Ch. 4. | Before GK bank optimization and direct holdings, translate the familiar balance sheet into the source symbols. Explain what asset-specific pledgeability and continuation value add. |
| 7 — 109 [124] | Ch. 1 Euler/Calvo logic and Ch. 5 transmission. | Recall the simpler formula immediately before habit, growth, indexation or Kimball terms modify it. Make exact recovery claims only when all relevant preference/technology restrictions are stated. |
| 8 — 145 [160] | Actual rate, desired rate and anticipated continuation. | Use the familiar consumption/inflation equations to show why clipping today's rate does not select a complete equilibrium path. |
| 9 — 155 [170] | The guessed spell and terminal rule from Ch. 8. | Preserve the scalar forward path, then its matrix form and signed inequality test. |
| 10 — 161 [176] | Ch. 9's state, forcing, duration and endpoint. | Briefly reproduce the relation being generalized; map it to OccBin's matrices before the recursion. |
| 11 — 165 [180] | The same spell and the conditions making an inverse legitimate. | Revisit redundant versus inconsistent equations when QL/rank preprocessing appears. Recall the finite sum when a closed-form inverse fails. |
| 12 — 179 [194] | Bank constraint, macro propagation, observed/hidden states and path consistency. | Reactivate each at its corresponding BGS section; avoid a long all-foundations recap at the opening. Keep the existing 170/100 entrant and capital-clock examples. |
| 13 — 206 [221] | The twenty-unit purchase and its declared seller/settlement. | Follow exactly that transaction across household valuation, bank constraint, spell and observation. Translate reused symbols such as Omega when source traditions give them different meanings. |
| 14 — 213 [228] | Chs. 6–7 source foundations and Ch. 13's transaction. | Retrieve prerequisites at each equation family: Euler at C.52, portfolio absorption at C.55, capital timing at C.59, bank constraint at C.69, bond clock at C.79, observation units at C.84, shock memory at C.86 and gap/measurement after C.96. |
| 15 — 277 [292] | The exact level relation behind each disputed linear row. | Recall only the relevant formula, then distinguish a source error, source/code difference and separately defined comparator. |
| 16 — 288 [303] | The same dates, holdings and units. | Deepen the earlier examples into joint effects: entrant wealth plus survivor wealth, current liquidity plus inherited cashflow, investment today plus services tomorrow. |
| 17 — 301 [316] | One declared candidate, parameter vector, data and path. | Let the same purchase be replayed, scored and tested for regime consistency. Show why these tests can disagree without a logical contradiction. |
| 18 — 310 [325] | The level payoff, bank ownership base and local derivative. | Return to the earlier examples as a diagnosis: identify the faulty term, derive its replacement and state the code/run consequence. |
| 19 — 326 [341] | Hidden-state likelihood, prior, bank liquidity channels and parameter dependence. | Repeat the exact definitions needed before the posterior decomposition, zero-liquidity experiment, transformation and covariance discussion. Add the scalar curvature example. |
| 20 — 338 [353] | The Ch. 2 hidden-state problem and Ch. 19 density distinction. | Re-express the same scalar update in vector form. A short reminder of likelihood versus posterior is warranted even though Ch. 19 already taught it. |
| 21 — 351 [366] | For each finding: which economy, sample, path and test. | Return to the mechanism when reading the numerical consequence. Deepen the ridge from abstract ab to the actual confounded bank channels. |
| 22 — 377 [392] | Original purchase, investment/inflation/consumption signs and unsettled model differences. | Explain what the complete argument now permits the reader to conclude, preserving the distinction between conditional mechanism and replay evidence. |
| 23 — 383 [398] | The distinctions in Chs. 17 and 20. | At each technical comparison recall the exact candidate and computation; add detail that reproduces or challenges the conclusion. |
| 24 — 401 [416] | Model variable, code variable, unit and date. | Before YAML/MOD translation, work one equation through the mapping; before mode files, recall density coordinates and covariance purpose. |
| 25–26 — 410 [425], 415 [430] | The tested model/sample and identity of the published figure/table. | Attach result-specific context before numbers. Do not let a nearby successful result confer validity on a different object. |
| 27–28 — 419 [434], 429 [444] | Meaning of replay, matched likelihood, posterior exploration and exact path. | Retrieve the relevant criterion at the corresponding historical calculation. Preserve distinct populations, units and failed diagnostics. |
| 29–30 — 453 [468], 484 [499] | Figure-specific observable/normalization and the established correction. | Reconnect detailed source/code comparisons to the main finding. Keep reference use possible without restarting the monograph's whole argument. |
| References A–C — 493 [508] onward | Notation and worked source concordances. | Keep lookup value and the complete examples. Check that no definition or intermediate inference needed in the main narrative exists only here. |

Do not add a recap at every heading. Insert one where a prior result becomes a
premise again, after a long gap, at a change of notation/representation, or
where several unfamiliar ideas would otherwise enter together. Each proposed
reminder must be assessed against what the preceding page actually supplies.

## 5. Worked additions that make the plan concrete

These are illustrative arithmetic, not BGS calibrations or new research results.
They must be labeled accordingly in the manuscript. Preserve the source's
symbols and dates when integrating them.

**A. Return to the existing entrant example, rather than introduce unrelated
asset totals.** Ch. 12 already uses total assets 170, bank-held assets 100 and a
ten-percent entrant transfer. For an elementary one-asset illustration, set its
price and trend-growth factor to one. The source bank-held base gives entrant
funds 10; a full-total comparator gives 17.

In Ch. 16 let the central bank buy twenty units from the bank at date t. Under
the already declared settlement convention, deposits fall by the same twenty;
incumbent net worth is unchanged on impact. Total assets remain 170, bank-held
assets become 80, and nonbank holdings rise from 70 to 90. The lagged source
transfer responds at t+1: entrant funds fall from 10 to 8. The pure total-base
comparator stays at 17. This is a direct accounting effect with prices and
other channels held fixed, not a solved QE response.

The historical hybrid requires a separate comparison. Its bank steady weight
multiplies the total-quantity deviation, so the holder swap gives zero direct
entrant response. In a separate one-percent expansion of all holdings, its
direct wealth increment is 0.10, while the full-total comparator's is 0.17.
The two perturbations distinguish all three laws. Use absolute wealth changes,
retain each law's own steady reference and say that a complete alternative
transfer law also needs a financing counterpart. In Ch. 18 a short recall of
this same case explains why replacing total-quantity deviations with bank-held
deviations is a substantive implementation correction.

**B. Make the financial weights visible before C.71.** If a positive stock has
steady value 100, a two-percent first-order movement means an absolute change
of 2. A shadow value with steady value 0.4 changes by 0.004 when it rises one
percent. Thus, holding the asset quantity at 100, simultaneous one-percent
movements in lambda = 0.4 and nu = 0.1 change `(lambda - nu) × 100` by
`(0.004 - 0.001) × 100 = 0.3`. Subtracting the two proportional movements
without their weights would incorrectly give zero. Follow this arithmetic
with the existing product rule, including the asset-price/quantity movement.

Return to the contrast at zero steady liquidity: a movement from zero to two
is an absolute change of two; a percentage change relative to zero is undefined.
With quarterly GDP of 100, two units are a quarterly share 0.02 and, if the
declared observable uses percent of annualized GDP, 0.5 percent. Do not confuse
the fraction, percentage and annualized convention. Reuse this example at the
measurement conversion and the Ch. 18 correction.

**C. Let the familiar Euler tradeoff survive its richer notation.** Before the
C.52 algebra, recall that the safe real return is the reward for postponing
consumption. Habit makes yesterday's consumption matter. After the full
derivation, illustrate H = h/gamma = 0.5 and sigma_c = 1: current consumption
has weights 1/3 on lagged and 2/3 on expected future consumption, and coefficient
-1/3 on the deposit-return deviation. Holding those consumption terms fixed,
a 0.01 return deviation contributes -0.00333 to current log consumption.
Explain why this is a conditional contribution; equilibrium expectations need
not stay fixed. Retain the full nonseparable-preference labor term in the
general equation.

**D. Show shock memory before a companion matrix.** Starting from zero history,
give the same unit innovation at date zero and no subsequent innovations to
three illustrative processes: AR(1) with coefficient 0.5; ARMA(1,1) with AR
coefficient 0.5 and lagged-innovation coefficient -0.25; AR(2) with coefficients
0.5 and 0.2. Their first three states are respectively `(1, 0.5, 0.25)`,
`(1, 0.25, 0.125)` and `(1, 0.5, 0.45)`. A small timeline exposes what must be
stored. These coefficients teach memory; they do not compare fitted BGS shock
variances or replace its source processes.

**E. Explain covariance through width before transforming Hessians.** For
`f(theta) = constant - a(theta - m)^2/2`, a > 0, curvature gives precision a
and Gaussian variance 1/a. At a = 100 the standard deviation is 0.1; at a = 1
it is 1. Zero curvature cannot supply a finite inverse-curvature approximation;
negative precision cannot describe a local Gaussian mode. This does not by
itself diagnose which historical failure occurred or identify data separately
from prior information. Then return to the existing logistic example and
preserve all three terms of the Hessian chain rule. This makes the matrix
formula answer a question the reader already understands.

**F. Carry one filter example across representations.** Keep the current
prediction 8, observation 10, P = R = 0.08, gain 1/2 and updated mean 9. Before
the vector filter, identify the scalar counterparts of the state, observation
matrix, innovation and innovation covariance. Recall why the likelihood scores
the surprise before seeing it, while the update revises the state after seeing
it. The next posterior comparison can then reuse that distinction instead of
restarting Bayes' rule as disconnected terminology.

## 6. Visual restoration

Fifteen removed placements were inspected through their definitions in
`source/visual_master_catalog.tex`. Their continued existence in that file is
not evidence that a reader sees them. Equally, a suggestive caption is not
evidence that the drawing explains its question.

| Old placement(s) | Decision | Useful visual treatment |
|---|---|---|
| P034, rank | Keep the generic boxes omitted. | Use the surviving duplicate-versus-inconsistent equation example at rank preprocessing; add a small matrix annotation if needed. |
| P037, equation families | Do not restore a generic households→banks→policy→data overview just to fill space. | Restore the concrete economic dependency picture specified for R04. |
| P089, evidence | Keep the generic evidence boxes omitted. | Use actual named results and their different conclusions where the comparison occurs. |
| P178, financial scales | Recast. Its arrows do not show the three units named in its question. | Use the stock/shadow-value/liquidity arithmetic in example B. |
| P180, fiscal/bond/measurement | Recast. | Show the acquisition price, current coupon and continuation price on dates, then the observation conversion. |
| P181–P183, shocks | Replace the three generic maps with one differentiated comparison. | Draw the innovation/state-memory timeline in example D beside the process equations. |
| P184, closure | Recast if a visual helps after prose. | Show a concrete model-output→growth-observation chain and the separate flexible-output→gap relation. |
| P186–P188, candidate trees | Keep omitted. | Distinguish established errors, historical implementations and defined comparators in the local argument; do not revive a false free-choice tree. |
| P191, entrant base | Restore its purpose with an actual worked comparison. | Show the same 170 total / 100 bank holdings before and after the twenty-unit transfer, with the t+1 entrant consequence. |
| P192, capital clock | Recast locally in Ch. 16 if the present prose still burdens the reader. | Label inherited services at t, installation/end-of-t stock, services at t+1 and their payoffs. Do not imply that an end-of-t stock is first defined at t+1. Ch. 18 already has a usable timeline. |
| P247, experiment cards | Keep the generic cards omitted. | Use the existing numerical filter and density examples to explain what is calculated. |

## 7. Execution sequence and verification

1. **Finish the deletion comparison before manuscript edits.** Use
   `V/body_delta.patch`, `body_delta.json`, `content_preservation.md`, the
   label map and both frozen source trees. For each removed explanatory
   passage identify its old location, actual current rendered counterpart,
   teaching function and one of the five dispositions. Trace marker-selected
   inputs; inactive source text is not preservation. All substantive removals
   need a checked disposition. Extend the existing record rather than build a
   new controller or validator family.
2. **Pilot the dense transition at C.52–C.71 in Ch. 14.** Implement R04–R06
   with economic paragraphs, the Euler example and units/product-rule example,
   keeping the source's derivation order and every necessary intermediate step.
   Inspect the resulting contiguous pages and their entry/exit passages. The
   pilot tests whether recurrence actually lowers the reconstruction burden;
   it does not license another whole-book style replacement.
3. **Complete Ch. 14 and its immediate dependencies.** Implement R07–R09,
   reconnect Chs. 12–13, and reread the complete chapter. Check that imported
   reminders faithfully match Chs. 4–7 and the actual source model.
4. **Repair Chs. 15–18 as a connected argument.** Distinguish findings from
   legitimate alternatives, implement the holder-swap/current-versus-inherited
   consequences in Ch. 16, retain Ch. 17's experiment identities, then use
   those familiar relations to explain the concrete remedies in Ch. 18.
5. **Decompress Chs. 19–21.** Insert curvature-before-matrix teaching, connect
   the scalar/vector filter, preserve the posterior and liquidity numerical
   anchors, and attach local model/path/sample reminders to each finding.
6. **Complete the earlier and later recurrence checks.** Apply the Chs. 1–11
   and 22–30 rows above, including source-notation changes and technical-entry
   context. Preserve passages that already do this work. Additions from one
   stage can require a focused return to another; the sequence is not a ban on
   repairing dependencies.
7. **Read the resulting book as a book.** Review complete affected Parts in
   order, cumulative prefixes after every two Parts, then the whole final PDF.
   Use continuous normal-resolution segments, not contact sheets. Recheck
   recurrence for both absence and overload, along with introduction/conclusion
   consistency. Record human acceptance separately from author/model review.

During drafting, ask these questions at the actual changed passages:

- Does the preceding page supply the quantities and economic reason for the
  next equation, or does the new reminder need to occur earlier?
- Can the reader perform the substitution/derivative and explain the sign,
  timing and units without the source PDF open?
- Does the recurrence retrieve something needed now, or merely announce that
  the topic was discussed elsewhere?
- At a correction, can the reader name the wrong term, replacement, source/code
  distinction and actual implementation status?
- At a result, can the reader identify the tested economy, parameter/sample/
  regime conditions and the conclusion justified by this calculation?
- Does the text retain the qualifiers that distinguish a conditional example,
  a local derivative and a full equilibrium or posterior result?

Use the existing build tool after actual TeX changes, with a new unique tag:

```bash
python3 docs/AIpostdoc/finalBGS/release_2026_10_21/review_tools/build_candidate.py --tag recurrence_v1
```

For subsequent builds choose unused tags. Inspect the log, references, affected
rendered pages and body diff. Compare to **both** v16 (lost teaching) and v7
(repairs and new derivations that must survive). Keep known source errors
distinct from corrected equations and all historical numerical claims bound to
the systems actually run. Preserve original deliveries and frozen build trees.

The original fine-grained ledger's unresolved equation/source obligations do
not become passed through this editorial plan or its targeted examples.
Update the existing review evidence to the actual final candidate; no label or
page count certifies comprehension. Human feedback can refine provisional
drafting; absence of feedback is not a reason to discard authorized safe work,
but it cannot establish final reader acceptance.

## 8. Skeptical review of this plan

| Risk examined | Finding / control |
|---|---|
| Wrong baseline | Compare the immediate pre-consolidation v16 with v7, not only the original August PDF. Protect both mathematical repairs and old teaching. Hashes and working-source equality checked. |
| Shorter/longer as a proxy | Neither 529 nor 554 pages is a target. The criterion is reconstructable reasoning at the point of use. |
| “Preserved somewhere” treated as local teaching | Require an actual rendered destination and entry-prerequisite check. Distant archives and inactive TeX do not satisfy this. |
| Restoring a corrected error | Restore interpretation around the checked formulas. Keep literal erroneous source rows only as identified comparisons. |
| Restoring what already survives | Ch. 9, Ch. 16, Ch. 19's likelihood/Jacobian examples and Ch. 20's four uses have been checked explicitly; the plan protects them. |
| New examples change the model | Label the arithmetic illustrative; state frozen prices, settlement, dates, units and reference values. Do not infer an equilibrium effect from a partial comparison. |
| Mixing two existing teaching cases | Reuse Ch. 12's 170/100 entrant example and Ch. 13's twenty-unit transaction. Keep Ch. 4's separate ten-unit constraint illustration explicitly separate. |
| A generic diagram substitutes for explanation | Inspect the drawing itself; redraw scales, dates and quantities rather than revive generic boxes. |
| New repetition becomes another template | Use varied prose, arithmetic, limits and diagrams at actual points of need; no per-section recap quota. |
| Prior reviewer agreement treated as acceptance | Earlier reviews establish inspected content only. The user's objection reopens the pedagogical judgment. |
| Overclaim from limited inspection | This plan identifies specific checked passages and proposed coverage; it is not a fresh whole-document audit. Uninspected deletions remain unresolved. |
| Environment/source routing mismatch | Active source matches the v7 manifest. Edit the marker-selected bodies actually used by the wrapper, not similarly named inactive copies. Use the existing local CPU LaTeX build. |
| Missing stop/repair conditions | An unsupported source claim, changed scientific target or unaccounted substantive deletion blocks acceptance and triggers focused investigation. Continue independent editorial work. A build alone, a positive style score or a page increase cannot close the task. |

Review conclusion: the plan is suitable for staged editorial execution because
it distinguishes actual losses, surviving teaching and new decompression,
preserves the checked mathematics, and has passage-specific reader tests.
It is not yet a completed deletion-by-deletion audit or a release verdict.
No simulations, model/data changes, package installations, publication,
commit/push or new authoring runtime are required for this plan.

Plan verification: reread the proposed dispositions against the inspected old
and current passages; confirmed both PDF hashes and working-source agreement
with v7; checked the arithmetic of examples A–F and the posterior decomposition
with a short standard-library calculation. In particular, the entrant example
uses the existing 170/100 case and distinguishes the hybrid from the full-total
law with a second perturbation. These checks validate the planning examples,
not the full BGS model or reader acceptance. Review was author self-review,
not a new independent review.

Execution update, 2026-10-22: the bounded candidate and its rendered Chapter
14, 16, 18, 19 and 20 passages are recorded in
`docs/plans/bgs_monograph_recurrence_execution_plan_2026_10_22.md`. The
independent plan review required retaining the deletion and whole-book gates
and limiting the entrant example to its direct entrant-wealth component; the
final local wording now includes those qualifications. The v7-to-current
delta is additive in five active files, so this tranche removed no current
equation or explanation. It has not dispositioned the earlier v16-to-v7
removals, completed the full recurrence map, or received a continuous whole-
book/human read. The candidate is provisional, not a release version. Those
open tasks—not another page-count target—are the next work under this plan.
