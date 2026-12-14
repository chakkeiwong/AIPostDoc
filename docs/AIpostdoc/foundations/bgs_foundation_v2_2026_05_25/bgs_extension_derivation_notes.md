# BGS Extension Derivation Notes

Date: 2026-05-25

Authority status: derivation evidence. This file updates specific derivation-obligation rows only
after review. It does not certify BGS correctness, executable readiness, likelihood readiness, or
thesis completion.

## DER-020 / FEQ-BGS-002 / SEQ-020: Policy And OBC Mapping

Status:

```text
complete_for_source_to_foundation_mapping
```

Source witnesses:

- BGS PDF Appendix C.4, page 52, Eqs. (C.39)-(C.40).
- BGS YAML lines 139 and 144.
- Foundation anchors FEQ-NK-004 through FEQ-NK-007.

Source relation:

BGS defines an unconstrained or notional nominal rate \(R^s_t\) by a smoothed Taylor-type rule:

```text
R^s_t / R^n = (R_{t-1}/R^n)^rho *
  [(Pi_t/Pi)^phi_pi (Y_t/Y_t^*)^phi_y
   Delta(Y_t/Y_t^*)^phi_dy
   (E_t[R^k_{t+1}]/R^d_t)/(R^k/R^d)^(-phi_s)]^(1-rho)
  v_{r,t}
```

The actual nominal policy rate is:

```text
R^n_t = max(Rbar, R^s_t)
```

The YAML linearized policy witness is:

```text
rn = rho*rn(-1)
     + (1-rho)*(phi_pi*Pi + phi_y*y_gap
     + phi_dy*(y_gap-y_gap(-1)) + phi_sprd*(rd-rk(+1)))
     + eps_r
```

and the pydsge-style constraint witness is:

```text
constrained: [r]
constraint: r = rn
```

Mapping to foundation:

- FEQ-NK-004 defines a notional policy rule \(Z_t\).
- FEQ-NK-005 says actual and notional rates coincide in the slack regime.
- FEQ-NK-006 imposes the lower-bound operator.
- FEQ-NK-007 represents the OBC as two regimes, slack and binding.

BGS adds:

- lagged interest-rate smoothing;
- output-gap level and growth feedback;
- spread feedback through \(E_t[R^k_{t+1}]/R^d_t\) or YAML `rd-rk(+1)`;
- a source-side max operator with \(Rbar\);
- a YAML constrained-rate representation.

Closed claim:

```text
BGS policy/OBC is a source-grounded extension of the PF-001 notional-rate/lower-bound spine.
```

Not closed:

```text
No pydsge runtime semantics are certified.
No exact nonlinear-to-linear coefficient scaling beyond the inspected source/YAML mapping is certified.
No likelihood or posterior claim follows.
```

## DER-022 / FEQ-BGS-004 / SEQ-022: Exogenous QE AR(2) Mapping

Status:

```text
complete_for_source_to_code_mapping
```

Source witnesses:

- BGS PDF Appendix C.4, page 53, Eqs. (C.42)-(C.43).
- BGS PDF Appendix C.5, page 58, Eqs. (C.94)-(C.95).
- YAML lines 131-132 for GDP-share observable scaling.

Source equations:

```text
Ktilde_cb,t = rho_k,1 Ktilde_cb,t-1 + rho_k,2 Ktilde_cb,t-2 + eps_QEK,t
Btilde_cb,t = rho_b,1 Btilde_cb,t-1 + rho_b,2 Btilde_cb,t-2 + eps_QEB,t
```

YAML scaling witnesses:

```text
eps_qe_b_GDP = QB*B_Y/4*eps_qe_b
eps_qe_k_GDP = K_Y/4*eps_qe_k
```

Mapping:

The BGS exogenous QE processes are AR(2) quantity laws for central-bank capital-claim and
government-bond holdings expressed as GDP shares. They are not lower-bound equations and not
substitutes for the conventional policy-rate rule. Their foundation anchor is FEQ-NK-007, because
the economic role of QE in the thesis is an unconventional policy quantity around a constrained
nominal-rate state.

Closed claim:

```text
BGS exogenous QE purchase processes are source-grounded AR(2) extension laws with YAML
GDP-share scaling witnesses.
```

Not closed:

```text
No runtime validation, posterior validation, or impulse-response claim is certified.
```

## DER-023 / FEQ-BGS-005 / SEQ-023: Endogenous QE Mapping

Status:

```text
complete_for_source_to_foundation_mapping_with_code_caveat
```

Source witnesses:

- BGS PDF Appendix I, pages 71-72, Eqs. (I.1)-(I.2).
- YAML lines 140-141.
- Sims-Wu extension comparator SEQ-014.

Source relation:

Appendix I replaces benchmark exogenous QE equations with rules active at the ZLB. The central
term is the notional-gap expression:

```text
((r_t - r^n_t) - rho*(r_{t-1} - r^n_{t-1})) / (1-rho)
```

The paper says this term deactivates when the prevailing nominal rate equals the notional rate and
becomes active at the ZLB. It also states that the term inherits the same response to inflation,
output gap, output-gap growth, and excess return as the linearized conventional policy rule.

YAML witnesses:

```text
eps_qe_b_GDP =
  phi_qeb/(1-phi_qeb)*(1-rho_qe_b1-rho_qe_b2)
  *((r-rn)-rho*(r(-1)-rn(-1)))/(1-rho)
  + rho_qe_b1*eps_qe_b_GDP(-1)
  + rho_qe_b2*eps_qe_b_GDP(-2)
  + e_qe_b

eps_qe_k_GDP =
  phi_qek/(1-phi_qek)*(1-rho_qe_k1-rho_qe_k2)
  *((r-rn)-rho*(r(-1)-rn(-1)))/(1-rho)
  + rho_qe_k1*eps_qe_k_GDP(-1)
  + rho_qe_k2*eps_qe_k_GDP(-2)
  + e_qe_k
```

Mapping to foundation:

- FEQ-NK-004 supplies the notional-rate concept.
- FEQ-NK-005 defines the slack equality, where the notional gap is zero.
- FEQ-NK-006 and FEQ-NK-007 supply the binding-regime interpretation in which the actual rate is
  pinned and the notional rate can move below the lower bound.
- Sims-Wu SEQ-014 is an extension comparator for QE rules responding at the ZLB.

Closed claim:

```text
BGS endogenous QE rules are source-grounded ZLB-contingent quantity rules driven by a notional-rate
gap, with YAML witnesses preserving the same gap expression and AR terms.
```

Not closed:

```text
No claim is made that the YAML coefficients exactly reproduce the paper's printed coefficients
without normalization differences.
No runtime or posterior evidence is certified.
```

## DER-016 / DER-019: Habit/Growth Normalization

Status:

```text
blocked_after_source_reinspection
```

BGS PDF page 54 gives C.52 and states that small letters are log deviations. It displays the
habit coefficients \(h/\gamma\), \(1+h/\gamma\), and \(1-h/\gamma\). This is enough to map BGS
habit to the SW-style Euler row, but not enough to derive the equation from primitives in the
project notation because the growth-normalization route from utility to the displayed C.52 remains
unshown in the inspected source excerpt.

Closed claim:

```text
C.52 is source-grounded as the BGS habit Euler witness.
```

Blocked claim:

```text
The primitive derivation of BGS C.52 from utility, trend normalization, household aggregation, and
RANK/H2M code split remains blocked.
```

## DER-024: Banking Primitive Derivation

Status:

```text
blocked_after_source_reinspection
```

BGS PDF pages 56-57 provide linearized banking equations C.69-C.77, and YAML lines 52-66 provide
matching project witnesses for the banking FOC, incentive-constraint component, shadow values,
banker SDF, net-worth law, and new-bankers equation.

This closes a source-to-code witness map for banking equation locations. It does not close the
primitive derivation of the banking block from C.22-C.31, because the required derivation still
must show:

- the exact primitive incentive constraint and banker value-function objects;
- timing of bank-held capital, bonds, deposits, liquidity, and net worth;
- why central-bank liquidity enters as absolute deviations when its steady state is zero;
- how C.71, C.75, C.76, and C.77 jointly follow without domain aliasing;
- how paper symbols map to YAML scaling constants and steady-state ratios.

Closed claim:

```text
BGS banking has source and YAML witnesses for the linearized equation block.
```

Blocked claim:

```text
BGS banking primitive derivation remains blocked and cannot be promoted to solved thesis math.
```

