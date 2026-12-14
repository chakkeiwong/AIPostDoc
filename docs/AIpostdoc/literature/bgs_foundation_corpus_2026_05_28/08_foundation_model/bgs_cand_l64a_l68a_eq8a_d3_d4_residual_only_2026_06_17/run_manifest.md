# Run Manifest

Date: 2026-06-17/18 Asia/Hong Kong

## Identity

| field | value |
| --- | --- |
| git commit | `d2104e7` |
| timestamp | `2026-06-18T00:12:29+08:00` |
| plan | `docs/plans/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_plan_2026_06_17.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/` |

## Environment

| field | value |
| --- | --- |
| Octave | GNU Octave 6.4.0 |
| Dynare package | `5.0-1build1` |
| Dynare runtime log version | 5.0 |
| command route | Octave `--eval` adding `/usr/lib/dynare/matlab` |
| CPU/GPU | CPU-only residual/runtime entry; GPU not applicable |
| seeds | N/A |
| data | N/A |

## Command Results

```text
file	parser_exit	resid_exit
cand_l64a_l68a_eq8a_zero.mod	0	0
cand_l64a_l68a_eq8a_probe_l64.mod	0	0
cand_l64a_l68a_eq8a_probe_l68.mod	0	0
cand_l64a_l68a_eq8a_probe_eq8.mod	0	0
cand_l64a_l68a_eq8a_probe_guard.mod	0	0
```

## Key Artifact Hashes

```text
a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c  D0-D2 source candidate
0e4c4e81f4013149d963677a8ddc030df8131a0de657ae33abf5fefdd66ed658  run/cand_l64a_l68a_eq8a_zero.mod
85d83adb5162b426be7d6a710d88a294de1c7ba66aa596547d53b9102186b264  run/cand_l64a_l68a_eq8a_probe_l64.mod
2d757ee0b6063d598a33ffcd87b17ee2e5b810b897aea39b2f392e0cee3f28e9  run/cand_l64a_l68a_eq8a_probe_l68.mod
fbd60c2d0a61246763ff783e42eb71cadf84ad9d1784fa1ac9a6de3a0481c79e  run/cand_l64a_l68a_eq8a_probe_eq8.mod
74847773628b8a91fbf175a65bc8ee412e3f0d94a2573742aa5377323ee31c35  run/cand_l64a_l68a_eq8a_probe_guard.mod
0e39afc7815ce0132ece749d04c9cbb53694070895d6ccebc2cc269498156ecf  run/residual_summary.tsv
5a0d77a4db62074591fefcb185cef68263eb726c6f1db8a5fc813e3209a92a4b  run/residual_signature_matrix.tsv
789ddb9f5ab6312e018898da48dff09fa43d14e11b115bc6aa51b35ccc937e50  run/raw_residuals.tsv
95d95aded2c5020e4d5c1fc5ba3d19f08094b6bf004c8f2ea8c58ec7976226e1  run/command_results.tsv
```

## Generated Runtime Artifacts

Dynare generated MATLAB package directories and `Output/*_results.mat` files for each residual-only
run. These are byproducts of Dynare runtime entry, not simulation or estimation outputs.

## Forbidden Commands Not Run

```text
NO_STEADY
NO_CHECK
NO_MODEL_DIAGNOSTICS
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_OBC_OR_ZLB_METHOD_RUN
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_GENERATION
NO_BRANCH_DEMOTION
```

