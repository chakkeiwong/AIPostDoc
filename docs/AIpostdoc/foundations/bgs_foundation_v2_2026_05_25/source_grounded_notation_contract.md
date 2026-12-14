# BGS Foundation v2 Source-Grounded Notation Contract

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Objective-output contract: establish notation provenance before foundation chapters or thesis
foundation prose. This file is substrate only.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Notation Rows

| notation_id | symbol | project_definition | source_id | source_equation_id_or_location | source_symbol_if_different | transformation_or_renaming | units_or_timing | first_allowed_tex_location |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NOT-001 | `\beta`, `\beta_t` | discount factor; possibly time-varying discount factor in GI/Sims-Wu | SRC-001 | SEQ-001, SEQ-002 | `\beta_t` | Keep `\beta_t` only when source is time-varying; use `\beta` for steady discount factor. | quarterly | blocked until prose gate |
| NOT-002 | `\rho_\beta` | persistence of discount-factor process | SRC-001 | SEQ-001 | `\rho` in GI Eq. (15) | Rename to avoid conflict with interest-rate smoothing. | quarterly AR(1) | blocked |
| NOT-003 | `\varepsilon_t` | innovation in discount/preference process | SRC-001 | SEQ-001 | `\epsilon_t` | Standardize epsilon spelling in prose; preserve source expression in inventory. | time t shock | blocked |
| NOT-004 | `u_{c,t}` | marginal utility of consumption | SRC-002 | SEQ-002 | `uc` in code | TeX symbol maps to code log variable `uc`. | time t | blocked |
| NOT-005 | `R_t`, `r_t` | actual gross/net/log policy rate; exact interpretation must be stated per source | SRC-001/SRC-002/SRC-003/SRC-005 | SEQ-002, SEQ-004, SEQ-005, SEQ-006, SEQ-010, SEQ-011, SEQ-020, SEQ-023 | `R_t`, `r`, `r_t`, `R^{re}_t`, `R^d_t` | Use `R_t` for gross paper equations, `r_t` for log/net code equations; never conflate without derivation row. | time t | blocked |
| NOT-006 | `\Pi_{t+1}` | gross inflation entering Euler equations | SRC-001/SRC-002 | SEQ-002 | `dp(+1)` in code | `dp` is code inflation/log inflation object; TeX must disclose mapping. | t+1 expectation | blocked |
| NOT-007 | `\pi_t`, `\Pi_t` | inflation/log inflation; exact gross/log status source-specific | SRC-001/SRC-002/SRC-003/SRC-004/SRC-005 | SEQ-003, SEQ-004, SEQ-010, SEQ-018, SEQ-020 | `dp`, `Pi` | Use `\pi_t` for log-linear inflation and `\Pi_t` for gross inflation. | time t | blocked |
| NOT-008 | `X_{p,t}` | price markup / price distortion object | SRC-002 | SEQ-003 | `xp` | Direct code-to-TeX rename. | time t | blocked |
| NOT-009 | `\iota_p` | lagged price inflation indexation | SRC-002/SRC-004 | SEQ-003, SEQ-018 | `LAGP`, `\iota_p` | Direct conceptual mapping. | parameter | blocked |
| NOT-010 | `u_{p,t}` | price markup shock | SRC-002/SRC-004 | SEQ-003, SEQ-018 | absent from `dnk.mod` equation 8 except no explicit shock | Mark as source-level; code omission is alignment gap. | shock | blocked |
| NOT-011 | `Y_t`, `y_t` | output / log output | SRC-001/SRC-002/SRC-003/SRC-004/SRC-005 | SEQ-004, SEQ-008, SEQ-009, SEQ-010, SEQ-015, SEQ-020 | `y`, `Y` | Gross/level/log status must be local to equation. | time t | blocked |
| NOT-012 | `Z_t`, `r^n_t`, `rnot_t` | notional/shadow policy rate | SRC-001/SRC-002/SRC-005 | SEQ-004, SEQ-005, SEQ-006, SEQ-007, SEQ-020, SEQ-023 | `Z_t`, `rnot`, `rn` | Use `r^n_t` in BGS mapping, `Z_t` for GI gross notional rate. | time t | blocked |
| NOT-013 | `\phi_\pi`, `\phi_y` | Taylor-rule feedback coefficients | SRC-001/SRC-002/SRC-003/SRC-005 | SEQ-004, SEQ-010, SEQ-020 | `TAYLOR_P`, `TAYLOR_Y`, `phi_pi`, `phi_y` | Direct mapping with source-specific scaling. | parameters | blocked |
| NOT-014 | lower bound `1`, `0`, `\bar R` | lower bound in gross/net/log units | SRC-001/SRC-002/SRC-005 | SEQ-006, SEQ-007, SEQ-011, SEQ-020 | `1`, `0`, `Rbar`, `elb_level`, `x_bar` | Must state unit conversion before use. | constraint threshold | blocked |
| NOT-015 | `M_1`, `M_2` | reference and alternative OBC regimes | SRC-001 | SEQ-007 | `M1`, `M2` | Direct GI notation. | regime labels | blocked |
| NOT-016 | `C_t`, `c_t` | consumption / log consumption | SRC-001/SRC-002/SRC-004/SRC-005 | SEQ-008, SEQ-015, SEQ-016, SEQ-019 | `c`, `c_r`, `c_h2m` | BGS splits RANK/H2M code variables; foundation baseline uses representative object first. | time t | blocked |
| NOT-017 | `I_t`, `i_t` | investment | SRC-002/SRC-004 | SEQ-008, SEQ-017 | `ik`, `i` | Direct conceptual mapping with level/log caution. | time t | blocked |
| NOT-018 | `n_t`, `L_t` | labor / hours | SRC-001/SRC-002/SRC-004/SRC-005 | SEQ-009, SEQ-016, SEQ-019 | `n`, `l` | Use `L_t` in BGS utility and `n_t` in GI/SW production if source-specific. | time t | blocked |
| NOT-019 | `b_t`, `B_t` | government bond/debt object | SRC-001/SRC-002/SRC-005 | SEQ-008, SEQ-024 | `b`, `B`, `Bb`, `Bh` | Need holder superscript in BGS extension. | time t | blocked |
| NOT-020 | `k_t`, `K_t` | capital stock/capital services | SRC-002/SRC-004/SRC-005 | SEQ-009, SEQ-024 | `k`, `kb`, `kh`, `K` | BGS distinguishes bank/household/central-bank holdings. | time t or lag | blocked |
| NOT-021 | `A_t`, `z_t` | productivity / utilization source variable | SRC-002/SRC-004 | SEQ-009 | `a_z`, `z`, `zk` | Keep source-local definitions. | time t | blocked |
| NOT-022 | `R^{TR}_t` | Sims-Wu desired policy/Taylor rule rate | SRC-003 | SEQ-010, SEQ-011 | `R_t^{TR}` | Extension-only; maps to notional rate. | time t | blocked |
| NOT-023 | `R^{re}_t`, `R^d_t` | reserves/deposit rates in Sims-Wu | SRC-003 | SEQ-011 | same | Extension-only. | time t | blocked |
| NOT-024 | `Q_t` | asset/bond/capital price; exact asset source-specific | SRC-003/SRC-005 | SEQ-012, SEQ-024 | `Q_t`, `Qt`, `q` | Must identify asset subscript before use. | time t | blocked |
| NOT-025 | `f_{cb,t}`, `F_{cb,t}`, `K_{cb,t}` | central bank private/capital asset holdings | SRC-003/SRC-005 | SEQ-012, SEQ-013, SEQ-014, SEQ-022, SEQ-023 | `fcb`, `Ktilde_cb`, `eps_qe_k_GDP` | Extension mapping from Sims-Wu private bonds to BGS capital-security purchases. | time t | blocked |
| NOT-026 | `B_{cb,t}`, `\tilde B_{cb,t}` | central bank government bond holdings | SRC-003/SRC-005 | SEQ-012, SEQ-013, SEQ-022, SEQ-023 | `bcb`, `Btilde_cb`, `eps_qe_b_GDP` | Extension mapping. | time t | blocked |
| NOT-027 | `RE_t` | reserves in Sims-Wu central bank balance sheet | SRC-003 | SEQ-012 | `RE_t` | No direct BGS baseline mapping yet. | time t | blocked |
| NOT-028 | `\rho_f`, `\rho_b`, `\rho_{qek}`, `\rho_{qeb}` | QE process persistence parameters | SRC-003/SRC-005 | SEQ-013, SEQ-014, SEQ-022, SEQ-023 | multiple source names | Source-specific naming required. | parameters | blocked |
| NOT-029 | `\Psi_f`, `\phi_k`, `\phi_b` | endogenous QE response intensity | SRC-003/SRC-005 | SEQ-014, SEQ-023 | `Psi_f`, `phi_qek`, `phi_qeb` | Extension mapping; not baseline. | parameters | blocked |
| NOT-030 | `\varepsilon^g_t` | government-spending shock | SRC-004 | SEQ-015 | `eps_g`, `g` | Extension only unless used for GI driver. | shock | blocked |
| NOT-031 | `h`, `\lambda`, `\gamma` | habit and growth-normalization objects | SRC-004/SRC-005 | SEQ-016, SEQ-019 | SW `lambda`; BGS `h`, `gamma` | Must not conflate `h/gamma` and `h*gamma`; derivation required. | parameter | blocked |
| NOT-032 | `q_t` | Tobin's Q / value of installed capital | SRC-004/SRC-005 | SEQ-017 | `q`, `qk` | Extension mapping. | time t | blocked |
| NOT-033 | `\varepsilon^i_t` | investment-specific technology shock | SRC-004/SRC-005 | SEQ-017 | `eps_i` | Extension mapping. | shock | blocked |
| NOT-034 | `\mu^p_t` | price markup | SRC-004 | SEQ-018 | `mc` sign conventions differ | Need sign audit before prose. | time t | blocked |
| NOT-035 | `\mu^w_t`, `w_t` | wage markup and real wage | SRC-004/SRC-005 | SEQ-018 | `wh`, `w` | Extension mapping. | time t | blocked |
| NOT-036 | `C_{i,t}`, `C_{t-1}` | household individual and aggregate consumption in BGS utility | SRC-005 | SEQ-019 | same | Project mapping. | time t/t-1 | blocked |
| NOT-037 | `spread_t` | BGS policy spread term | SRC-005 | SEQ-020 | `Et[Rk_{t+1}]/R^d_t`, `rd-rk(+1)` | Extension beyond GI/SW. | expected t+1 | blocked |
| NOT-038 | `\tilde L_t`, `L^q_t` | central bank liquidity injection as share/GDP or level | SRC-005 | SEQ-021, SEQ-024 | `cbl`, `Ltq` | Project-specific liquidity extension. | time t | blocked |
| NOT-039 | `\epsilon_{CBL,t}` | CBL innovation | SRC-005 | SEQ-021 | `e_cbl` | Project-specific shock. | shock | blocked |
| NOT-040 | `N_t` | bank net worth | SRC-005 | SEQ-024 | `n`, `N` | Project-specific banking extension. | time t | blocked |
| NOT-041 | `D_t` | deposits | SRC-005 | SEQ-024 | `D`, `rd` | Project-specific banking extension. | time t | blocked |
| NOT-042 | `\lambda_{k,t}`, `\lambda_b`, `\mu_t`, `\nu_{j,t}` | BGS/GK incentive constraint objects | SRC-005 | SEQ-024 | `lamb_k`, `lamb_b`, `mu`, `nu_k`, `nu_b`, `nu_n` | Project-specific banking extension requiring derivation. | time t | blocked |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | --- | --- | --- |
| notation symbols mapped to sources >= 90% | 42/42 rows mapped | PASS | NOT-001 through NOT-042 |
| symbols in displayed equations with `notation_id` = 100% | N/A, no displayed prose equations yet | PASS | Stage 2 only. |
| symbols introduced only by agent convenience = 0 in core foundation equations | 0 | PASS | New names are explicit renamings to avoid collisions. |

## Review Verdict Placeholder

This file cannot authorize prose until `notation_provenance_review.md` returns `ACCEPT`.
