# Close Record: BGS cand_l64a_l68a_eq8a D0-D2 Runtime Preflight And Parser

Date: 2026-06-17

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_plan_2026_06_17.md
```

Master-program row:

```text
0.859CI
```

## Objective

Execute only:

```text
D0 contract preflight
D1 isolated file integrity/hash check
D2 parser/preprocessor check
```

for planning-leading candidate:

```text
cand_l64a_l68a_eq8a
```

## Artifacts

| artifact | purpose |
| --- | --- |
| `d0_contract_preflight.md` | verifies contract fields, retained candidate family, `L64-C`, D0-D2 scope, and non-claims |
| `d1_isolated_file_integrity.md` | records source and isolated-copy hashes and candidate header |
| `d2_parser_preprocessor_result.md` | records parser command, exit code, logs, generated JSON, and parser-only boundary |
| `run_manifest.md` | records command, environment, hashes, and forbidden commands not run |
| `local_check_record.md` | summarizes local verification checks |
| `next_boundary.md` | states D3-D4 requires separate authorization |
| `run/cand_l64a_l68a_eq8a.mod` | isolated byte-identical candidate copy |
| `run/cand_l64a_l68a_eq8a/model/json/modfile.json` | generated parser JSON artifact |
| `run/logs/cand_l64a_l68a_eq8a_parser_stdout.log` | parser stdout |
| `run/logs/cand_l64a_l68a_eq8a_parser_stderr.log` | parser stderr |

## Scientific Delta

Before this block:

```text
0.859CG had drafted a future debug contract but had not executed D0-D2.
```

After this block:

```text
the D0-D2 minimum has been executed and recorded
the contract preflight passed
the isolated candidate copy matches the intended source hash
the parser/preprocessor command exited 0
the parse JSON artifact exists
no residual, steady, check, model_diagnostics, OBC/ZLB, simulation, estimation, or solver run was executed
```

Important nuance:

```text
the source .mod file contains residual/steady/check/model_diagnostics statements, and the parser JSON records those statements, but this D0-D2 command did not execute them
```

## Verdict

```text
BGS_CAND_L64A_L68A_EQ8A_D0_D2_PREFLIGHT_PARSER_COMPLETE_WITH_LIMITS
CONTRACT_PREFLIGHT_PASS
ISOLATED_FILE_HASH_MATCH
PARSER_EXIT_0
PARSE_JSON_ARTIFACT_CREATED
PARSED_MODEL_EQUATION_ENTRIES_75
NO_RESIDUAL_STEADY_CHECK_RUN
NO_OCTAVE_DYNARE_SOLVER_SESSION_RUN
NO_BGS_CORRECTNESS_CLAIM
NEXT_BOUNDARY_D3_D4_REQUIRES_SEPARATE_AUTHORIZATION
```

## Non-Claims

```text
NO_RESIDUAL_VALIDITY
NO_STEADY_STATE_VALIDITY
NO_DETERMINACY_CLAIM
NO_MODEL_DIAGNOSTICS_CLAIM
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM_BEYOND_D2_PARSEABILITY
NO_OBC_OR_ZLB_VALIDATION
NO_SIMULATION_VALIDITY
NO_ESTIMATION_VALIDITY
NO_THESIS_PROGRESS_CLAIM
```

