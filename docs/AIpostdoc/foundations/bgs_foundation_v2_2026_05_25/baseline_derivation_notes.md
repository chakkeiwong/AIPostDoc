# Baseline Derivation Notes For Stage 3

Date: 2026-05-25

Purpose: close only the primary foundation derivation obligations needed for a self-contained
baseline chapter. This file does not close BGS/SW banking, QE, or habit-growth extension derivations.

Authority status: derivation support artifact. It is non-authoritative by function unless consumed
by a live approval artifact with the required approval payload.

## DER-002 / FEQ-NK-002: Euler Condition

Source rows: SEQ-002, NOT-001, NOT-004, NOT-005, NOT-006, CB-001.

The primary source condition is the household bond Euler condition:

```text
u_{c,t} = beta E_t[u_{c,t+1} R_t / Pi_{t+1}].
```

The companion code writes the same object in log/exponential variables:

```text
exp(uc) = BETA*exp(r-dp(+1)+uc(+1)).
```

This is a notation transformation, not a new equation. If `uc`, `r`, and `dp` are log variables,
then exponentiating the log form gives:

```text
U_{c,t} = beta * U_{c,t+1} * exp(r_t - dp_{t+1}).
```

The code expression is deterministic/perfect-foresight notation inside the `.mod` file; the source
paper expression carries the expectation operator. A chapter equation may present the paper form
and then cite the code form as the implementation witness.

Status: complete for baseline exposition; not a proof of BGS C.52.

## DER-003 / FEQ-NK-003: Price Phillips Curve

Source rows: SEQ-003, NOT-007, NOT-008, NOT-009, NOT-010, CB-002.

The companion equation file gives:

```text
log Pi_t - iota_p log Pi_{t-1}
  = beta(E_t log Pi_{t+1} - iota_p log Pi_t)
    - epsilon_p log(X_{p,t}/X_p) + u_{p,t}.
```

The code row:

```text
dp - LAGP*dp(-1)
  = BETA*(dp(1) - LAGP*dp)
    - ((1-TETAP)*(1-BETA*TETAP)/TETAP)*(xp-log(XP_SS)).
```

The derivation for prose is a notation and parameter-specialization mapping: `dp` is log
inflation, `LAGP` is `iota_p`, `xp` is the price markup/distortion object, and the code has no
explicit `u_{p,t}` shock term in the inspected baseline. A chapter must state that the code witness
is the no-explicit-price-shock baseline implementation.

Status: complete for baseline exposition with a code-omission caveat.

## DER-004 / FEQ-NK-004: Notional Taylor Rule

Source rows: SEQ-004, NOT-005, NOT-007, NOT-011, NOT-012, NOT-013, CB-003.

The paper-level rule is:

```text
Z_t = R (Pi_t/Pi)^{phi_pi} (Y_t/Y)^{phi_y}.
```

The companion code uses a smoothed log-linear/notional rule:

```text
rnot_t = rho_R rnot_{t-1}
  + (1-rho_R) phi_pi dp_t
  + (1-rho_R) (phi_y/4)(y_t-log(Y_ss))
  + (1-rho_R) log(1/beta).
```

The chapter may teach the paper rule first and then explain that the code implementation adds
interest-rate smoothing and a steady-state term. It must not present the code rule as identical to
the paper rule without the smoothing transformation.

Status: complete for baseline exposition with a smoothing caveat.

## DER-005 / FEQ-NK-005: Slack-Regime Equality

Source rows: SEQ-005, NOT-005, NOT-012, CB-004.

When the lower-bound constraint is slack, the actual policy rate equals the notional policy rate:

```text
R_t = Z_t.
```

In the companion code's log/net notation this is:

```text
r_t = rnot_t.
```

Status: complete.

## DER-006 / FEQ-NK-006: Binding Lower Bound

Source rows: SEQ-006, NOT-005, NOT-012, NOT-014, CB-005.

The paper expresses the lower bound in gross terms:

```text
R_t = max(Z_t, 1).
```

The constrained code fixes the net/log deviation rate:

```text
r_t = 0.
```

The transformation is the usual gross-to-net/log convention around a zero net lower bound:
gross one corresponds to zero net/log lower-bound value in the constrained code. Any chapter use
must state this conversion explicitly.

Status: complete for baseline exposition; not a proof of BGS `Rbar` calibration.

## DER-007 / FEQ-NK-007: OBC Regime Switch

Source rows: SEQ-007, NOT-005, NOT-012, NOT-014, NOT-015, CB-006.

The primary foundation has two model files:

```text
M1/reference: r_t = rnot_t
M2/alternative: r_t = 0
```

The inspected driver uses:

```text
constraint       = 'r<-(1/BETA-1)'
constraint_relax = 'rnot>-(1/BETA-1)'
```

The chapter may present the regime logic as: if the unconstrained/reference solution would violate
the lower bound, use the binding-regime equations; relax when the notional rate is again above the
threshold. The exact threshold reflects the code's net/log steady-state convention and needs to be
shown as code correspondence, not rederived as a universal formula.

Status: complete for baseline exposition with code-threshold caveat.

## DER-008 / FEQ-NK-008: Resource Constraint

Source rows: SEQ-008, NOT-016, NOT-017, NOT-018, NOT-019, CB-007.

The source equation is a goods/resource-budget relation with consumption, capital accumulation,
labor income, capital returns, markup profits, taxes, government debt, and debt returns. The
baseline chapter may use it to explain market clearing and the accounting role of government debt.

The chapter must not simplify it to a textbook `Y=C+I+G` equation unless it creates a new
transformation row. The current allowed displayed equation is the source-level relation from
`Equations.tex` tag (1), or a prose paraphrase with no new displayed equation.

Status: complete for source-level presentation; simplified textbook equation is blocked.

## DER-009 / FEQ-NK-009: Production And Factor Prices

Source rows: SEQ-009, NOT-011, NOT-018, NOT-020, NOT-021, CB-008.

The companion equations define output from productivity, labor, capital, and utilization, then
define wage and capital return objects through factor-price conditions. The baseline chapter may
display the source production function and cite factor-price equations as code/source rows.

Status: complete for source-level presentation.

## Extension Derivations

The following remain intentionally pending or blocked and must appear only as extension gaps or
mapped deviations until completed:

- DER-010 through DER-014: Sims-Wu QE extension rows;
- DER-015 through DER-018: SW medium-scale extension rows;
- DER-019 through DER-024: BGS project-specific habit, policy/OBC, QE, liquidity, and banking rows.

In particular, DER-016, DER-019, and DER-024 remain blocked. They must not be written as solved
foundation mathematics.
