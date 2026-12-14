# SW2007 `.mod` Variable And Notation Map

Date: 2026-06-07

Purpose:

```text
map executable SW2007 macro notation to source rows and BGS target notation
```

This is a notation contract for the macro backbone only. It does not cover the GK/BGS bank block
except where BGS macro rows interface with bank returns or spreads.

## Endogenous Variables And Observables

| map_id | SW `.mod` token | SW source meaning | BGS/YAML target token | BGS anchor | status / warning |
| --- | --- | --- | --- | --- | --- |
| `SWNOT-001` | `y` | log-linear output | `y` | lines 37, 39, 107, 117 | direct macro backbone token |
| `SWNOT-002` | `c` | representative-household consumption | `c`, `c_r`, `c_h2m` | lines 26-32 | BGS splits household types; representative SW `c` is not enough |
| `SWNOT-003` | `inve` | investment | `i` | lines 22-23, 37, 45, 119 | rename required |
| `SWNOT-004` | `pk` | real value of installed capital / Tobin's q | `q` | lines 23, 25, 56, 66 | rename required; bank block also uses `q` |
| `SWNOT-005` | `kp` | installed capital stock | `k` | lines 45, 68, 76, 104 | SW distinguishes capital stock `kp` from services `k`; BGS uses `k` for stock |
| `SWNOT-006` | `k` | capital services | `keff` | lines 21, 25, 39 | BGS `keff` is the safer target name |
| `SWNOT-007` | `zcap` | capital utilization | `cap` | lines 17, 37, 83, 100 | BGS uses `cap`; SW source text uses utilization notation |
| `SWNOT-008` | `rk` | rental rate / marginal product of capital | `mpk`, `rk` | lines 17-25, 58, 111 | BGS separates marginal product and bank return objects |
| `SWNOT-009` | `lab` | hours/labor | `l`, `l_r`, `l_h2m` | lines 27, 31, 39 | BGS household split requires separate labor variables |
| `SWNOT-010` | `w` | real wage | `w`, `wh` | lines 15, 29-30, 43 | BGS adds household marginal wage/MRS object `wh` |
| `SWNOT-011` | `mc` | implemented marginal-cost object used in the price Phillips curve, despite the variable long-name "gross price markup" | `mc` | lines 14-15, 41 | sign and naming must be checked against source row when deriving NKPC |
| `SWNOT-012` | `pinf` | inflation | `Pi` | lines 27, 41, 43, 151 | rename required |
| `SWNOT-013` | `r` | nominal policy rate | `r`, `rn` | lines 27, 139, 144 | BGS separates constrained rate `r` and notional rate `rn` |
| `SWNOT-014` | `rrf` | flexible real interest-rate object | `rrf` | lines 93, 105 | flex-only target |
| `SWNOT-015` | `dy`, `dc`, `dinve`, `dw` | observed growth rates | `dy`, `dc`, `di`, `dw` | lines 117-120, 147-153 | `dinve` maps to BGS `di` |
| `SWNOT-016` | `labobs`, `pinfobs`, `robs` | observed hours, inflation, policy rate | `Lab`, `Infl`, `FFR` | lines 150-153 | observation-level rename required |
| `SWNOT-017` | `yf` | flexible-output level | `yf` | lines 100, 102, 107 | needed for output gap |
| `SWNOT-018` | `cf`, `invef`, `pkf`, `kpf`, `kf`, `labf`, `wf`, `rkf`, `zcapf` | flexible-economy counterparts | `cf`, `i_f`, `qf`, `kf`, `keff_f`, `lf`, `wf`, `rkf`, `capf` | lines 79-104 | direct family with systematic rename |

## Shock Variables

| map_id | SW `.mod` token | SW source meaning | BGS/YAML target token | BGS anchor | status / warning |
| --- | --- | --- | --- | --- | --- |
| `SWSHOCK-001` | `a`, `ea` | productivity process and innovation | `z`, `e_z` | lines 15, 39, 81, 102, 123 | BGS uses `z` for technology; SW uses `a` |
| `SWSHOCK-002` | `b`, `eb` | scaled risk-premium process and innovation | `u`, `e_u`, `rd=rr+u` | lines 27, 47-48, 129 | active scaling warning from SW header |
| `SWSHOCK-003` | `g`, `eg` | spending process and innovation | `g`, `e_g` | lines 37, 100, 124 | direct macro shock family |
| `SWSHOCK-004` | `qs`, `eqs` | investment-specific technology shock | `eps_i`, `e_i` | lines 23, 45, 89, 104, 128 | direct macro shock family |
| `SWSHOCK-005` | `ms`, `em` | monetary-policy shock process | `eps_r`, `e_r` | lines 127, 139 | BGS notional/constrained policy delta applies |
| `SWSHOCK-006` | `spinf`, `epinf`, `epinfma` | price markup ARMA process | `eps_p`, `e_p`, `mu_p` | line 125 | direct macro shock family |
| `SWSHOCK-007` | `sw`, `ew`, `ewma` | wage markup ARMA process | `eps_w`, `e_w`, `mu_w` | line 126 | direct macro shock family |
| `SWSHOCK-008` | none in SW2007 | QE bond/loan shocks, liquidity shock, leverage shock | `eps_qe_b`, `eps_qe_k`, `cbl`, `lamb_k` | lines 130-136, 140-141 | BGS/GK extension, not SW macro backbone |

## Key Parameter And Composite Mappings

| map_id | SW `.mod` token | SW source meaning | BGS/YAML target token | status / warning |
| --- | --- | --- | --- | --- |
| `SWPAR-001` | `cgamma` | gross steady growth | `gamma` | direct macro calibration rename |
| `SWPAR-002` | `cbetabar` | growth-adjusted discount factor | `betabar` | direct macro calibration rename |
| `SWPAR-003` | `csadjcost` | investment adjustment-cost parameter | `phiss` | rename required |
| `SWPAR-004` | `chabb` | external habit parameter | `h` | header notes paper prior table mislabeled habit as `h`; BGS uses `h` directly |
| `SWPAR-005` | `csigma` | consumption curvature / risk aversion | `sig_c` | rename required |
| `SWPAR-006` | `csigl` | labor disutility curvature / inverse Frisch object | `sig_l` | rename required |
| `SWPAR-007` | `calfa` | capital share | `alpha` | direct production mapping |
| `SWPAR-008` | `ctou` | depreciation rate | `delta` | rename required |
| `SWPAR-009` | `cfc` / `clandap` | fixed-cost/gross price-markup object | `Phi_p`, `lamb_p` | active notation ambiguity with source tables |
| `SWPAR-010` | `czcap` | utilization cost parameter | `psi` | direct utilization mapping |
| `SWPAR-011` | `cprobp`, `cindp`, `curvp` | price Calvo, indexation, Kimball curvature | `zeta_p`, `i_p`, `epsilon` | BGS `kappa` compresses these composites |
| `SWPAR-012` | `cprobw`, `cindw`, `curvw`, `clandaw` | wage Calvo, indexation, Kimball/markup parameters | `zeta_w`, `i_w`, `lamb_w`, `kappa_w` | BGS `kappa_w` compresses these composites |
| `SWPAR-013` | `cwhlc` | coefficient entering consumption Euler labor term | `c_2` | direct source-row mapping needed |
| `SWPAR-014` | `crpi`, `cry`, `crdy`, `crr` | Taylor-rule coefficients | `phi_pi`, `phi_y`, `phi_dy`, `rho` | BGS adds spread and QE/ZLB policy terms |
| `SWPAR-015` | `crhoa`, `crhob`, `crhog`, `crhoqs`, `crhoms`, `crhopinf`, `crhow` | shock persistences | `rho_z`, `rho_u`, `rho_g`, `rho_i`, `rho_r`, `rho_p`, `rho_w` | mostly direct with risk-premium naming caution |

## Naming Hazards

| hazard_id | issue | consequence |
| --- | --- | --- |
| `SWHZ-001` | SW `k` means capital services, while BGS `k` is installed capital in many rows | direct symbol matching can silently shift timing |
| `SWHZ-002` | SW `b` is a scaled risk-premium shock, while BGS `b` is government bond stock | never map `b` by token name |
| `SWHZ-003` | SW `pk` is Tobin's q, while BGS `q` also enters bank balance-sheet rows | macro q and bank asset-price q must be tied by an interface contract |
| `SWHZ-004` | SW `r` is a nominal policy rate, while BGS has `r`, `rn`, `rr`, and `rd` | rate taxonomy must be fixed before candidate search |
| `SWHZ-005` | SW flex block has representative-household variables only | BGS H2M/Ricardian split cannot be inherited from SW without a delta derivation |
| `SWHZ-006` | SW `.mod` line 150 labels `crhoqs` as risk-premium persistence although TeX says `rho_i` | treat as a code-label typo, not a model equation |

## Notation Verdict

```text
SW2007_MOD_NOTATION_MAP_READY_FOR_MACRO_BACKBONE
TOKEN_MATCHING_ALONE_FORBIDDEN
RISK_PREMIUM_CAPITAL_AND_RATE_TAXONOMY_REQUIRE_INTERFACE_CONTRACT
GK_BGS_BANK_NOTATION_STILL_SEPARATE
```
