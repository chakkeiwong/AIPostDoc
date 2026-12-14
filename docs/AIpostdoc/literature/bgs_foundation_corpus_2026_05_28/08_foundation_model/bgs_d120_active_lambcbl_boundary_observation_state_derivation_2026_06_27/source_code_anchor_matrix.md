# D120 Source/Code Anchor Matrix

Date: 2026-06-27

## Purpose

This matrix preserves the source/code facts that constrain any future active
`lamb_cbl` repair. It separates three claims that must not be conflated:

1. BGS gives `lambda_CBL` an economic role in the bank incentive constraint.
2. Local runtime/profile evidence says active `lamb_cbl` is boundary-prone or
   weakly identified in the reconstructed surface.
3. Neither fact proves the true economic CBL/liquidity effect is zero.

## Anchor Rows

| anchor id | source | local location | content | implication for D120 |
| --- | --- | --- | --- | --- |
| D120-PAPER-01 | BGS paper main text | `04_text_extracts/bgs_qe_primary_pdftotext.txt:331-400` | BGS adds emergency liquidity injections to bank net worth and writes the bank incentive constraint with `-lambda_CBL L_t^q`. The surrounding prose says larger `lambda_CBL` makes liquidity injections more effective at preventing fire sales. | Active `lamb_cbl` is economically meaningful; it cannot be silently deleted or treated as a pure nuisance parameter. |
| D120-PAPER-02 | BGS estimation discussion | `04_text_extracts/bgs_qe_primary_pdftotext.txt:850-853` | BGS states that `lambda_CBL=0` means liquidity injections have no effect, uses a wide prior, and reports the estimate `0.149` as low. | Boundary/low values are source-plausible, but they are not proof that the true CBL effect is zero. |
| D120-PAPER-03 | BGS Appendix C.71 | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3165-3205` | The CBL term in the linearized bank-incentive row uses absolute deviations because steady-state central-bank liquidity is zero; the paper says the shadow value of central-bank liquidity can be omitted from the rest of equilibrium dynamics. | Ordinary log-linear/interior-parameter intuition is fragile. Any active repair must state how zero-steady-state absolute deviations and omitted shadow-value dynamics are handled. |
| D120-PAPER-04 | BGS robustness appendix | `04_text_extracts/bgs_qe_primary_pdftotext.txt:4488-4505` | When balance-sheet observables/processes are excluded, BGS also excludes `lambda_cbl` and does not consider CBL provision because it lacks independent identification. | The paper itself ties `lambda_cbl` identification to the CBL observation/state contract. |
| D120-YAML-01 | BGS source YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml:56` | The incentive row contains `(lamb_cbl+NU_CBL)*cbl`. | `lamb_cbl` is not alone; it enters jointly with derived `NU_CBL` and the CBL state. |
| D120-YAML-02 | BGS source YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml:66` | The old-bank net-worth law includes `(R-RCBL)/Y*cbl(-1)`. | Zeroing the contemporaneous incentive effect does not automatically remove all CBL bank dynamics. |
| D120-YAML-03 | BGS source YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml:133,155` | `cbl = rho_cbl*cbl(-1)+e_cbl` and observable `CBL : 0 + cbl`. | CBL remains an observed state process unless the observation/state contract is explicitly changed. |
| D120-YAML-04 | BGS source YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml:204,230` | `NU_CBL` is a function of `lamb_cbl`, `rho_cbl`, `MU`, `OM`, and `R`; source calibration sets `lamb_cbl: 2`. | Active repair must address the `lamb_cbl`/`NU_CBL` coupling, not only the scalar prior support. |
| D120-D83-01 | D83 derivation note | `bgs_d83_d86.../d83_cbl_derivation_note.md:11-42` | D83 derives `C_incentive = lamb_cbl + NU_CBL` and shows `C_incentive(lamb_cbl=0)` is generally nonzero because `NU_CBL` remains. | Setting only `lamb_cbl=0` is not a source-faithful paper-zero repair. |
| D120-D83-02 | D83 derivation note | `bgs_d83_d86.../d83_cbl_derivation_note.md:44-67` | D83 separately identifies the lagged CBL net-worth cashflow and the CBL state/measurement equations. | CBL repair must track cashflow, state, and measurement, not only the contemporaneous incentive coefficient. |
| D120-D83-03 | D83-D86 report | `bgs_d83_d86.../final_report_d83_d86.md:41-78` | D83-D86 tested H1/H2/H3: H1 is not paper-zero; H2/H3 are source-backed paper-zero candidates but blocked before usable mode/replay artifacts. | D120 may cite H1/H2/H3 as previously tested and blocked, but cannot use them as active repair evidence. |
| D120-D89-01 | D89 CBL-zero audit | `bgs_d89.../run/d89_cbl_zero_algebra_audit.tsv` | H2 zeroes the contemporaneous bank-incentive CBL coefficient but leaves lagged CBL cashflow, CBL state, and CBL observable active. H3 also zeroes lagged CBL cashflow but still leaves CBL state/observable active. | Prior paper-zero branches did not remove the observation/state identification problem; a new repair must be explicit about the CBL observation/state contract. |
| D120-D89-02 | D89 phase close | `bgs_d89.../d89_phase_close_record.md` | D89 interprets H2/H3 as weak-identification/nonidentification evidence and recommends returning to D75-D unless a source-backed observation/state repair is derived. | More sampler branching on H2/H3 is not legitimate without a new source/model hypothesis. |
| D120-D115-01 | D115-B1 source-geometry audit | `bgs_d115.../node_cards/d115_node_b1_lamb_cbl_source_geometry_audit.md` | Active estimation collapsed near lower support and nonfinite Hessian behavior localized to `lamb_cbl`; D76 removed `lamb_cbl` from the 45-row restricted surface. | The active blocker is localized and repeated; D120 must not reopen it as an ordinary unconstrained parameter. |
| D120-D115-02 | D115-B2 profile | `bgs_d115.../run/d115_lane_b_lamb_cbl_conditional_profile.tsv` | Conditional profile is best at `1e-6`; `0.149` is lower by about `0.74`, `1.0` by about `5.18`, and `20` by about `190.29`. | The conditional likelihood surface prefers the boundary over the fixed-low value and prior center, but this is not a full posterior or model-choice result. |
| D120-D115-03 | D115-B6b shock-updated profile | `bgs_d115.../run/d115_lane_b6b_shock_updated_lamb_cbl_profile.tsv` | Shock-updated conditional profile is again best at `1e-6`; `0.149` is lower by about `0.82`, `1.0` by about `5.71`, and `20` by about `199.51`. | Boundary preference survives one important shock-block update. |
| D120-D34-01 | D34 CBL proxy contract | `bgs_d34.../cbl_financial_channel_proxy_contract.md` | Direct CBL shock checks predeclare local signs for `cbl`, `qe_all`, `mu`, `n`, and `lev`, but state these are internal local proxies only. | Local signs can support mechanism sanity checks only; they cannot validate CBL policy effects or posterior/counterfactual claims. |
| D120-D34-02 | D34 close record | `bgs_d34.../d34_close_record.md` | D34 passes local direct QE/CBL sign/measurement reuse with limits and explicitly forbids final BGS correctness, branch truth, and headline claims. | Future D120 runtime nominations must remain pre-posterior mechanism diagnostics unless a separate posterior/counterfactual gate passes. |
| D120-D118-01 | D118 decision package | `bgs_d118.../active_lamb_cbl_model_design_decision_package.md` | D118 accepts the restricted fixed-low lane for D119 and keeps active `lamb_cbl` as a separate model-design lane. | D120 cannot contradict D118 by putting active `lamb_cbl` back into the main D119 lane. |

## Immediate Consequence

The closest source-backed repair problem is not "try another sampler for active
`lamb_cbl`." It is:

```text
Derive which CBL effect, cashflow, state, observable, and prior/support objects
remain active under each proposed active-lamb_cbl repair.
```

Any runtime node that skips this contract is a blind branch and should be
blocked.
