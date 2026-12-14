# Hansen (1985) PI Technical Reading Note

Date: 2026-07-13

Source ID: H85-PAPER-PRIMARY

Reading status: TECHNICAL_READING_COMPLETE_FOR_PHASE02_SCOPE

## Question And Scope

This note reads Hansen's Sections 2-6, footnotes 15-18, Table 1, and the
Appendix for the bounded question: can the divisible- and indivisible-labor
Table 1 moments be reconstructed from the paper and pinned public code, and
what evidence could explain the disputed output-capital correlation?

The PDF, not its OCR extract, controls mathematical and tabular facts.

## Model Primitives And Timing

The period-t state is beginning-of-period capital k[t] and observed technology
lambda[t]. Controls are consumption c[t], investment i[t], and hours h[t] in
the divisible economy, or work probability alpha[t] in the indivisible
economy.

    y[t] = lambda[t] * k[t]^theta * h[t]^(1-theta)
    c[t] + i[t] = y[t]
    k[t+1] = (1-delta) * k[t] + i[t]

This timing is material. Table 1's contemporaneous capital stock is naturally
the state k[t] used to produce y[t], not just-chosen k[t+1]. Phase 03 must
compute both correlations rather than assume the interpretation.

The paper prints the level process

    lambda[t+1] = gamma * lambda[t] + epsilon[t+1]
    E(epsilon[t]) = 1-gamma

which normalizes E(lambda[t]) = 1. Section 3 assumes positive innovations with
bounded support. Section 4 later calls their distribution lognormal, which is
positive but not bounded above. This is an internal source inconsistency. It
does not prevent a local centered representation, but it blocks an
unqualified exact stochastic-law claim.

## Divisible-Labor Economy

Household period utility is

    u(c[t], 1-h[t]) = log(c[t]) + A * log(1-h[t]).

Competitive equilibrium equals the equal-weight planner allocation because
the economy is undistorted and households are homogeneous. The common Euler
condition and divisible-labor condition are

    1/c[t] = beta * E[t]((r[t+1] + 1-delta) / c[t+1])
    (1-theta) * y[t]/h[t] = A * c[t]/(1-h[t]).

Labor variation is entirely on the intensive margin.

## Indivisible-Labor Economy

An individual works fixed hours h0 with probability alpha[t], or zero hours
otherwise. With a continuum of agents,

    h[t] = alpha[t] * h0.

Lottery contracts pay according to the probability of working, providing full
unemployment insurance. Expected period utility is

    log(c[t]) + A * alpha[t] * log(1-h0).

Substituting alpha[t] = h[t]/h0 and leisure l[t] = 1-h[t], then dropping a
constant, gives Hansen's equation (14):

    U(c[t], l[t]) = log(c[t]) + B * l[t]
    B = -A * log(1-h0) / h0 > 0.

Equivalently, utility is log(c[t]) - B*h[t] up to a constant. The labor
condition is

    (1-theta) * y[t]/h[t] = B * c[t].

The aggregate leisure term is linear even though individual preferences are
not. The mechanism is convexification by lotteries plus complete insurance,
not a claim that individual labor supply is infinitely elastic.

## Appendix Insurance Argument

The Appendix permits consumption, investment, and insurance compensation to
depend on the work outcome. Actuarially fair insurance has price
p(alpha) = 1-alpha. First-order conditions imply equal marginal utility, hence
equal consumption and next-period capital across employment states. Binding
constraints then imply full insurance v = w*h0, so household capital holdings
coincide and the problem reduces to the Section 3.2 lottery problem.

The equivalence requires publicly observable and enforceable lottery
probabilities. Hansen says it can fail when work probability depends on
unobserved effort. The Appendix is an equilibrium-support argument, not a
robustness result for moral hazard.

## Calibration

| Object | Value | Paper provenance | Status |
| --- | ---: | --- | --- |
| discount factor beta | 0.99 | Section 4, p. 319 | paper calibration |
| depreciation delta | 0.025 quarterly | Section 4, p. 319 | paper calibration |
| capital share theta | 0.36 | Section 4, p. 319 | paper calibration |
| divisible leisure weight A | 2 | Section 4, p. 319 | paper calibration |
| fixed work hours h0 | 0.53 | Section 4, p. 320 | rounded calibration |
| technology persistence gamma | 0.95 | Section 4, p. 320 | paper calibration |
| innovation standard deviation | 0.00712 | Section 4, p. 320 | calibrated to indivisible-output SD |
| HP penalty | 1600 | footnote 18, p. 321 | paper measurement protocol |

Hansen chooses h0 by equating steady-state hours across the two economies.
Using printed h0 = 0.53, the exact formulas give about 0.300866 divisible
hours and 0.302084 indivisible hours. Exact equality requires
h0 about 0.534324. This is consistent with a rounded reported calibration; it
is not evidence of a model error.

The shock standard deviation is selected so mean indivisible-output volatility
matches U.S. output volatility. It is a calibration target, not independent
validation.

## Solution Method

Hansen substitutes the model into dynamic programs with state
(lambda[t], k[t]) and controls (i[t], h[t]), then follows Kydland and Prescott
(1982) to approximate the nonlinear objective quadratically around the
deterministic steady state while keeping a linear state representation.
Footnote 16 specifies finite-neighborhood deviations
(0.012, 0.006, 0.08, 0.017) for (lambda, k, i, h) and reports a factor-of-ten
sensitivity check.

This is not automatically the same numerical algorithm as modern Dynare
order=1, which locally linearizes equilibrium conditions. Both yield linear
decision rules, but method identity has not been established. A modern
first-order result is a locally related reconstruction unless the original
approximation is independently reproduced.

## Table 1 Evidence Contract

Every series is logged, HP filtered with penalty 1600, and summarized within
each sample. The paper reports the mean across 100 simulations of 115
quarters, with the across-simulation standard deviation in parentheses.

| Series | Divisible SD (MC SD) | Divisible corr. (MC SD) | Indivisible SD (MC SD) | Indivisible corr. (MC SD) |
| --- | ---: | ---: | ---: | ---: |
| output | 1.35 (0.16) | 1.00 (0.00) | 1.76 (0.21) | 1.00 (0.00) |
| consumption | 0.42 (0.06) | 0.89 (0.03) | 0.51 (0.08) | 0.87 (0.04) |
| investment | 4.24 (0.51) | 0.99 (0.00) | 5.71 (0.70) | 0.99 (0.00) |
| capital stock | 0.36 (0.07) | 0.06 (0.07) | 0.47 (0.10) | 0.05 (0.07) |
| hours | 0.70 (0.08) | 0.98 (0.01) | 1.35 (0.16) | 0.98 (0.01) |
| productivity | 0.68 (0.08) | 0.98 (0.01) | 0.50 (0.07) | 0.87 (0.03) |

Parentheses quantify dispersion of sample statistics, not structural-parameter
uncertainty and not uncertainty of the reported Monte Carlo mean. With no
paper seed or exact innovation stream, Phase 03 compares distributions and
batch means with separately reported Monte Carlo standard errors.

## Paper Claims, Derived Implications, And Open Questions

Paper claims:

- Indivisible labor increases volatility for a fixed technology-shock process.
- It raises hours volatility relative to productivity without requiring high
  individual intertemporal substitution.
- The lottery economy can be decentralized with full unemployment insurance
  under observability and enforceability.

Source-grounded implications derived here:

- Pinned-code current k is paper k[t+1], because production uses k(-1).
  Correlating current output with current code k therefore tests
  corr(y[t], k[t+1]), not paper-timed corr(y[t], k[t]).
- The level and log technology laws agree only after centering and local
  first-order approximation.
- Rounded h0 = 0.53 does not make steady hours exactly equal.

Still empirical or unchecked:

- Whether capital timing explains the reported 0.06/0.05 correlations.
- Whether the code reproduces its header claim under a current Dynare release.
- Whether Hansen's finite-neighborhood method and a modern first-order
  solution produce materially different moments.
- Exact random distribution, seed, initialization, and any unreported burn-in.

## Phase 02 Scientific Verdict

The paper defines a tractable, source-grounded two-economy comparison. The
pinned code captures the core equilibrium equations and calibration closely
enough to justify bounded execution, but it is not an exact-paper
implementation: timing, stochastic-law, and approximation-method differences
must remain explicit. Capital timing is a concrete hypothesis to test before
a paper-typo hypothesis.
