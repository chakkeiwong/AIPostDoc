# Foundation chapters: bounded preservation and recurrence review

> Historical bounded record. The completed 75-hunk v16→v9 source comparison,
> scoped v9→v10 check, relocations and exclusions are recorded in
> `final_foundations_recurrence_regression.md`. Current continuous v10 rendered
> coverage is recorded separately in `foundations_v10_continuous_regression.md`.
> Do not treat the unresolved older coverage below as the latest source-audit status.

Date: 2026-10-22. Reviewer: `monograph_foundations_review`.
Scope: active Chapters 1–13 and the active Chapter 19 pydsge block. This is a
passage-level disposition of principal consolidation changes and targeted
rendered checks. It is not an exhaustive deletion audit, a continuous reread
of all scoped pages, mathematical/source certification, or human acceptance.
No TeX, model, numerical result, or delivered PDF was changed by this reviewer.

## Comparators, routing, and skeptical preflight

`R` denotes `docs/AIpostdoc/finalBGS/release_2026_10_21`. Source line anchors
refer to `R/build_evidence/<tag>/source`; section/equation names control if
later edits shift lines. Body printed page = physical PDF page minus 15.

| Build | Pages | PDF SHA256 |
|---|---:|---|
| `integrated_v16` | 554 | `b2608759edba4eb272a3161f5a063adff8a741e27bcd77380bd82b3051a6a7d0` |
| `monograph_v7` | 529 | `75986b7f9a149f68f8e670cabea61106e655e25502f77251055a4149d68a2578` |
| `recurrence_exec_v4` | 531 | `ea6c337bf5d48d542d77224824b3461bc3449ab677d826cfa388564bf263f15b` |

Hashes and page counts were checked. v16 is the protected pre-consolidation
comparator; v7 is the consolidated comparator and remained delivered at audit
start; v4 is the rendered candidate checked here. Parent subsequently built
v5/v6. The four scoped files `bgs_mathematical_economic_teaching_reconstruction.tex`,
`parts_ii_iii_causal_reader_route.tex`, `chapter_7_reader_route.tex`, and
`mathematical_teaching_bridge.tex` are unchanged v4→v6. This carries their
source findings forward, not a visual review of v6 or later callbacks.

Preflight passed for this bounded review: these are the correct before/after
sources; neither is assumed mathematically perfect; page count is not the
criterion; preservation somewhere does not establish accessibility at first
use. An unresolved substantive deletion, or restoration of a corrected error,
blocks the affected passage. No model run, external retrieval, or new
scientific default is needed for the preservation question.

Active dispatch was inspected. `bgs_domain_reader_rewrite.tex` forwards to
`bgs_mathematical_economic_teaching_reconstruction.tex`; detailed GK/SW, OBC,
and pydsge chapters are marker-selected. Inactive duplicate text in
`bgs_forensic_opening_repaired_main.tex` does not count as retained teaching.
The active pydsge block is v16 lines 8212–8721, v7 8313–8870, and v4
8313–8884. Chapter 10’s selected compact block starts at
`BGSORIGINALPARTIIISOURCECOMPACTSTART`; reminders inserted before that marker
can be absent from the rendered compact chapter.

## Passage dispositions

`Retain current` protects checked surviving teaching. `Recast` requests a
local reminder, not wholesale restoration. `Keep omitted` applies to duplicate
framing rather than unique mathematics. No page restoration target is used.

| Passage and source anchors | Checked teaching delta | Disposition |
|---|---|---|
| Ch. 1, `concept_first_frontmatter.tex`, `eq:panel-reset-price-problem` through `eq:panel-phillips-curve`, current 798–943 | Original 1.23→1.24 gap now includes profit product rule, finite tail, conditional-expectation recursion, differentiated price index, and explicit substitution. | **Retain current.** Retrieve the simple Phillips curve in Ch. 7; never restore the compressed gap. |
| Chs. 1–3, concept-first inputs and `statistical_object_handoff.tex` | Checked changes add Cobb–Douglas ratio-to-cost substitution, balance-sheet product weights, Gaussian filter bridge, and replay/reconstruction interpretation. `sme_scene_equation_reading.tex` is unchanged. | **Retain current** checked deltas. Full continuous rendered read remains open. |
| Ch. 3, `sme_scene_reconstruction.tex` | Hypothetical “7.94” is replaced by the actual historical BGS maximum and bank-valuation propagation. | **Keep omitted** old illustrative figure; preserve historical qualification. |
| Chs. 4–5, `parts_ii_iii_causal_reader_route.tex`, yield/installation passages | Two coupon substitutions precede the yield sum; bank versus frictionless pricing, investment derivatives at both dates, and toy-to-SW transition are explicit. | **Retain current.** No unique loss identified in checked passages. |
| Ch. 6, v16 2052–2169 “Reference Map Before The Equations” → current 4102–4219 “The Derived GK Relations At A Glance” | Notation/mechanism/dependency maps and balance-sheet illustration moved after derivations; directional wording is repaired. Rendered at printed 102–104 [physical 117–119]. | **Retain relocation.** Do not recreate the long preliminary tour. |
| Ch. 6, v16 dictionary 2171–2284 → current 4221–4334 | Definitions, gross-return/source ambiguity, SDF explanation, and timing table survive. Household variables and bank holdings also have local first-use explanations; 2158–2160 explains uncertain real payoff inside expectation. | **Retain current.** No confirmed nominal-safe/real-riskless first-use regression. Exact source ambiguity survives at 4279–4296. |
| Ch. 6, v16 BGS bridge 3457–3496 → current 4407–4447 | Bridge follows GK derivations and keeps scaling/limited-equivalence qualification. TB1–TB5 become Pricing, Bank value, Capacity, Purchases, Equilibrium. | **Retain relocation and substantive names.** Keep old administrative IDs omitted. |
| Ch. 7, v16 preview 4831–5224 → current 6189–6583 “Translating The Derived SW Equations Into BGS” | Detailed habit Euler, investment, Calvo/Kimball differential, price-index drift, wage indexation/collection now precede recap. Tool-witness paragraph is replaced by dates/scale requirements. | **Retain current; recast two precursor reminders** below. Do not restore whole preview. |
| Ch. 7 production/resource accounting, especially `eq:sw-resource`, 4840–4860 | Exponential productivity multiplier and local detrended-hat definitions preserve original user corrections. | **Retain current (R02).** Recall relevant units in later applications; a blanket new glossary is unnecessary. |
| Ch. 9, removed standalone `sme_scene_efficient_obc.tex` tail → active `parts_ii_iii_causal_reader_route.tex` 2057–2267 | Scalar law, 1/1.8/2.44, limiting cases, matrix finite sum/proof, terminal rule, rank conditions, inequality checks, and inconsistency example survive. Terminal-zero target is explicitly an arithmetic imposition, not equilibrium continuation. | **Keep duplicate scene omitted; retain current; recast Chs. 10–11 callbacks (R03).** |
| Chs. 10–11, compact OccBin and efficient-OBC blocks | Two regimes, backward rules, state/control map, rank examples, affine recursion, equilibrium tests remain. New control normalization requires nonsingular C and shows premultiplication/substitution. | **Retain current.** Add retrieval at exact locations below. |
| Ch. 12, `chapter_7_reader_route.tex`, convention input now at “How A Convention Changes The Economy,” around 934ff | Examples follow main relations/closure. Capital clock, continuation value, 170/100 entrants, shock receivers, bond units, and zero liquidity remain. Local household/bank valuation recall at 453–460 replaces stale forward Omega reference. | **Retain relocation and local recall.** They repair prerequisite order. |
| Ch. 12, `sme_scene_bgs_candidate.tex` | Generic scene framing/diagram and World One…Six headings are removed/recast; equations, numbers, conditions, qualifications remain. Nominal-coupon toy is distinguished from BGS real coupon/decay. | **Keep generic framing omitted; retain distinctions.** Six examples are not independent admissible switches. |
| Ch. 12 filter derivation | Centered ensemble columns, covariance dimensions, and cancellation of 1/(J−1) added. | **Retain current decompression.** |
| Ch. 13, `mathematical_teaching_bridge.tex` | Three small edits restrict delayed effects to installation channel, allow earlier demand/labor/utilization/expectations effects, and fix stale Part IV transition. Twenty-unit bank-seller/deposit-retirement example remains; Omega/Psi notation changes are locally explained. | **Retain current.** Do not restore overbroad claim that all production/inflation effects wait for installation. |
| Active Ch. 19 pydsge block | v16→v7 adds likelihood product/log-sum and prior, exact gap decomposition 1.8231292=0.0534862+1.7696430, Jacobian probability argument, logistic numbers, scalar Hessian chain rule, and exit example. No substantive deletion found in active block. | **Retain current.** Preserve calculation/inference and repaired/unresolved distinctions. |
| Ch. 19 v7→v4 curvature addition, printed 333 [348] | Fourteen lines add exact Gaussian, variance 1/a, SD .1 at a=100 and 1 at a=1. Local approximation and historical-diagnosis limits remain; multivariate chain rule remains. | **Retain additive recurrence.** |

## Exact remaining callback actions

Anchors below use frozen v4/v6
`bgs_mathematical_economic_teaching_reconstruction.tex`. They are advice to the
parent, not claims about later working edits.

1. **Ch. 7 before 4910 / `eq:sw-consumption`.** Recall Chapter 1’s actual
   relation `u'(C_0)=beta R u'(C_1)` (`eq:panel-euler`): marginal utility
   forgone today equals discounted marginal utility from tomorrow’s payoff.
   Its displayed special case is log utility; do not attribute a general CRRA
   formula to that passage. Explain that the same saving comparison now uses
   habit- and labor-dependent marginal utility, uncertain real payoff, and
   the stated wedge. Two or three sentences and the familiar relation are
   sufficient before the existing coefficient derivation.
2. **Ch. 7 before 5531, Price Markup section.** Retrieve
   `pi_t=beta E_t pi_{t+1}+kappa_p mc_t`
   (`eq:panel-phillips-curve`) and its two ingredients: optimal reset price
   and aggregation with surviving prices. Explain that indexation and
   variable-elasticity/Kimball demand add the new lag/slope terms. Preserve
   markup = minus marginal cost. This completes R01’s reuse action.
3. **Ch. 10 after 6694, before 6696, inside active compact block.** Recall
   the previous lesson’s inherited state, forcing, proposed duration, and
   ordinary continuation. The matrices now solve that same conditional path
   for all variables, after which rates must validate the proposed regime
   sequence. Do not identify primitive OccBin matrices one-for-one with a
   solved scalar coefficient. The earlier 6669–6675 wherebox is not rendered
   by the compact selection.
4. **Ch. 11 before 7559, Closed-Form Spell Solution.** Retrieve Chapter 9’s
   `x_(t+1)=0.8*x_t+1`, initial zero, and path 1, 1.8, 2.44. N now propagates
   a vector, `q_0*bar r` supplies constant forcing, and k counts binding
   transitions. The following current paragraph supplies terminal conditions.
   Distinguish a known initial value in arithmetic from controls chosen to
   satisfy continuation. The max-feedback illustration at 7314–7324 already
   exists and should not be duplicated. This completes the useful R03 cue.

Ch. 6’s nominal-safe/real-riskless concern is **not a confirmed defect**: local
SDF prose keeps the random real payoff inside expectation, policy derivation
shows conversion, and dictionary states the exact source ambiguity. A short
cross-reference is optional; wholesale glossary restoration is not justified.

## Actual rendered inspection and unresolved intervals

Normal-resolution v4 pages viewed in this continuation: physical 86, 87, 90,
91, 92, 117, 119, 132, 176, 180, 215, 217, 218, 219, 221, 225, 343, 346,
348, 349, 350, 351. Images are in
`/tmp/bgs_foundations_deletion_2026_10_22/v4_pNNN.png`. No clipping identified
on these checked pages. This does not mean every available rendered image
was read.

The rendered sample confirms residual voice/layout issues: recurring blue
questions, generic diagrams, boxes, and “Visual.” captions interrupt the
argument. Printed 165 [180] has two consecutive generic diagrams. Printed
104 [119] ends with a stranded dictionary subheading. These are reader-path
issues for a continuous pass, not grounds to restore deleted algebra.

Explicitly unresolved for this reviewer:

- Fresh continuous rendered comparison of Chapters 1–5 and all pages between
  GK/SW/OBC samples. Source-hunk preservation does not substitute for it.
- Continuous Ch. 12–13 read across moves, especially whether the long C-row
  catalogues still precede sufficient motivation. Surviving examples do not
  establish that every transition teaches well.
- Continuous rendered Ch. 19, including likelihood/Jacobian pages between
  samples. Source additions were compared; every page was not viewed.
- Remaining v16→v7 hunks outside the passage families above; Chapters 14–18
  and 20 onward belong to the parent/other assigned reviewers. This report
  does not close the global deletion ledger.
- Parent’s new callbacks and later builds need focused rendered regression.
  This report stops at v4 rendering and scoped v4→v6 equality.

## Policy implications and bounded verdict

Relevant repair/linear-narrative skills and teaching/equation references were
read in full earlier in this review. Scholarly-readability mission files and
validator were checked; validation establishes structural consistency only.
Unrelated industry-DSGE milestones must not be advanced. Policy hashes match
the earlier review: global
`6e579cc52079bd4d6eaf59ec103eeea7232dc1d4cd43f41bbb30ef4b274cffa0`, literature
`d48fbd27212fabfa230097b150d244e7ce046fbb022ba09f199b7895844f28b1`, humanizer
`523bcd9a71c76b568dfb9f316b9327a89f9d977407b57b6ff2a0e3f5b40c23af`. Global
reader-facing sections, literature policy, and initial humanizer guidance
were inspected, not every clause certified.

Preservation evidence supports keeping current expanded derivations and
adding concrete reminders. It does not support wholesale restoration of old
preliminary maps or duplicate scalar lessons. R01/R03 address remaining
retrieval costs while the original shock, hats, and price-setting repairs
remain protected. Preservation somewhere is not teaching at the point of use.

The whole-monograph complaint stays open: workflow-like headings/diagrams
remain, some source catalogues are still dense, and compilation/preservation
cannot establish a natural cumulative argument. Earlier incomplete forward
citation/version/errata coverage is also not resolved here. Human acceptance,
whole-book review completion, and final release readiness remain unclaimed.
No numerical result or new corrected model was executed or validated.
