# D58 Close Record

Date: 2026-06-21

## Verdict

```text
CLOSED_BLOCKED_WITH_DUAL_REDUCED_BRIDGES_AND_COMPLETE_D58M_D58N_ACTIVE_RETEST_MAP
```

## Objective Status

D58 was authorized to debug toward a final Dynare-pydsge matched BGS model or
produce a precise resolved-or-blocked report. The full match did not pass. The
block produced precise reduced bridges and a complete one-at-a-time active
retest map for the six missing pydsge-prior dimensions from both the
consolidated D58-K bridge and the D58-M source-`pac` bridge.

This close record supersedes the earlier D58-L close. That close was premature
because D58-M fixed source-calibration probes and D58-N source-`pac`
active-restoration retests remained safe, in-contract nodes.

```text
full_54_parameter_surface = blocked
fit_best_package_local_reduced_surface = d58k_w48_lcbl_low_pac050_m4cov
source_pac_package_local_reduced_surface = d58m_w48_pac_source1_m4cov
```

## Reduced Bridges

| field | fit-best bridge | source-`pac` bridge |
| --- | --- | --- |
| mod | `local_inputs/d58k_w48_lcbl_low_pac050_m4cov.mod` | `local_inputs/d58m_w48_pac_source1_m4cov.mod` |
| mode | `local_inputs/d58k_w48_lcbl_low_pac050_m4cov/Output/d58k_w48_lcbl_low_pac050_m4cov_mode.mat` | `local_inputs/d58m_w48_pac_source1_m4cov/Output/d58m_w48_pac_source1_m4cov_mode.mat` |
| active parameters | 48 | 48 |
| diagnostic fixed values | `lamb_cbl=0.1000000047150561`, `pac=0.50` | `lamb_cbl=0.1000000047150561`, `pac=1.0` |
| mode vector | `48/48` finite | `48/48` finite |
| Hessian/covariance | `2304/2304` finite | `2304/2304` finite |
| Cholesky | pass | pass |
| minimum eigenvalue | `0.7180966774` | `0.6728457188` |
| objective | `1034.2685315505` | `1043.7962509080` |
| MH40 mechanics | pass: `40 x 48`, finite draws/log posterior, `38/40` accepted | pass: `40 x 48`, finite draws/log posterior, `38/40` accepted |

`d58m_w48_pac_source1_m4cov` is numerically identical to the earlier
`d58_w48_ablate_lcbl_m4cov`; D58-M revalidated it as the source-`pac`
low-`lamb_cbl` bridge and added MH40 mechanics evidence.

## Failed Active Restorations

| parameter | latest source-`pac` retest | failure class |
| --- | --- | --- |
| `phi_y` | `d58n_phiy_m4cov` | lower-bound nonfinite Hessian; `phi_y=0.0010000542`, `hh=2304/2401` |
| `LEV` | `d58n_lev_m4cov` | finite but non-PD; min eigenvalue `-428.3779036453`, `LEV`/`mean_term_spread` direction |
| `rho_g` | `d58n_rhog_m4cov` | finite but non-PD; min eigenvalue `-8.8165211580`, diffuse spread/utility direction |
| `lamb_cbl` | `d58n_lcbl_m4cov` | lower-bound nonfinite Hessian; `lamb_cbl=0.1000000045`, `hh=2304/2401` |
| `theta` | `d58n_theta_m4cov` | nonfinite Hessian; `theta=0.9456770783`, `hh=2304/2401` |
| `pac` | `d58n_pac_m4cov` | lower-bound nonfinite Hessian; `pac=0.1000002641`, `hh=2304/2401` |

The first D58-N build used names too long for Dynare. That was a runner-level
filename blocker and was repaired by rebuilding short-name variants; it is not
a model failure.

## Decision Table

| decision | primary criterion status | veto diagnostic status | main uncertainty | next justified action | not concluded |
| --- | --- | --- | --- | --- | --- |
| full 54 match | fail | finite/PD fails for all six active restorations from the current reduced bridges | whether source/code mapping, timing, normalization, or prior-support translation is wrong | source/code alignment repair, not more blind optimizer runs | no final BGS model or equivalence |
| fit-best W48 diagnostic bridge | pass with limits | no source edits; MH40 only | bridge fixes `pac=0.50`, away from source calibration | use only as diagnostic surface and document restrictions | no posterior validity or convergence |
| source-`pac` W48 diagnostic bridge | pass with limits | no source edits; MH40 only | bridge still fixes low `lamb_cbl` and omits four active dimensions | use for source-faithful diagnostic comparisons | no posterior validity or convergence |
| continue D58 optimizer branching | stop | D58-M/D58-N safe nodes exhausted; active restorations still fail | coupled restoration could exist but lacks current source/equation justification | require a new source-backed D59 repair plan before more runtime | no claim that all possible repairs are impossible |

## Run Manifest

| field | value |
| --- | --- |
| git commit | N/A; worktree has uncommitted/user changes |
| environment | local Dynare/Octave via `/usr/bin/octave` and `/usr/bin/dynare-preprocessor` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d58_full_surface_convergence_debugging_2026_06_21/` |
| main plan | `docs/plans/bgs_d58_full_surface_convergence_debugging_plan_2026_06_21.md` |
| progress ledger | `progress_ledger.md` |
| gap ledger | `d58_gap_ledger.md` |
| senior readout | `senior_pi_readout_d58.md` |
| D58-J result | `d58j_lev_spread_result.md` |
| D58-K result | `d58k_consolidation_result.md` |
| D58-L result | `d58l_consolidated_base_retest_result.md` |
| D58-M result | `d58m_d58n_continuation_result.md` |
| key fit-best mode | `local_inputs/d58k_w48_lcbl_low_pac050_m4cov/Output/d58k_w48_lcbl_low_pac050_m4cov_mode.mat` |
| key source-`pac` mode | `local_inputs/d58m_w48_pac_source1_m4cov/Output/d58m_w48_pac_source1_m4cov_mode.mat` |
| key fit-best tiny chain | `local_inputs/d58k_w48_lcbl_low_pac050_mh40/metropolis/d58k_w48_lcbl_low_pac050_mh40_mh1_blck1.mat` |
| key source-`pac` tiny chain | `local_inputs/d58m_w48_pac_source1_mh40/metropolis/d58m_w48_pac_source1_mh40_mh1_blck1.mat` |
| random seed | Dynare default; not promoted |
| wall time | continuation ran bounded D58-M/D58-N diagnostics; exact per-node runtimes in `run/*_stage_summary.*` |

## Non-Claims

No posterior validity, convergence, final BGS model, pydsge-Dynare equivalence,
shock extraction, counterfactual, or QE/CBL headline claim is made.
