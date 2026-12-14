# Independent continuous rendered review: frontmatter, Chapters 1–5 and 12–13

Reviewer: `math_plan_review`. Date: 2026-10-21. Implementer of the reviewed chapters: root. Status: assigned frozen-v4 reading complete; the findings below and later source changes require verification in a new frozen build.

## Exact scope and evidence

The reviewed PDF is `../build_evidence/integrated_v4/bgs_release_candidate_2026_10_21.pdf`, SHA-256 `65a1031d77fe8a1ad49c40e62cd78559c73166e67ea102ff28ec1597870f0078`, with 547 pages. This reviewer actually opened and read PDF pages 1–83 and 193–228, a total of 119 pages, in sequential groups of at most six. The two intervals are separately continuous. Pages 84–192 were assigned to the colleague reviewing Chapters 6–11; this record does not claim personal reading across that gap or of pages 229 onward.

The accompanying JSON preserves all exact source hashes from the integrated-v4 build, the render-manifest location, and each segment’s entry knowledge, exit knowledge, findings and judgment. Text extraction assisted inspection; it did not replace normal-resolution page viewing. The images were generated from the frozen PDF under `/tmp/bgs_release_2026_10_21/root_independent_v4/`. This review did not mutate the v4 PDF or its hash binding.

The bounded pass condition was that the repaired argument be reconstructible in its rendered context, with explicit timing, units, notation and approximation scope. A missing nontrivial step, incorrect economic direction or unreadable display blocks its passage. Symbolic residuals and compilation do not establish a reader pass. This is independent review of root-authored chapters, separate from this reviewer’s authorship of Chapters 6–11.

## Confirmed repair evidence

- PDF 29 displays the product-rule derivative and the nonzero scaling from the Calvo profit problem to the reset-price first-order condition, closing the PI’s reported 1.23→1.24 gap. PDF 29–30 then stage the zero-bracket linearization, reset recursion, aggregation and Phillips curve.
- IR-01: PDF 80 derives the no-shock indexed relation before introducing its markup disturbance.
- IR-02: PDF 75 states that spread compression raises capital value given the expected payoff.
- IR-03: PDF 204 describes liquidity as reducing the diversion opportunity.
- IR-04: PDF 61–66 state the fixed supplies and household holdings before attributing the sale to banks.
- IR-05: PDF 223–225 describe bank sale proceeds as retiring deposit funding, without treating the bank seller as receiving a household deposit asset.
- IR-06: the originally reported hard-cap and utilization/shock-scale number spacing was visibly repaired. Additional caption and chapter-number spacing is recorded as RR-04 below.

## Findings requiring post-v4 verification

| ID | Frozen-v4 location | Finding and required repair |
| --- | --- | --- |
| RR-03 | PDF 36 | Two diagram annotation boxes overlap at their corners. Text remains readable; separate the boxes and inspect the changed figure. |
| RR-04 | PDF 2–3 and 49 | Caption/transition tokens remain attached: “in2014Q3”, “in2014Q1”, “by4”, “over2004Q4–2019Q4”, “Chapter17” and “Chapter3”. Repair and inspect the changed captions/transitions. |
| RR-05 | PDF 25, Eq 1.15 | The equality `q Phi′(I)=1` requires a finite interior optimum in the constrained problem `I>=0`. At a differentiable zero-investment corner, the right derivative gives `q Phi′(0)<=1`. State the scope before using the equality. |
| RR-06 | PDF 43 | Replacing tomorrow’s rental payoff by today’s rent does not use information unavailable at the choice date; today’s rent is observed. It changes the payoff date and its uncertainty. Correct the information explanation. |
| RR-07 | PDF 213 | The exact real payoff moves inversely with realized inflation. A statement using expected inflation requires the stated first-order expected-return approximation. Separate the two. |

All findings were sent to root, who owns their integration. Their source disposition and subsequent PDF verification must be recorded without overwriting this frozen-v4 evidence.

## Continuous reading record

### Segment 1: PDF 1–6

Entry: The reader begins with the question whether buying long assets at the lower bound can alter real activity and prices.

Exit: The public output reproduces investment up, consumption and inflation down, while model uniqueness, exact lower-bound admissibility and identification remain separate questions; household valuation and constrained banks are the promised foundation.

Review: Title, introductory mechanism and qualifications are readable; panels distinguish units, extrema, mean/median and dispersion. Evidence-chain diagram and narrative introduce the necessary branches before the technical chapters.

Findings: RR-04: residual attached-number caption spacing on PDF2–3; reported to root.

### Segment 2: PDF 7–12

Entry: The public output reproduces investment up, consumption and inflation down, while model uniqueness, exact lower-bound admissibility and identification remain separate questions; household valuation and constrained banks are the promised foundation.

Exit: The contents establish the sequence from individual choices and bank scarcity to SW propagation, the lower-bound solution, the BGS candidate, and the computational evidence.

Review: Contents pagination and hierarchy are legible; long chapter and subsection titles fit without clipping. Later-stage boundaries are visible before the technical route starts.

### Segment 3: PDF 13–18

Entry: The contents establish the sequence from individual choices and bank scarcity to SW propagation, the lower-bound solution, the BGS candidate, and the computational evidence.

Exit: The same aggregate purchase can come from a constrained bank or an unconstrained holder; the distinction requires a price of waiting, a priced payoff, a financing limit and market clearing.

Review: Remaining contents and Part I transition render correctly. Chapter1 labels its small examples as separate and distinguishes initial transaction from subsequent economic adjustment. Previously attached numbers in PDF18 are now spaced.

### Segment 4: PDF 19–24

Entry: The same aggregate purchase can come from a constrained bank or an unconstrained holder; the distinction requires a price of waiting, a priced payoff, a financing limit and market clearing.

Exit: The two-date saving optimum and its no-borrowing boundary are explicit; multipliers price resource relaxations, and uncertain payoffs are priced with state marginal utility and dated information.

Review: Feasibility/preferences distinction, saving substitutions, boundary inequality, multiplier units and state-contingent pricing are reconstructible. The uncertain example explicitly resets the allocation and safe return, avoiding an inconsistent continuation of the first example.

### Segment 5: PDF 25–30

Entry: The two-date saving optimum and its no-borrowing boundary are explicit; multipliers price resource relaxations, and uncertain payoffs are priced with state marginal utility and dated information.

Exit: Risk compensation is separated from financing scarcity; dated capital and the firm's input choice give nominal cost, and an explicit price derivative plus aggregation now carries that cost into the simple NK Phillips curve.

Review: Isoquant and tangent agree numerically; nominal/real marginal-cost distinction and capital timing are explicit. PDF29 closes the reported Eq1.23–1.24 gap with the product rule and nonzero scaling; PDF29–30 stage the log coordinates, zero-bracket linearization, recurrence and inflation substitution.

Findings: RR-05: Eq1.15 needs an interior-optimum qualification for the constrained investment problem; reported root.

### Segment 6: PDF 31–36

Entry: Risk compensation is separated from financing scarcity; dated capital and the firm's input choice give nominal cost, and an explicit price derivative plus aggregation now carries that cost into the simple NK Phillips curve.

Exit: The hard-cap example determines feasible ownership and a scarcity spread, while shared goods accounts force choices into one equilibrium. Timing distinguishes states and choices, and local coordinates preserve log products exactly but approximate sums with shares.

Review: The bank example retains hard feasibility and separates final equilibrium holdings from initial sellers. Unit-price normalization, spread units, nonnegative holdings, weak binding and derivative scope are explicit. Resource clearing and log-zero limitation follow naturally.

Findings: RR-03: overlapping corners of two annotation boxes on PDF36; cosmetic, text readable; reported root.

### Segment 7: PDF 37–42

Entry: The hard-cap example determines feasible ownership and a scarcity spread, while shared goods accounts force choices into one equilibrium. Timing distinguishes states and choices, and local coordinates preserve log products exactly but approximate sums with shares.

Exit: The lower-bound example solves and rejects regime guesses using their own inequalities; the conditional QE chain now calls for source foundations, declared BGS alternatives, distinct computational tests and a dated measurement map.

Review: Hat notation is introduced before the share example. Euler-to-natural-rate transformation names its reference allocation; the two-date example states the terminal assumption and verifies the competing spell. Tables and diagrams fit, and old PDF38 attached-number spacing is fixed.

### Segment 8: PDF 43–48

Entry: The lower-bound example solves and rejects regime guesses using their own inequalities; the conditional QE chain now calls for source foundations, declared BGS alternatives, distinct computational tests and a dated measurement map.

Exit: Each equation now has a dated economic role and compatible units; a declared transition and measurement system yields a scalar prediction update, a conditional Gaussian density, likelihood and posterior.

Review: The five equation roles and level-to-log balance-sheet shares are clear. Filter variance/noise assumptions precede the gain and Gaussian density; 0.8-to-1.1 update and 1.5 standardized error are consistent, and posterior dummy integration notation is explained.

Findings: RR-06: PDF43 reverses the information interpretation when tomorrow's rental payoff is replaced by today's rent; reported root.

### Segment 9: PDF 49–54

Entry: Each equation now has a dated economic role and compatible units; a declared transition and measurement system yields a scalar prediction update, a conditional Gaussian density, likelihood and posterior.

Exit: Likelihood agreement, stored-output reproduction and structural regeneration answer different questions. A BGS candidate must propagate timing, valuation, asset-base, liquidity, payoff and regime choices consistently; the next step is to derive bank capacity from choice.

Review: The identification-ridge example separates sampling from identification. Chapter3 connects each model ambiguity to a downstream economic consequence and clearly labels the earlier hard-cap slope as illustrative rather than a BGS derivation.

Findings: RR-04 extension: PDF49 has attached “Chapter3”; remaining text is readable.

### Segment 10: PDF 55–60

Entry: Likelihood agreement, stored-output reproduction and structural regeneration answer different questions. A BGS candidate must propagate timing, valuation, asset-base, liquidity, payoff and regime choices consistently; the next step is to derive bank capacity from choice.

Exit: The bank holds dated capital and bond claims financed by deposits and net worth; asset diversion constrains financing, and the funded portfolio's payoffs enter a recursive continuation value.

Review: Safe-asset baseline retains interior scope and state valuation. Asset prices and returns have explicit dates and units; balance-sheet substitution into next-period net worth is displayed before valuation. Incentive constraint alone is explicitly distinguished from finite bounded capacity.

### Segment 11: PDF 61–66

Entry: The bank holds dated capital and bond claims financed by deposits and net worth; asset diversion constrains financing, and the funded portfolio's payoffs enter a recursive continuation value.

Exit: Optimized one-state bank value justifies the augmented discount factor and linear portfolio values; interior FOCs and complementary slackness produce adjusted capacity. QE relaxes that capacity conditionally on sellers and other holdings, and consol yields require a separate cash-flow identity.

Review: Homogeneity is not used alone to assert multivariate linearity: the optimized one-state argument and fixed aggregate discounting are supplied. Interior/corner and weak-binding scope are explicit. Market-clearing seller assumption is now stated; finite consol iteration exposes the reciprocal-expectation source difference.

### Segment 12: PDF 67–72

Entry: Optimized one-state bank value justifies the augmented discount factor and linear portfolio values; interior FOCs and complementary slackness produce adjusted capacity. QE relaxes that capacity conditionally on sellers and other holdings, and consol yields require a separate cash-flow identity.

Exit: The long-bond return wedge maps into a yield under stated stochastic qualifications. The macro chapter then shows how installation, predetermined capital, factor prices and the nominal lower bound can produce the three signs through different dates and margins.

Review: Consol certainty/first-order boundary is explicit. The toy installation optimum, 100-to-100.20 capital clock, factor-price ratio and cost calculation agree. Expected versus realized real returns are distinguished. The resource identity cannot by itself select the consumption response.

### Segment 13: PDF 73–78

Entry: The long-bond return wedge maps into a yield under stated stochastic qualifications. The macro chapter then shows how installation, predetermined capital, factor prices and the nominal lower bound can produce the three signs through different dates and margins.

Exit: The external-habit Euler equation now carries the household MRS wage into the consumption response, while the installation FOC retains trend-growth curvature and the chosen shock scale. Installed capital and current utilization remain distinct, leaving factor costs and indexed price setting as the next link.

Review: The nominal deposit payoff remains inside the expectation. Habit feasibility, balanced-growth scaling and the MRS wage precede the full consumption coefficient collection; the no-habit limit is explicit. Spread compression for a given payoff is visibly corrected. Capital valuation and installation retain the raw trend-growth-squared curvature and distinguish primitive from divided efficiency shocks. Capital services, utilization and installed stocks have separate timing.

### Segment 14: PDF 79–83

Entry: The external-habit Euler equation now carries the household MRS wage into the consumption response, while the installation FOC retains trend-growth curvature and the chosen shock scale. Installed capital and current utilization remain distinct, leaving factor costs and indexed price setting as the next link.

Exit: Gross-output accounting preserves the correct fixed-cost marginal-cost coefficients; an explicit Calvo recursion and price index yield inflation, and the indexed SW version adds its separately assumed markup shock. The three QE signs remain conditional channels whose exact source equations and lower-bound path must now be checked.

Review: Production versus cost is distinguished before differentiation, with gross rather than net output supplying the labor share. Reset-price recursion, aggregation, indexation and division are displayed in sequence. IR01 is visibly fixed: the no-shock relation is derived first and the disturbance is then introduced as a model assumption. The end of Chapter5 links the dated investment/cost mechanism to the lower-bound expectations problem without claiming quantitative validation.

### Segment 15: PDF 193–198

Entry: New assigned interval after the colleague-reviewed Chapters6–11: the reader arrives with source-led banking and macroeconomic foundations, lower-bound regime consistency, and a declared distinction between source equations and numerical evidence. This reviewer is not claiming continuous personal reading of pages84–192.

Exit: The BGS reconstruction makes timing, valuation, entrant capitalization, shock receivers, bond payoff units and zero-steady-state liquidity explicit before assembling a candidate. The next economic link distinguishes desired monetary policy from the traded return actually faced by households.

Review: Part IV and Chapter12 transitions are legible. Each of the six illustrative ambiguities identifies a first affected equation and its consequence. The investment-shock example is expressly separate from the multiplicative efficiency primitive, and liquidity's level/GDP scaling avoids a nonexistent zero-steady-state log. Candidate combinations must satisfy their own timing, units and closure rather than forming an automatically valid binary family.

### Segment 16: PDF 199–204

Entry: The BGS reconstruction makes timing, valuation, entrant capitalization, shock receivers, bond payoff units and zero-steady-state liquidity explicit before assembling a candidate. The next economic link distinguishes desired monetary policy from the traded return actually faced by households.

Exit: Actual and desired rates have distinct roles and a correctly translated gross-rate floor; each proposed binding spell must pass its own inequalities. Filtering remains conditional on a specified economy, and household deposit pricing supplies the payoff units before the bank's constrained portfolio and marginal-value equations are assembled.

Review: The first-order expected real return is separated from the realized return. The net-rate measurement includes its steady-rate Jacobian and distinct annualized log convention. The anticipated regime path is expressly a zero-future-innovation approximation rather than an exact stochastic conditional mean. Ensemble dimensions, centering, normalization cancellation and rank conditions are supplied. Deposit differentiation, capital payoff timing and interior bank FOCs are displayed; IR03 is visibly fixed by describing liquidity as reducing diversion opportunity.

### Segment 17: PDF 205–210

Entry: Actual and desired rates have distinct roles and a correctly translated gross-rate floor; each proposed binding spell must pass its own inequalities. Filtering remains conditional on a specified economy, and household deposit pricing supplies the payoff units before the bank's constrained portfolio and marginal-value equations are assembled.

Exit: The bank's return-date translation and deposit substitution produce its net-worth sensitivities. Liquidity has both a funding spread and a persistent continuation value; the printed C.38 and recovered YAML formulas are different. QE's GDP-scaled state must be converted into asset units before market clearing determines which private balance sheet changes.

Review: The deposit and liquidity timing translation is explicit and does not fabricate an economic timing gap. Net-worth expansion and partial derivatives are readable. C.38's fixed-point numerator, denominator and transversality requirement are separated from the YAML expression; the source-derived alternative is not represented as numerically evaluated. The purchase-rule long-run target, lagged-gap effect, annualized-GDP conversion, zero-reference central-bank holding and household-versus-bank seller example preserve units and conditionality.

### Segment 18: PDF 211–216

Entry: The bank's return-date translation and deposit substitution produce its net-worth sensitivities. Liquidity has both a funding spread and a persistent continuation value; the printed C.38 and recovered YAML formulas are different. QE's GDP-scaled state must be converted into asset units before market clearing determines which private balance sheet changes.

Exit: Closing the BGS economy requires the flexible allocation, observation conventions and jointly determined steady coefficients. Auxiliary household and firm problems test the dated payoff logic without pretending to be literal C.1–C.6; the bank illustration then separates slack capacity, weak binding and the effect of a genuine bank sale.

Review: The apparent closure chain is explicitly an explanatory order, not a recursive solution algorithm. The auxiliary budget contains utilization costs before capital differentiation, and the firm FOC uses gross output despite fixed cost. The basic Calvo benchmark remains distinct from BGS indexation/Kimball pricing. The bank's interior conditions and liquidity's real-level versus nominal/GDP observation units are explained.

Findings: RR-07: PDF213 says real payoff moves inversely with expected inflation; pointwise payoff uses realized inflation, while expected-inflation relation is first order. Reported root.

### Segment 19: PDF 217–222

Entry: Closing the BGS economy requires the flexible allocation, observation conventions and jointly determined steady coefficients. Auxiliary household and firm problems test the dated payoff logic without pretending to be literal C.1–C.6; the bank illustration then separates slack capacity, weak binding and the effect of a genuine bank sale.

Exit: Policy instruments, asset stocks and measured series remain distinct; first-order rows inherit their coordinates and steady-state Jacobians from level equations. The candidate comparison now excludes domain errors and inconsistent substitutions, and Chapter13 fixes an actual bank seller so a single transaction can be followed through the entire economy.

Review: The local derivative formula defines log and level coordinates before applying them, places conditional expectation after linearization, and holds parameters fixed. Shock persistence is separated from its economic receiver and initial condition. Candidate discussion does not let numerical fit repair inconsistent timing or source meaning. Chapter13 explicitly distinguishes the assumed bank sale from an aggregate purchase and begins with asset, deposit, capital and payoff dates.

### Segment 20: PDF 223–228

Entry: Policy instruments, asset stocks and measured series remain distinct; first-order rows inherit their coordinates and steady-state Jacobians from level equations. The candidate comparison now excludes domain errors and inconsistent substitutions, and Chapter13 fixes an actual bank seller so a single transaction can be followed through the entire economy.

Exit: The assumed bank seller uses proceeds to retire deposit funding; its resulting capacity change passes through valuation and installed capital before prices and consumption. A candidate binding spell still needs a stable, full-rank continuation and valid inequalities, and an ensemble update remains conditional on the declared economy. The next chapter can now test exact source equations against this dated transaction.

Review: IR05 is visibly repaired on PDF223: settlement proceeds retire deposits, and the bank is not described as receiving a household deposit asset. Household SDF and source contracting-date conventions remain distinct from the auxiliary bank discounting normalization. Interior/corner bank restrictions are stated; installation and the rental-payoff-versus-gross-return distinction prevent double counting. The finite matrix sum survives singular I−N; uniqueness and the ordinary tail need separate checks. Perturbed measurement draws appear in both the covariance and ensemble innovations, with rank and approximation limitations explicit.

## Decision and limit

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Retain the verified repairs provisionally; keep final acceptance pending | Assigned 119-page frozen-v4 reading completed and original derivation repair visible | RR-05–07 require substantive correction; RR-03–04 require layout/copy repair | Later source changes and whole-document integration are outside this frozen review | Root repairs, freezes the next PDF, then independent review verifies each changed passage and its neighbours | Universal absence of errors, full-document acceptance, human comprehension or publication approval |

Live source contains post-v4 changes. None of those changes inherits this PDF’s rendered-review status automatically.
