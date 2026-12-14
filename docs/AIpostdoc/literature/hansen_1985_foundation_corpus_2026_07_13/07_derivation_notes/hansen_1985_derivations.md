# Hansen (1985) Source-Led Derivations

Date: 2026-07-13

Status: PHASE02_DERIVATIONS_COMPLETE_PENDING_REVIEW

Primary source: H85-PAPER-PRIMARY

These derivations follow Hansen's equation order. Local algebra only unpacks
compressed source steps; it does not substitute a generic RBC derivation.

## H85-DER-001: Firm First-Order Conditions

Source: equation (1), p. 313, and factor-price statement p. 314.

    y[t] = lambda[t] * k[t]^theta * h[t]^(1-theta)
    r[t] = d y[t]/d k[t] = theta * y[t]/k[t]
    w[t] = d y[t]/d h[t] = (1-theta) * y[t]/h[t].

Paper k[t] is code k(-1). Code price equations are correct; comments reverse
their labels.

## H85-DER-002: Binding Resource Constraint

Source: equations (2)-(3), p. 313.

Increasing consumption utility makes the goods constraint bind:

    c[t] + i[t] = y[t].

Using i[t] = k[t+1] - (1-delta)*k[t]:

    c[t] = y[t] + (1-delta)*k[t] - k[t+1].

Under code timing:

    c = y + (1-delta)*k(-1) - k.

## H85-DER-003: Centered Technology Process

Source: equation (4), p. 313, and Section 4, p. 320.

    lambda[t+1] = gamma*lambda[t] + epsilon[t+1]
    E(epsilon[t+1]) = 1-gamma.

Define lambda_tilde[t] = lambda[t]-1 and
u[t+1] = epsilon[t+1]-(1-gamma). Then

    lambda_tilde[t+1] = gamma*lambda_tilde[t] + u[t+1].

Near lambda=1, log(lambda[t]) is approximately lambda_tilde[t]. The code log
law is a centered first-order analogue if the intended variances match, not
the same level law or distribution.

Source ambiguity: Section 3 requires bounded positive innovation support;
Section 4 says lognormal, which is not bounded above.

## H85-DER-004: Divisible Utility Marginal Values

Source: equation (5), p. 314.

    u(c[t],1-h[t]) = log(c[t]) + A*log(1-h[t])
    u_c = 1/c[t]
    -u_h = A/(1-h[t]).

## H85-DER-005: Divisible Planner FOCs

Source: equations (7)-(8), pp. 314-315.

Write the binding transition as

    k[t+1] = lambda[t]*k[t]^theta*h[t]^(1-theta)
             + (1-delta)*k[t] - c[t].

The consumption/next-capital condition is

    1/c[t] = beta * E[t]((r[t+1] + 1-delta)/c[t+1]).

The intratemporal condition is

    A/(1-h[t]) = w[t]/c[t]
    w[t] = A*c[t]/(1-h[t]).

Substituting H85-DER-001 yields the code divisible equation.

## H85-DER-006: Lottery Aggregation And Linear Leisure

Source: equations (9), (10), and (14), pp. 316-318.

Expected period utility:

    alpha[t]*(log(c[t]) + A*log(1-h0))
      + (1-alpha[t])*log(c[t])
    = log(c[t]) + A*alpha[t]*log(1-h0).

Since h[t] = alpha[t]*h0 and l[t] = 1-h[t]:

    alpha[t] = h[t]/h0 = (1-l[t])/h0.

Substitution and removal of a constant gives

    U(c[t],l[t]) = log(c[t]) + B*l[t]
    B = -A*log(1-h0)/h0 > 0.

Equivalently U = log(c[t]) - B*h[t] + constant.

## H85-DER-007: Indivisible Planner Labor FOC

Source: equations (13)-(14), p. 318.

The Euler equation is unchanged. The marginal utility cost of aggregate hours
is B:

    B = w[t]/c[t]
    w[t] = B*c[t]
    (1-theta)*y[t]/h[t] = B*c[t].

## H85-DER-008: Full-Insurance Reduction

Source: Appendix equations (A.1)-(A.7), pp. 325-326.

Actuarially fair pricing gives p(alpha)=1-alpha. State-contingent capital FOCs
have equal right-hand sides. The insurance FOC gives u'(c1)=u'(c2). Strict
concavity implies c1=c2; the capital FOCs then imply k1'=k2', hence equal
investment. Binding state budgets require v=w*h0. All households choose the
same capital sequence, reducing the problem to equation (12).

This requires observable, enforceable alpha and complete insurance. It is not
robust to hidden effort by construction.

## H85-DER-009: Common Steady Capital-Hours Ratio

Source: footnote 15, p. 319.

Define

    q = 1/beta - (1-delta).

The steady Euler equation gives r=q. With r=theta*y/k:

    y/k = q/theta.

At lambda=1:

    y/k = (h/k)^(1-theta),
    k/h = (theta/q)^(1/(1-theta))
        = (q/theta)^(1/(theta-1)).

Let x=k/h. Since c=y-delta*k:

    c/h = x*(q/theta-delta)
        = x*(q-theta*delta)/theta.

## H85-DER-010: Divisible Steady Hours

Use w=(1-theta)*q*x/theta and
c=h*x*(q-theta*delta)/theta:

    (1-theta)*q*x/theta
      = A*h*x*(q-theta*delta)/(theta*(1-h)).

Therefore

    hD = (1-theta)*q
         / ((1-theta)*q + A*(q-theta*delta)).

At beta=.99, delta=.025, theta=.36, A=2:

    hD = 0.3008658009.

## H85-DER-011: Indivisible Steady Hours

The indivisible FOC gives

    (1-theta)*q*x/theta
      = B*h*x*(q-theta*delta)/theta,

so

    hI = (1-theta)*q / (B*(q-theta*delta)).

With h0=.53:

    B  = -2*log(.47)/.53 = 2.8491418275
    hI = 0.3020843351.

## H85-DER-012: Exact Equal-Hours Calibration

Source: Section 4 statement that h0 equates steady hours.

At common h,c,w, the labor FOCs require

    B = A/(1-hD).

Combining with B's definition:

    -A*log(1-h0)/h0 = A/(1-hD).

The numerical root is

    h0 = 0.5343241705.

Printed h0=.53 gives a steady-hours gap about .0012185. This is a rounding
diagnostic, not a paper-error verdict.

## H85-DER-013: HP Filter Objective

Source: Hansen footnote 18, p. 321, and H85-FILTER-HP81 pp. 3-8.

For logged x[t], choose trend s[t] to minimize

    sum_(t=1 to T) (x[t]-s[t])^2
      + LAMBDA * sum_(t=2 to T-1)
        ((s[t+1]-s[t])-(s[t]-s[t-1]))^2,

with quarterly LAMBDA=1600. Cycle d[t]=x[t]-s[t]. Positive normalization
differences do not change the minimizer. Endpoint implementation remains a
Phase 03 check.

## H85-DER-014: Monte Carlo Table Construction

Source: Table 1 note and Section 5, pp. 321-322.

For each economy and replication j=1,...,100:

1. simulate 115 quarters;
2. log six series;
3. HP filter each sample separately at 1600;
4. compute within-sample SDs and correlations with output.

Table 1 reports the mean of m[j] and sample SD across j. The SD across samples
is not the standard error of that mean; Phase 03 reports both SD and
SD/sqrt(100).

No paper seed, innovation stream, initialization, or burn-in is printed.

## H85-DER-015: Capital-Timing Diagnostic

Source: equations (1), (3), Table 1, and H85-CODE-DYNARE71-MANUAL.

Hansen production uses paper k[t]. The code has

    code k[t] = (1-delta)*code k[t-1] + i[t]

and production uses code k[t-1]. Therefore:

    code k[t-1] = paper k[t]
    code k[t]   = paper k[t+1].

The helper computes corr(y[t], code k[t]), a lead-capital correlation relative
to the paper state. Phase 03 must compute both

    corr(y[t], code k[t-1])
    corr(y[t], code k[t])

after identical logging/filtering. Static alignment nominates timing; only the
dual-timing run can test it.

