# Bank Mechanism Teaching Calibration

This is a bounded authoring record for the next BGS iteration. It is not a
governance gate and does not certify the whole report.

## Reader Contract

- Target reader: an educated chemist or physicist who knows calculus but not DSGE notation.
- Running case: one lower-bound quarter in which a central-bank purchase moves a long asset off a constrained private-bank balance sheet.
- Entry belief: changing the asset holder should not change the asset price if the asset's payoff is unchanged.
- Required earned inference: the price can move because the private holder has scarce pledgeable capacity and non-bank arbitrage is incomplete.

## Unit Sequence

1. The balance sheet identifies what is held and how it is funded.
2. The continuation recursion explains why future bank net worth has a value beyond ordinary consumption.
3. The net-worth substitution exposes the excess payoff of each asset over deposit funding.
4. The Lagrangian derivatives show how the promise-keeping multiplier becomes an asset-pricing wedge.
5. The adjusted-capacity equation turns the wedge into a carrying limit.
6. The same capacity arithmetic follows one private-security purchase and one bond purchase.

## Acceptance Question

Can the reader explain why the equation for the private-claim spread appears,
why the bond spread is multiplied by `Delta`, and why a QE purchase has no local
price effect when the bank constraint is slack, without consulting the later
source-led layer?

## Integrity Boundary

The new paragraphs are source-led fill-ins and numerical illustrations. They do
not change the GK mechanism, parameter meanings, candidate branches, or the
committee verdict.

## Bounded Result

- Reader-facing TeX repaired: `parts_ii_iii_causal_reader_route.tex`, Sections 3.4--3.6.
- Rendered location: PDF pages 30--33.
- The continuation-value recursion, definition of `Omega`, marginal net-worth derivatives, KKT conditions, two asset FOCs, spread arithmetic, and QE capacity arithmetic now occur in the common reader route.
- Full build: pass, 425 pages.
- Duplicate labels: none.
- Undefined references or citations: none found in the build log.
- Rendered inspection: pages 30--33 inspected at normal resolution; no clipping or broken displays found.

## Four Ledgers

| Ledger | Bounded verdict |
| --- | --- |
| Reader comprehension | The missing algebraic and economic bridges are now present in the common route. Human retelling remains pending. |
| Mathematical integrity | The recursion and FOCs match the retained GK source-led derivation. A pre-existing toy-example defect was repaired: load 110 against capacity 100 was infeasible, not binding; capacity is now 110. The capacity-release arithmetic is explicitly conditional on pre-purchase prices. |
| Source fidelity | The edit expands source-compressed steps and does not change the GK mechanism or the report's BGS verdict. |
| Typography and rendering | Full compilation passes; affected pages are legible and unclipped. Existing unrelated underfull boxes remain elsewhere in the report. |

## Human Retelling Test

Read PDF pages 30--33 without consulting the detailed source-led layer, then answer:

1. Why does substituting deposits out of next-period net worth produce excess returns rather than total returns?
2. Why does `Omega` multiply the household discount factor, and where does `Omega` come from?
3. Why does differentiating the bank's Lagrangian produce `1 + lambda` in front of each asset value?
4. Why is the bond wedge `Delta` times the private-claim wedge?
5. In the numerical balance sheet, why does a private-claim purchase release twice as much adjusted capacity as the same-sized bond purchase?
6. Why can the purchase fail to move prices even though the market-clearing substitution is algebraically correct?

The unit is not reader-accepted until a human can reconstruct these links and identify any interruption point.

## Macro Propagation Unit

The next bounded unit is Chapter 4, PDF pages 35--40. It now teaches the
complete local chain:

`resource accounting -> household saving choice -> capital value -> investment adjustment -> installed capital -> current services -> marginal cost -> sticky prices -> inflation`.

- The level household Euler equation precedes the Fisher and habit equations.
- The full consumption coefficient-collection line is displayed before division.
- A no-habit consumption limit gives the return-to-consumption sign a scale.
- The level capital-pricing equation precedes the linear Tobin- `q` row.
- Investment adjustment terms are expanded and collected before the solved row.
- A response derivative shows how adjustment-cost curvature limits investment.
- A clock distinguishes inherited capital services from end-of-period installed capital.
- Utilization is derived from its level FOC before the linear service equation.
- Marginal cost is derived from the labor cost-minimization condition.
- A simplified reset-price bridge is explicitly labeled as a no-indexation,
  unit-slope teaching case before the indexed Phillips curve.

### Four Ledgers

| Ledger | Bounded verdict |
| --- | --- |
| Reader comprehension | The missing bridges from the bank return to the three BGS signs are now in the common route. Human retelling remains pending. |
| Mathematical integrity | New level-to-linear steps, collection lines, timing clock, and limiting cases compile and preserve the existing source equations. |
| Source fidelity | The edit expands the inherited SW teaching path without changing the BGS candidate or committee verdict. The reset-price display is explicitly a simplified teaching bridge, not a replacement for the source's full indexed/Kimball recursion. |
| Typography and rendering | Full build passes at 428 pages. PDF pages 35--40 were inspected at normal resolution; equations and the aside are legible and unclipped. |

### Human Retelling Test

Read PDF pages 35--40 without consulting the detailed source-led layer, then answer:

1. Why can the resource constraint permit falling consumption without explaining the household's choice?
2. Why does the real deposit return enter the consumption equation with a negative coefficient?
3. Why is the capital-value equation not yet an investment equation?
4. Why do adjustment costs create both lagged and expected-future investment terms?
5. Why does current production use inherited capital services rather than newly installed capital?
6. How does a rise in effective capital services reach marginal cost and then inflation?
7. Which assumptions would make the inflation-down sign fail?

The macro unit is not reader-accepted until a human can reconstruct these links
and identify any interruption point.

## Lower-Bound Spell Unit

Chapters 7--8 in `parts_ii_iii_causal_reader_route.tex` now teach the lower
bound as a path-consistency problem rather than a maximum-operator slogan.

- The scalar row is motivated by the expectations in the Chapter 4 household
  and price-setting blocks.
- One-period and two-period conditional solutions are derived by substitution
  and coefficient collection rather than stated as finished formulas.
- A numerical example makes a one-period guess refute itself and shows a
  consistent illustrative two-period sign pattern.
- The route explains why the conditional system is solved backward but its
  regime labels are verified forward.
- The vector recursion defines the dimensions and jobs of `A`, `B`, `C`, `D`,
  `P_t`, and `R_t` before displaying the inverse formulas.
- The efficient representation begins with a scalar affine iteration, derives
  the matrix geometric sum, names the terminal manifold, and maps `(l,k)` to a
  before/during/after spell timeline.
- The final numerical sign check separates a computationally well-formed map
  from an economically admissible regime path.
- Four literal `qquad` rendering artifacts were removed from the numerical
  displays and replaced by aligned rows.

### Four Ledgers

| Ledger | Bounded verdict |
| --- | --- |
| Reader comprehension | The common route now contains the missing duration, substitution, backward/forward, and sign-verification bridges. Human retelling remains pending. |
| Mathematical integrity | The scalar examples, vector collection, geometric identity, terminal condition, and sign inequalities are explicit. The numerical values are labeled as an illustrative conditional system, not a BGS calibration. |
| Source fidelity | The edit expands the OccBin and efficient-OBC logic without changing the BGS regime verdict or treating the computational shortcut as equilibrium certification. |
| Typography and rendering | Full build passes at 431 pages. The affected Chapters 7--8 render without stray command text, duplicate labels, undefined references, or overfull boxes. |

### Human Retelling Test

Read Chapters 7--8 in the common reader route, then answer:

1. Why does the maximum operator define two local rows but not the future regime path?
2. Why can one-period and two-period spells produce different current values when today's actual rate is identical?
3. What numerical fact makes the one-period illustrative guess refute itself?
4. Why is the conditional model solved backward but checked forward?
5. What do `P_t` and `R_t` store, and why do they not certify the guessed regime?
6. What does `(l,k)` mean on a dated timeline?
7. Why does the geometric matrix sum reduce computation without weakening the sign test?

The lower-bound unit is not reader-accepted until a human can reconstruct this
chain and identify any remaining algebraic jump.

## Applied BGS Bridge Unit

Chapter 11 in `chapter_7_reader_route.tex` now adds two missing learner bridges
inside the main route.

- A scalar predict--observe--correct equation introduces the filter gain before
  the Ensemble Kalman Filter matrix.
- The ensemble sizes `J`, `n_x`, and `n_z` and the dimensions of the state,
  observation, innovation, covariance, and cross-covariance objects are stated
  before the matrix update is interpreted.
- A one-percent-of-annualized-GDP example stages the conversion from the QE
  policy series to the capital-market residual.
- The Chapter 3 adjusted-capacity arithmetic returns after market clearing to
  show why a purchase from banks releases capacity while an otherwise equal
  purchase from households need not do so on impact.

### Four Ledgers

| Ledger | Bounded verdict |
| --- | --- |
| Reader comprehension | The filter and QE unit-conversion equations no longer arrive as unexplained assembled objects. Human retelling remains pending. |
| Mathematical integrity | Matrix dimensions are conformable, the scalar gain is a teaching analogue, and the numerical QE conversion is labeled as an illustration rather than a calibration. |
| Source fidelity | The EnKF equation, BGS purchase rule, unit conversion, and market-clearing equation are unchanged; the new text supplies prerequisites and physical interpretation. |
| Typography and rendering | Full two-pass build passes at 431 pages with no undefined references, duplicate labels, overfull boxes, or visible `qquad` artifacts in the repaired route. |

### Human Retelling Test

Read the filter and QE-purchase sections of Chapter 11, then answer:

1. What is the observation innovation in the scalar filter, and what does the gain decide?
2. Why is `X_{t|t-1}` added to the ensemble correction rather than omitted?
3. What are the dimensions and roles of `X`, `Z`, `z_t 1'`, and `\bar X\bar Z'`?
4. Why can a filter update hidden states but not decide the meaning of an ambiguous bank equation?
5. Why must a GDP-scaled purchase state be converted before it enters capital-market clearing?
6. Why does the same purchase total release bank capacity when banks sell but not necessarily when households sell?
7. Which equilibrium objects still determine the final price and investment response after the fixed-price capacity arithmetic?

The applied bridge is not reader-accepted until a human can retell these links
without consulting the source-led archive.

## Candidate-Branch Unit

Chapter 12 in `part_iv_candidate_and_evidence_route.tex` now turns the first
three live BGS ambiguities into learner-sized comparisons before presenting the
eight-member candidate family.

- The bank discount-factor branch begins with the source-led product
  `Omega_t = M_t H_t`, separates the household multiplier ratio from the
  continuation-value term, and derives the disputed sign as a translation
  choice in the first factor rather than a disagreement about bank continuation.
- A normalized `0.02` deposit-return example shows how the two sign branches
  first change `Omega`, then risky-asset shadow values, then required spreads.
- The entrant-base branch distinguishes bank-held assets from total assets and
  carries the distinction through a fixed-price ownership-transfer example.
- The investment-shock branch carries the disputed `(1+beta)` factor into a
  numerical installed-capital difference, explicitly labeled as a unit check,
  not a calibration.
- The accounting audit corrected an initially misleading sentence: a pure QE
  holder swap leaves total assets unchanged at fixed prices but lowers the
  bank-held base when banks sell. The final example reflects that identity.

### Four Ledgers

| Ledger | Bounded verdict |
| --- | --- |
| Reader comprehension | The first three candidate branches now state the changed object, show a small consequence, and carry it to the next receiver before the candidate cross-product. Human retelling remains pending. |
| Mathematical integrity | The `Omega` product rule follows the source-led archive; entrant arithmetic preserves total-asset accounting; the investment example uses the displayed capital-law coefficient. |
| Source fidelity | Printed and standard bank-SDF branches remain explicit; bank-held assets remain source-leading; the BGS investment normalization remains source-leading. No branch is silently promoted to a unique correction. |
| Typography and rendering | Full build passes at 432 pages. Part IV pages 143--150 were rendered and inspected; no undefined references, duplicate labels, overfull boxes, or literal command artifacts were found. |

### Human Retelling Test

Read Chapter 12 through the first three branches, then answer:

1. What are the two jobs hidden inside `Omega_t`, and which job is actually disputed?
2. Why does the sign dispute reach both risky-asset shadow values rather than only the bank's notation?
3. Under a QE holder swap, why do bank-held and total-asset entrant bases respond differently?
4. Which fixed-price accounting identity prevents total assets from changing merely because ownership changes?
5. How does the `(1+beta)` factor become a real installed-capital difference?
6. Why must the bond, liquidity, and capital-clock branches be checked in their receiving equations rather than judged from one printed row?

The candidate-branch unit is not reader-accepted until a human can explain
these differences without treating code convention as model meaning.

## Computational-Evidence Unit

Chapters 17--18 in `parts_v_vi_scientific_reader_route.tex` now stage the
computational evidence before asking the reader to accept the verdict.

- A hidden-bank-state example precedes the state-space vector and measurement
  equations.
- A one-observation Gaussian likelihood is derived conditionally on a fixed
  state prediction, followed by the distinction between measurement variance
  and full predictive variance.
- The posterior ridge begins with a two-mechanism observational-equivalence
  equation before sampler dimensions and diagnostics appear.
- The lower-bound evidence is presented as successive rescue hypotheses:
  insufficient spell horizon, wrong event vector or selector return, harmless
  nearby path, and remoteness from the headline dates.
- The final wording preserves the affirmative author-output replay while
  refusing the unsupported upgrade to exact structural OBC effects.

### Four Ledgers

| Ledger | Bounded verdict |
| --- | --- |
| Reader comprehension | The computational route now explains what each likelihood, posterior ridge, replay, and regime test is trying to decide. Human retelling remains pending. |
| Mathematical integrity | The scalar likelihood is explicitly conditional on a fixed state prediction; state uncertainty is identified with the predictive observation variance. Ridge and OBC numbers retain their source/evidence status. |
| Source fidelity | The evidence values, public-output replay, exact-regime diagnostics, and nonclaims are unchanged; new prose only stages their scientific meaning. |
| Typography and rendering | Historical intermediate build passed at 433 pages; the current final build is 450 pages. The affected Chapters 17--18 render without undefined references, duplicate labels, overfull boxes, or literal command artifacts. |

### Human Retelling Test

Read Chapters 17--18, then answer:

1. What hidden-state ambiguity does the bank-net-worth example represent?
2. What does the one-observation likelihood penalize, and what changes when state uncertainty is included?
3. Why can the posterior ridge leave the three-sign QE result fitted while leaving its attribution unresolved?
4. What did the wider spell search rule out?
5. Why does replaying the same event vectors matter for the wrong-vector hypothesis?
6. Why do finite nearby paths not establish harmless approximation error?
7. Why is reproducing the headline output an affirmative result but not exact structural validation?

The computational-evidence unit is not reader-accepted until a human can
retell the evidence classes and the final claim boundary without treating a
large number as self-interpreting.

## Whole-Report Retelling Test

This is the next human check for the complete 450-page candidate. Read the
main route from the introduction through Part VI without opening the archive.
The purpose is to test the cumulative narrative, not to reward recognition of
headings or the ability to quote the final sentence.  A reader should be able
to answer in ordinary language, with equations opened only when they help:

1. What is the QE puzzle, and why is the combination of investment up,
   inflation down, and consumption down surprising?
2. What does a bank do in the model, what is scarce on its balance sheet, and
   why can the identity of the marginal asset holder matter?
3. Starting from the bank constraint, how does a purchase from a constrained
   bank travel through required returns, asset prices, investment, installed
   capital, marginal cost, and inflation?
4. Why can consumption move in the opposite direction from investment when
   the nominal policy rate is at its lower bound?
5. Why must the lower-bound spell solve its own regime inequalities rather
   than merely impose a maximum operator date by date?
6. Which notation, timing, unit, and closure choices create genuinely
   different BGS candidate models, and where do those choices first affect an
   economic receiver?
7. What do the likelihood bridge, posterior ridge, author-output replay, and
   exact-regime scan each establish, and why cannot one of them substitute for
   the others?
8. What is the strongest positive conclusion, what stronger numerical claim
   is unsupported, and what single new object or experiment would move that
   boundary?

The main route fails this test if the reader answers only ``the mechanism is
interesting but replication is incomplete,'' if any answer requires hunting in
the archive, or if the reader cannot explain why the final caveats change the
scientific interpretation rather than merely decorating it.  A successful
retelling should feel like one chain of necessity: puzzle, constrained holder,
macro propagation, regime consistency, candidate ambiguity, discriminating
evidence, and a falsifiable restricted verdict.

## Continuation: Derivation And Error-Map Repair (2026-07-28)

The next repair pass did not shorten the report. It repaired four source-compressed
transitions in the common reader route and added a prose chapter collecting the
paper, code, and validation findings.

- Chapter 4, current PDF pages 37--43: habit-adjusted consumption is defined;
  marginal utility is differentiated; the balanced-growth habit linearization
  and labor steady-state substitution are shown; the reset-price recursion and
  price-index law are displayed before their Phillips-curve collection.
- Chapter 11, current PDF pages 140--145: the source-versus-reader return-date
  convention is stated; deposit substitution is differentiated term by term;
  the liquidity funding sign is fixed as $R^d-R^L$; the liquidity continuation
  derivative and fixed point are collected before the closed form.
- Chapter 19, current PDF pages 275--286: the findings are organized by physical
  capital, bank valuation, units/policy, missing paper contracts, local
  pydsge-based reconstruction bugs, closed input-alignment gaps, and validation
  limits. Each item has a problem, consequence, and route to the full derivation
  or evidence. It is deliberately prose, not a dense audit table.

The Chapter 11 additions are source-led fill-ins, not a silent correction of the
paper. They use one consistent next-period payoff convention in the reader route
and point back to the source archive, where the original date convention and C.75
sign/timing ambiguity remain visible. The pydsge section now also distinguishes
local harness bugs from upstream-package claims and labels initial-state/shock
alignment as a closed comparison gap rather than a new bug.

Current artifact: 450-page PDF, SHA-256
`7593975af088f84325ee0dc22745fa19519b7020f2b2040a60a93e0f58afc24f`.
The two-pass build succeeds; final-log scans find no undefined references,
duplicate labels, overfull boxes, placeholders, or fatal errors. Underfull boxes
remain in inherited dense tables/prose. The rendered repair pages are legible
and unclipped. Independent reader acceptance remains pending.
