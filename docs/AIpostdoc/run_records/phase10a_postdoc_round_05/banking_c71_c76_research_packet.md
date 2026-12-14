# Banking C.71/C.76 Research Packet

Date: 2026-05-16T23:07:38+05:00
Status: stronger witness and proof-obligation packet; no corrected banking block claim.

## Primitive Witnesses

### Paper page 50: incentive constraint and FOCs

```text
Formally, the latter condition is given by the following incentive compatibility constraint of the bank Vt ≥ λk,t Qt Kb,t + λb Qbt Bb,t − λcbl Ltq , (C.27) where λ j for j ∈ {k, b} denotes the respective fraction of capital claims or government bonds that the bank can diverted. Following Dedola et al. (2013) and Gelain and Ilbas (2017), we allow λk,t to be time-varying, formally following an AR(1) process in logs with mean λk . Ultimately, this shock triggers variations in the divertibility of capital assets and can be interpreted as variations in the trust depositors have in the quality of banks’ capital assets. To solve the bank problem, let an initial guess of the value function be of the form Vt = νk,t Qt Kb,t + νb,t Qbt Bb,t + νn,t Nt + νL,t Ltq , (C.28) where νk,t , νb,t , νd,t , and νL,t are time-varying coefficients. Maximizing (C.28) with respect to Kb,t andBb,t subject to (C.27) yields the following first order conditions for capital claims, governments bonds, and µt , the Lagrangian multiplier on the incentive compatibility constraint µt , 1 + µt µt , νb,t = λb 1 + µt νn,t Nt + (λcbl + νL,t )Ltq = (λk,t − νk,t )Qt Kb,t + (λb − νb,t )Qbt Bb,t . νk,t = λk,t 50 (C.29) (C.30) (C.31)
```

### Paper page 56: linearized C.71 witness

```text
The first order condition for the Lagrangian multiplier of the incentive constraint can be linearized as (λ̂k,t − ν̂kt )Kb + (λk − νk )Kb (qt + kb,t ) =Qb Bb (νb ν̂b,t + (νb − λb )(qbt + bb,t )) + (νL + λL )Ltq + νn N(ν̂n,t + nt ) (C.71)
```

### Paper page 57: C.76/C.77 witness

```text
The remaining equations are the linearized law of motion of bankers, and the linearized equation, defining the starting capital that new bankers have, when they enter the sector Nnt = γθ [(Rk − R)Kb (qt−1 + kb,t−1 ) + Rk Kb rtk + (Rb − R)Qb Bb (qbt−1 + bb,t−1 ) + Qb Bb Rb rtb q d + Rd Nn ] + Nn , +(R − RL )Lt−1 − Rd Drt−1 t−1 n,t (C.76) ω (Kb (qt−1 + kb,t−1 ) + Qb Bb (qbt−1 + bb,t−1 ))) γ (C.77)
```

### YAML witnesses

```text
line 56: ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) + (lamb_cbl+NU_CBL)*cbl
line 66: ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
line 68: ~ nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
```

## Proposition B5.1: C.71 Is A Linearized Binding-Constraint FOC, Not Accounting

Start from the level binding condition reported on page 50:

```text
nu_n,t N_t + (lambda_cbl + nu_L,t) L_t^q
  = (lambda_k,t - nu_k,t) Q_t K_b,t
    + (lambda_b - nu_b,t) Q_b,t B_b,t.
```

A first-order expansion around steady state has four classes of terms:

1. capital-side wedge: changes in `lambda_k,t - nu_k,t` and in `Q_t K_b,t`;
2. bond-side wedge: changes in `lambda_b - nu_b,t` and in `Q_b,t B_b,t`;
3. net-worth-side term: changes in `nu_n,t N_t`;
4. liquidity-relaxation term: changes in `(lambda_cbl + nu_L,t) L_t^q`.

Paper C.71 and YAML line 56 both contain exactly these four classes. This promotes C.71 from
"opaque label" to "primitive-compatible proof target." It does not prove coefficient equality.

## Proposition B5.2: The Sign Of The CBL Term Is Semantically Consistent With Relaxation

In the level constraint, liquidity appears on the left side as an additive relaxation term. Moving
all non-capital terms to the right of a capital-demand equation yields a positive CBL contribution
to the right side, as in YAML line 56:

```text
+ (lamb_cbl + NU_CBL) * cbl
```

This sign is locally compatible with the paper narrative that central-bank liquidity relaxes the
bank incentive constraint. The remaining ambiguity is scale and state convention, not sign alone.

## Proposition B5.3: C.76 Has The Correct Term Classes But Not Yet A Full Timing Proof

The level old-banker net-worth law on page 49 implies:

```text
N_e,t = theta * [
  R_k,t Q_{t-1} K_{b,t-1}
  + R_b,t Q^b_{t-1} B_{b,t-1}
  - R^d_{t-1} D_{t-1}
  - R^L_{t-1} L^q_{t-1}
].
```

Linearizing and normalizing by output should generate return terms, valuation terms, liability
terms, survival, and growth scaling. YAML line 66 contains those term classes. This is material
progress over Round 4. It still needs a term-by-term algebraic derivation before the paper/YAML
mapping can be admitted as a corrected equation.

## Proof Obligations

| ID | Status | Next test |
| --- | --- | --- |
| `BGS-BANK-C71-FOC` | proof obligation with local sign/object mapping | derive coefficient-level C.31-to-C.71 expansion |
| `BGS-BANK-C76-OLD-NET-WORTH` | term-class candidate | derive scale/timing from C.24-C.26 |
| `BGS-BANK-C77-NEW-BANKERS` | surviving branch | test bank-held versus aggregate substitution worlds |

## Dossier Decision

The banking dossier gains local admitted subclaims: C.71 and C.76 are now primitive-compatible
targets with explicit witnesses and proof obligations. The parent dossier remains blocked because
coefficient-level derivations and timing/scale proofs are not complete.
