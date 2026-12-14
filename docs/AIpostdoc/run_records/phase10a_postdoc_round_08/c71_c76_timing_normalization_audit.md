# Phase 10a Round 8: C.71/C.76 Timing And Normalization Audit

Date: 2026-05-17T00:37:43+05:00
Status: diagnostic audit plus local Round 7 derivation context. No corrected banking block claim.

## Research Question

Do the diagnostic `.mod` branches support the Round 7 local coefficient derivations for C.71 and
C.76, and do they reveal any immediate timing/normalization contradiction?

## Findings

- **R8-C71-STATIC-FOC** (diagnostic): Across branches with available source diagnostics, C.71 is represented as a static banking incentive-constraint FOC. This is consistent with the Round 7 local coefficient derivation, but not a full Dynare/DynareJSON admission. Evidence rows: 9.
- **R8-C76-LAGGED-BALANCE-SHEET** (diagnostic): C.76 branch equations use lagged asset valuation, lagged net worth, lagged central-bank liquidity, and lagged deposit-rate repayment terms while keeping current realized returns rk and rb. This matches the Round 7 old-banker route from beginning-of-period assets after balance-sheet substitution. Evidence rows: 11.
- **R8-C75-C76-LINK** (review_debt): C.75 supplies the banker SDF object used around C.76, but the candidate branches only prove a local sign/timing surface. They do not prove the global state-space settlement convention. Evidence rows: 9.
- **R8-C77-STILL-BRANCH** (review_debt): C.77 remains a branch node because paper-bank-held and YAML-aggregate asset bases are not globally equivalent without extra market-clearing restrictions. Evidence rows: 11.

## Branch Evidence

| Branch | Tag | Lead/Lag Usage | Source Equation |
| --- | --- | --- | --- |
| `bgs-branch-iter02-a` | `C76_visual_page_yaml_bank_networth_law` | `{"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter02-a` | `C77_new_banker_entry_alias_world` | `{"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter02-b` | `C76_visual_page_yaml_bank_networth_law` | `{"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter02-b` | `C77_new_banker_entry_yaml_literal_world` | `{"b": [-1], "k": [-1], "q": [-1], "qb": [-1]}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))` |
| `bgs-branch-iter03-a` | `C71_bank_asset_supply_or_incentive_foc` | `{}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter03-a` | `C75_banker_sdf_yaml_sign_world` | `{"rd": [-1]}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter03-a` | `C76_old_banker_networth_law` | `{"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter03-a` | `C77_new_banker_entry_paper_bank_held_world` | `{"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter03-b` | `C71_bank_asset_supply_or_incentive_foc` | `{}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter03-b` | `C75_banker_sdf_yaml_sign_world` | `{"rd": [-1]}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter03-b` | `C76_old_banker_networth_law` | `{"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter03-b` | `C77_new_banker_entry_yaml_literal_world` | `{"b": [-1], "k": [-1], "q": [-1], "qb": [-1]}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))` |
| `bgs-branch-iter03-c` | `C71_bank_asset_supply_or_incentive_foc` | `{}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter03-c` | `C75_banker_sdf_paper_extracted_sign_world` | `{"rd": [-1]}` | `omeg*OM = rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter03-c` | `C76_old_banker_networth_law` | `{"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter03-c` | `C77_new_banker_entry_paper_bank_held_world` | `{"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter05-a` | `C71_bank_asset_supply_or_incentive_foc` | `{}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter05-a` | `C75_banker_sdf_yaml_sign_world` | `{"rd": [-1]}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter05-a` | `C76_old_banker_networth_law` | `{"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter05-a` | `C77_new_banker_entry_paper_bank_held_world` | `{"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter06-a` | `C71_bank_asset_supply_or_incentive_foc` | `{"evidence_source": "source_heuristic", "value": {}}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter06-a` | `C75_banker_sdf_yaml_sign_world` | `{"evidence_source": "source_heuristic", "value": {"rd": [-1]}}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter06-a` | `C76_old_banker_networth_law` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter06-a` | `C77_new_banker_entry_paper_bank_held_world` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter06-b` | `C71_bank_asset_supply_or_incentive_foc` | `{"evidence_source": "source_heuristic", "value": {}}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter06-b` | `C75_banker_sdf_yaml_sign_world` | `{"evidence_source": "source_heuristic", "value": {"rd": [-1]}}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter06-b` | `C76_old_banker_networth_law` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter06-b` | `C77_new_banker_entry_paper_bank_held_world` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter06-c` | `C71_bank_asset_supply_or_incentive_foc` | `{"evidence_source": "source_heuristic", "value": {}}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter06-c` | `C75_banker_sdf_yaml_sign_world` | `{"evidence_source": "source_heuristic", "value": {"rd": [-1]}}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter06-c` | `C76_old_banker_networth_law` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter06-c` | `C77_new_banker_entry_paper_bank_held_world` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter07-a` | `C71_bank_asset_supply_or_incentive_foc` | `{"evidence_source": "source_heuristic", "value": {}}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter07-a` | `C75_banker_sdf_yaml_sign_world` | `{"evidence_source": "source_heuristic", "value": {"rd": [-1]}}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter07-a` | `C76_old_banker_networth_law` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter07-a` | `C77_new_banker_entry_paper_bank_held_world` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |
| `bgs-branch-iter07-b` | `C71_bank_asset_supply_or_incentive_foc` | `{"evidence_source": "source_heuristic", "value": {}}` | `(LAMB_K-NU_K)*KB_Y*(q+kb) - KB_Y*nu_k*NU_K + KB_Y*LAMB_K*lamb_k = QB*BB_Y*((NU_B-lamb_b)*(qb+bb) + nu_b*NU_B) + NU_N*N_Y*(nu_n+n) + (lamb_cbl+NU_CBL)*cbl` |
| `bgs-branch-iter07-b` | `C75_banker_sdf_yaml_sign_world` | `{"evidence_source": "source_heuristic", "value": {"rd": [-1]}}` | `omeg*OM = -rd(-1)*OM + theta*NU_N*((1+MU)*nu_n + MU*mu)` |
| `bgs-branch-iter07-b` | `C76_old_banker_networth_law` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "cbl": [-1], "kb": [-1], "n": [-1], "q": [-1], "qb": [-1], "rd": [-1]}}` | `n*N_Y = theta/gamma*(RK*KB_Y*rk +(RK-R)*KB_Y*(q(-1) + kb(-1)) + RB*QB*BB_Y*rb + (RB-R)*QB*BB_Y*(qb(-1) + bb(-1)) + (R-RCBL)/Y*cbl(-1) - R*D_Y*rd(-1)+ n(-1)*R*N_Y) + nn*N_N` |
| `bgs-branch-iter07-b` | `C77_new_banker_entry_paper_bank_held_world` | `{"evidence_source": "source_heuristic", "value": {"bb": [-1], "kb": [-1], "q": [-1], "qb": [-1]}}` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` |

## Interpretation

The evidence supports the local algebra route for C.71 and C.76 under explicit branch conventions.
It does not promote the full banking block. The timing evidence remains source-heuristic because
Dynare JSON incidence is not available in these artifacts.

## Remaining Blockers

- Dynare JSON incidence is unavailable; timing classification remains source-heuristic.
- No steady-state/calibration admission was run.
- No OBC runtime semantics were validated.
- No state-space measurement ordering or raw-data likelihood contract has been admitted.
