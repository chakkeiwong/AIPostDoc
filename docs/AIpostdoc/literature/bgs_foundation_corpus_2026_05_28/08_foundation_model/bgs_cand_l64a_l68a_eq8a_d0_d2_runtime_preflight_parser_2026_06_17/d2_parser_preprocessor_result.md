# D2 Parser Preprocessor Result

Date: 2026-06-17

## Command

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

## Environment Evidence

| field | value |
| --- | --- |
| preprocessor path | `/usr/bin/dynare-preprocessor` |
| Debian/Ubuntu Dynare package version | `5.0-1build1` |
| `dynare-preprocessor --version` behavior | not a version flag in this environment; it exited 1 with `ERROR: Could not open file: --version` |

## Logs

| artifact | status |
| --- | --- |
| `run/logs/cand_l64a_l68a_eq8a_parser_stdout.log` | 78 bytes |
| `run/logs/cand_l64a_l68a_eq8a_parser_stderr.log` | 0 bytes |

Stdout:

```text
Starting preprocessing of the model file ...
JSON written after Parsing step.
```

Stderr:

```text
empty
```

## Generated Parse Artifact

```text
run/cand_l64a_l68a_eq8a/model/json/modfile.json
```

Evidence:

```text
size: 130882 bytes
lines: 427
sha256: 84f9988b6ac92a707cb9b8cfa5921398eb135da3373f94ef29b6bd02130e3d25
```

Lightweight text inspection, because `jq` is not installed:

| item | count/status |
| --- | --- |
| `endogenous` block visible | PASS |
| `exogenous` block visible | PASS |
| `parameters` block visible | PASS |
| `model` block visible | PASS |
| `lhs` model-equation entries | 75 |
| endogenous variables by visible JSON block | 75 |
| exogenous variables by visible JSON block | 11 |
| deterministic exogenous variables | 0 |
| parameters by visible JSON block | 124 |

## Important Boundary Note

The parsed JSON includes these source-file statements:

```text
{"statementName": "native", "string": "resid(1);"}
{"statementName": "steady"}
{"statementName": "check"}
{"statementName": "model_diagnostics"}
```

These statements were parsed as JSON text only. They were not executed in this D0-D2 block because
the command was `dynare-preprocessor ... onlyjson json=parse notime`, not an Octave/Dynare solver
session.

## D2 Verdict

```text
PARSER_EXIT_0
PARSE_JSON_ARTIFACT_CREATED
PARSER_STDERR_EMPTY
PARSED_MODEL_EQUATION_ENTRIES_75
NO_RESIDUAL_STEADY_CHECK_EXECUTED
NO_OCTAVE_DYNARE_SOLVER_SESSION_EXECUTED
NO_BGS_CORRECTNESS_CLAIM
```

## Non-Claims

This pass does not certify residuals, steady state, determinacy, OBC/ZLB method behavior,
simulation validity, estimation validity, branch truth, singleton corrected model status, BGS
correctness, executable readiness, or runtime readiness beyond parser/preprocessor acceptance.

