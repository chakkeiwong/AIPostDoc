# BGS cand_l64a_l68a_eq8a D0-D2 Runtime Preflight And Parser Plan

Date: 2026-06-17

Master-program row: `0.859CI`

## Objective

Execute the smallest authorized runtime-adjacent block for the planning-leading BGS candidate:

```text
cand_l64a_l68a_eq8a
```

Allowed scope:

```text
D0 contract preflight
D1 isolated file integrity/hash check
D2 parser/preprocessor check
```

This plan does not authorize residual diagnostics, steady-state work, `check`, `model_diagnostics`,
Octave/Dynare solver sessions, OBC/ZLB method runs, simulations, estimation, likelihood/posterior
work, MCMC/HMC, YAML edits, or candidate authoring.

## Input Artifacts

| role | path |
| --- | --- |
| debug contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/planning_leading_candidate_debug_contract.md` |
| runtime ladder contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` |
| authorization boundary | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/authorization_boundary.md` |
| source candidate file | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/run/cand_l64a_l68a_eq8a.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/
```

Required artifacts:

```text
d0_contract_preflight.md
d1_isolated_file_integrity.md
d2_parser_preprocessor_result.md
run_manifest.md
local_check_record.md
close_record.md
next_boundary.md
run/cand_l64a_l68a_eq8a.mod
run/logs/cand_l64a_l68a_eq8a_parser_stdout.log
run/logs/cand_l64a_l68a_eq8a_parser_stderr.log
```

## Skeptical Plan Audit

| risk | audit verdict | repair in this plan |
| --- | --- | --- |
| Wrong baseline | PASS WITH LIMITS | Uses the 0.859CG debug contract and the prior isolated first-ladder candidate file. It does not select a new model. |
| Proxy metric promoted | PASS WITH HARD GUARD | Parser exit 0 can only certify syntactic/preprocessor acceptance, not residual validity, steady state, branch truth, or BGS correctness. |
| Missing stop condition | PASS | Stop after D2 artifacts and local checks; D3-D8 require separate authorization. |
| Unfair comparison | PASS WITH LIMITS | This block checks only the planning-leading candidate; all eight alternatives remain retained by contract and are not demoted here. |
| Hidden assumptions | PASS WITH GUARD | YAML remains target/code witness, not oracle; `cand_l64a_l68a_eq8a` remains planning-leading, not final. |
| Stale context | PASS | Consumes 2026-06-17 debug-contract package and 2026-06-14 candidate file. |
| Environment mismatch | PASS WITH DIAGNOSTIC | Record `dynare-preprocessor` path/version if discoverable and command exit/output paths in `run_manifest.md`. |
| Artifacts would not answer question | PASS | Copy/hash answers identity; parser command answers parseability only. |
| Scope creep | FAIL IF TAKEN | Do not run `resid`, `steady`, `check`, `model_diagnostics`, Octave/Dynare solver sessions, OBC/ZLB, simulations, or model edits. |

Skeptical audit result:

```text
PLAN_PASSES_FOR_D0_D2_PREFLIGHT_PARSER_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Is the intended planning-leading candidate file intact in an isolated run directory, and does it parse under the declared Dynare preprocessor command? |
| exact baseline/comparator | Source file `cand_l64a_l68a_eq8a.mod` from the 2026-06-14 executable candidate convergence ladder; comparator is byte/hash equality with the isolated copy. |
| primary pass criterion | D0 required contract fields present, D1 source and isolated hashes match, and D2 parser command exits 0 with expected parse output/log artifacts recorded. |
| veto diagnostics | Missing contract fields; source file missing; hash mismatch; parser exit nonzero; missing logs; generated output absent when expected; any residual/steady/check/OBC/simulation/estimation command executed. |
| explanatory diagnostics | Preprocessor version/path, stdout/stderr contents, generated JSON presence, and parser artifact locations. |
| non-conclusions | No residual validity, no steady state, no determinacy, no branch truth, no singleton corrected model, no BGS correctness, no executable readiness, no runtime readiness beyond D2 parseability. |
| artifact preserving result | This plan and the D0-D2 output package listed above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Target candidate `cand_l64a_l68a_eq8a` | 0.859BE/0.859CE/0.859CG | planning-leading branch vector after source/dynamic discrimination | overclaiming as final BGS model | non-claim rows and retained-family boundary | planning hypothesis |
| Source file path | 2026-06-14 convergence-ladder package | existing isolated candidate used in prior ladder | silent wrong file or user edit | D1 hash manifest and candidate header check | baseline artifact |
| Isolated copy before run | runtime ladder D1 | prevents accidental mutation of source candidate | source file modified by generated output or command side effects | hash compare source vs copy before parser | reviewed default |
| Parser command | prior ladder route | already used for the candidate family and avoids solver work | parser success mistaken for model validity | D2 non-claim and no forbidden command check | reviewed command |
| 60 second timeout | prior ladder route | bounded smoke-level preprocessor call | too short in unusual environment | timeout exit/nonzero stderr recorded | convenience guard |
| Generated JSON expectation | Dynare preprocessor `onlyjson json=parse` behavior in prior ladder | useful parse artifact if produced | path differs by Dynare version | file search under run directory recorded | diagnostic only |

## Execution Steps

1. Create package and `run/logs` directories.
2. D0: inspect the debug contract, runtime ladder, authorization boundary, post-C.96 checklist, guard checklist, and fallback policy for required fields.
3. D1: copy the source `.mod` file into the package `run/` directory and compute SHA256 for source and isolated copy.
4. D2: run exactly:

```bash
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8a.mod onlyjson json=parse notime
```

from the isolated `run/` directory, saving stdout and stderr logs.
5. Record generated parse artifacts, exit code, command path/version evidence, and forbidden-command absence.
6. Write local check, close record, and next-boundary file.

## Forbidden Commands And Actions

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
NO_BRANCH_DEMOTION
NO_BGS_CORRECTNESS_CLAIM
```

## Stop Conditions

Stop successfully after D0-D2 artifacts and close record are written.

Stop as blocked if the contract preflight fails, the candidate file is missing, hashes do not
match, the parser exits nonzero, required logs cannot be captured, or any step would require
changing the candidate/source/YAML files.

## Next Boundary

If D0-D2 pass, the next possible frontier is a separately authorized D3-D4 residual-only plan.
This D0-D2 plan does not authorize that transition.
