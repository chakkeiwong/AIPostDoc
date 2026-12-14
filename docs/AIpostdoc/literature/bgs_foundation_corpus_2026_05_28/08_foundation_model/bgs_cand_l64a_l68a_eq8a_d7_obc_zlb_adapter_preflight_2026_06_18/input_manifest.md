# Input Manifest

Date: 2026-06-18

| input id | role | path | status |
| --- | --- | --- | --- |
| `D6-CAND` | accepted planning-leading candidate from D6 comparator rerun | `../bgs_eight_candidate_d6_comparator_rerun_2026_06_18/run/cand_l64a_l68a_eq8a.mod` | copied into isolated D7 adapter |
| `D6-REPORT` | all-eight finite-family evidence | `../bgs_eight_candidate_d6_comparator_rerun_2026_06_18/close_record.md` | all eight retained |
| `POST-D6` | source/economic/dynamic discriminator | `../bgs_post_d6_source_economic_dynamic_signature_discrimination_2026_06_18/close_record.md` | planning-leading only |
| `BGS-YAML` | local BGS YAML witness | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | static witness, not oracle |
| `OBC-LAYER` | source-led OBC/ZLB method layer | `../bgs_source_math_baseline_delta_atlas_2026_06_14/zlb_obc_baseline_layer.md` | method semantics source |
| `BGS-CHAPTER` | BGS source-led derivation chapter | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex` | source max row and notional/actual distinction |
| `DYNARE-OCCBIN` | Dynare OccBin syntax witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` | syntax witness, not BGS code |

## Hashes

| file | sha256 |
| --- | --- |
| original D6 candidate | `a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c` |
| isolated D7 adapter | `243c5a404fb6b1129374c196ff62a1d69bd4fe4bc5bb89c8c4e97ee9d6ad2f19` |

## Non-Claim Boundary

The adapter hash differs because the isolated D7 copy adds OccBin-style bind/relax rows and
comments out runtime commands. This is an authorized adapter preflight, not a source candidate
repair and not a new final model.

