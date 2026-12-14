# D58-J LEV And Spread Source Witness

Date: 2026-06-21

## Source Facts

Source file:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

Relevant source lines:

```text
25:     ~ RK*rk = MC*MPK*(mc+y-keff) + (1-delta)*q - RK*q(-1)
34:     ~ pac*KH*kh = (RK/R)*(rk(+1)-rd)
35:     ~ pac*BH*bh = (RB/R)*(rb(+1)-rd)
56:     ~ (LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb + bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n +n) + (lamb_cbl+NU_CBL)*cbl
58:     ~ nu_k*NU_K = betabar*OM*((RK-R)*omeg(+1) + rk(+1)*RK - rd*R)                    
60:     ~ nu_b*NU_B = betabar*OM*((RB-R)*omeg(+1) + rb(+1)*RB - rd*R)                    
66:     ~ n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N
72:     ~ RB*QB*B_Y/gamma*(rb+qb(-1)+b(-1)) + G_Y*g - kap_tau*b(-1)*B_Y/gamma = QB*B_Y*(qb+b)
74:     ~ RB*(rb+qb(-1)) = mat*qb                                 
91:     ~ RK*rkf = MC*MPK*(yf-keff_f) + (1-delta)*qf - RK*qf(-1)
114:     ~ LEV*N_Y*(lev+n) = KB_Y*(q+kb) + QB*BB_Y*(qb+bb) # Leverage
157:     GZSpread  : mean_spread + excessreturnkb
170:     RB      : R + mean_term_spread/100 # real rate on long-term government bonds (0.5 annualized - motivated by 10Y-2Y Treasury spread)
171:     RK      : RB + mean_spread/100 # real rate on capital assets/loans (motivated by AAA10T-spread and 10Y-2YTreasury spread)
172:     MPK     : RK - (1-delta)
186:     QB      : r_c/(RB-mat) # stst. price of gov. bonds
191:     N_Y     : (KB_Y + QB*BB_Y)/LEV # banks' net worth
192:     D_Y     : (KB_Y+QB*BB_Y)*(1-1/LEV) # banks' deposits  
193:     N_O     : theta/gamma*(RK*KB_Y+RB*QB*BB_Y-R*D_Y) # net worth of old bankers
194:     N_N     : N_Y-N_O # net worth of new bankers
196:     asset_growth : ((RK-R)*KB_Y+(RB-R)*QB*BB_Y+R*N_Y)/N_Y*gamma # growth rate of assets of old bankers
199:     NU_B    : betabar*OM*(RB-R) # shadow value of bond holdings
200:     NU_K    : betabar*OM*(RK-R) # shadow value of capital holdings
201:     LAMB_K  : (NU_K*KB_Y+NU_B*QB*BB_Y+NU_N*N_Y)/(KB_Y+(RB-R)/(RK-R)*QB*BB_Y) # divertibility of capital assets
202:     lamb_b  : (RB-R)/(RK-R)*LAMB_K # divertibility of gov. bonds
208:     N       : N_Y*Y
235:     LEV : 2.00 # average leverage 1998Q1 - 2007Q4
236:     mean_spread : 0.5739 # GZspread average: 1998Q1-2007Q4 
237:     mean_term_spread : 0.1975 # 10y-2y Treasury spread: average: 1998Q1-2007Q4
368:     LEV     : [normal,3.0,1.]
372:     mean_term_spread : [gamma,0.5,0.1]
373:     mean_spread      : [normal,0.5,0.1]
```

## D58-J Rationale

`LEV` enters both steady-state bank net worth and the leverage identity.
`mean_term_spread` and `mean_spread` enter steady returns:

```text
RB = R + mean_term_spread/100
RK = RB + mean_spread/100
```

D58 found:

| evidence | interpretation |
| --- | --- |
| active `LEV` W49 finite but non-PD, negative direction dominated by `LEV` | leverage curvature blocker |
| fixed `pac=2.0` W48 finite but non-PD, negative direction dominated by `mean_term_spread` and `mean_spread` | spread normalization/support interacts with the financial block |
| fixed `pac=0.50` W48 finite/PD | useful baseline for the LEV/spread node |

## Authorized Variants

| variant | changes | rationale |
| --- | --- | --- |
| `d58j_w49_pac050_unfreeze_lev_m4cov` | assignments={}; active_rows=['LEV,3.0,0.5,10,NORMAL_PDF,3.0,1.;'] | Restores LEV on the best D58-I fixed-pac surface using the original D58/Dynare translated normal prior and source support. |
| `d58j_w48_pac050_lev_source2_m4cov` | assignments={'LEV': 2.0}; active_rows=[] | YAML calibration says LEV=2.00 from 1998Q1-2007Q4 average leverage; tests whether D56H mode freeze LEV=3.603 is a curvature source. |
| `d58j_w48_pac050_term_source_m4cov` | assignments={'mean_term_spread': 0.1975}; active_rows=[] | YAML calibration says mean_term_spread=0.1975. This preserves active surface count while checking source-calibration term-spread normalization. |
| `d58j_w48_pac050_spreads_source_m4cov` | assignments={'mean_term_spread': 0.1975, 'mean_spread': 0.5739}; active_rows=[] | YAML calibrates both spreads from pre-2008 averages. Fixed source spreads test whether spread estimation drives the pac=2/high-financial-block failure. |

## Non-Claims

These variants are diagnostics only. They do not certify posterior validity,
convergence, final BGS truth, pydsge-Dynare equivalence, shock extraction, or
counterfactual readiness.
