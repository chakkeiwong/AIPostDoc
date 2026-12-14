# BGS Candidate D7 OBC/ZLB Adapter Preflight Plan

Date: 2026-06-18

Master-program row: `0.859CT`

## Objective

Execute the first separately authorized debug step after Decision 2:

```text
BGS_CAND_L64A_L68A_EQ8A_D7_OBC_ZLB_ADAPTER_PREFLIGHT
```

This is a method-semantics and parser preflight for the planning-leading candidate
`cand_l64a_l68a_eq8a`. It is not an OccBin/OBC solution run and not a policy simulation.

## Scientific Question

Can the current planning-leading candidate be transformed into an isolated Dynare/OccBin-style
adapter surface that makes the BGS notional/actual policy-rate distinction explicit and parses
under Dynare before any OBC/ZLB solver run is attempted?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| planning-leading candidate | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/run/cand_l64a_l68a_eq8a.mod` |
| D6 finite-family result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/` |
| D7 method source layer | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_source_math_baseline_delta_atlas_2026_06_14/zlb_obc_baseline_layer.md` |
| BGS source max row | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex` |
| YAML witness | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` |
| Dynare OccBin syntax witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
obc_zlb_semantics_adapter_contract.md
adapter_transform_record.md
run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod
run/original_candidate.sha256
run/adapter_candidate.sha256
run/parser_stdout.txt
run/parser_stderr.txt
run/parse/
d7_parser_preflight_result.md
local_check_record.md
senior_pi_readout.md
close_record.md
next_boundary.md
```

## Skeptical Plan Audit

| risk | verdict | repair |
| --- | --- | --- |
| wrong baseline | PASS | starts from the D6 accepted planning-leading candidate, not a stale local branch |
| proxy metric promoted | PASS WITH GUARD | parser success is syntax evidence only, not OBC solution evidence |
| missing stop condition | PASS | stop after adapter contract, isolated adapter, parser preflight, checks, and closeout |
| unfair comparison | PASS WITH GUARD | all eight candidates remain retained; D7 touches only the planning-leading candidate as first target |
| hidden OBC claim | PASS WITH HARD GUARD | no `occbin_solver`, simulation, pydsge, likelihood, posterior, estimation, or policy interpretation |
| hidden branch collapse | PASS WITH HARD GUARD | `L64-B`, `L68-B`, `EQ8-B`, and `L64-C` remain live boundaries |
| command artifact would not answer question | PASS | preprocessor parse of an isolated adapter answers whether the adapter surface is syntactically admissible |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D7_ADAPTER_PREFLIGHT_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| target candidate `cand_l64a_l68a_eq8a` | finite-family report and post-D6 discriminator | planning lead only | mistaken for final model | non-claim scan and all-eight carry-forward |
| actual constrained object is `r` | YAML `constrained: [r]`, candidate row NRP-028 | reviewed default for D7 | `r`/`rn` reversed | source/YAML contract check |
| notional policy object is `rn` | YAML policy row and BGS source notation bridge | reviewed default for D7 | bind/relax inequality uses wrong object | adapter contract check |
| lower-bound deviation is `x_bar` | YAML parafunc formula using `elb_level` | hypothesis with source support | wrong unit or normalization | keep as explicit hypothesis; do parser only |
| slack equation is `r = rn` | YAML constraint row and OccBin slack/notional regime logic | reviewed default for adapter | treating YAML equality as unconstrained final model | bind/relax tagged equations and non-claim |
| binding equation is `r = x_bar` | BGS max row and YAML `x_bar` formula | adapter hypothesis | bound should be zero in another normalization | no solver run; require D7b source/numerical review before execution |
| Dynare OccBin syntax | local Dynare example | syntax witness | syntax unsupported by installed preprocessor | parser preflight |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can an isolated D7 adapter surface for `cand_l64a_l68a_eq8a` represent the BGS OBC/ZLB slack and binding policy-rate rows with explicit bind/relax semantics and parse under Dynare? |
| primary criterion | adapter file exists, preserves the non-OBC model body, replaces the single `r = rn` placeholder by bind/relax tagged rows, includes `occbin_constraints`, and parser exits 0 |
| veto diagnostics | hidden source/YAML edit; missing hash record; missing all-eight carry-forward; missing `L64-C`; no `occbin_constraints`; active `occbin_solver`; simulation/estimation/pydsge/likelihood/posterior command; treating parser success as OBC validation |
| explanatory diagnostics | source/YAML line references, parser JSON existence, focused scans for bind/relax rows, no-solver scan |
| non-conclusions | no OBC/ZLB solution, no policy result, no simulation validity, no estimation validity, no branch truth, no BGS correctness, no executable/runtime readiness, no final model |
| artifact | D7 output package |

## Forbidden Actions

```text
NO_OCCBIN_SOLVER
NO_PYDSGE_RUN
NO_OBC_POLICY_SIMULATION
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT_SOLVER
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_L64C_AUTHORING
NO_BRANCH_TRUTH
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
```

## Execution Steps

1. Create package and run directory.
2. Record input hashes and source witness references.
3. Write D7 OBC/ZLB semantics adapter contract.
4. Copy the D6 planning-leading candidate into an isolated D7 adapter file.
5. Patch only the isolated adapter file: replace NRP-028 `r = rn` with slack/binding tagged rows and add `occbin_constraints`.
6. Run `dynare-preprocessor` parser-only with JSON output.
7. Run focused scans: bind/relax rows present, `occbin_constraints` present, no solver/simulation/estimation commands present, all eight candidates and `L64-C` carried in documentation.
8. Write result, local check, senior-PI readout, close record, and next boundary.
9. Update master row `0.859CT`.
