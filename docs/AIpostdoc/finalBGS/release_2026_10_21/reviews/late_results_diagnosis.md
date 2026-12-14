# Later results and diagnosis: baseline pages 331–417

Date: 2026-10-21 (Asia/Hong_Kong). Read-only assignment under the reviewed
master release program. Reviewer: native Codex colleague `coverage_plan_review`.
Status: **rendered diagnosis complete for pages 331–417; named source checks
remain open below**. No manuscript edits or new scientific runs.

Baseline: `docs/AIpostdoc/finalBGS/bgs_final_2026_08_12.pdf`, SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.
Physical PDF pages are used below; printed Arabic page = PDF page minus 15.
Source paths abbreviate
`docs/AIpostdoc/finalBGS/bgs_reader_journey_transition_repair_2026_08_09/`.
The exact rendered baseline controls. The repaired inventory is navigation,
not evidence that the mathematics was read.

Skeptical preflight: the main hazards are confusing fixed-mask simulation with
exact equilibrium, a posterior point/ridge with inference, and restored runtime
compatibility with model correctness. The comparison is against the exact
baseline, its local result artifacts, and source equations when inspected.
The assignment permits diagnosis only. A factual or mathematical discrepancy
is recorded and work continues through page 417. Missing underlying evidence
remains pending; no new experiment or invented resolution is allowed.

Rendering: PyMuPDF at scale 1.7 (122.4 dpi, 1041×1347 pixels), one normal-size
PNG per page at `/tmp/bgs_release_2026_10_21/late_renders/page-NNN.png`.
Images are actually opened in ordered groups of at most six pages. Text/source
extraction assists checking and finding anchors. Prior context pages 324–330
was read from extracted text; it is not claimed as rendered coverage.

## Issue register

| ID | Exact anchor | Defect or question | Required disposition |
| --- | --- | --- | --- |
| LR01 | PDF 335, unnumbered `M_t=Lambda_t/Lambda_{t-1}` and `hat M_t=-r^d_{t-1}`; `paper_appendix_mathematical_issues_reader_chapter.tex:154` onward | A realized stochastic discount-factor ratio is equated to the negative lagged safe-rate deviation by “denominator logic.” The household Euler equation generally fixes a conditional expectation of the ratio, not its realized value. Need inspect the earlier/source derivation before accepting the pathwise equality. | Retain a deterministic/perfect-foresight qualification if that is the intended local comparison, or keep the valuation innovation and condition the expectation correctly. Carry the same correction into C.75 diagnoses and valuation consequences. Source check pending. |
| LR02 | PDF 335–336, P063/P064 comparison figures | The label “compare the same object” overlaps the tops of both neighboring boxes. The text is readable only with effort and the comparison arrow crowds the label. | Move label above the arrow with sufficient separation or revise the figure widths; inspect every reuse of this comparison macro. Rendering defect confirmed from both pages. |
| LR03 | PDF 340–341; `paper_appendix_mathematical_issues_reader_chapter.tex:334` and `:385` | `r^n=max(0,r^s)` is followed by `FFRobs=400(bar r+r^n)`. The former treats zero as the level bound; the latter treats `r^n` as a deviation around a positive steady rate. These conventions cannot both describe the same zero lower bound without an explicit shift. `bar Robs+r^n` on 340 also omits the annualization scale used on 341. | Define actual and notional quarterly level/deviation rates, the shifted bound, and the observation scaling in one place; propagate throughout repeated diagnosis and OBC chapters. Confirmed internal inconsistency; exact source convention pending. |
| LR04 | PDF 339, liquidity shadow fixed point; `paper_appendix_mathematical_issues_reader_chapter.tex:299` | A branch-specific formula with numerator `beta theta rho(mu lambda_L+Omega R)` is presented as a generic steady-state shadow value despite the earlier source-C.38/YAML distinction. No denominator domain or valuation-stability condition accompanies the display. | Identify its exact branch and derivation, distinguish nonzero denominator from a convergent continuation-value condition, and keep the other source branch visible. Check against source before promoting a unique fixed point. |
| LR05 | PDF 337 | Two lines completing the entrant paragraph occupy a separate nearly blank page before the next section. | Repair forced pagination/float constraints after body changes; preserve the continuation text. |
| LR06 | PDF 341; `paper_appendix_mathematical_issues_reader_chapter.tex:393` | The text points to a later chapter titled “What Object Is the Computer Being Asked to Calculate?”, but the actual Chapter 20 title is “Test the BGS Candidate: From Computed Object to Evidence.” | Replace stale prose titles with current numbered cross-references; check all repeated “verification-record” claims against the active structure. |

## Ordered segment notes

Additional confirmed issues and questions from the continuing read:

- **LR07**, PDF344, `paper_appendix_mathematical_issues_reader_chapter.tex:521`: says a holder swap changes bank-held assets only under the bank-held entrant convention. The swap changes holdings under both conventions; it changes entrant capitalization only under the bank-held base. Replace the incorrect noun phrase, retaining fixed-price assumptions.
- **LR08**, PDF356/358–359, (20.5), (20.7), (20.9), `sme_scene_computation.tex` and `parts_v_vi_scientific_reader_route.tex:79–89,125–128`: the full BGS transition is homogeneous `x=T_s xlag+G_s epsilon`, but a nonzero lower bound generally gives an affine regime map. No constant-state augmentation is declared, and s is described as just slack/binding rather than the needed spell-dependent selector. Declare an illustrative reference or include the intercept/augmented state and selector, including the predictive mean. Code mapping pending.
- **LR09**, PDF360 (20.20), `parts_v_vi_scientific_reader_route.tex:220–227`: pi is called quarterly log inflation and then bar pi is added. It must be the deviation from steady quarterly log inflation. Tighten total/deviation meaning, net/log rate language, and the zero-stock ratio's percentage factor.
- **LR10**, PDF362 after (20.28), `parts_v_vi_scientific_reader_route.tex:333–341`: `H_z=J' H_theta J` at a stationary point holds for a scalar objective composed with a coordinate map, not automatically for a transformed log density including the Jacobian required in (20.26). Modes generally move with density coordinates. Name the objective; include log-Jacobian curvature and chain-rule gradient terms for the density, or explicitly describe proposal-covariance transport. Later treatment still to inspect.
- **LR11**, PDF366 after (20.36): lambda=0 is said to leave positive continuation value whenever persistence and retained value remain. Need positive numerator/denominator and the valuation condition `|beta theta rho(1+mu)|<1`; source branch must be named (LR04). Fixed-point rearrangement itself is correct when denominator is nonzero.
- **LR12**, PDF368–369: separated short-chain ridge medians and split diagnostics establish failed mixing in the tested runs, not by themselves likelihood non-identification or a unique absence of an isolated mode. Check actual profile/ridge evidence before retaining categorical chapter title and sentence “The missing evidence is discriminating identification, not merely more patience.” Preserve observed ridge directions; distinguish statistical identification from sampler exploration. Evidence review pending.

### LR-S01: pages 331–336

Entry understanding: the restricted implementation has one-point likelihood
agreement after prior decomposition; stored author output reproduces headline
extrema; tested official masks lack exact selector acceptance; none of these
facts selects a unique full-BGS model. The next task is to locate the first
equation or source convention responsible for each discrepancy.

Read page 331's Part title, page 332's paper-versus-software distinction,
Chapter 18's purpose on 333, and the capital/valuation/entrant diagnoses on
334–336. The chapter's causal ordering is comprehensible: investment timing
sets the payoff date, then the valuation and entrant definitions change bank
capacity. The schematic chain on 333 is a timing reminder, not a quantitative
derivation. The service equation `K^s_t=U_t K^p_{t-1}` correctly distinguishes
current services from end-of-period installation under the declared timing.
The capital payoff on 334 needs the same real/nominal and utilization/shock
conventions as its earlier derivation; no independent full-BGS payoff verdict
is inferred from this schematic summary.

Checked the shock-normalization arithmetic on 335: with the displayed teaching
values, `(1-(1-delta)/gamma)*(1+beta)*gamma^2*S''*v_i = .004975`, the comparator
is `.0025`, and their difference `.002475` equals the displayed beta-only
difference. These numbers illustrate a fixed written shock under distinct
normalizations; they do not establish equivalent stochastic processes. The
primitive-versus-scaled shock source question remains tied to the earlier
Chapter 7 repair.

The valuation product `Omega=M H` and the definition of `H` are readable, but
the move to a pathwise negative lagged safe rate is not justified by the text
(LR01). The entrant illustration on 336 is arithmetically correct: `.1*170=17`,
`.1*100=10`, `.1*80=8`; the claim is conditional on fixed asset prices and the
selected capitalization base. Its description of the total-asset form as a
controlled comparator preserves the source boundary. Source branch selection
is not established by that example. The P063/P064 figure overlap is confirmed
(LR02).

Exit understanding: the timing and shock-scaling comparisons have concrete
local consequences, and a fixed-price holder swap changes entrant funds only
under the bank-held base; the realized discount-factor/risk-free-return link
still needs an expectation qualification before its sign diagnosis is valid.
Next question: how do the long-bond payoff, liquidity units, wage block, and
measurement choices further constrain the candidate model?

## Check and source-evidence status

This section will collect the actual equation-family and result-artifact
checks as the ordered read proceeds. A segment's existence does not imply that
all external source claims within it have been verified.

### LR-S02: pages 337–342

Entry understanding: the timing and shock-scaling comparisons have concrete
local consequences, and a fixed-price holder swap changes entrant funds only
under the bank-held base; the realized discount-factor/risk-free-return link
still needs an expectation qualification before its sign diagnosis is valid.

Read the entrant continuation, long-bond payoff, liquidity units/shadow value,
actual/notional/observed rates, wage gap, measurement transforms, and the
Appendix C closure argument. For the bond payoff, differentiation at a fixed
coupon yields `bar R_b (r_b,t+q_b,t-1)=kappa_b q_b,t` for proportional/log
first-order deviations; the current-price coefficient is positive and the
acquisition-price coefficient negative. The level expression is coherent for
a real coupon/price convention, but exact source C.47/C.79 transcription is
pending a source check. The paragraph correctly explains why every receiving
bank/fiscal/spread relation must use the same return.

The zero-baseline argument is correct: `log L` cannot be defined at `L=0`;
a level deviation remains meaningful. A ratio `L/(P Y)` also requires nominal
`L` or a stated price conversion, which should be made explicit at the source
mapping. The displayed shadow-value formula cannot be certified as a generic
BGS relation without naming the branch and denominator conditions (LR04).
Setting its `lambda_L` term to zero does not algebraically eliminate the
`Omega R` contribution, conditional on the formula's validity and nonzero
denominator.

The three rate equations on 340 contradict the additive steady-rate observation
on 341 unless their units are translated (LR03). The wage gap
`mu^w=w-w^h` is a log-wage markup relation, not a subtraction of two arbitrary
wage levels; its intended convention should accompany the recap. Growth and
annualized inflation transformations on 341 are first-order/log conventions:
`bar gamma` must mean log trend growth, and `bar pi` a quarterly log inflation
rate, not the gross factors used in other chapters. Those meanings are not
restated here. The stock-to-GDP conversion and flexible-allocation requirement
are substantively useful. The closure chain is a dependency diagram, not an
equation or proof that every named source omission exists; the latter still
requires the exact source inventory.

Exit understanding: bond-return signs follow from the level payoff; liquidity
at zero needs a level variable; rate and observation units must be reconciled;
and the printed Appendix C equations need explicit flexible allocation,
measurement, steady-state, shock, and regime definitions before a likelihood
is a fully declared object. Next question: which implementation failures are
mere runtime compatibility problems, and which expose a changed mathematical
target?

### LR-S03: pages 343–348

Entry understanding: bond-return signs follow from the level payoff; liquidity
at zero needs a level variable; rate and observation units must be reconciled;
and the printed Appendix C equations need explicit flexible allocation,
measurement, steady-state, shock, and regime definitions before a likelihood
is a fully declared object.

Read Appendix I–L diagnoses and the Chapter19 transition. I's source-near
profile is explicitly not a posterior or paper-error verdict; J distinguishes
caption endpoints from prose; K separates a stale predicate from a finite
poorly identified reconstruction; L enumerates borrower, aggregation, debt
stabilization, and covariance closure. Exact source assertions remain pending
checks. Closing causal list contains LR07. Chapter19 correctly separates
compatibility, changed equations/helpers, posterior geometry, and regime
validity. YAML calibration/transform/prior/measurement roles are staged.
Zeroing direct liquidity need not erase continuation or lagged cash flow;
validity of the selected continuation formula is still a source question.

Exit understanding: compatibility permits evaluation but does not select the
model; liquidity affects multiple equations; kernel differences must be split
into likelihood and prior before being interpreted economically.

### LR-S04: pages 349–354

Entry understanding: compatibility permits evaluation but does not select the
model; liquidity affects multiple equations; kernel differences must be split
into likelihood and prior before being interpreted economically.

Read liquidity interventions, posterior identity, runtime descriptions, and
PartVI opening. `.149+.74106106027890639` rounds to `.8901`. The posterior
identity is correct on a common parameter measure and with finite positive
normalizer. Timings compare distinct recorded workloads descriptively without
a software ranking. Source checks are pending. D258 total4319.09s versus
2213.90+2078.79s may include overhead; it is not an error without inspecting
the manifest. The finite-family phrase on354 must mean listed interpretations,
not a verified closed family (page329 explicitly denies the latter).

Exit understanding: timings describe workloads, not software superiority;
transition, measurement, probability coordinates, and solution rule must now
be defined before agreement can be tested.

### LR-S05: pages 355–360

Entry understanding: timings describe workloads, not software superiority;
transition, measurement, probability coordinates, and solution rule must now
be defined before agreement can be tested.

Read (20.1)–(20.22). P=R=.08 gives gain .5, posterior mean9, and log-density
without the Gaussian constant `-.5*(log(.16)+4/.16)=-11.583709...`; -11.58
is correct. Independent Gaussian innovations/measurement errors should be
stated before the reference filter, along with positive-definite S for its
inverse/density. The homogeneous full-BGS map has LR08. Fixed-regime
linear-Gaussian (20.8)–(20.18) dimensions and updates are correct under these
conditions; the text properly calls the ensemble filter an approximation on360.
Growth and GDP-ratio linearization are coherent for appropriately detrended
levels; inflation/zero-stock percentage units need LR09. The product ridge
ab=1 correctly separates predictive means from parameter identification.

Exit understanding: likelihood scores surprises under declared uncertainty;
replay, parity, posterior exploration, and regime validation answer different
questions. BGS affine/selector conventions remain to be supplied.

### LR-S06: pages 361–366

Entry understanding: likelihood scores surprises under declared uncertainty;
replay, parity, posterior exploration, and regime validation answer different
questions. BGS affine/selector conventions remain to be supplied.

Read (20.23)–(20.36) and generated-data/liquidity derivations. Logistic
derivative, scalar density Jacobian, first-order covariance transport for
nonsingular J, and posterior normalization are correct with finite evidence.
Hessian interpretation has LR10. The displayed kernel sums/differences agree
at printed precision; artifact provenance/four-point residuals remain pending.
The generated-data paragraph correctly rejects shock-name fallback and
scale-mismatched truth, limiting the repaired result to implementation parity.
Continuation algebra follows by collecting coefficients; positivity needs
LR11 and source branch LR04. No scientific run was performed.

Exit understanding: common probability coordinates and recomputed derived
parameters are prerequisites for parity; generated-data agreement does not
establish identification or exactness; liquidity needs source/domain repair.
Next question: what does the actual Chapter21 evidence support?

### LR-S07: pages 367–372

Entry understanding: common probability coordinates and recomputed derived
parameters are prerequisites for parity; generated-data agreement does not
establish identification or exactness; liquidity needs source/domain repair.

Read Chapter21 through the I–L reconstruction summary. Toy equation(21.1)
teaches a local linear combination; it is not an estimated BGS equation, and
the text identifies it as stripped down. Ridge evidence must distinguish
author-sampler diagnostics, restricted local chains, and likelihood profiles
(LR12). (21.3) correctly averages paired path differences by draw then takes
outcome-specific temporal extrema, rather than averaging over time. Local D140
phase result confirms the 2000draw construction and all three printed values.
Its old aggregate flags do not by themselves support the later event-level
exactness verdict; the latter needs its own event artifacts. (21.4)–(21.5)
give a consistent max-rule tie convention, but exact code family4 acceptance
at equality must be reconciled. Diagram overlap LR02 recurs on370.
The chapter qualifies forced-path differences as stored scales, not welfare
percentages, and avoids interpreting a finite-grid failure as global
nonexistence. Tables/figures retain correct distinctions between summary
reproduction, plot route, and structural regeneration. Their row counts and
sampler shape remain pending raw-artifact checks.

Exit understanding: released output reproduces the three extrema; separate
posterior and regime checks constrain their interpretation. The next passage
must locate the exact equation or computation at which each inference fails.

### LR-S08: pages 373–378

Entry understanding: released output reproduces the three extrema; separate
posterior and regime checks constrain their interpretation. The next passage
must locate the exact equation or computation at which each inference fails.

Read diagnostic premises, four illustrative failure classes, and the capital
clock/shock discussion. (21.7) arithmetic is correct: .95*100+5=100, with
beginning-of-period stock convention stated in the example. Its K_t differs
from end-of-period K^p_t below, so preserve both labels or explicitly map them.
(21.8) uses the same max-rule tie convention as21.4–21.5. Restricted-domain
root failure does not imply no unrestricted root, correctly illustrated by
x=2 versus |x|<1. (21.9) beta-only normalization difference and teaching
numbers agree. (21.10)'s rental payoff needs the convention checked earlier:
if MPK is with respect to services U K^p, a unit of installed capital yields
U*MPK less utilization cost; if it already means installed-capital derivative,
define it. No full payoff correctness follows from this shorthand alone.
The near-empty page378 repeats LR05.

Exit understanding: date, payoff definition, shock scaling, and search domain
must match before a numerical failure has economic meaning. The next bank
diagnoses inherit the realized-SDF and source-branch issues already found.

### LR-S09: pages 379–384

Entry understanding: date, payoff definition, shock scaling, and search domain
must match before a numerical failure has economic meaning. The next bank
diagnoses inherit the realized-SDF and source-branch issues already found.

Read (21.11)–(21.23). The pathwise household ratio to lagged safe-return
equality reappears explicitly as(21.12), reinforcing LR01. Bank-held entrant
example 17versus10→8 is consistent and conditional on fixed prices. Long-bond
level payoff fixes the opposite current/lagged price signs for the stated
coupon convention. Source coefficient ambiguity remains a source issue.
Zero-stock level subtraction (21.14) is correct, but nominal-GDP scaling
requires compatible real/nominal units. Liquidity fixed point repeats LR04/11.
(21.17) and (21.22) repeat LR03's level/deviation contradiction on the same
page382. Wage-gap sign is correct given `mu_w=w-w_h`; exact b_w/iota_w/kappa_w
and habit/shock definitions need their preceding source derivation and cannot
be certified from this recap. Growth/inflation observations repeat LR09.
Generated-data repair properly limits the parity test to 0.15sigma scale and
does not extrapolate it through changed regimes.

Exit understanding: the economics of entrant funds and bond-price signs is
clear, but SDF realization, liquidity branch, and rate units still invalidate
specific repeated equations. Computational conclusions require matched
coordinates and correctly bounded evidence.

### LR-S10: pages 385–390

Entry understanding: the economics of entrant funds and bond-price signs is
clear, but SDF realization, liquidity branch, and rate units still invalidate
specific repeated equations. Computational conclusions require matched
coordinates and correctly bounded evidence.

Read total derivative(21.24), transform(21.25–26), compatibility/search/rank
diagnoses, initial-state matching, ridge/replay summaries, and I–L branches.
Chain rule for d=f(theta) is correct; freezing d changes the target's total
derivative. Density Jacobian is correct on the declared measure. A redundant
row example has one independent equation; preserving the same timed system
and recovery map is the relevant condition. Full column rank belongs to the
specific eliminated block, not to validity of an orthogonal row operation in
general; name that block in the detailed treatment. On387 the 13.22 author
split statistic is juxtaposed with three local ridge chains; it must not be
mistaken for their rough3.82 statistic (LR12). Recurring comparison figures
overlap on388. Candidate/evidence version boundaries on390 are good and
should govern all earlier uses of “the posterior”.

Exit understanding: compatibility and redundant-row repair differ from model
repair; a result belongs to the candidate that generated it. The conclusion
must preserve those separate objects and their actual levels of support.

### LR-S11: pages 391–396

Entry understanding: compatibility and redundant-row repair differ from model
repair; a result belongs to the candidate that generated it. The conclusion
must preserve those separate objects and their actual levels of support.

Read the diagnosis ending, PartVII, and full committee conclusion. The
conditional mechanism is distinguished from the unresolved numerical effects,
and exact headline interpretation is withheld. However the declaration that
“every later technical result is tied to this declared candidate” on395 is
false literally: the later record includes author objects and superseded
D246/B16 branches. Preserve named candidate ownership, not blanket identity.
The proposed evidence upgrade on396 says a quantitative error bound could
support *exact* structural effect sizes; a finite nonzero bound supports
quantified approximate effects, not exactness. This is **LR13**, exact
anchor `parts_v_vi_scientific_reader_route.tex` committee evidence item3.
The source-backed model-selection and new-data clauses remain real research
requirements; this release review does not authorize or perform them.

Exit understanding: the report can support a conditional mechanism and
reproduction of released numerical summaries, but its exact-effect and
identification claims need careful candidate and approximation boundaries.
Next task: check the technical evidence chapter's exact formulas and records.

### LR-S12: pages 397–402

Entry understanding: the report can support a conditional mechanism and
reproduction of released numerical summaries, but its exact-effect and
identification claims need careful candidate and approximation boundaries.

Read the Technical Verification part opening, its entry route, the inventory
of computational targets, and the evidence-ladder page. The distinction among
mode, covariance, chain, regime, and counterfactual targets is useful, although
the claim that computation enters only now is stale after Chapters 20–21.
The promise of no new scientific premise does not excuse contradictions of
earlier definitions. Page 401 assigns incorrect meanings to l and k (LR14).
The ladder on 402 is visibly malformed and its implication arrows are also
mathematically misleading (LR15). The page contains literal “quad” and
“Rightarrow” strings, so this is not merely an extracted-text problem.

Exit understanding: each computational result needs its own target and
evidence; a chain of arrows cannot make those different targets imply each
other. The following likelihood and headline formulas must match their actual
calculations.

### LR-S13: pages 403–408

Entry understanding: each computational result needs its own target and
evidence; a chain of arrows cannot make those different targets imply each
other. The following likelihood and headline formulas must match their actual
calculations.

Read (23.1)–(23.3), the kernel decomposition, reported headline values,
aggregate solver flags, and exact-selector inequalities. Posterior and kernel
identities are correct for a common parameter measure; the decomposition's
numbers add at the printed precision. Page 404 blurs a posterior mode with
any high-density point and empirical/proposal covariance with inverse local
curvature (LR21). The comparison-label overlap recurs on 405 (LR02).
Equation (23.3) uses a temporal mean, contradicting the draw-average followed
by temporal-extremum construction that actually produces the numbers (LR16).
The old 8-of-2000 flag count is properly distinguished from later event-level
checks. Page 408 repeats the incorrect l/k meanings (LR14). Its selector
inequalities agree with the independently inspected D164 NumPy comparator:
m0 >= 0 if l > 0; m1 >= 0 if l > 1; m4 >= 0 always; m2 <= 0 always; and
m3 <= 0 if k > 1. Their numerical-family semantics still require preprocessing
inspection, so a positive family-4 margin is not assigned an economic date
from its name alone.

Exit understanding: kernel arithmetic and numerical selector guards agree
with inspected evidence; the headline operator and spell definitions do not.
Next check whether replay, covariance repair, and bounded regime searches are
given their correct implications.

### LR-S14: pages 409–414

Entry understanding: kernel arithmetic and numerical selector guards agree
with inspected evidence; the headline operator and spell definitions do not.
Next check whether replay, covariance repair, and bounded regime searches are
given their correct implications.

Read event reconciliation, liquidity recaps, covariance floors, exactness
discussion, and the methodological synthesis. D165's selfcheck supports 74
events, three inactive family-1 mismatches in two events, zero active-condition
discrepancies, equal best pairs, and zero exact candidates on the scanned grid.
Family-4 timing remains pending (LR17). Balance-sheet and incentive terms
need compatible real/nominal liquidity units; the zero-baseline subtraction in
(23.4) is algebraically correct. The eigenfloor in (23.5) defines a changed
covariance; its factor is mislabeled as a matrix square root on 411 (LR19).
Page 412 overstates finite-grid failure as absence of an exact fixed point
(LR18), and repeats the exact-versus-bounded-approximation confusion (LR13).
The h185 discrepancies are descriptive diagnostics against their stated rule;
they are not effect-size estimates. Page 413 asserts discontinuity merely
because a regime indicator changes and promises a best approximation without
an optimization argument (LR20). Page 414 correctly says the evidence forms
separate dimensions, directly contradicting the ladder on 402.

Exit understanding: event reproduction is well supported on the inspected
finite objects; mathematical existence, continuity, approximation error, and
structural interpretation need distinct arguments. The close must preserve
that distinction without turning finite failures into general impossibility.

### LR-S15: pages 415–417

Entry understanding: event reproduction is well supported on the inspected
finite objects; mathematical existence, continuity, approximation error, and
structural interpretation need distinct arguments. The close must preserve
that distinction without turning finite failures into general impossibility.

Read the event-verification judgment, practical implementation guidance, and
closing linkage to the report. The positive replay statement is scoped to
released output and matched event objects. It does not prove paper error or
validate exact structural effects. The prose consistently separates runnable
software, likelihood parity, numerical replay, posterior exploration, and
regime validity here; carry these boundaries backward to the overstatements
already identified. The family-4 naming is inherited rather than independently
derived in this passage. No additional numbered equation follows (23.5).

Exit understanding: the reader can reproduce the restricted objects and
understand why stronger interpretations remain unsupported, provided the
earlier definition and inference defects are repaired. The remaining technical
appendices now need checking against these same candidate boundaries.

## Additional issue register and inspected evidence

- **LR14 — incorrect spell indices**, PDF 401 and 408,
  `part_iv_candidate_and_evidence_archive.tex:1389,1724`, with another occurrence
  at `bgs_mathematical_economic_teaching_reconstruction.tex:11232`: l is described
  as current constrained periods and k as anticipated constrained periods. The
  earlier solution construction uses l as the initial waiting/slack duration and
  k as the binding-spell duration. Restore the actual dated convention and
  inspect every use, including zero-length and equality cases.
- **LR15 — malformed and false implication ladder**, PDF 402,
  `part_iv_candidate_and_evidence_archive.tex:1400` onward: malformed TeX exposes
  literal command fragments; arrows imply that density/likelihood agreement
  yields replay and stronger evidence. Those are separate checks. Page 414
  explicitly recognizes this. Use a clean list or dimensions diagram with no
  unsupported logical implication.
- **LR16 — wrong headline statistic**, PDF 406, (23.3),
  `part_iv_candidate_and_evidence_archive.tex:1655` onward: a temporal average
  cannot represent the extrema printed on 407. The author witness
  `bgs_d140_published_counterfactual_target_preflight_2026_06_28/author_code_witnesses/counterfactuals.py`
  first averages paired sim0-minus-sim4 paths across draws at every date, then
  takes the outcome-specific temporal maximum/minimum (lines 65–80).
  D140's phase result records 2000 draws and values -0.89652922667113,
  7.944702638945252, -1.1551950065782763. Equation (21.3) already has the correct
  operation. Repair the repeated formula and prose together; preserve units,
  dates, and the fixed stored-output interpretation.
- **LR17 — family-4 economic interpretation pending**, PDF 409,
  `part_iv_candidate_and_evidence_archive.tex:1793`: D164 selector code confirms
  the m4 >= 0 guard and D165 labels it `binding_condition`. Earlier derivation
  appears to evaluate it at the spell exit. Do not infer its economic timing
  from either label. Inspect actual preprocessing indices before changing the
  manuscript. **Resolved by source inspection below:** it is the exit/slack
  boundary at s=l+k; the code guard's sign is correct, but “binding-condition
  margin” is economically misleading if it means an in-spell binding date.
- **LR18 — finite-grid failure promoted to global nonexistence**, PDF 412,
  `part_iv_candidate_and_evidence_archive.tex:1997`: “the exact fixed point is
  absent for the official object” overstates zero accepted pairs on the tested
  finite grid. Specify the object, state/shock mapping, finite search domain,
  and acceptance rule; do not assert no equilibrium outside that domain.
- **LR19 — covariance factor versus square root**, PDF 411,
  `part_iv_candidate_and_evidence_archive.tex:1938`: U D_+^(1/2) is a valid
  factor L satisfying LL' = U D_+ U', but generally is not a matrix square root
  satisfying L^2 = Sigma_+. Use factor notation or the symmetric square root
  U D_+^(1/2) U', with the symmetric/eigendecomposition assumptions explicit.
- **LR20 — unsupported discontinuity and best-approximation claims**, PDF 413,
  `part_iv_candidate_and_evidence_archive.tex:2085`: a changed regime indicator
  can create a kink in a continuous piecewise-linear map; discontinuity does
  not follow automatically. An underclosed model plus finite search does not
  establish that the returned fallback is a best approximation. Name the
  fallback objective or state the narrower actual selection rule.
- **LR21 — mode/covariance category errors**, PDF 404: define a mode as a
  local/global maximizer under stated coordinates, not merely a high posterior
  point. Distinguish covariance estimated from draws, proposal covariance, and
  inverse-Hessian/Laplace covariance. Transport/Jacobian issue LR10 remains.
- **LR22 — overbroad candidate ownership**, PDF 395,
  `parts_v_vi_scientific_reader_route.tex`: “every later technical result is tied
  to this declared candidate” conflicts with subsequent author-object and
  historical D246/B16 evidence. Name each result's generating candidate rather
  than assigning all results to one current candidate.

Source checks performed after the ordered read:

1. Primary BGS extract `04_text_extracts/bgs_qe_primary_pdftotext.txt`, lines
   2670–2855, gives C.23 as an expected discounted terminal-wealth problem,
   C.34 as `Omega_t=(Lambda_t/Lambda_{t-1})[(1-theta)+theta(1+mu_t)nu_n,t]`,
   and C.35–C.38 with conditional expectations. This supports LR01's expectation
   concern but a final repair must also inspect the household Euler equation and
   the intended linearization conventions. The source C.38 retains the
   current rate-difference term and a separate continuation term; it is not the
   generic YAML helper repeated in the late chapters.
2. Author YAML `03_code_and_replication_sources/bgs_rnk_exo.yaml:204` defines
   `NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU))`.
   Line 166 defines `betabar=beta*gamma^(-sig_c)`. LR04 therefore also needs the
   trend-adjusted discount factor; silently substituting beta is unsupported
   unless beta is explicitly redefined. The denominator's nonzero condition
   and the convergence condition of the associated forward recurrence differ.
3. D164 comparator lines 137–176 reproduce all five exact selector guards.
   D165's `run/d165_event_margin_vector_mismatch_reconciliation_selfcheck.json`
   confirms the 74-event active/inactive reconciliation described in LR-S14.
   This checks finite-object reproduction only; LR17 and LR18 remain separate.
4. D386's phase result and `run/d386_ridge_chain_summary.tsv` use three runs of
   92 walkers by only 16 steps (1472 draws/run), rough split statistic 3.81527,
   median separation 8.28262 pooled SD, and median ridge locations about
   -0.09905, -0.00379, 0.09896. These establish failed exploration for these
   short diagnostics, not structural non-identification alone. D302's inspected
   phase result reports actual-data alignment with the synthetic ridge at only
   2/4 anchors. D383/D429/D446 provide additional profile and history summaries;
   their existence does not convert local chains into an identification proof.
   The separate author-sampler statistic near 13.22 still needs raw-artifact
   inspection in any final precise numerical verification.
5. D444's phase result supports the stated limited I–L reconstruction outcomes
   as a local result summary. Original appendix equations and underlying raw
   reconstruction outputs remain pending for claims requiring those witnesses.
6. Inspected installed pydsge `engine.py` without importing/executing it and
   captured the complete small source plus hash at
   `release_2026_10_21/source_evidence/pydsge_engine/`. In preprocessing,
   families 0,1,2,3,4 evaluate dates s=0,l-1,l,l+k-1,l+k respectively
   (lines 122–136). Thus m4 is the exit/slack boundary, not an interior
   binding-period condition. The exact selector requires m4 >= 0 and
   m2,m3 <= 0, consistent with that timing (lines 312–331). The fallback
   (lines 288–305) fixes l=0, scans k until the family-4 sign first goes
   negative then positive, or reaches k_max; it minimizes no displayed
   loss. This confirms LR14 and the substantive naming concern LR17, and
   supplies direct evidence against LR20's “best approximation” assurance.
   These five boundary checks must not automatically be called a proof of
   every interior/future inequality unless the one-spell/sign assumptions
   or a full-path check are supplied. The capture manifest records limits
   on historical-environment identity; this source read performs no run.

All 87 assigned pages 331–417 were opened and read in ordered normal-resolution
segments. This completes the rendered diagnosis assignment, not the source
verification of every scientific assertion and not release acceptance. Open
checks above must remain explicit during repair and verification.
