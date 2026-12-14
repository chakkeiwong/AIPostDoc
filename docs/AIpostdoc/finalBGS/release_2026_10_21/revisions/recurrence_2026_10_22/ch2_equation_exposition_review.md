# Chapter 2 equation-exposition review and repair

Date: 2026-10-23. Baseline: frozen `recurrence_exec_v15`, PDF SHA256
`429c9fd09e83639dad51c05df90cd80304c1c369cf1463ab4511eb2e868a889f`.
Target: a junior macro-finance reader who knows calculus and probability but
has not memorized the earlier notation. Scope: Chapter 2, its Chapter 1 entry,
and the Chapter 3 consequence. This is the next bounded tranche of the open
whole-document equation audit, not a declaration that the remaining displays
have been checked.

## Baseline rendered reading

All physical pages 42–55 were opened individually at 120 dpi, in the ordered
groups below. Images and hash binding are in `/tmp/bgs_v15_equation_review_ch2`.
The frozen PDF is the durable evidence; these are actual image inspections,
not coverage inferred from extracted text.

| Physical pages | Entry understanding | Observations and exit understanding |
|---|---|---|
| 42–47 | Chapter 1 has derived a small economy and distinguished structural quantities from their recorded transformations. | The dated 100/104 payoff works as a retrieval example. The Euler display needs a local reminder of M. The accounting section uses A as value but does not carry Chapter 1's unit-price normalization into the adjacent clearing and measurement equations. Product-rule steps are present, but price/quantity definitions and a numerical implication of the shares would make them independently usable. **Exit:** dates and value weights govern compatible equations; the next problem is learning a hidden state from a noisy observation. |
| 48–53 | Dates and value weights govern compatible equations; the next problem is learning a hidden state from a noisy observation. | Scalar mean update is derived; uncertainty propagation and posterior variance are omitted. The vector notation interrupts the scalar case before its first measurement. The density is stated without the marginalization over hidden states; the conditional-product rule is asserted. The posterior paragraph conflates the mathematical target with implementation and treats differing prior constants too loosely. Chapter 3 preserves the distinct meanings of replay, agreement and endogenous regeneration. Its dependency display has arrows alongside text rather than between rows. **Exit:** the candidate must determine both economic evolution and the distribution of observations; agreement between programs cannot select among ambiguous equations. |
| 54–55 | The candidate must determine both economic evolution and the distribution of observations; agreement between programs cannot select among ambiguous equations. | The six BGS questions remain separate and their consequences are explicit. The final return to the capacity example correctly admits that phi and household demand still need microeconomic derivation. No new substantive loss is found here. **Exit:** household valuation and the bank constraint must be derived before interpreting the BGS spread and its macroeconomic consequences. |

## Every Chapter 2 display in the baseline

There are 22 displayed environments, containing 23 numbered/unnumbered
relations when the two numbered transition/measurement rows are distinguished.
The numbers below identify displayed environments in reading order. The
equations are local teaching constructions, not quotations of the BGS model.
Where a relation recalls Chapter 1, its exact predecessor is named. A useful
example or limit is supplied only where it helps the inference.

| ID / v15 equation or anchor | Role, definitions, assumptions and reconstruction checked | Exposition verdict / action |
|---|---|---|
| C2-01 / (2.1), `eq:sme-equation-return-card` | Gross real return: one claim costs 100 at t, pays rent 6 and net resale 98 at t+1; (6+98)/100=1.04. The resale figure already includes depreciation. | Correct local arithmetic and dated meaning. Retain the contrasting denominator 98; it explains the next timing lesson. |
| C2-02 / unnumbered Euler | Interior FOC recalls `eq:panel-sdf-definition` and Chapter 1's price/return normalization: divide Q=E[MX] by positive Q and use R=X/Q. M uses discounted marginal utility in the simple separable example. | Relation correct in that setting; M lacks a local definition. Retrieve its economic meaning and simple expression before the display. No claim about a constrained bank's distinct discount factor. |
| C2-03 / (2.2), quarter clock | Schematic support, not an equilibrium equation. Stocks carried from t−1 precede news, choices and recorded outcomes; K_t and N_t then become inputs to the next period. The arrows do not make all stocks free choices. | Retain support classification with this exact reason. Define capital, bonds and net worth locally and clarify N_t is determined by returns/balance-sheet evolution. |
| C2-04 / A=D+N | Real-value funding identity. No optimization follows from it. | Recall A as portfolio value, D as deposits and N as net worth before use. |
| C2-05 / A≤phi N | Feasibility restriction, phi dimensionless and positive. Binding status is not implied by the inequality alone. | Recall the capacity meaning. Keep it separate from the behavioral condition. |
| C2-06 / S=G+H+A | Market clearing recalls `eq:panel-asset-clearing`. In Chapter 1 price is normalized to one so physical amounts and values coincide. | Locally ambiguous when adjacent rows restore prices. State all four terms are current values here; preserve the equation. |
| C2-07 / QE observation | Recorded percentage requires a goods value numerator and output in goods for the stated quarter. Physical holdings need a price; values do not need another one. | Use an explicitly physical G coordinate and show G(value)=price×G(physical). Preserve both forms rather than silently choosing units. |
| C2-08 / (2.3), capital return | One unit acquired at positive Q_t, depreciation fraction delta, rental Z and remaining-capital resale at t+1. Division by acquisition cost reproduces (2.1). | Preserve the formula; recall price and rental units and depreciation. Use Q_t consistently in interpretation. |
| C2-09 / (2.4), level balance sheet | Two asset classes: physical K_b and B_b times their respective goods prices; N and D in the same goods units. | Correct identity; define the new bond price/quantity before it appears. |
| C2-10 / product differential | d(QK)=Kbar dQ+Qbar dK, then dQ=Qbar q and dK=Kbar k at first order. Positive reference values are needed for logs. | Correct local derivative. Make log convention explicit and keep exact level versus first-order interpretation separate. |
| C2-11 / differentiated balance sheet | Apply C2-10 to both assets; linear funding terms give Nbar n+Dbar d. | Correct under the same positive-reference and common-unit assumptions. Retain. |
| C2-12 / four omega definitions | Divide each steady value by positive Abar. Asset weights sum to one and funding weights separately sum to one. | Definitions correct. Add the separate adding-up statements and a 100/20/80 level example to explain leverage without implying all four weights form one partition. |
| C2-13 / (2.5), weighted row | Divide C2-11 by Abar and substitute C2-12; no extra elasticity introduced. Local approximation only. | Correct. Keep zero-steady-liquidity and rate-unit qualifications. |
| C2-14a / (2.6), transition | Generic state law supplied by a solved candidate, not a new structural BGS equation. State dimensions and the law of innovations/initial state are part of its probabilistic meaning. | Move the vector pair after the scalar case; define n-dimensional state and parameter vector before use. Do not infer Gaussianity from a piecewise transition. |
| C2-14b / (2.7), measurement | Observation mapping H takes n states to m recorded quantities, with m-dimensional noise. Each row must specify its own units. | Define dimensions and the need for noise/initial distributions; retain the declared-observation-error boundary. |
| C2-15 / (2.8), scalar measurement | y=z+eta is an illustrative direct survey in percentage-point units. eta has zero mean and is independent of predicted-state error conditional on past data. | Retain. Add the explicit .8-persistence scalar transition so the starting prediction and uncertainty can be reconstructed. |
| C2-16 / quadratic log posterior | Multiply N(a,P) prediction by N(z,R) survey density, drop terms independent of z; negative log kernel is one half the sum of squared errors divided by variances. P,R>0. | Correct. Define positivity, conditioning and Gaussian assumptions before the quadratic. |
| C2-17 / stationary point | Differentiate C2-16: (m−a)/P−(y−m)/R=0; multiply by PR and collect m to obtain m=a+P(y−a)/(P+R). Strict positive curvature gives unique Gaussian mean/mode. | Correct. Add inverse curvature PR/(P+R) to carry updated uncertainty into the next prediction. |
| C2-18 / (2.9), gain | P/(P+R)=.5 with equal .08 variances. Gain is dimensionless. | Retain and explain R→0 and R large with fixed P; equality of uncertainty, not an arbitrary half-weight, drives the example. |
| C2-19 / (2.10), update | .8+.5(1.4−.8)=1.1, in percentage points. | Correct. Distinguish posterior variance .04 from predictive measurement variance .16. |
| C2-20 / (2.11), prediction density | Sum of independent Gaussian state-prediction error and measurement error gives variance P+R and mean a. Density is conditional on data through t−1 and fixed parameters; its units are inverse measurement units. | Add the hidden-state marginalization and say why likelihood uses the prediction before the same observation updates the state. The Gaussian formula is exact only in this example/linear Gaussian setting. |
| C2-21 / (2.12), likelihood | Probability chain rule, repeatedly p(y1,y2|theta)=p(y1|theta)p(y2|y1,theta); no independence of observations required. Initial-state distribution determines the first term. | Add the two-date step, meaning of y1:t−1 and first-date initialization. Retain full-candidate conditioning. |
| C2-22 / (2.13), posterior | Bayes normalization over the parameter space; finite positive denominator required. Dummy vartheta is correctly explained. | Clarify mathematical target versus numerical approximation. Only parameter-independent constants in proportional kernels cancel; changes of prior support or shape need not. |

Inline checks: gross/net rate 1.01/0.01 is consistent; zero-baseline liquidity
has no log deviation; rho in .8–.95 is a hypothetical persistence example;
the product ridge uses positive pairs (1,1), (2,.5), (.5,2), all with ab=1.
Finite-run summaries may depend on starting points, whereas the posterior
itself does not. Preserve that distinction in the repair. The 7.94 replay in
Chapter 3 retains its historical-source boundary; no rerun is implied.

## Repair design and skeptical review

Question: can the reader go from a dated balance sheet to a sequential
likelihood and a parameter posterior without changing units or inventing a
missing distribution? Baseline is the frozen v15, not a mutable copy. The
smallest repair keeps the existing economic and statistical examples,
recalls units at use, completes scalar uncertainty and probability steps, and
only then expands to the vector model. Chapter 3's dependency display receives
a layout correction; its capacity callback qualifies what determines the
spread. No source model or empirical conclusion changes.

Pass criterion: locally reconstructable algebra and conditioning, plus readable
rendering of the actual successor. Vetoes: changed target model, lost original
equation/qualification, Gaussian exactness claimed for a nonlinear BGS filter,
or missing transformation of physical/value units. Compiler success, added
pages, equation count and symbolic agreement are diagnostic only. Illustrative
variance values remain the inherited teaching values, not a calibration.

The plan passes skeptical review: the baseline, units and probabilistic
assumptions are explicit; independent observations are not smuggled into the
chain rule; constant prior factors are distinguished from different priors;
and normal-resolution inspection follows a unique frozen build. Selected
deterministic algebra checks will validate the new local equalities, not the
economics or a historical likelihood. No new scientific run is authorized or
needed. Independent and human review remain pending.

## Execution and successor review

Completed against frozen `recurrence_exec_v16`, 532 pages, PDF SHA256
`0f94b0ab2b274eb324ce110a94e35b05f3125e4c98be086dc433387a439ec13e`.
The build records unchanged inputs during compilation, zero overfull boxes,
warnings or undefined references, and 16 inherited underfull boxes.

The active changes are in `concept_first_part_i.tex` and
`statistical_object_handoff.tex`. They implement the local definitions,
quantity/value distinction, leverage example, scalar prediction and variance
update, hidden-state integration, vector dimensions, probability chain rule,
and posterior/kernel distinctions diagnosed above. The Chapter 3 dependency
arrows now sit between rows. No source model or historical result changes.

`ch2_local_algebra_checks.json` checks the scalar stationary condition,
positive posterior precision, completed-square identity, gain limits,
mean 1.1, variance 0.04, predictive density 0.32379398916472935 per percentage
point, and 1%/5% leverage arithmetic. These are deterministic local checks.
The inverse posterior variance is the **second derivative** of the negative
log density, not merely its squared-term coefficient. The added displays
state the scalar transition/variance recursion, posterior variance,
marginalization and two-date chain rule. The original vector pair is moved
after the scalar example, with its equations retained. The QE measurement is
re-expressed with an explicitly physical holding and its current value.
`v15_ch2_source_delta.patch` and `.json` preserve the inspected differences;
all citation, reference and label commands survive.

Actual successor inspection opened individual 120-dpi images of physical
43–56 in order (43–48, 49–54, 55–56), and contents 7–15 with preceding
context 6. Pages 43–47 now retrieve units before comparing financial rows;
48–51 proceed from scalar state prediction through uncertainty updating,
integration, vector notation, likelihood and the posterior. Pages 52–56
carry the consequence into the reconstruction question without implying
that Gaussian filtering is exact for the full nonlinear model. The final
55–56 segment enters with the need to distinguish candidate models and
leaves with household valuation and bank optimization as the next missing
explanation. No clipping, collision or lost qualification was observed.
Section 2.5's heading and diagram end physical 46 while its algebra starts
47; this remains a minor pacing observation, not a missing premise.

The changed-page map identifies 21 changed/reflowed pages, all inspected:
7–15, 43–51 and 54–56. `v15_v16_exact_carry.json` compares the other 511
mapped pages: all body rasters match at 72 dpi in the explicit y=60–730 pt
crop; only 33 full rasters and full texts match because later folios move.
No body-raster mismatch remains. These comparisons carry earlier evidence
only within its original scope; they are not a fresh whole-book read.
`v16_navigation_checks.json` separately records outline and contents-link
checks. The contents remain legible with updated destinations.

| Ledger | Bounded finding | Remaining limit |
|---|---|---|
| Reader comprehension | The units, uncertainty update and probability steps can now be reconstructed in the local sequence. | Author review only; whole-book and human judgments remain open. |
| Mathematics | Added scalar algebra and illustrative arithmetic checked under explicit Gaussian/independence assumptions. | No exact nonlinear BGS filter, model validation or universal equation audit follows. |
| Source fidelity | Local teaching additions preserve the existing formulas, labels and historical distinctions; the one measurement re-expression makes units explicit. | Broader source-version, successor and errata reading remains incomplete. |
| Typography | All changed pages and adjacent Chapter 3 context inspected; no material new defect found. | Contents length, repeated framing and sparse endings remain whole-book pacing work. |
