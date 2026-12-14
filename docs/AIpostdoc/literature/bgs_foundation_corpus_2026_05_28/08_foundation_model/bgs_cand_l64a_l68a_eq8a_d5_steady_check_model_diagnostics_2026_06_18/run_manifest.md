# Run Manifest: BGS cand_l64a_l68a_eq8a D5

Date: 2026-06-18

| field | value |
| --- | --- |
| git commit | `d2104e73a90fbebaabb2df295fddd7a1ff59831c` |
| plan | `docs/plans/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_plan_2026_06_18.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18/` |
| machine time zone | `Asia/Hong_Kong` |
| Octave | `GNU Octave, version 6.4.0` |
| Dynare package | `5.0-1build1` |
| GPU | `N/A` |
| random seeds | `N/A` |
| data version | `N/A` |
| input `.mod` sha256 | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| generated `.log` sha256 | `4f058eb094e8a899865f74980aa67c49c1dd523f23a7b366ad08e3edd8a232c9` |
| generated results `.mat` sha256 | `b10ba7ed8fc4859dfb0796a0e814edad8d48a2ffb444ea0d4690d78f68c97c64` |
| parser JSON sha256 | `84f9988b6ac92a707cb9b8cfa5921398eb135da3373f94ef29b6bd02130e3d25` |

## Commands

| command id | command | exit |
| --- | --- | --- |
| `parser_precheck` | `timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a_d5.mod onlyjson json=parse notime` | `0` |
| `dynare_d5` | `timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d5-runtime'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8a_d5.mod noclearall nograph nointeractive"` | `0` |
| `parser_postrun_preserve_json` | `timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a_d5.mod onlyjson json=parse notime` | `0` |

## Output Files

| path | role |
| --- | --- |
| `run/cand_l64a_l68a_eq8a_d5.mod` | isolated D5 input |
| `run/cand_l64a_l68a_eq8a_d5.log` | Dynare D5 log |
| `run/logs/cand_l64a_l68a_eq8a_d5_dynare_stdout.log` | captured stdout |
| `run/logs/cand_l64a_l68a_eq8a_d5_dynare_stderr.log` | captured stderr/warnings |
| `run/cand_l64a_l68a_eq8a_d5/model/json/modfile.json` | preserved parser JSON |
| `run/+cand_l64a_l68a_eq8a_d5/` | generated static/dynamic model files |
| `run/cand_l64a_l68a_eq8a_d5/Output/cand_l64a_l68a_eq8a_d5_results.mat` | Dynare output matfile |

