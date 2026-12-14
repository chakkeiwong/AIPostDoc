# Trial-2 Chapter Package Candidate: Banking Incentive Constraint And Net-Worth Laws

Date: 2026-05-17
Dossier target: narrowed banking subblock inside C.69-C.77, focused on C.71 and C.76
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 2 of 10
Status before critic review: `chapter_package_candidate_pending_claude`

## Reader-Facing Thesis

This package does not claim to solve the full BGS banking block. It asks a narrower question:

> Can the central banking mechanism equations around C.71 and C.76 be represented as a
> mathematically auditable family of candidate worlds, with local propositions separated from
> unresolved global claims?

For this narrow question the answer is yes:

1. C.71 is locally derivable as the first-order expansion of the binding incentive-constraint FOC,
   under explicit normalization and zero-steady-state liquidity assumptions.
2. C.76 is locally derivable from the old-banker net-worth law after substituting the bank balance
   sheet to eliminate deposit-stock deviations.
3. The earlier C.76 `gamma*theta` conflict is not a surviving mathematical conflict for the leading
   factor: the rendered page crop shows `theta/gamma`, matching YAML.
4. C.77 remains a genuine branch because paper C.77 uses bank-held lagged assets while YAML line 68
   uses aggregate asset variables.
5. C.75 remains a sign branch: the primitive SDF identity favors the YAML negative-sign world, while
   the rendered paper crop must remain review debt until sign conventions or source TeX resolve it.

The parent banking chapter remains blocked from final promotion. The point of this package is not a
single corrected model. It is a ranked candidate-world portfolio for further investigation.

## Economic Background

The banking block is the core financial mechanism in the BGS QE model. Banks finance capital claims
and government bonds with net worth, deposits, and central-bank liquidity. Because bankers can
divert assets, households supply deposits only if the bank's continuation value is high enough.
This incentive constraint limits balance-sheet expansion and creates spreads. QE or central-bank
liquidity can then affect the economy by relaxing the constraint, changing asset demands, and moving
spreads.

For implementation, this block is delicate. A sign error in the banker stochastic discount factor,
a wrong growth normalization in the old-banker law, or replacing bank-held assets by aggregates in
new-banker entry changes the mechanism. The forensic workflow therefore treats the paper, YAML,
diagnostic `.mod` files, and rendered page crops as witnesses rather than authorities.

## Source Witnesses

See `source_witness_packet.md` for the full witness table. The key witnesses are:

- rendered page 56 crop for C.69-C.71;
- rendered page 57 crop for C.72-C.81;
- YAML lines 52, 54, 56, 58, 60, 62, 64, 66, 68, 76, and 77;
- diagnostic branches `bgs-branch-iter02-b`, `bgs-branch-iter03-c`, and `bgs-branch-iter07-b`;
- prior Round 7 and Round 8 derivation/audit packets.

## Notation And Timing

See `notation_timing_dictionary.md` for the full dictionary. The most important conventions are:

1. `Q_t K_{b,t}` and `Q_t^b B_{b,t}` are bank-held asset values.
2. C.71 is static in the current bank problem.
3. C.76 uses current realized returns on lagged asset positions.
4. `theta/gamma` is the old-banker survival factor divided by trend growth in normalized units.
5. CBL has zero steady state in C.71, so the paper treats it as an absolute deviation rather than a
   log deviation.

## Assumptions For The Narrow Package

The local propositions below use these assumptions:

1. The incentive constraint binds locally, as the paper states.
2. Asset quantities and prices in C.71 are log deviations around nonzero steady states.
3. CBL in C.71 is an absolute deviation because its steady state is zero.
4. YAML coefficients such as `KB_Y`, `BB_Y`, `N_Y`, and `D_Y` are output-normalized steady-state
   quantities.
5. Deposit-stock deviations in C.76 can be eliminated with the bank balance sheet.
6. C.76 is expressed in current normalized units, producing the `theta/gamma` factor.
7. The local proofs do not settle C.75 final sign status, C.77 final implementation diagnosis, or
   full model readiness.

## Proposition 1: C.71 Is A Linearized Binding Incentive-Constraint FOC

### Statement

Under the assumptions above, the C.71/YAML line-56 coefficient structure follows from the binding
bank incentive-constraint FOC.

### Proof

The binding FOC for the multiplier of the incentive constraint can be written as:

```text
nu_n,t N_t + (lambda_cbl + nu_L,t)L_t^q
= (lambda_k,t - nu_k,t)Q_t K_b,t
  + (lambda_b - nu_b,t)Q_t^b B_b,t.
```

Define the capital-side object:

```text
A_t = (lambda_k,t - nu_k,t)Q_t K_b,t.
```

A first-order expansion around steady state gives:

```text
d A_t
= K_b(LAMB_K*lamb_k,t - NU_K*nu_k,t)
  + (LAMB_K - NU_K)K_b(q_t + kb_t).
```

Define the bond-side object:

```text
B_t = (lambda_b - nu_b,t)Q_t^b B_b,t.
```

Moving this term to the right side of a capital-side expression gives:

```text
-d B_t
= Q_b B_b[NU_B*nu_b,t + (NU_B - lambda_b)(qb_t + bb_t)].
```

The net-worth term linearizes as:

```text
d(nu_n,t N_t) = NU_N N(nu_n,t + n_t).
```

Because the steady state of central-bank liquidity is zero, CBL enters as an absolute deviation:

```text
d[(lambda_cbl + nu_L,t)L_t^q] = (lambda_cbl + NU_CBL)L_t^q.
```

Combining these pieces and normalizing by output yields:

```text
(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*NU_K*nu_k + KB_Y*LAMB_K*lamb_k
= QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + NU_B*nu_b)
  + NU_N*N_Y*(nu_n+n)
  + (lamb_cbl+NU_CBL)*cbl.
```

This is the YAML line-56 structure and the rendered C.71 structure.

### MathDevMCP Evidence

MathDevMCP certified the local algebraic grouping:

```text
(LAMBK-NUK)*K*(q+kb) - K*NUK*nu_k + K*LAMBK*lamb_k
= K*(LAMBK*lamb_k - NUK*nu_k) + (LAMBK-NUK)*K*(q+kb).
```

### Status

`proved_under_assumptions` for the local C.71 coefficient structure. This does not prove global CBL
scaling, state-space ordering, or full model readiness.

## Proposition 2: C.76 Follows From Old-Banker Net Worth After Balance-Sheet Substitution

### Statement

Under the assumptions above, C.76/YAML line 66 follows from the old-banker law once deposit-stock
deviations are eliminated using the bank balance sheet.

### Proof

Start with the old-banker net-worth law:

```text
N_e,t = theta[
  R^k_t Q_{t-1}K_{b,t-1}
  + R^b_t Q^b_{t-1}B_{b,t-1}
  - R^d_{t-1}D_{t-1}
  - R^L_{t-1}L^q_{t-1}
].
```

The capital asset term contributes:

```text
RK*KB_Y*rk_t + RK*KB_Y(q_{t-1}+kb_{t-1}).
```

The government-bond asset term contributes:

```text
RB*QB*BB_Y*rb_t + RB*QB*BB_Y(qb_{t-1}+bb_{t-1}).
```

The deposit repayment term is:

```text
-R*D_Y*rd_{t-1} - R*D_Y*d_{t-1}.
```

The balance sheet implies:

```text
D_Y*d_{t-1}
= KB_Y(q_{t-1}+kb_{t-1})
  + QB*BB_Y(qb_{t-1}+bb_{t-1})
  - N_Y*n_{t-1}
  - L^q_{t-1}/Y.
```

Substituting this expression into the deposit repayment term changes the lagged asset valuation
coefficients from gross return coefficients to excess-over-deposit coefficients:

```text
RK*KB_Y - R*KB_Y = (RK-R)KB_Y,
RB*QB*BB_Y - R*QB*BB_Y = (RB-R)QB*BB_Y.
```

It also creates:

```text
+R*N_Y*n_{t-1} + R*L^q_{t-1}/Y.
```

Combining that liquidity term with the liquidity repayment term:

```text
-RCBL*L^q_{t-1}/Y
```

gives:

```text
(R-RCBL)L^q_{t-1}/Y.
```

Multiplying by `theta/gamma` and adding new-bank net worth `N_N*nn_t` yields:

```text
N_Y*n_t
= theta/gamma * [
  RK*KB_Y*rk_t
  +(RK-R)*KB_Y(q_{t-1}+kb_{t-1})
  +RB*QB*BB_Y*rb_t
  +(RB-R)*QB*BB_Y(qb_{t-1}+bb_{t-1})
  +(R-RCBL)cbl_{t-1}/Y
  -R*D_Y*rd_{t-1}
  +R*N_Y*n_{t-1}
]
+N_N*nn_t.
```

This is the YAML line-66 structure.

### MathDevMCP Evidence

MathDevMCP certified the balance-sheet substitution identity:

```text
RK*K*rk + RK*K*x + RB*B*rb + RB*B*y - R*D*rd
- R*(K*x + B*y - N*n - L) - RCBL*L
= RK*K*rk + (RK-R)*K*x + RB*B*rb + (RB-R)*B*y
  - R*D*rd + R*N*n + (R-RCBL)*L.
```

### Status

`proved_under_assumptions` for the local C.76 coefficient route. This does not prove the full
banking block or implementation readiness.

## Proposition 3: The C.76 Leading-Factor Conflict Is Closed For The Tested Sub-Block

### Statement

The earlier `gamma*theta` versus `theta/gamma` conflict is not a surviving mathematical conflict
for the leading C.76 factor.

### Proof

The rendered page 57 crop shows the old-banker law prefactor as `theta/gamma`. YAML line 66 also
uses `theta/gamma`. The `gamma*theta` reading came from lossy text extraction. If the two readings
were compared algebraically for a common bracket `A`, the residual would be:

```text
A*theta*(gamma^2 - 1)/gamma.
```

This is not generically zero. Because the rendered witness supports `theta/gamma`, the generic
conflict is reclassified as a text-extraction artifact for the leading factor.

### Status

`proved_by_visual_witness_for_subblock`. This does not certify every C.76 term.

## Proposition 4: Paper Bank-Held C.77 And YAML Aggregate C.77 Are Not Generically Equivalent

### Statement

Paper C.77 uses bank-held asset variables, while YAML line 68 uses aggregate variables. These are
not generically equivalent under market clearing.

### Proof

The paper-bank-held entry law is:

```text
N_N*nn_t = omega/gamma[
  KB_Y(q_{t-1}+kb_{t-1})
  + QB*BB_Y(qb_{t-1}+bb_{t-1})
].
```

The YAML-literal entry law is:

```text
N_N*nn_t = omega/gamma[
  KB_Y(q_{t-1}+k_{t-1})
  + QB*BB_Y(qb_{t-1}+b_{t-1})
].
```

Market clearing gives:

```text
k = KH/K*kh + KB/K*kb + eps_qe_k,
b = BH/B*bh + BB/B*bb + eps_qe_b.
```

Substituting market clearing into the YAML expression and subtracting the paper-bank-held
expression yields:

```text
omega/gamma * [
  KB_Y*(KH/K*(kh-kb) + eps_qe_k)
  + QB*BB_Y*(BH/B*(bh-bb) + eps_qe_b)
].
```

This residual is not generically zero. It vanishes only under explicit restrictions tying
household holdings to bank holdings and/or eliminating QE residuals. Those are additional branch
assumptions, not generic model identities.

### Status

`proved_local_non_equivalence`. The final diagnosis remains open: YAML C.77 may be a shortcut,
alias convention, source-generation artifact, or code/model bug.

## Proposition 5: C.75 Negative Sign Is Primitive-Dominant But Not Finally Adjudicated

### Statement

Under the usual local log-deviation interpretation of the SDF identity:

```text
Lambda_t/Lambda_{t-1} * R^d_t = 1,
```

the deposit-return contribution is negative.

### Proof

Let:

```text
X_t = Lambda_t/Lambda_{t-1}.
```

Then:

```text
X_t R^d_t = 1.
```

Taking first-order log deviations gives:

```text
hat X_t + r^d_t = 0,
```

so:

```text
hat X_t = -r^d_t.
```

Therefore the banker SDF contribution from the household SDF component is negative under this
convention. YAML line 64 has the negative sign. The rendered C.75 crop appears to show the positive
sign. The package therefore ranks the YAML/primitive negative-sign world higher, but does not make
a final paper-error claim.

### Status

`candidate_derivation` and `dominant_world`, not final typo/correction.

## Hypothesis Tree Summary

| World | Decision |
| --- | --- |
| `BANK-W1-DOMINANT-LOCAL` | strongest local candidate: C.71/C.76 derived, C.75 negative sign, C.77 paper bank-held |
| `BANK-W2-YAML-LITERAL` | survives as implementation witness; not primitive truth |
| `BANK-W3-PAPER-SIGN` | survives as C.75 sign review debt |
| `BANK-W4-AGGREGATE-ALIAS` | special-case only |
| `BANK-W5-MARKET-CLEARING-SUBSTITUTED` | useful residual world; not literal equivalence |
| `BANK-W6-CBL-SCALE-FORK` | review debt for data/scale conventions |

## Implementation Implications

The strongest next diagnostic `.mod` branch should not be named "corrected BGS." It should be a
branch-labelled candidate:

```text
bank_w1_dominant_local_c71_c76_c75neg_c77bankheld.mod
```

or a similar explicit branch name. It should declare:

- C.71 and C.76 are local derivation-supported;
- C.75 sign is primitive-dominant but unresolved against rendered paper;
- C.77 uses paper-bank-held assets;
- CBL scale is a branch assumption;
- the file is diagnostic-only until steady-state, determinacy, OBC, data, and likelihood gates pass.

The YAML-literal branch should remain in the portfolio because it is useful for comparing public
implementation witnesses:

```text
bank_w2_yaml_literal_c77aggregate.mod
```

## Forbidden Claims

This package forbids the following claims:

- "The BGS banking block is corrected."
- "The paper C.75 sign is definitively wrong."
- "YAML C.77 is definitively a bug."
- "The diagnostic `.mod` files are implementation-ready."
- "C.71/C.76 local derivations prove likelihood or TFP readiness."

## Chapter-Package Decision Before Critic Review

The narrow C.71/C.76 package is a candidate for local admission. The full banking chapter remains:

```text
blocked_from_final_claim_but_candidate_worlds_remain
```

The next Phase 10a action after this package should continue the iteration budget by selecting the
next highest-value safe block, not by jumping to Phase 10 final assembly.
