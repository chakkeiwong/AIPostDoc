# D87 Phase Close Record

Date: 2026-06-24

## Verdict

```text
D87_AUDIT_SUPPORTS_D88_STAGED_RESTART_AND_ALTERNATIVE_SAMPLER_PROTOCOL
D88_REPAIRED_SAMPLER_PROPOSAL_PROTOCOL_READY_WITH_SYNTAX_PREFLIGHT
```

D87 reached a source/code/runtime-evidence-backed phase close. It did not
establish posterior convergence or H2/H3 model choice.

## What Changed

D87 converted the D86 broad split-Rhat block into a concrete sampler/proposal
geometry diagnosis. The D86F chains are finite and have plausible acceptance,
but the remaining convergence failure is still visible after projecting and
whitening by the mode covariance. The proposal covariance is positive definite
but extremely ill-conditioned.

No new MCMC was run. No source YAML, source data, source model, or installed
Dynare source was edited.

## Main Evidence

| artifact | role |
| --- | --- |
| `run/d87_geometry_and_sampler_source_audit.py` | read-only D86 final-chain and Dynare-source audit |
| `run/d87_geometry_and_sampler_source_audit_result.json` | full result manifest |
| `run/d87_raw_parameter_diagnostics.tsv` | raw parameter split-Rhat and chain-gap diagnostics |
| `run/d87_covariance_eigendirection_diagnostics.tsv` | proposal-covariance eigendirection and whitened Rhat diagnostics |
| `run/d87_offender_prior_and_geometry.tsv` | D86G offender prior/support and geometry table |
| `run/d87_dynare_sampler_source_audit.tsv` | installed Dynare source evidence |
| `node_cards/d87_node_001_geometry_and_sampler_source_audit.md` | compact node result |
| `d88_repaired_sampler_proposal_protocol.md` | next executable protocol |

## Key Diagnostics

| candidate | raw max Rhat | raw >1.1 | whitened max Rhat | whitened >1.1 | covariance condition | acceptance |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| H2 | `1.8773` | `26/45` | `1.5156` | `6/45` | `9.9148e5` | `0.43275-0.44125` |
| H3 | `1.8769` | `27/45` | `1.7553` | `5/45` | `8.6344e5` | `0.41000-0.43350` |

Leading whitened blocks:

| candidate | leading blocked eigendirections |
| --- | --- |
| H2 | `LEV/phiss/mean_l`, `phi_pi/i_p/rho_r`, `kap_tau/i_w/rho_r` |
| H3 | `e_u/phi_pi/LEV/rho_u`, `mean_l/phiss`, `rho_r/e_lk/theta` |

## Interpretation

D86 was not merely too short in a way that justifies blind lengthening. D87
shows a persistent low-dimensional geometry block inside a high-dimensional
ill-conditioned proposal surface. Because the block is visible after whitening,
the next legitimate move is to test sampler/proposal alternatives that are
source-supported in installed Dynare:

1. multi-start/more-chain RWMH as a control;
2. tailored random block MH for local ridge movement;
3. rotated slice as a coordinate/rotated alternative;
4. heavy-tailed RWMH as a proposal-tail diagnostic.

D88 must begin with syntax/parser probes because the installed command-line
`dynare` executable is not on PATH in this environment; prior runs use
Octave/Dynare path invocation.

## Nonclaims

```text
No posterior convergence.
No posterior validity.
No H2/H3 model selection.
No economic comparison.
No full active 54-row BGS model.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth claim.
No overall project completion claim.
```

## Required Next Frontier

```text
D88_STAGED_SAMPLER_OPTION_SYNTAX_AND_BOUNDED_PROTOCOL_DEBUG
```

The next run should execute the D88 protocol, not rerun D86 with a longer
two-chain RWMH ladder.
