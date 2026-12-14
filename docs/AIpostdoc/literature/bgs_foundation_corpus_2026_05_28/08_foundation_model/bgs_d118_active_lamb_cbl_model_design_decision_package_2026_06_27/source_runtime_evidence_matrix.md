# D118 Source/Runtime Evidence Matrix For Active `lamb_cbl`

Date: 2026-06-27

## Evidence Rows

| evidence id | source | local anchor | content | implication |
| --- | --- | --- | --- | --- |
| D118-SRC-01 | BGS paper | `04_text_extracts/bgs_qe_primary_pdftotext.txt:331-400` | BGS introduces emergency liquidity injections `L_t^q`, adds them to the bank balance sheet, and places `-lambda_CBL L_t^q` in the bank incentive constraint. The paper states that larger `lambda_CBL` makes central-bank liquidity more effective at preventing fire sales. | `lamb_cbl` is economically meaningful in the paper; it cannot be deleted silently. |
| D118-SRC-02 | BGS paper | `04_text_extracts/bgs_qe_primary_pdftotext.txt:850-853` | The paper describes a wide prior for `lambda_CBL`, says `lambda_CBL=0` means liquidity injections have no effect, and reports the estimate `0.149` as low. | Boundary/near-zero behavior is source-plausible, but not proof that true liquidity effects are zero. |
| D118-SRC-03 | BGS paper appendix | `04_text_extracts/bgs_qe_primary_pdftotext.txt:3165-3205` | The C.71 log-linear bank-incentive row warns that the steady state of central-bank liquidity is zero, so `L_t^q` denotes absolute deviations rather than log deviations; the appendix also says the shadow value of central-bank liquidity can be omitted from the rest of equilibrium dynamics. | The CBL channel has a nonstandard zero-steady-state/absolute-deviation structure, which makes ordinary interior estimation fragile. |
| D118-SRC-04 | BGS paper appendix | `04_text_extracts/bgs_qe_primary_pdftotext.txt:4488-4505` | In a robustness setting without balance-sheet observables, the paper excludes parameters associated with the three balance-sheet processes as well as `lambda_cbl`; due to lack of independent identification, it does not consider CBL provision there. | The paper itself treats `lambda_cbl` as dependent on the CBL observation/modeling contract rather than universally identified. |
| D118-YAML-01 | BGS source YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml:56` | YAML bank incentive row contains `(lamb_cbl+NU_CBL)*cbl`. | Active `lamb_cbl` interacts with `NU_CBL` and the observed CBL state, not a stand-alone measurement-free scalar. |
| D118-YAML-02 | BGS source YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml:133,155,204,230,370` | YAML gives `cbl = rho_cbl*cbl(-1)+e_cbl`, measures `CBL : 0 + cbl`, sets source `lamb_cbl : 2`, defines `NU_CBL` as a function of `lamb_cbl`, and gives prior `lamb_cbl: [gamma,3.0,3.0]`. | The source file contains tension: source/default value `2` and wide prior center differ from paper-reported low posterior and local boundary profiles. |
| D118-RUN-01 | D65/D66 reports | `bgs_d65.../candidate_family_report_d65.md`; `bgs_d66.../final_finite_family_report_d66.md` | D64 low-support active probe moved to about `1e-6` and failed covariance with full nonfinite `lamb_cbl` Hessian row/column; D65/D66 classified active `lamb_cbl` as boundary/identification blocker. | Earlier Dynare evidence says active `lamb_cbl` is not a regular finite/PD interior parameter in the reconstructed surface. |
| D118-RUN-02 | D115-B1 | `d115_node_b1_lamb_cbl_source_geometry_audit.md` | D75 active estimation collapsed near lower support and D76 removed `lamb_cbl` from the 45-row restricted pydsge surface; source anchor is `(lamb_cbl+DYN_NU_CBL)*cbl`. | The pydsge-side reconstruction independently points to boundary/weak identification. |
| D118-RUN-03 | D115-B2 profile | `run/d115_lane_b_lamb_cbl_conditional_profile.tsv` | Conditional profile is best at `1e-6` with log probability `-1073.1974`; it worsens at `0.149` to `-1073.9403`, at `1.0` to `-1078.3794`, and at `20` to `-1263.4903`. | Conditional evidence favors the lower boundary, not the source prior center or source default. |
| D118-RUN-04 | D115-B6b shock-updated profile | `run/d115_lane_b6b_shock_updated_lamb_cbl_profile.tsv` | Under the shock update, conditional profile is again best at `1e-6` with log probability `-991.1979`; it worsens at `0.149` to `-992.0207`, at `1.0` to `-996.9128`, and at `20` to `-1190.7095`. | Boundary preference is stable to the shock-update candidate. |
| D118-RUN-05 | D89 CBL-zero audit | `bgs_d89.../d89_phase_close_record.md` | H2/H3 paper-zero variants zero bank-effect rows while the CBL observation/state contract remains active; D89 reports weak-identification/nonidentification evidence and recommends returning to the restricted protocol unless a source-backed CBL observation/state repair is derived. | More sampler branching is not justified without a new source/model observation-state contract. |
| D118-RUN-06 | D117 diagnostic repair | `bgs_d117.../d117_phase_close_record.md` | Walker-wise R-hat was demoted; Lane A and B16 passed repaired-contract preflights. D117 did not repair active `lamb_cbl`. | The sampler diagnostic blocker is repaired, but the `lamb_cbl` model-design blocker remains separate. |

## Evidence Synthesis

The paper says `lambda_CBL` is a real economic effect-scale parameter, but also
says zero means no CBL effect, reports a low estimate, uses a zero-steady-state
absolute-deviation CBL term, and excludes `lambda_cbl` when the CBL balance-sheet
contract is absent. The source YAML keeps a wide prior/default value and couples
`lamb_cbl` through `NU_CBL`, the CBL AR(1), and the observed CBL series.

The runtime evidence repeatedly says the current reconstructed active parameter
is boundary or weakly identified:

| profile | best boundary value | log probability at boundary | log probability at `0.149` | boundary minus `0.149` | boundary minus `1.0` |
| --- | ---: | ---: | ---: | ---: | ---: |
| D115-B2 | `1e-6` | `-1073.1974` | `-1073.9403` | `0.7429` | `5.1820` |
| D115-B6b | `1e-6` | `-991.1979` | `-992.0207` | `0.8228` | `5.7149` |

These are conditional profiles, not posterior validity. But combined with D64's
full nonfinite Hessian row/column and D89's CBL observation-state warning, they
are enough to reject active `lamb_cbl` as an ordinary main-lane interior
parameter for the next posterior protocol.
