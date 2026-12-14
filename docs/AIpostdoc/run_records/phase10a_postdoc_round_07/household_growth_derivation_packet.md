# Household Growth-Normalization Derivation Packet

Date: 2026-05-16
Status: local derivation packet; household dossier remains blocked for full admission.

## Evidence Used

- Rendered witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/household_page54_c52_c56.png`.
- Rendered witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/real_side_page55_c57_c68.png`.
- YAML witness: `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, lines 27, 29, 30, 34, 35, 47, and 48.

## Proposition H7.1: The Rendered C.52 Witness Supports The `h/gamma` Habit Convention

### Statement

The rendered page-54 C.52 equation uses the coefficients

```text
h/gamma over 1+h/gamma,
1 over 1+h/gamma,
(1-h/gamma)/(sigma_c(1+h/gamma)).
```

YAML line 27 uses the same convention:

```text
(h/gamma)/(1+h/gamma)*c_r(-1)
+ (1/(1+h/gamma))*c_r(+1)
- (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u).
```

Therefore the C.52/YAML habit convention is locally aligned for the representative saver Euler
equation.

### Proof Sketch

With external habit in a balanced-growth economy, the normalized habit stock entering period `t`
is naturally written as `h C_{t-1}/Gamma` when consumption is divided by the current trend. Let

```text
X_t = C_t - h C_{t-1}/Gamma.
```

The marginal utility object and Euler equation contain derivatives with respect to current and
lagged normalized consumption. Linearization around a steady balanced-growth path gives lag and
lead weights governed by `h/Gamma`, not `h*Gamma`, under this normalization.

This is the same convention visible in C.52 and YAML line 27. It does not, by itself, prove every
coefficient in the consumption Euler equation because the labor term and RANK/H2M aggregation
require additional model-specific normalization.

## Proposition H7.2: C.57 Conflicts With The C.52/YAML Habit Convention Unless A Different Variable Definition Is Introduced

### Statement

Rendered page 55 writes the efficient wage/marginal-rate condition as

```text
w^h_t = 1/(1-h gamma) * (c_t - h gamma c_{t-1}) + sigma_l l_t.
```

YAML lines 29-30 write

```text
wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r
wh = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m.
```

If `c_t` and `c_{t-1}` are the same normalized log-deviation objects used in C.52, then these two
expressions are not equivalent unless `gamma = 1`.

### Proof

The coefficient on lagged consumption in the C.57 paper expression is

```text
- h gamma / (1 - h gamma).
```

The coefficient in the YAML expression is

```text
- (h/gamma) / (1 - h/gamma).
```

These are equal only if

```text
h gamma / (1 - h gamma) = (h/gamma)/(1 - h/gamma).
```

For `h != 0`, cross multiplication gives

```text
gamma(1 - h/gamma) = (1/gamma)(1 - h gamma),
gamma - h = 1/gamma - h,
gamma = 1/gamma,
gamma^2 = 1.
```

With positive gross trend growth, this requires `gamma = 1`. Therefore, away from zero trend
growth, the paper C.57 expression and YAML line 29 are not algebraically equivalent under the same
variable definition.

## Surviving Worlds For C.57

| World | Description | Evidence | Status |
| --- | --- | --- | --- |
| `C57-TYPO-HGAMMA` | The paper should use `h/gamma`, matching C.52 and YAML. | C.52 rendered witness and YAML lines 27, 29, 30. | Strong candidate, not final without author/source confirmation. |
| `C57-DIFFERENT-NORMALIZATION` | Page-55 `c_t` uses a different normalization from page-54 C.52/YAML. | Mathematically possible. | Needs explicit variable-definition witness; currently weak. |
| `C57-GAMMA-ONE-APPROXIMATION` | The authors approximate `gamma=1` in the MRS block. | Would make coefficients close/equal only under approximation. | Needs explicit approximation statement; not found in current witnesses. |

## Proposition H7.3: C.55-C.56 Portfolio FOCs Have Coefficient-Level Local Support

Assume the household pays quadratic portfolio adjustment costs for holding capital and government
bonds:

```text
Phi_K = (kappa/2)(K^h_t/KH - 1)^2 KH,
Phi_B = (kappa/2)(B^h_t/BH - 1)^2 BH.
```

The first-order condition equates the marginal cost of deviating from steady-state holdings with
the expected excess return over deposits. At first order this gives

```text
kappa KH kh_t = (RK/R)(rk_{t+1} - rd_t),
kappa BH bh_t = (RB/R)(rb_{t+1} - rd_t),
```

which matches rendered C.55-C.56 and YAML lines 34-35 with `pac` as the portfolio-cost parameter.

## Dossier Decision

Round 7 locally promotes:

- C.52 habit convention: aligned with YAML under `h/gamma`;
- C.55-C.56: coefficient-level primitive-compatible portfolio FOC route;
- C.57: likely inconsistency with the C.52/YAML convention unless a separate normalization witness is found.

The household block still cannot be called corrected or implementation-ready because:

- the full C.52 labor/marginal-utility derivation is not complete;
- RANK/H2M aggregation is not fully reconciled;
- the C.57 branch needs source confirmation or a stronger independent derivation before a typo claim.
