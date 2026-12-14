# Trial-2 Chapter Package Candidate: Real-Side Standard DSGE Block

Date: 2026-05-17
Dossier target: narrowed real-side subblock C.58-C.68
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 3 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package does not claim to solve the full BGS real side. It asks:

> Which parts of C.58-C.68 can be represented as standard DSGE candidate derivations, and which
> parts remain proof or citation debt before a thesis-grade real-side chapter can be admitted?

The answer is mixed:

1. C.63 effective capital, C.65 production, and major parts of C.59-C.66 have local standard-DSGE
   support.
2. C.58 has the standard investment-adjustment lag/lead/q structure, but this package does not
   complete the full primitive coefficient derivation.
3. C.67 and C.68 are recognizable Calvo price/wage objects, but they require dedicated
   coefficient-level Calvo packets before admission.
4. The broad diagnostic branch `bgs-branch-iter07-b` is useful evidence that source-parity branch
   construction is possible, but it is not a proof of closure or implementation readiness.

The parent real-side dossier remains blocked from final promotion. The research contribution here
is a ranked candidate-world package and a set of locally admissible subclaims.

## Economic Background

The real side supplies the nonfinancial backbone into which the banking/QE mechanism must fit.
Investment adjustment costs determine how Tobin's q moves investment. Capital accumulation and
utilization determine productive capital services. Cobb-Douglas production and cost minimization
connect wages, labor, effective capital, marginal product, and marginal cost. Calvo price and wage
frictions generate the inflation and wage dynamics that interact with monetary policy.

If this block is wrong, even a well-derived banking block cannot become a usable DSGE model. If the
block is only source-aligned but not primitive-derived, a Dynare or TFP implementation may reproduce
a file while missing the economics. Therefore this package separates local identities, standard
template candidates, and unresolved proof debts.

## Source Witnesses

See `source_witness_packet.md` for the full table. The key witnesses are:

- rendered page 55 crop for C.58-C.67;
- YAML actual-side lines 20-45;
- YAML flexible-side lines 80-107;
- diagnostic branch `bgs-branch-iter07-b`;
- Round 3/4 real-side derivation attempts and proposition seed.

## Notation And Timing

See `notation_timing_dictionary.md`. The core distinction is physical capital versus effective
capital:

```text
keff_t = k_{t-1} + cap_t.
```

Paper notation writes this as:

```text
bar k_t = u_t + k_{t-1}.
```

The package treats `cap_t` and `u_t` as a notation node, not as an unexamined equality.

## Assumptions For The Narrow Package

1. Variables are log deviations or normalized deviations consistent with the rendered/YAML
   witnesses.
2. `cap_t` in YAML is the utilization deviation `u_t` in the paper.
3. `betabar = beta*gamma^(-sig_c)` is the effective discount factor used in dynamic real-side
   equations.
4. `k_1 = 1-(1-delta)/gamma` is the steady investment share in normalized capital accumulation.
5. `rkky = MPK*K_Y` maps utilization-cost output shares into the YAML resource term.
6. Standard DSGE templates may support candidate derivations but do not by themselves prove BGS
   coefficient correctness.

## Proposition 1: Effective Capital Separates Utilization From Physical Capital

### Statement

If effective capital services are the product of utilization and lagged physical capital, then the
log-linear relation is the C.63/YAML effective-capital equation.

### Proof

Let:

```text
Keff_t = U_t K_{t-1}.
```

Taking log deviations around steady state gives:

```text
keff_t = u_t + k_{t-1}.
```

The rendered paper witness writes this as `bar k_t = u_t + k_{t-1}`. YAML writes
`keff = k(-1) + cap`. Under the notation node `cap=u`, the equations coincide.

### Status

`proved_loglinear_identity`. This does not prove the full capital block.

## Proposition 2: Cobb-Douglas Production Gives The C.65/YAML Production Form

### Statement

A Cobb-Douglas production function with effective capital gives the log-linear production equation
used in C.65/YAML.

### Proof

Let:

```text
Y_t = A_t (Keff_t)^alpha L_t^(1-alpha).
```

Taking log deviations gives:

```text
y_t = z_t + alpha*keff_t + (1-alpha)*l_t.
```

The rendered paper writes:

```text
y_t = Phi_p(alpha*bar k_t + (1-alpha)l_t + z_t).
```

YAML writes:

```text
y = Phi_p*(alpha*keff + (1-alpha)*l + z).
```

The `Phi_p` factor is a steady-state/fixed-cost or markup normalization node. The log-linear
production structure is locally standard and source-aligned.

### Status

`proved_under_standard_primitive` for the core Cobb-Douglas structure; `Phi_p` normalization remains
review debt.

## Proposition 3: Capital Accumulation Uses The Normalized Investment Share

### Statement

The coefficient:

```text
1-(1-delta)/gamma
```

is the normalized steady investment share entering the capital accumulation law.

### Proof

In a balanced-growth economy with gross trend growth `gamma`, normalized capital satisfies:

```text
K_t/gamma = (1-delta)K_{t-1}/gamma + I_t/gamma.
```

At steady growth, replacement plus trend growth imply the investment share:

```text
k_1 = 1 - (1-delta)/gamma.
```

MathDevMCP certified:

```text
1-(1-delta)/gamma = (gamma-1+delta)/gamma.
```

This supports the YAML capital law coefficient `k_1`.

### Status

`proved_local_identity`; investment-shock coefficient remains partial.

## Proposition 4: C.58 Has The Standard Investment-Adjustment Lag/Lead/Q Structure

### Statement

C.58/YAML investment has the standard investment-adjustment form with lagged investment, expected
future investment, and Tobin's q.

### Proof Sketch

The rendered C.58 has:

```text
i_t = 1/(1+betabar) i_{t-1}
      + betabar/(1+betabar) E_t i_{t+1}
      + [1/((1+betabar) gamma^2 S'')] q_t.
```

YAML writes the same grouping with `betabar*gamma` as the effective forward coefficient:

```text
i = (1/(1+betabar*gamma)) *
    (i(-1) + betabar*gamma*i(+1) + (1/(gamma^2*phiss))*q) + eps_i.
```

MathDevMCP certified the algebraic expansion of this grouping:

```text
(1/(1+B))*(i_lag + B*i_lead + (1/(gamma**2*S))*q)
= (1/(1+B))*i_lag + (B/(1+B))*i_lead
  + (1/((1+B)*gamma**2*S))*q.
```

This proves the local grouping identity. It does not complete the primitive FOC from the adjustment
cost function.

### Status

`standard_template_candidate`.

## Proposition 5: The Resource Constraint Maps Under Steady-Share Aliases

### Statement

The rendered C.66 and YAML resource equation are locally compatible when steady shares and
utilization-cost notation are mapped explicitly.

### Proof Sketch

The rendered paper form is:

```text
y_t = (G/Y)g_t + (C/Y)c_t + (I/Y)i_t + (R^k K/Y)u_t.
```

YAML writes:

```text
y = C_Y*c + I_Y*i + g + rkky*cap.
```

Under:

```text
C_Y = C/Y,
I_Y = I/Y,
g already scaled by G/Y,
cap = u,
rkky = MPK*K_Y,
```

the two forms are locally compatible. MathDevMCP did not certify the equality because it did not
apply textual substitution assumptions automatically; the residual it returned is a tool-gap
artifact rather than a mathematical rejection.

### Status

`candidate_derivation`, pending a more explicit steady-share and government-spending scale proof.

## Proposition 6: C.67/C.68 Are Standard Calvo Objects But Not Yet Admitted

### Statement

C.67 and C.68 have the recognizable structure of indexed Calvo price and wage equations, but this
package does not admit them as fully derived BGS equations.

### Argument

C.67 contains:

- expected future inflation;
- lagged inflation/indexation;
- a marginal-cost or markup driver.

YAML line 41 has the same object:

```text
Pi = (1/(1+betabar*gamma*i_p)) *
     (betabar*gamma*Pi(+1) + i_p*Pi(-1) + kappa*mc) + eps_p.
```

C.68/YAML wage Phillips curve contains:

- lagged and future real wage;
- inflation indexation terms;
- a wage-markup gap `wh-w`;
- wage markup shock.

These are standard Calvo-style objects, but the exact BGS coefficient map requires a dedicated
Calvo price/wage proof or citation packet.

### Status

`citation_or_template_debt`, not admitted proof.

## Hypothesis Tree Summary

| World | Decision |
| --- | --- |
| `REAL-W1-STANDARD-SW-CEE` | dominant template world with Calvo review debt |
| `REAL-W2-YAML-LITERAL` | diagnostic implementation witness |
| `REAL-W3-PAPER-RENDERED` | source witness world |
| `REAL-W4-REDUCED-REAL-SIDE` | locally admissible subclaims for C.59-C.66 |
| `REAL-W5-FLEXIBLE-BLOCK-DIAGNOSTIC` | diagnostic-only flexible/output-gap branch |

## Implementation Implications

The real-side branch can support diagnostic `.mod` construction when labelled as a source-parity or
template candidate. It cannot yet support:

- implementation-ready Dynare claims;
- steady-state/determinacy promotion;
- state-space/likelihood readiness;
- TFP port readiness.

The next diagnostic branch should carry explicit flags for:

- `cap=u` notation assumption;
- `keff != k` distinction;
- C.58 coefficient proof debt;
- C.67/C.68 Calvo proof debt;
- flexible-side diagnostic-only status.

## Forbidden Claims

This package forbids:

- "The BGS real side is corrected."
- "The 75/75 branch proves closure."
- "C.67/C.68 are fully derived."
- "The real-side block is Dynare/TFP/likelihood ready."
- "YAML source parity is paper truth."

## Chapter-Package Decision Before Critic Review

The narrow real-side package is a candidate for local admission of selected subclaims. The full
real-side chapter remains:

```text
blocked_from_final_claim_but_candidate_worlds_remain
```

Because this is iteration 3 of 10, acceptance of this package should continue Phase 10a rather than
move to Phase 10.
