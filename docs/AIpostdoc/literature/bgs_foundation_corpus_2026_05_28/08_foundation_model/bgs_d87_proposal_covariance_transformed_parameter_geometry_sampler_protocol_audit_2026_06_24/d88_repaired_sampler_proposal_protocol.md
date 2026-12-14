# D88 Repaired Sampler/Proposal Protocol

Date: 2026-06-24

## Verdict

```text
D88_REPAIRED_SAMPLER_PROPOSAL_PROTOCOL_READY_WITH_SYNTAX_PREFLIGHT
```

D87 supports a bounded D88 sampler/proposal repair protocol. It does not
support another blind longer two-chain RWMH run.

## Why D88 Is Needed

D86 showed that both H2 and H3 paper-zero candidates are runnable and finite
under the D85 `lyapunov_db` repair, but MH4000 failed broad split-Rhat:

| candidate | raw max split-Rhat | raw Rhat > 1.1 | acceptance |
| --- | ---: | ---: | --- |
| H2 | `1.8773` | `26/45` | `0.43275-0.44125` |
| H3 | `1.8769` | `27/45` | `0.41000-0.43350` |

D87 then whitened the split-chain geometry using the mode covariance. The
block remains visible in proposal-covariance eigendirections:

| candidate | covariance condition | whitened max Rhat | whitened Rhat > 1.1 | leading blocked directions |
| --- | ---: | ---: | ---: | --- |
| H2 | `9.9148e5` | `1.5156` | `6` | `LEV/phiss/mean_l`, `phi_pi/i_p/rho_r`, `kap_tau/i_w/rho_r` |
| H3 | `8.6344e5` | `1.7553` | `5` | `e_u/phi_pi/LEV/rho_u`, `mean_l/phiss`, `rho_r/e_lk/theta` |

This is not a simple runtime problem, not a stale-file problem, and not just a
burn-in accounting problem. It is a sampler/proposal geometry problem or a
posterior weak-identification/multiridge problem.

## Dynare Source Evidence

D87 read installed Dynare source, not documentation guesses:

| source fact | evidence |
| --- | --- |
| RWMH blocks start from perturbed mode draws | `posterior_sampler_initialization.m` lines near 200 and `metropolis_hastings_initialization.m` near 126 use `rand_multivariate_normal(transpose(xparam1), d * options_.mh_init_scale, npar)` |
| block seeds are independent by block index | `posterior_sampler_initialization.m` near 288 and `metropolis_hastings_initialization.m` near 207 call `set_dynare_seed(... seed+j)` |
| RWMH uses Cholesky-scaled proposal covariance | `posterior_sampler_core.m` near 114 stores `d*diag(bayestopt_.jscale)` |
| TaRB-MH exists and randomizes parameter blocks | `posterior_sampler_iteration.m` near 79 draws random blocks using `new_block_probability` |
| slice sampler exists and can use rotated mode/covariance starts | `check_posterior_sampler_options.m` near 224-300 exposes `slice`, `rotated`, `slice_initialize_with_mode`, and `initial_step_size` |

The installed command-line `dynare` executable was not found in PATH during
D87; D86 runners used Octave with Dynare paths directly. Therefore D88 must
start with a package-local parser/syntax probe before sampler runtime.

## D88 Evidence Contract

| field | contract |
| --- | --- |
| question | Which bounded Dynare sampler/proposal protocol, if any, improves H2/H3 convergence diagnostics relative to D86F without crossing posterior-claim boundaries? |
| baseline | D86F H2/H3 MH4000, two-chain RWMH, `mh_jscale=0.15`, `mh_drop=0`, finite but raw/whitened Rhat blocked |
| primary pass criterion | A protocol writes fresh finite artifacts for H2 and H3, improves raw and whitened split-Rhat materially versus D86F, and has a clear longer-run gate if it still does not pass |
| readiness criterion | H2 and H3 raw split-Rhat max `<=1.1`, no whitened eigendirection Rhat `>1.1`, all sampled draws/log posteriors finite, no degenerate acceptance/sticking, and diagnostics documented |
| veto diagnostics | parser failure for sampler options; nonfinite samples or log posteriors; stale artifacts; acceptance degeneracy; worse broad Rhat; source/model/data edits; unbounded MCMC; model choice from failed convergence |
| explanatory diagnostics | raw Rhat, whitened eigendirection Rhat, acceptance, chain starts/finals, top offender traces, bound proximity, log-posterior ranges, runtime return codes |
| nonclaims | no posterior validity, H2/H3 model choice, economic analysis, final code/doc, full 54-row model, shock extraction, counterfactual, QE headline, or final BGS truth unless later gates pass |

## Stage D88-A: Syntax And Parser Probe

Before any meaningful sampler runtime, create package-local H2/H3 probes with
small `mh_replic` only to prove Dynare accepts the option syntax under the
same Octave/Dynare runner style as D86.

Probe variants:

| probe | purpose | candidate syntax to test |
| --- | --- | --- |
| RWMH student | heavier-tailed proposal, same global random walk | `posterior_sampler_options=(posterior_sampling_method=random_walk_metropolis_hastings,proposal_distribution=rand_multivariate_student,student_degrees_of_freedom=5)` |
| TaRB-MH | local random-block updates for ill-conditioned ridges | `posterior_sampler_options=(posterior_sampling_method=tailored_random_block_metropolis_hastings,proposal_distribution=rand_multivariate_normal,new_block_probability=0.25,mode_compute=4)` |
| rotated slice | coordinate-wise/rotated alternative for ridges | `posterior_sampler_options=(posterior_sampling_method=slice,rotated=1,slice_initialize_with_mode=1,initial_step_size=0.4)` |

D88-A pass:

- H2 and H3 parser return code `0` for a variant.
- Fresh small chain/result artifacts are written or the failure is classified
  as syntax/runtime unsupported.
- No posterior interpretation.

If the exact syntax above fails, D88 may inspect generated option parsing and
try at most two package-local syntax repairs per sampler family. If all fail,
close the family as `D88_SAMPLER_OPTION_SYNTAX_BLOCKED`.

## Stage D88-B: Bounded Finite-Chain Discrimination

For every sampler family passing D88-A, run H2 and H3 with a small but
diagnostic budget:

| setting | value |
| --- | --- |
| candidates | H2 and H3 D86F definitions only |
| chains | `mh_nblocks=4` where supported |
| draws | `mh_replic=1200` |
| burn-in accounting | preserve raw chains; compute diagnostics at full, drop 25 percent, and drop 50 percent |
| baseline comparator | D86F and D86G metrics |
| primary metrics | raw split-Rhat and whitened eigendirection Rhat |
| secondary metrics | acceptance, finite counts, log-posterior range, trace shape for D86G offenders |

D88-B can nominate a branch only if:

- both H2 and H3 are finite;
- raw max Rhat improves by at least 20 percent versus D86F for both candidates,
  or whitened max Rhat falls below `1.2` for both candidates;
- no new broad offender class appears;
- acceptance/sticking is not degenerate.

Nomination is not posterior readiness.

## Stage D88-C: One Longer Nominated Branch

Only if D88-B nominates a branch, run one longer bounded diagnostic:

| setting | value |
| --- | --- |
| chains | `4` |
| draws | `6000` per chain |
| burn-in accounting | predeclared full, drop 25 percent, drop 50 percent |
| diagnostics | raw Rhat, whitened Rhat, finite counts, acceptance, ESS if available, offender trace summaries |

D88-C pass:

```text
D88_H2_H3_POSTERIOR_PROTOCOL_DIAGNOSTIC_PASS_WITH_NONCLAIMS
```

only if the readiness criterion above passes. If finite but still blocked,
close as:

```text
D88_FINITE_BUT_POSTERIOR_GEOMETRY_REMAINS_BLOCKED
```

and report whether the block looks sampler-specific or model-identification
specific.

## Explicitly Forbidden In D88

- Editing source YAML, data, or source model files.
- Editing installed Dynare source.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction, historical decomposition, or counterfactual runtime.
- H2/H3 model choice from failed Rhat.
- Economic comparison before posterior diagnostics pass.
- Treating a syntax probe or finite chain as posterior validity.

## Handoff

D88 should be a runtime/debugging phase, not a report-only phase. The first
artifact should be a D88 plan with this protocol copied into the evidence
contract, followed by a package-local sampler-option parser probe.
