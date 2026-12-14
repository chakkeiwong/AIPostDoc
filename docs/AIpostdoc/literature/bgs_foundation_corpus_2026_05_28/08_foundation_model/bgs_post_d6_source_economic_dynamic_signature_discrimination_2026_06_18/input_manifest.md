# Input Manifest

Date: 2026-06-18

## Core Inputs

| input_id | role | path | status |
| --- | --- | --- | --- |
| `D6-RESULT` | D6 survival verdict | `../bgs_eight_candidate_d6_comparator_rerun_2026_06_18/d6_result.md` | read |
| `D6-MATRIX` | per-candidate parser/Dynare comparator matrix | `../bgs_eight_candidate_d6_comparator_rerun_2026_06_18/candidate_ladder_matrix.md` | read |
| `D6-NEXT` | D6 next boundary | `../bgs_eight_candidate_d6_comparator_rerun_2026_06_18/next_boundary.md` | read |
| `SURVIVOR-GATE` | prior source/dynamic discrimination | `../bgs_survivor_source_dynamic_signature_discrimination_gate_2026_06_14/` | read |
| `BRANCH-STRESS` | branch-stress residual matrix | `../bgs_branch_stress_residual_sensitivity_portfolio_gate_2026_06_13/residual_signature_matrix.md` | read |
| `D3D4-SIGNATURE` | same-candidate artificial residual probes | `../bgs_cand_l64a_l68a_eq8a_d3_d4_residual_only_2026_06_17/residual_signature_matrix.md` | read |
| `DELTA-CONTRACT` | candidate-delta contract from source-surpassing derivation | `../bgs_candidate_delta_contract_gap_closure_2026_06_17/candidate_delta_contract_from_source_surpassing_derivation.md` | read |
| `DELTA-ATLAS` | BGS source/math baseline delta atlas | `../bgs_source_math_baseline_delta_atlas_2026_06_14/bgs_delta_ambiguity_atlas.md` | read |
| `L64-PROPAGATION` | line-64 dependency derivation package | `../bgs_l64a_sdf_dependency_propagation_2026_06_12/` | sampled by search |
| `HISTORICAL-WITNESSES` | historical predecessor baseline and L64/L68/EQ8 witness packages | `../bgs_historical_predecessor_baseline_2026_06_07/` | sampled by search |

## Evidence Roles

| evidence family | what it can support | what it cannot support |
| --- | --- | --- |
| D6 runtime diagnostics | whether parser/resid/steady/check/model_diagnostics prune the eight finite candidates | source truth, final BGS correctness, branch demotion, OBC/ZLB validity |
| source/code witnesses | branch provenance and planning weight | automatic truth when paper and code conflict |
| branch-stress signatures | whether artificial probes touch expected row families | branch correctness or dynamic validity |
| dynamic signatures | caution flags and non-veto status from comparable check outputs | source truth or final model selection |
| economic interpretation | whether a branch has coherent holder/timing/capital-law meaning | proof that a branch is the published BGS model |

## Candidate Set

| candidate | L64 | L68 | EQ8 | D6 status |
| --- | --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | A | A | A | accepted after one clean retry |
| `cand_l64a_l68a_eq8b` | A | A | B | direct accepted |
| `cand_l64a_l68b_eq8a` | A | B | A | direct accepted |
| `cand_l64a_l68b_eq8b` | A | B | B | direct accepted |
| `cand_l64b_l68a_eq8a` | B | A | A | direct accepted |
| `cand_l64b_l68a_eq8b` | B | A | B | direct accepted |
| `cand_l64b_l68b_eq8a` | B | B | A | direct accepted |
| `cand_l64b_l68b_eq8b` | B | B | B | direct accepted |

`L64-C` is an input boundary, not an executable candidate.

