# Run Manifest

Date: 2026-06-17

## Identity

| field | value |
| --- | --- |
| git commit | `d2104e7` |
| timestamp | `2026-06-17T23:47:54+08:00` |
| host/kernel | `Linux DESKTOP-O4SCJCJ 6.6.87.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 5 18:30:46 UTC 2025 x86_64 x86_64 x86_64 GNU/Linux` |
| plan | `docs/plans/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_plan_2026_06_17.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/` |

## Candidate

| field | value |
| --- | --- |
| candidate | `cand_l64a_l68a_eq8a` |
| branch vector | `L64-A,L68-A,EQ8-A` |
| target status | planning-leading only |
| source file hash | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| isolated copy hash | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |

## Command Actually Run

Working directory:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/
```

Command:

```bash
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a.mod onlyjson json=parse notime
```

Exit code:

```text
0
```

## Environment

| field | value |
| --- | --- |
| preprocessor path | `/usr/bin/dynare-preprocessor` |
| Dynare package version | `5.0-1build1` |
| CPU/GPU | CPU-only parser/preprocessor action; GPU not applicable |
| seeds | N/A |
| data version | N/A |
| random draws | N/A |

## Output Artifacts

| artifact | sha256/status |
| --- | --- |
| `run/cand_l64a_l68a_eq8a.mod` | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| `run/cand_l64a_l68a_eq8a/model/json/modfile.json` | `84f9988b6ac92a707cb9b8cfa5921398eb135da3373f94ef29b6bd02130e3d25` |
| `run/logs/cand_l64a_l68a_eq8a_parser_stdout.log` | `0a60e414ed8231c99b8bcffc3f0e2638ba82a315895c816108628dbb58fa5a8c` |
| `run/logs/cand_l64a_l68a_eq8a_parser_stderr.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

## Forbidden Commands Not Run

```text
NO_RESID
NO_STEADY
NO_CHECK
NO_MODEL_DIAGNOSTICS
NO_OCTAVE_DYNARE_SOLVER_SESSION
NO_OBC_OR_ZLB_METHOD_RUN
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_GENERATION
```

