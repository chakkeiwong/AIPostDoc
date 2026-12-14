# Notation Consistency Matrix

Date: 2026-06-14

## Purpose

The BGS reconstruction risk is not only missing equations. It is also symbol collision across GK,
SW, BGS, YAML, and method sources. This matrix records the collisions that must be kept visible
before debugging.

## Core Collision Matrix

| symbol family | GK2013 / primary layer | SW/Pfeifer layer | BGS/YAML layer | OBC/method layer | risk | atlas rule |
| --- | --- | --- | --- | --- | --- | --- |
| `B` / `b` | `B` aggregate government bonds; `b` individual bank bond holdings; `B^p,B^h,B^g` sector holdings | `b` is risk-premium shock in SW code | YAML `b` total bonds, `bb` bank bonds, `bh` household bonds | none | total vs bank-held confusion drives line 68 | always state total/bank/household/CB qualifier |
| `K` / `k` | `K` capital stock or private-security backing; `S` private securities in GK | `k`, `kp`, `kf`, `kpf` log capital states | YAML `k` total capital, `kb` bank capital, `kh` household capital, `eps_qe_k` CB purchases | `k` can be OBC spell index in Boehl-Strobel | capital vs spell-duration collision; total vs bank-held collision | reserve `k` for YAML only with qualifier; write `spell k` for method |
| `q` / `Q` | `Q` private-security price / Tobin's Q; `q` long-bond price | `pk` / `pkf` capital value in Pfeifer code | YAML `q` capital value, `qb` bond price | none | GK `q` and BGS `q` mean different asset prices unless qualified | name asset: capital price, bond price, Tobin's q |
| rates `R,r,rr,rd,rn` | `R` safe return, `R^k`, `R^b`; nominal/real relation | `r` policy rate; `rrf`; risk premium shock `b` | `r` actual constrained policy rate, `rn` notional rate, `rr` real rate, `rd` deposit rate, `rk/rb` returns | constrained rate / max operator | line 64 sign/timing and ZLB semantics depend on rate taxonomy | include timing and actual/notional/deposit labels |
| spreads | GK excess return over safe rate | SW risk premium wedge | `rk(+1)-rd`, `rb(+1)-rd`, `rd-rk(+1)`, `excessreturnkb` | none | policy spread response and bank FOCs can use opposite sign conventions | state spread orientation every time |
| `phi` family | `phi` leverage/portfolio limit; `phi_s`, `phi_b` LSAP shares | SW policy coefficients `crpi`, `cry`, etc., not same phi | BGS `phi_pi`, `phi_y`, `phi_sprd`, `phi_qeb`, `phi_qek`; `Phi_p` fixed cost/markup | none | policy coefficient vs leverage vs QE feedback collision | never use bare `phi` in report prose |
| `Pi` / `pi` | profits/dividends or price-level notation by row; inflation in policy row | `pinf` inflation | YAML `Pi` inflation | none | `Pi` can look like profits or inflation | write `inflation Pi` or `profits/dividends` |
| `L` / `l` | labor `L` | `lab`, `labf`; sometimes `l` in source notes | YAML `l`, `l_h2m`, `l_r` labor | `l` spell transition/start index in OBC | labor vs OBC spell collision | write `labor l` or `spell l` |
| `I` / `i` | investment `I`; nominal rate sometimes `i` | `inve`; `i` not used as main investment variable in code | YAML `i` investment; policy rates are `r/rn` | none | uppercase/lowercase convention flips between sources | avoid bare `i` in prose; write investment or rate |
| `Omega` / `omeg` | `Omega` marginal value of net worth | none | YAML `omeg` banker SDF/value object | none | line 64 depends on banker SDF/value timing | tie to C.75/YAML line 64 |
| `nu` / `lambda` | GK multipliers and bank shadow values | none | `nu_k,nu_b,nu_n,lamb_k,lamb_b,lamb_cbl,mu` | none | bank FOC notation compressed in BGS | preserve source variables and explain role |
| QE variables | `S^g`, `B^g`, LSAP shares | absent | `eps_qe_k`, `eps_qe_b`, GDP-scaled variants, `qe_all` | none | QE purchase variables and observables may be confused | distinguish asset stock, shock process, and observable |
| `CBL` / `cbl` | not a GK primitive | absent | central-bank liquidity injection and observable | none | liquidity may be smuggled into QE without derivation | treat as BGS-specific extension gap |
| `ZLB` / `OBC` | no primary GK foundation object | absent in baseline SW | BGS constrained rate `r` and notional `rn` | GI/Boehl method notation | method proof can be confused with economic proof | separate economic constraint from solution method |
| YAML lines | no source authority | no source authority | strong static target witness | no method authority unless solver reads it | YAML can be mistaken for final source truth | YAML is witness, not oracle |

## Preferred Unified Language

| concept | preferred report phrase |
| --- | --- |
| `k` in BGS line 68 | total capital stock `k`, unless branch says bank-held `kb` |
| `b` in BGS line 68 | total government bonds `b`, unless branch says bank-held `bb` |
| `kb`, `bb` | bank-held capital/bond positions |
| `kh`, `bh` | household direct capital/bond holdings |
| `eps_qe_k`, `eps_qe_b` | central-bank/QE purchases of capital assets or government bonds |
| `r` | actual constrained policy rate |
| `rn` | notional policy rate before the ZLB/OBC constraint |
| `rd` | real deposit rate / bank funding return, with timing stated |
| `rk`, `rb` | returns on capital assets and bonds, with timing stated |
| `omeg` | banker SDF/value recursion object in BGS YAML line 64 |
| `cbl` | central-bank liquidity injection, BGS-specific |

## Debug-Preparation Warnings

Before any future debug contract, the candidate model file or diagnostic should state:

```text
L64 branch and rate timing
L68 asset-base branch
EQ8 factor branch
CBL units/convention
actual/notional ZLB variables
QE stock/process/observable distinction
YAML witness authority limit
```

## Matrix Verdict

```text
NOTATION_CONSISTENCY_MATRIX_READY_FOR_READER_REPORT
```

