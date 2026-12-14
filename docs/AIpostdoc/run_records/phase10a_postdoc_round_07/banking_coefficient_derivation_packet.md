# Banking Coefficient Derivation Packet

Date: 2026-05-16
Status: local derivation packet; parent BGS banking dossier remains blocked for full-model admission.

## Evidence Used

- Rendered witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page49_balance_networth_entry.png`.
- Rendered witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page50_incentive_focs.png`.
- Rendered witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page56_c69_c71.png`.
- Rendered witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page57_c72_c81.png`.
- YAML witness: `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, lines 56, 66, and 68.

## Proposition B7.1: C.71 Follows From The Binding Incentive-Constraint FOC Under The Stated Linearization Convention

### Statement

Assume:

1. the binding bank incentive-constraint FOC is

```text
nu_n,t N_t + (lambda_cbl + nu_L,t) L_t^q
  = (lambda_k,t - nu_k,t) Q_t K_b,t
    + (lambda_b - nu_b,t) Q_t^b B_b,t;
```

2. capital and bond asset quantities/prices are log deviations around nonzero steady states;
3. `L_t^q` is an absolute deviation because its steady state is zero, as the paper states below C.71;
4. hatted continuation-value terms are percentage deviations, so
   `d nu_j,t = NU_J * nuhat_j,t`;
5. the equation is rearranged to solve for the capital-side wedge.

Then the first-order expansion is

```text
K_b [LAMB_K * lamb_k,t - NU_K * nu_k,t]
  + (LAMB_K - NU_K) K_b (q_t + k_b,t)
= Q_b B_b [NU_B * nu_b,t + (NU_B - lamb_b)(q_b,t + b_b,t)]
  + NU_N N (nu_n,t + n_t)
  + (lambda_cbl + NU_CBL) L_t^q.
```

After normalizing by output and using the YAML names, this is the same coefficient structure as
YAML line 56:

```text
(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k
= QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B)
 + NU_N*N_Y*(nu_n+n)
 + (lamb_cbl+NU_CBL)*cbl.
```

### Proof

Let

```text
A_t = (lambda_k,t - nu_k,t) Q_t K_b,t.
```

At first order,

```text
d A_t
= K_b d(lambda_k,t - nu_k,t)
  + (lambda_k - nu_k) K_b d log(Q_t K_b,t)
= K_b(LAMB_K lamb_k,t - NU_K nu_k,t)
  + (LAMB_K - NU_K)K_b(q_t + k_b,t).
```

For bonds,

```text
B_t = (lambda_b - nu_b,t)Q_t^b B_b,t.
```

Moving the bond term to the opposite side of the capital-side equation changes
`lambda_b - nu_b` into `nu_b - lambda_b`. Therefore

```text
-d B_t
= Q_b B_b[NU_B nu_b,t + (NU_B - lamb_b)(q_b,t + b_b,t)].
```

For net worth,

```text
d(nu_n,t N_t) = NU_N N(nu_n,t + n_t).
```

For central-bank liquidity, the paper states the steady state is zero, so the level deviation enters
directly:

```text
d[(lambda_cbl + nu_L,t)L_t^q] = (lambda_cbl + NU_CBL)L_t^q.
```

Combining the four terms yields the displayed expression and matches YAML line 56 after replacing
levels by the corresponding output-normalized objects.

### Interpretation

This is stronger than the earlier "primitive-compatible" classification. The C.71/YAML line 56
mapping is locally derived under explicit linearization and normalization assumptions. It is still
not a complete corrected banking block because the surrounding model, state ordering, and CBL
scaling convention are not globally admitted.

## Proposition B7.2: C.76 Follows From Old-Banker Net Worth Plus The Balance Sheet Up To Growth Normalization

### Statement

Assume the old-banker law is

```text
N_e,t = theta [
  R_k,t Q_{t-1} K_{b,t-1}
  + R_b,t Q^b_{t-1} B_{b,t-1}
  - R^d_{t-1} D_{t-1}
  - R^L_{t-1} L^q_{t-1}
],
```

and the bank balance sheet is

```text
Q_t K_b,t + Q_t^b B_b,t = N_t + D_t + L_t^q.
```

Then, after using the balance sheet to eliminate deposit deviations, the old-banker law has the
YAML line-66 term classes and coefficients:

```text
theta/gamma * [
  RK*KB_Y*rk
  +(RK-R)*KB_Y*(q(-1)+kb(-1))
  +RB*QB*BB_Y*rb
  +(RB-R)*QB*BB_Y*(qb(-1)+bb(-1))
  +(R-RCBL)/Y*cbl(-1)
  -R*D_Y*rd(-1)
  +R*N_Y*n(-1)
]
+ N_N*nn.
```

### Proof

The asset-return terms linearize as

```text
d[R_k,t Q_{t-1}K_{b,t-1}]
= RK*KB_Y*rk_t + RK*KB_Y(q_{t-1}+kb_{t-1}),
```

and

```text
d[R_b,t Q^b_{t-1}B_{b,t-1}]
= RB*QB*BB_Y*rb_t + RB*QB*BB_Y(qb_{t-1}+bb_{t-1}).
```

The deposit repayment term is

```text
-d[R^d_{t-1}D_{t-1}]
= -R*D_Y*rd_{t-1} - R*D_Y*d_{t-1}.
```

From the balance sheet,

```text
D_t = Q_t K_b,t + Q_t^b B_b,t - N_t - L_t^q.
```

Therefore

```text
D_Y*d_{t-1}
= KB_Y(q_{t-1}+kb_{t-1})
 + QB*BB_Y(qb_{t-1}+bb_{t-1})
 - N_Y*n_{t-1}
 - L_{t-1}^q/Y.
```

Substituting this into the deposit repayment term converts the gross asset valuation coefficients:

```text
RK*KB_Y - R*KB_Y = (RK-R)KB_Y,
RB*QB*BB_Y - R*QB*BB_Y = (RB-R)QB*BB_Y,
```

and generates the net-worth and liquidity terms:

```text
+ R*N_Y*n_{t-1},
+ R*L_{t-1}^q/Y.
```

Combining this with the liquidity repayment term

```text
-RCBL*L_{t-1}^q/Y
```

gives

```text
(R-RCBL)L_{t-1}^q/Y.
```

Multiplying by survival and growth normalization, `theta/gamma`, and adding new-bank net worth,
`N_N*nn`, yields YAML line 66.

### Interpretation

This promotes C.76 from "term-class compatible" to "locally coefficient-derived under balance-sheet
substitution and output/growth normalization." What remains blocked is not the algebraic route in
isolation, but global admission:

- verifying all timing conventions against the full state-space implementation;
- deciding whether paper C.76's rendered expression has any typo or only text-extraction noise;
- reconciling this with the candidate `.mod` branches and estimation observables.

## Proposition B7.3: C.77 Remains A True Branch, Not A Solved Typo

The paper's primitive new-banker law uses bank-held lagged assets:

```text
N_n,t = omega [Q_{t-1}K_{b,t-1} + Q^b_{t-1}B_{b,t-1}].
```

The YAML witness uses aggregate asset variables:

```text
nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1))).
```

The balance-sheet and market-clearing equations do not make `k` identical to `kb` or `b` identical
to `bb` without additional assumptions about household and central-bank holdings. Therefore C.77
remains a surviving branch:

- `C77-BANK-HELD`: use `kb` and `bb`, directly matching the rendered paper witness;
- `C77-AGGREGATE-SHORTCUT`: use `k` and `b`, matching YAML line 68 but requiring an alias/shortcut
  explanation;
- `C77-MARKET-CLEARING-SUBSTITUTED`: derive aggregate form by substituting market clearing under
  explicit exclusions or steady-state share restrictions.

No branch is globally admitted yet.
