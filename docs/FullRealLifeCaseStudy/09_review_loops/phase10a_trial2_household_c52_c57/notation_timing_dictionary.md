# Trial-2 Household C.52-C.57 Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Scope

This dictionary covers the narrow household subblock needed for the Trial-2 chapter package:

- habit-growth convention in C.52 and C.57;
- C.55-C.56 household portfolio spread conditions;
- YAML RANK/H2M split witnesses;
- diagnostic branch timing for the same equations.

It does not cover the full household problem, all equilibrium equations, or production-side closure.

## Symbols

| Symbol | Meaning in chapter package | Timing/status |
| --- | --- | --- |
| `c_t` | paper consumption log-deviation in compact household equations | paper witness; exact household type not always explicit |
| `c_r` | YAML Ricardian-household consumption log-deviation | current `t`; leads/lags explicit in YAML |
| `c_h2m` | YAML hand-to-mouth household consumption object | current `t`; appears in static consumption rule |
| `l_t` | paper labor log-deviation | current `t` |
| `l_r` | YAML Ricardian-household labor | current `t`, with `l_r(1)` in C.52-style term |
| `l_h2m` | YAML hand-to-mouth labor | current `t` |
| `w^h_t`, `wh` | efficient wage / household MRS wedge | current `t` |
| `h` | habit parameter | time invariant |
| `gamma` | gross growth-normalization object | time invariant in linearized block |
| `r^n_t`, `r`, `rn` | nominal interest-rate object | current `t`; notation differs by witness |
| `rr_t`, `rr` | real interest-rate object | current `t`; C.54/YAML link |
| `r^d_t`, `rd` | deposit rate | current `t` |
| `r^k_{t+1}`, `rk(+1)` | capital return innovation/linearized return | lead in C.55/YAML |
| `r^b_{t+1}`, `rb(+1)` | bond return innovation/linearized return | lead in C.56/YAML |
| `K_h`, `KH` | household steady-state capital-claim scale | parameter |
| `B_h`, `BH` | household steady-state bond-claim scale | parameter |
| `k_{h,t}`, `kh` | household capital-claim deviation | current `t` |
| `b_{h,t}`, `bh` | household bond-claim deviation | current `t` |
| `kappa`, `pac` | portfolio adjustment-cost coefficient | parameter mapping; paper/YAML names differ |

## Mappings Used In This Package

| Paper object | YAML/diagnostic object | Status |
| --- | --- | --- |
| `h/gamma` in C.52 | `h/gamma` in YAML line 27 and branch C.52 | source-aligned |
| `h gamma` in paper C.57 | no direct YAML counterpart | contested witness |
| `h/gamma` candidate C.57 | YAML lines 29-30 and branch C.57 | strong implementation-world survivor |
| `kappa K_h k_{h,t}` | `pac*KH*kh` | portfolio-cost mapping |
| `kappa B_h b_{h,t}` | `pac*BH*bh` | portfolio-cost mapping |
| `(R^k/R)(r^k_{t+1}-r^d_t)` | `(RK/R)*(rk(+1)-rd)` | timing aligned as one-period-ahead excess return |
| `(R^b/R)(r^b_{t+1}-r^d_t)` | `(RB/R)*(rb(+1)-rd)` | timing aligned as one-period-ahead excess return |

## Open Dictionary Items

- Whether paper `c_t` in C.57 is the same normalized object as C.52 `c_t`.
- Whether the paper's `h gamma` in C.57 is an author/source typo, a hidden normalization, or an
  approximation.
- How the compact paper household equation maps to the YAML Ricardian/H2M split in the full RANK
  model.

