# BGS Candidate D8 Tiny Dynare OccBin Solver Smoke Plan

Date: 2026-06-18

Master-program row: `0.859CV`

## Objective

Execute the first tiny Dynare OccBin solver smoke for the planning-leading candidate
`cand_l64a_l68a_eq8a`, using a fresh isolated copy of the D7 adapter after D7b confirmed the
adapter's OBC/ZLB threshold and bind/relax semantics.

This is a runtime-plumbing smoke only.

## Scientific Question

Does the D7/D7b accepted OccBin adapter surface survive a minimal Dynare OccBin runtime call and
produce classifiable evidence about whether the ZLB regime can be activated under a deliberately
large diagnostic monetary-policy shock?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| semantic predecessor | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7b_obc_zlb_semantics_solver_smoke_plan_2026_06_18/` |
| D7 adapter source | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_2026_06_18/run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod` |
| Dynare OccBin syntax witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
isolated_d8_copy_record.md
run/cand_l64a_l68a_eq8_occbin_d8.mod
run/original_d7_adapter.sha256
run/d8_adapter.sha256
run/parser_stdout.txt
run/parser_stderr.txt
run/logs/d8_dynare_stdout.log
run/logs/d8_dynare_stderr.log
run/command_results.tsv
d8_solver_smoke_result.md
d8_local_check_record.md
d8_close_record.md
d8_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair |
| --- | --- | --- |
| wrong baseline | PASS | starts from D7 adapter after D7b semantic pass, not the source candidate or YAML |
| proxy metric promoted | PASS WITH HARD GUARD | solver exit/smoke output is runtime plumbing evidence only |
| missing stop condition | PASS | stop after parser, tiny solver call, log classification, and close record |
| unfair comparison | PASS WITH GUARD | no finite-family pruning; all eight candidates remain retained |
| hidden BGS claim | PASS WITH HARD GUARD | no policy/QE/scientific correctness conclusion allowed |
| hidden implementation edit | PASS | patch only fresh isolated D8 copy; no YAML or source `.mod` edit |
| command artifact would not answer question | PASS | a bounded Dynare OccBin run directly tests the D8 runtime surface |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D8_TINY_DYNARE_OCCBIN_SOLVER_SMOKE_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| use Dynare OccBin first | D7 adapter and D7b solver-surface decision | reviewed debug choice | pydsge is the eventual source runtime instead | keep D8 as adapter smoke only |
| shock variable `e_r` | YAML monetary-policy shock process | diagnostic hypothesis | shock does not activate bound | inspect OccBin regime/output; if no binding, classify as shock-design failure |
| shock value `-2.0` | `x_bar=-1.3729` and `rn=e_r` impact at zero state | diagnostic choice | too large for meaningful economics | non-claim; tiny smoke only |
| horizon 8 | D8 next boundary | convenience choice | too short to resolve spell | classify only as smoke |
| `steady;` before OccBin | Dynare runtime prerequisite | required runtime setup | steady fails under OccBin tags | classify as D8 steady/setup blocker |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does a fresh isolated D8 adapter copy survive parser plus minimal Dynare OccBin solver smoke? |
| primary criterion | parser exits 0; Octave/Dynare command exits 0 or fails with a named D8 blocker; logs are captured; OccBin setup/solver evidence is classified |
| veto diagnostics | source/YAML edit; missing isolated-copy hash; unexpected candidate-family pruning; missing logs; uncaptured command; estimation/likelihood/posterior/MCMC; treating smoke as BGS correctness |
| explanatory diagnostics | Dynare/Octave exit, parser exit, generated output files, log grep for OccBin/binding/failure phrases |
| non-conclusions | no policy IRF validation, no QE transmission validation, no pydsge validation, no branch truth, no final BGS model, no BGS correctness, no executable/runtime readiness beyond D8 smoke classification |
| artifact | D8 output package |

## Forbidden Actions

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_L64C_AUTHORING
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
```

## Execution Steps

1. Create D8 package and copy the D7 adapter into a fresh isolated `.mod`.
2. Patch only the D8 isolated copy footer: activate `steady;`, add a one-period negative `e_r`
   surprise shock, add `occbin_setup;`, and add
   `occbin_solver(simul_periods=8, simul_check_ahead_periods=8);`.
3. Record source and D8 hashes.
4. Run parser-only preflight.
5. Run bounded Octave/Dynare command:

```text
timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d8-runtime'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8_occbin_d8.mod noclearall nograph nointeractive"
```

6. Classify exit, logs, generated files, and OccBin/binding evidence.
7. Write result, local check, close record, senior PI readout, and next boundary.
8. Update master row `0.859CV`.
