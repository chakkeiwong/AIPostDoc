# Household C.52-C.57 Research Packet

Date: 2026-05-16T23:07:38+05:00
Status: proof-obligation packet with local promotions; no final household block claim.

## Paper Witnesses

### Page 54: C.52-C.56

```text
Equation (C.52 is the Euler equation for consumption. The presence of habit formation justifies the presence of lagged consumption in the equation. ct = h/γ 1 (σc − 1)(W h L/C) ct−1 + Et [ct+1 ] + (lt − Et [lt+1 ])... (1 + h/γ) 1 + h/γ σc (1 + h/γ) (1 − h/γ) n (r − Et [πt+1 ] + vu,t ), − (1 + h/γ)σc t (C.52) The deposit rate is given by rtd = rrt + vu,t , (C.53) and the relationship between the real and the nominal interest rate is given by the Fisher equation rrt = rtn − Et [πt+1 ]. (C.54) The linearized conditions that relate to the households’ choices of capital assets and government bonds are Rk k rt+1 − rtd ), R Rb b κBh bh,t = r − rtd ). R t+1 κKh kh,t = 54 (C.55) (C.56)
```

### Page 55: C.57 and start of real-side block

```text
The efficient wage equals the marginal rate of substitution between consumption and leisure and reads 1 wht = (ct − hγct−1 ) + σl lt . (C.57) (1 − hγ) Equation (C.58) is the linearized first order condition for investment it = 1 1+β [it−1 ] + β 1+β Et [it+1 ] + 1 (1 + β)γ2 S ′′ qkt (C.58) where β = βγ(1−σc ) . The dynamics of investment are governed by Tobins q. S ′′ is the steady state value of the second derivative of the investment adjustment cost function. The accumulation equation of physical capital reads kt = (1 − δ)/γkt−1 + (1 − (1 − δ)/γ)ît + (1 − (1 − δ)/γ)(1 + β)γ2 S ′′ vi,t . (C.59)
```

## YAML Witnesses

```text
line 27: ~ c_r   = (h/gamma)/(1+h/gamma)*c_r(-1) + (1/(1+h/gamma))*c_r(1) +((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(l_r-l_r(1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u)
line 29: ~ wh    = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r
line 30: ~ wh    = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m
line 34: ~ pac*KH*kh = (RK/R)*(rk(+1)-rd)
line 35: ~ pac*BH*bh = (RB/R)*(rb(+1)-rd)
line 47: ~ rr = r - Pi(+1)
line 48: ~ rd = rr + u
```

## Proposition H5.1: C.56 Is More Than A String Match

The household portfolio FOC for a quadratic holding-cost term gives a marginal wedge proportional
to the asset deviation. YAML lines 34-35 express precisely this structure for household-held capital
and bonds. This supports the Round 4 promotion of C.56 to a primitive-compatible candidate.

## Proposition H5.2: C.57 Is A Genuine Growth-Normalization Fork

The paper witness writes the marginal-rate condition with an `h gamma` object, while the YAML
representative-household equations use `h/gamma`. These are not algebraically interchangeable
unless `gamma = 1` or the primitive variable has been defined under a different growth
normalization. Therefore the safe tree has at least two candidate worlds:

| World | Habit object | C.57 implication | Status |
| --- | --- | --- | --- |
| `HH-GROWTH-DIVIDE` | `C_t - h C_{t-1}/gamma` | YAML-style `h/gamma` | primitive-compatible |
| `HH-GROWTH-MULTIPLY` | `C_t - h gamma C_{t-1}` or redefined lag variable | paper-style `h gamma` | needs primitive justification |

This is exactly the kind of ambiguity the tool should preserve as a model-tree node.

## Proposition H5.3: The RANK YAML Adds H2M Split Objects Not Visible In The C.52 Witness

YAML lines 27-32 include `c_r`, `c_h2m`, `l_r`, and `l_h2m` variables. The paper excerpt on page 54
is written as a compact aggregate linearized block. Therefore the YAML is not a direct literal
transcription of the page witness; it is a model-variant representation that must be mapped through
household-type aggregation before implementation claims.

## Dossier Decision

The household dossier remains blocked for thesis-grade admission, but the local claim set is now
sharper:

- C.55/C.56 have primitive-compatible adjustment-cost routes;
- C.57 is a genuine normalization branch;
- C.52 requires full growth-normalized habit derivation and RANK/H2M mapping before admission.
