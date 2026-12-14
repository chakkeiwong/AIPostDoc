# Phase 10a Round 8: C.57 Source-Definition Witness Audit

Date: 2026-05-17T00:37:43+05:00
Status: source survey plus local algebra; no final typo claim.

## Research Question

Can the C.57 `h gamma` versus `h/gamma` fork be resolved automatically from local source witnesses?

## Paper Witnesses

- C.52 witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/household_page54_c52_c56.png`; local reading is `h/gamma habit convention in Euler coefficients`.
- C.57 witness: `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/real_side_page55_c57_c68.png`; local reading is `h gamma in the paper MRS expression`.

## YAML Witness Survey

| Line | YAML text |
| ---: | --- |
| 27 | `    ~ c_r   = (h/gamma)/(1+h/gamma)*c_r(-1) + (1/(1+h/gamma))*c_r(1) +((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(l_r-l_r(1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u)` |
| 29 | `    ~ wh    = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r` |
| 30 | `    ~ wh    = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m` |
| 93 | `    ~ cf_r   = (h/gamma)/(1+h/gamma)*cf_r(-1) + (1/(1+h/gamma))*cf_r(+1) +((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lf_r-lf_r(1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(rrf+u)` |
| 95 | `    ~ wf    = 1/(1-h/gamma)*(cf_r-h/gamma*cf_r(-1)) + sig_l*lf_r` |
| 96 | `    ~ wf    = 1/(1-h/gamma)*(cf_h2m-h/gamma*cf_h2m(-1)) + sig_l*lf_h2m` |

## Candidate Branch Survey

| Branch | Tag | Source Equation |
| --- | --- | --- |
| `bgs-branch-iter07-a` | `C52_consumption_euler_ricardian` | `c_r = (h/gamma)/(1+h/gamma)*c_r(-1) + (1/(1+h/gamma))*c_r(+1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(l_r-l_r(+1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u)` |
| `bgs-branch-iter07-a` | `C57_wage_mrs_ricardian` | `wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r` |
| `bgs-branch-iter07-a` | `C57_wage_mrs_h2m` | `wh = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m` |
| `bgs-branch-iter07-b` | `C52_consumption_euler_ricardian` | `c_r = (h/gamma)/(1+h/gamma)*c_r(-1) + (1/(1+h/gamma))*c_r(+1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(l_r-l_r(+1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(r-Pi(+1)+u)` |
| `bgs-branch-iter07-b` | `C57_wage_mrs_ricardian` | `wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r` |
| `bgs-branch-iter07-b` | `C57_wage_mrs_h2m` | `wh = 1/(1-h/gamma)*(c_h2m-h/gamma*c_h2m(-1)) + sig_l*l_h2m` |
| `bgs-branch-iter07-b` | `F8_flexible_consumption_euler_ricardian` | `cf_r = (h/gamma)/(1+h/gamma)*cf_r(-1) + (1/(1+h/gamma))*cf_r(+1) + ((sig_c-1)*c_2/(sig_c*(1+h/gamma)))*(lf_r-lf_r(+1)) - (1-h/gamma)/(sig_c*(1+h/gamma))*(rrf+u)` |
| `bgs-branch-iter07-b` | `F10_flexible_wage_mrs_ricardian` | `wf = 1/(1-h/gamma)*(cf_r-h/gamma*cf_r(-1)) + sig_l*lf_r` |
| `bgs-branch-iter07-b` | `F11_flexible_wage_mrs_h2m` | `wf = 1/(1-h/gamma)*(cf_h2m-h/gamma*cf_h2m(-1)) + sig_l*lf_h2m` |

## Hypothesis Tree

| Hypothesis | Status | Statement | Limitation |
| --- | --- | --- | --- |
| `C57-TYPO-HGAMMA` | `strong_survivor_not_final_typo_claim` | The C.57 paper expression should use h/gamma, matching C.52, YAML, and diagnostic branch equations. | Needs source-level author or TeX witness before final typo claim. |
| `C57-ALTERNATE-VARIABLE-NORMALIZATION` | `survives_as_review_debt` | C.57 may use a separately normalized consumption variable that makes h gamma coherent while C.52/YAML use h/gamma. | No local source witness found in YAML or diagnostic branches for this distinction. |
| `C57-DEGENERATE-GAMMA-ONE` | `rejected_as_general_solution` | If gamma=1, h gamma and h/gamma coincide. | Not a general BGS solution because gamma is used as a growth-normalization parameter. |
| `C57-OCR-ONLY-ERROR` | `weak_survivor_pending_manual_visual_review` | The h gamma reading may be an OCR/text extraction artifact. | Rendered crop and extracted text both keep C.57 as a distinct witness requiring manual review. |

## Interpretation

The local source survey strengthens the `C57-TYPO-HGAMMA` branch because all durable implementation
witnesses found in YAML and candidate `.mod` files use `h/gamma`. The mathematically honest status
is still `strong typo candidate`, not a final correction, because an alternate variable definition
or original source TeX witness has not been ruled out.
