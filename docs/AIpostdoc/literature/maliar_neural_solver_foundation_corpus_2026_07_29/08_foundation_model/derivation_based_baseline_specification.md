# Derivation-Based Baseline Specification

Date: 2026-07-30
Status: `MATHEMATICAL_BASELINE_SPECIFIED_EXECUTABLE_PENDING`

## Economic Problem

The primary reproduction benchmark is the one-agent consumption-saving model
in Maliar, Maliar, and Winant (2021), Section 4. Cash-on-hand is the endogenous
state. Four exogenous AR(1) states govern returns, impatience, permanent income,
and transitory income. Consumption cannot exceed cash-on-hand.

The policy outputs are the consumption share

```text
zeta(s) = c(s) / w
```

and the normalized multiplier `h(s)`. Output transformations must impose
`0 <= zeta <= 1` and `h > 0` without changing the economic conditions.

## Source Equations To Implement

At a current state `s`, future shocks generate next-period state `s'` and
consumption `c'`. The realized Euler residual is

```text
R1(s, epsilon') =
    beta * r_bar * [u'(c') / u'(c)]
    * exp(delta' - delta + r') - h(s).
```

The constraint residual is the unit-free Fischer--Burmeister equation

```text
R2(s) = Psi_FB(1 - zeta(s), 1 - h(s)).
```

The equality convention may be multiplied by `-1` only if the objective and
reported residual definitions remain equivalent. The code must document the
chosen convention.

The population Euler objective is

```text
E_s[(E_epsilon R1(s, epsilon))^2 + v * R2(s)^2].
```

Using independent future-shock draws conditional on the same current state,
the AiO form is

```text
E_{s,epsilon1,epsilon2}[
    R1(s, epsilon1) * R1(s, epsilon2) + v * R2(s)^2
].
```

The equality is exact under the independence and integrability assumptions.
A finite minibatch estimate is noisy and can be negative; it is not itself an
accuracy certificate.

## Required Baseline Components

1. A paper-equation evaluator independent of the training residual function.
2. A plain neural policy with the source output transforms and no local
   parameter conditioning, Sobolev loss, learned residual balancing, or
   posterior-derived sampling.
3. Explicit current-state and two independent future-shock inputs with stable
   TensorFlow signatures.
4. A regression test using distinct deterministic values for permanent and
   transitory shocks, proving that `e_p` updates `p` and `e_q` updates `q`.
5. Fresh accuracy evaluation using high-precision quadrature or nested Monte
   Carlo with uncertainty, separate from the stochastic training objective.
6. State-region diagnostics covering the paper domain, ergodic draws, and the
   borrowing-constraint boundary.

## Baseline Defaults As Hypotheses

The paper's two hidden layers, ADAM learning rate `0.001`, state interval, and
training budget may initialize a reproduction. They are paper-specific
baselines, not promoted defaults. Before any scientific comparison, the target
requires an objective-scaling check, bounded capacity and optimizer screen,
budget ladder, multi-seed policy, and held-out reference criterion.

## Pass And Stop Conditions

The baseline passes only when the code matches the source equations, the shock
order test passes, independent AiO streams are demonstrated, fresh residuals
are finite, and policy/reference evidence meets a predeclared tolerance with
uncertainty. Training loss alone cannot pass.

Stop before training if the source equations cannot be evaluated independently,
the TensorFlow graph retraces unexpectedly, the shock mapping is ambiguous, or
the available budget cannot support a target-specific protocol.

This specification is mathematical and documentary. It does not create or run
the executable baseline.
