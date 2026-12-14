# Chapters 4–5: source-led exposition repair

Date: 2026-10-23. Status at creation: diagnosis and skeptical repair review
complete; manuscript edits and successor verification pending. This is the
continuation of the recurrence program, not a new model or a release verdict.

## Protected baseline and reader task

Immediate baseline: `build_evidence/recurrence_exec_v16/`, 532 pages,
PDF SHA256 `0f94b0ab2b274eb324ce110a94e35b05f3125e4c98be086dc433387a439ec13e`.
All working source-manifest inputs were checked against that frozen build and
match. The latest packaged delivery is still v15. Earlier frozen versions and
the unrelated dirty harness/test files are protected.

Active files are `source/parts_ii_iii_causal_reader_route.tex` and its Chapter 5
include `source/sme_scene_macro.tex`. The wrapper selects the causal-mechanism
branch; later source-order and lower-bound branches are separate obligations.

The reader is a junior macro-finance researcher with elementary calculus,
probability and macroeconomics. By the end of this unit the reader should be
able to go from a dated payoff and bank funding identity to a conditional
capacity/price mechanism, then from the price of installed capital to dated
investment, capital services, costs, price setting and household saving.
The reader should be able to reconstruct the intervening algebra locally.
This repair preserves the distinction between a conditional mechanism and
an equilibrium BGS result.

## Rendered diagnosis already performed

V16 physical pages 57–86 were opened individually at 120 dpi in ordered groups
of at most six pages during this continuation. Images are in
`/tmp/bgs_v16_continuation/page-057.png` through `page-086.png`.
This record preserves those actual observations; it does not relabel them as
a fresh final-candidate or independent-reader review. Literal inter-segment
reader-state handoffs were not saved at the time, so this note does not claim
the stronger whole-book continuous-reading contract has been completed.

| Physical pages | Actual passage and diagnosis |
|---|---|
| 57–62 | Part opening, safe saving, capital and consol payoffs, funding identity, bank recursion. Definitions are mostly staged, but the coupon deflator differs from printed GK eq. 6 without a local source note; positivity and utility simplification need local statements. |
| 63–68 | Marginal payoffs, linear franchise value, KKT, capacity, purchases, household arbitrage and coupon iteration. Existing derivations should stay. The optimized marginal franchise value can now be closed explicitly. Purchase arithmetic needs deposit-retirement settlement; the accelerator needs conditional equilibrium language. |
| 69–74 | Yield conclusion, numerical installation/capital/cost scenes, start of SW resource account. The yield paragraph incorrectly treats a discounted expected wedge as a realized-return ratio. The scene's real-return introduction names a realized payoff but displays an expected return. Lowercase SW deviations arrive too abruptly. |
| 75–80 | Habit preferences, consumption collection, capital valuation, investment derivatives and capital clock. Preserve the full consumption algebra. The kernel-to-required-return step and the growth factor in the investment FOC are missing. Installed investment and government spending reuse G without warning. |
| 81–86 | Production, Calvo aggregation, indexation, conclusion and Chapter 6 entry. Define gross/net output coefficient and effective discount before use. The Kimball coefficient is imported, not fully derived in the cited local chapter. The final timing aside wrongly delays all inflation response until physical installation. Sparse ending at 85 is not a reason to cut substance. |

## Exact source evidence

All source paths below are relative to
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`.

* GK: `01_primary_foundation_candidates/gertler_karadi_2013_qe_1_2_3.pdf`;
  technical text `04_text_extracts/gertler_karadi_2013_qe_1_2_3_pdftotext.txt`.
  Sections 2.1–2.2.3, equations 4–17, printed pp. 13–18, and sections
  2.4–2.5, equations 23–28, printed pp. 23–27, were read. Rendered physical
  10, 12–14, 22–23 were inspected at 120 dpi. Printed eq. 6 really uses
  `1/P_t`; eqs. 26–27 really put expectation in the denominator. The
  derivative following eq. 16 supports `V_n = eta + nu^k phi`.
* SW: `01_primary_foundation_candidates/smets_wouters_2007_ecbwp722.pdf`;
  technical text `04_text_extracts/smets_wouters_2007_ecbwp722_pdftotext.txt`.
  Section 2, equations 1–10, printed pp. 10–14, and model appendix sections
  1.1–1.3, printed pp. 48–51, were read. Rendered physical 12–15 and 49–52
  were inspected. Household FOCs 14–19 identify the marginal-utility kernel,
  premium-bearing bond payoff, investment derivatives, capital payoff and
  utilization envelope. Main eq. 4 prints an unconditioned next-period
  inflation symbol while its prose calls the return ex ante: the local
  derivation explicitly keeps conditional expectation. Main eq. 10 supplies
  the Kimball coefficient. The appendix's generic concave aggregator alone
  does not establish its exact parameter normalization.

No new external source is required to repair the checked local gaps. The
remaining successor/version/errata search in the master plan stays open.
The existing source-order chapter is a cross-reference, not a substitute for
reading these source passages.

## Baseline display judgments

IDs below are sequential display-environment locators within each chapter,
with the Chapter 5 scene expanded in place. They are local diagnostic IDs,
not replacements for the universal audit's IDs. Multiple numbered align rows
can belong to one environment. Chapter 4 has 43 environments and Chapter 5
has 62; schematic arrows are identified separately from algebra. The source
and scope columns state what was actually judged, not whole-model correctness.

### Chapter 4

| ID / recognizable display | Judgment and required action |
|---|---|
| 4.01 today/tomorrow marginal effects | Local saving perturbation; goods and dates are given. Add positive marginal utility and discount assumptions to entry. |
| 4.02 safe FOC | Interior equality follows from 4.01. Retain separate reminder of the saving margin. |
| 4.03 zero marginal gain | Explicit derivative earns 4.02; useful recurrence, not duplicate deletion. |
| 4.04 household SDF | Division needs positive current marginal utility. Identify simple separable illustration versus richer GK preferences. |
| 4.05 safe Euler | Normalization follows by division. Real safe return is known at t; nominally safe payoff need not be real-safe later. |
| 4.06 capital return | Matches GK eq. 5. Define positive price/quality and depreciation, and explain quality scales rental and resale. |
| 4.07 bond return | Correct under the stated next-date coupon. Define goods price P and disclose difference from printed GK eq. 6. |
| 4.08 funding identity | Forty assets = ten equity + thirty deposits; exact accounting and leverage example retained. |
| 4.09 incentive constraint | GK eq. 10; add theta domain and qualify finite unweighted holdings when Delta=0. |
| 4.10 next net worth | Return on positions chosen t minus deposit repayment t+1; no new position earns early. |
| 4.11 market-value positions | Definitions let the reader differentiate dollars rather than heterogeneous asset units. Preserve. |
| 4.12 net-worth collection | Funding substitution and three contributions checked; fixed-portfolio accounting, not equilibrium response. |
| 4.13 bank recursion | Exit/survival payoffs explicit. State survival probability domain. |
| 4.14 Omega | Optimized homogeneous value supports marginal continuation value. Add eventual substitution after capacity is known. |
| 4.15 augmented SDF | Product separates household state valuation from internal-funds value; retain. |
| 4.16 three marginal payoffs | Partial derivatives hold bank-facing prices and continuation rule fixed; already explicit. |
| 4.17 nu-k, nu-b, eta | Discounted versions of 4.16; conditional expectations use known current positions. |
| 4.18 linear V | The next display verifies additivity rather than claiming homogeneity implies it. Preserve both. |
| 4.19 linear verification | Pulling known positions outside expectation is shown. Finite optimized value and atomistic bank assumptions essential. |
| 4.20 Lagrangian | Multiplier on incentive surplus gives the (1+lambda) coefficient; sign checked. |
| 4.21 KKT | Nonnegative multiplier, feasibility and complementary slackness retained. Weak binding distinguished from positive shadow price. |
| 4.22 private derivative | Interior holding derivative reproduces GK eq. 12. Existing boundary statement retained. |
| 4.23 bond derivative | Delta scales diversion cost and produces GK eq. 13. |
| 4.24 spread FOCs | Solving 4.22–23 yields lambda/(1+lambda); theta=.20 example is teaching arithmetic only. |
| 4.25 adjusted-value substitution | Uses nu-b=Delta nu-k; correct interior common-portfolio reduction. |
| 4.26 carrying capacity | Positive denominator stated. Add V_n substitution and note Delta=0 leaves bond quantity uncapped by this inequality. |
| 4.27 forty-unit capacity | Correct weighted arithmetic; explicitly a separate illustration from the earlier theta/lambda example. |
| 4.28 accelerator arrows | Schematic conditional mechanism. Net-worth decline follows at fixed inherited positions; lambda/price response needs no offsetting household, supply or other changes. Repair prose. |
| 4.29 asset clearing | Bank/household/central-bank shares sum to total supplies; dates and holders stated. |
| 4.30 aggregate capacity | GK eq. 17; aggregate N differs from individual n. |
| 4.31 purchase residual | Substitute clearing into capacity; signs on government purchases and residual bonds checked. |
| 4.32 load 110 | Correct 80+0.5(60); complete financing experiment by stating deposit retirement and fixed net worth/prices/phi. |
| 4.33 load 90 | Purchase twenty private claims releases twenty adjusted units under that settlement. |
| 4.34 load 100 | Purchase twenty bonds releases ten; differentiated recurrence earns relative diversion weight. |
| 4.35 purchase-to-price arrows | Schematic, already qualified by endogenous offset condition. Retain and attach settlement. |
| 4.36 household and deposit FOCs | Differentiate quadratic cost above normal holdings; source cost region explicitly stated. Require positive curvature before dividing. |
| 4.37 direct holdings | Subtract deposit FOC and divide by kappa. Limiting kappa statements concern equilibrium arbitrage, not literal division by zero. |
| 4.38 two limits to arbitrage | Verbal mechanism display, not new theorem. Conditions explained by 4.24 and 4.37. |
| 4.39 one coupon plus resale | Pathwise identity from realized holding return. Define frictionless comparison return before Psi. |
| 4.40 two substitutions | Exact finite recursion; preserve intermediate step. |
| 4.41 H substitutions | Exact pathwise terminal price retained; no stochastic expectation moved across reciprocal. |
| 4.42 infinite consol | Need positive returns, integrability and vanishing conditional terminal value. Explain nonnegative-sum limit. Source discrepancy stays explicit. |
| 4.43 yield definition | Complete geometric sum, inverse-price derivative and 20-to-25 example. Replace unsupported expected-wedge-to-pathwise ordering by a conditional deterministic comparison. |

### Chapter 5

| ID / recognizable display | Judgment and required action |
|---|---|
| 5.01 simplified resource account | Numerical accounting, not SW primitives. Clarify A is a generic resource cost; Calvo pricing itself imposes no separate goods cost. |
| 5.02 quadratic installation cost | Local static illustration differs from later growth-ratio cost. Explicitly separate kappa from household holding curvature. |
| 5.03 producer optimization | Price-taking value less real cost; interior comparison and non-negativity caveat retained. |
| 5.04 investment rule | Derivative and solved choice are shown; positive curvature gives concavity. |
| 5.05 5.20 investment | Retain concrete re-expression of the derivative; teaching values only. |
| 5.06 start-date capital clock | Mapping to later end-date convention is explicit and correct. |
| 5.07 100.20 next stock | Arithmetic preserves inherited 100 and new .20 at next date. |
| 5.08 Cobb–Douglas | Define A and positive inputs/output before optimization. |
| 5.09 input-cost Lagrangian | Required output fixed; positive factor prices and interior choice should be explicit. |
| 5.10 input FOCs | Correct derivatives; real multiplier interpretation retained. |
| 5.11 input ratio | Division valid under interior positive inputs; exponents cancel correctly. |
| 5.12 MC via zeta | The omitted substitution is already supplied. Preserve this intermediate display. |
| 5.13 unit cost | Powers collect to the constant-returns unit-cost expression; conditional factor-price interpretation retained. |
| 5.14 cost ratio .941 | Numeric ratio checked as (10/12)^(1/3), not an equilibrium estimate. |
| 5.15 simple Phillips preview | Define log marginal-cost and inflation units; numerical points must distinguish percent cost from percentage-point inflation. |
| 5.16 expected real return | Correct first-order expectation, wrong preceding description as realized. Show exact deflation and then expectation. |
| 5.17 SW resource row | Main SW eq. 1. Stage lowercase deviations/utilization; supply level and differential accounts before the row. |
| 5.18 one-third-percent crowding | Correct at fixed output and other uses; no behavioral claim. Preserve repeated accounting in scaled units. |
| 5.19 level consumption Euler | Define U_C and positive gross payoff; household multiplier derivation appears below. |
| 5.20 Fisher relation | Mean log gross-return deviation, not exact expected net return; define Pi and r-n accurately. |
| 5.21 deposit premium | SW appendix eq. 16 has premium-bearing bond payoff. Explicitly use e^(v_u) R-n/Pi to connect levels and logs. |
| 5.22 habit objects | Define parameter/labor domains and positive surplus before formal use. |
| 5.23 habit marginal utility | External habit derivative correct; internal-habit boundary retained. |
| 5.24 habit linearization | Requires H=h/gamma<1; put before denominators. |
| 5.25 log utility multiplier | Labor coefficient requires household MRS wage, not markup-inflated market wage. Existing explanation preserved; show MRS derivative locally. |
| 5.26 collected multiplier | Correct substitution of habit weights; m is defined and is not a shock. |
| 5.27 log bond Euler | First-order conditional equation; sign gives current marginal utility plus real return. |
| 5.28 consumption collection | All lag, lead, labor and return coefficients shown. Preserve. |
| 5.29 solved consumption | SW main eq. 2; coefficients consistent with household MRS wage. Preserve. |
| 5.30 no-habit case | Holding labor fixed with sigma=2 is required. Use .01 log-gross return movement, only approximately one net-rate percentage point near gross return one. |
| 5.31 level capital price | SW appendix eq. 18. Define M=beta Lambda'/Lambda and net utilization payoff; separate physical GK quality-shock comparison. |
| 5.32 constrained-bank comparison | Alternative valuation condition, not simultaneous frictionless/bank equations. Hold quality shock at one to compare payoff. |
| 5.33 linear q | Missing kernel normalization and envelope algebra. Derive weights, E M-hat=-r-d, and net-payoff derivative before conclusion; preserve main SW eq. 4 boundary. |
| 5.34 S-prime linearization | Correct to first order from g=gamma exp(i-i-lag), not exact identity; mark approximation. |
| 5.35 two installed-investment derivatives | Correct quotient/product derivatives; define primitive v-i and distinguish installed G from government G first. |
| 5.36 installation FOC | Multipliers differ from bank lambda; make link to household marginal utility explicit. |
| 5.37 investment collection | Missing gamma-cubed future derivative and gamma^(-sigma) multiplier growth. Add both to earn beta gamma^(1-sigma). |
| 5.38 expanded investment | Algebraically correct expansion of 5.37. Keep. |
| 5.39 collected investment | Lag/lead transfer and (1+b-i) coefficient correct. Keep. |
| 5.40 solved investment | SW main eq. 3 with explicitly primitive shock; scaling to coefficient-one shock retained. |
| 5.41 financing-to-investment arrows | Conditional schematic; existing fixed-payoff/adjustment assumptions govern. |
| 5.42 .1005 derivative | Correct 1/9.95; no BGS parameter inference. |
| 5.43 capital clock | Define k-p, k-s, z before this display, not after. |
| 5.44 capital law | SW eq. 8; replace verbal efficiency placeholder with already-explained chi-i v-i and show first-order shares. |
| 5.45 utilization FOC | Net rental benefit less cost; inherited stock cancels for positive stock. Household owns/rents capital in SW. |
| 5.46 services and utilization | SW eqs. 6–7; a-prime/a-double-prime relation gives (1-psi)/psi. Keep explicit definition and limiting case. |
| 5.47 .970/.030 shares | Correct growth-adjusted capital weights; illustrative values retained. |
| 5.48 production | Define fixed-cost gross/net ratio varphi-p before equation. |
| 5.49 net and gross levels | Fixed cost on detrended path; clarify normalization and keep distinction from markup phi-p. |
| 5.50 labor-cost FOC | Differentiated gross output, not net-output marginal product. |
| 5.51 log MC collection | y/varphi-p term is necessary; substitution given. |
| 5.52 compact MC | SW eq. 9 with mc=-markup; factor cost interpretation correct. |
| 5.53 partial MC derivative | -alpha at fixed wages, labor and productivity; no total-equilibrium claim. |
| 5.54 reset-price sum | Simplified first-order Calvo case clearly stated. Define probability/discount domains, log prices and b-p=beta gamma^(1-sigma) for SW application. |
| 5.55 reset recursion | Tail substitution and price-date conversion are shown. Preserve. |
| 5.56 aggregate price index | Reset fraction and survivor fraction generate gap/inflation relation. |
| 5.57 Calvo collection | Substitution cancels survivor terms and gives forward inflation weight b-p. Preserve. |
| 5.58 indexed/Kimball pair | Import exact chi-p from SW eq. 10, explain its economic role/limits. Remove unsupported claim of full local nonlinear derivation. |
| 5.59 indexed collection | Expanding d and collecting current inflation produces (1+b-p iota); disturbance rescaling explicit. |
| 5.60 compact Phillips | Source sign agrees with mc=-markup. Define admissible curvature/indexation domains; flexible-price limiting caveat retained. |
| 5.61 dated supply arrows | Conditional physical sequence. It does not forbid current price response to anticipated future cost. Repair following aside and preceding explanation. |
| 5.62 four-line mechanism | Schematic synthesis of distinct relations, not numerical prediction. Preserve the conditional model-hypothesis conclusion. |

## Repair plan and skeptical review before edits

The exact output contract is a successor TeX/PDF in which the checked local
inferences are reconstructable without losing the numerical scenes, source
qualifications or existing algebra. The live puzzle is how the asset holder
affects price and how that price reaches production and household choices.
The important belief changes are: funding accounting needs an incentive
constraint; expected excess value needs a distinct yield comparison; an
installed-capital price needs both an investment FOC and a physical clock;
that clock limits current production but not forward-looking price setting.

Candidate actions were compared against that contract:

| Action | Expected reader value | Fidelity risk | Decision |
|---|---|---|---|
| Shorten the repeated bank and capital examples | Low: removes retrieval at exactly the next dependency | High loss of teaching steps | Reject |
| Add only citations or an errata table | Low: missing substitutions remain on the page | Low mathematical risk but misses task | Reject |
| Rewrite the complete bank/macro chapters | Uncertain; existing extensive algebra already works | High unnecessary disturbance and review scope | Reject |
| Fill the identified local transitions, correct conditional claims and preserve examples | High: directly addresses observed inference gaps | Controlled by exact source and algebra checks | Select |

The source-order notation is not transplanted wholesale into these causal
chapters. Their common notation is already declared; exact source anchors and
translation boundaries will be local. Default/assumption audit: separable
utility, fixed-price purchases, deterministic yield comparisons and numerical
values are teaching cases, not inherited calibrations. Constant-growth
linearization uses SW's explicit beta/gamma/sigma convention. A generic
Kimball aggregator is insufficient to derive its particular coefficient, so
the coefficient is retained as a source specialization with a precise anchor.

Skeptical audit passes for this repair. Correct baseline: frozen v16, not the
August original. Proxy metrics: no length/count/compile criterion promotes
the book. Hidden assumptions: settlement, terminal-value condition, kernel,
quality shock and log units will be explicit. Unfair comparison: compare the
actual source diff and changed pages, retaining all worked scenes. Environment:
CPU LaTeX and deterministic arithmetic only. Stop condition: unsupported
new economic/model claim blocks that edit; ordinary local gaps trigger repair.
No model runs, estimates, data changes, publication, commit or push.

Selected checks: symbolic marginal franchise identity; first-order net rental
envelope; two-date investment derivatives and growth weights; capital/resource
shares; conditional consol geometric sum/monotonicity; existing calibration
free numerical examples. These support scoped algebra, not source truth or
human comprehension. Preserve a complete TeX diff, build a unique v17,
map and inspect every changed/reflowed page, verify navigation and account
for every changed/removed display. Then continue in chapter order.

## Execution and four ledgers

Completed for this tranche in frozen `recurrence_exec_v18`, 535 pages,
PDF SHA256 `2ea6d58e60c3432d5cc73f600bf79223cb030d069032a029079ad1a6edc554d0`.
Human and independent whole-book acceptance remain open.

| Ledger | Actual result and limit |
|---|---|
| Reader comprehension | The manuscript now supplies the optimized marginal franchise value, dated purchase settlement, conditional price/yield comparison, level-to-log resource account, household kernel substitution, installation-growth weights and capital-service clock. The worked numerical cases and intermediate derivations remain. This is author-reviewed local reconstruction, not human acceptance. |
| Mathematics | `ch4_5_local_algebra_checks.json` records 16 passing deterministic checks. V18 changes only two diagram layouts and a caption relative to the checked v17 mathematical text. The source display rubric above covers 43 Chapter 4 and 62 Chapter 5 baseline environments; it does not close the universal equation ledger or establish the full model's correctness. |
| Source fidelity | GK's next-date coupon correction and reciprocal/expectation discrepancy are explicit. SW's investment growth factors are derived and the exact Kimball coefficient is attributed to source equation 10 rather than claimed as locally derived from a generic aggregator. Sources and technical sections actually inspected are recorded above. |
| Typography | V17 physical 57–89 were read individually in ordered groups of at most six, plus contents 7–15. `v17_ch4_5_rendered_review.json` preserves the segment transitions. V18 physical 61–63 and 67–70 were individually inspected after the three follow-ups. The return labels now fit, the purchase boxes preserve all quantities without duplicated overlapping arrow text, and the yield caption states the deterministic comparison. Zero overfull boxes, warnings and undefined references; 16 inherited underfull diagnostics. |

`v16_v18_page_map.json` locates 39 changed/reflowed pages (7–15 and 59–88).
All 496 mapped unchanged bodies have identical 72-dpi rasters in the recorded
body crop (`v16_v18_exact_carry.json`). Between v17 and v18 the text map finds
only 68–69 changed, while the raster check additionally detects 62's diagram
spacing; all three were reopened. The other 532 mapped body rasters match.
Equality carries prior evidence only within its original scope and is not a
new read. `v18_navigation_checks.json` records 357 preserved outline entries
and 362 valid contents destinations, including named destinations.

The complete substantive diff is `v16_v18_source_delta.patch`, with hashes and
labels in `v16_v18_source_delta.json`. Only the causal-route source, macro
scene and visual catalogue changed. No pre-existing label was removed.
The original 105 display environments remain: the three altered existing
display bodies add punctuation, mark an approximation, or replace the verbal
investment-efficiency placeholder by the derived `chi_i v_i` term. New
displays supply missing substitutions. No worked example, source qualification
or substantive derivation was cut. The two removed arrow labels duplicated
the central purchase box and before/after loads; those boxes and numbers remain.
The caption's removed unconditional claim is replaced by the justified
conditional statement, not retained as an endorsed result.

Residual findings: Chapter 5's ending remains sparse, and the short openings
near physical 75 and 79 merit the later whole-Part pacing pass. They do not
justify removing explanation. The Chapter 6 context page exposed further
source-order repetition and possible cross-chapter inconsistencies; its own
diagnosis and repair is the next action. No model or historical experiment
was changed or run.
