# Central historical evidence identity

Recorded 2026-10-21 for candidate Chapters 14–17. This is a read-only provenance reconstruction from retained code, result files and tables. No likelihood, filter, model, counterfactual, regime search or posterior computation was rerun. Binary inputs were identified by paths and hashes; no claim is made that hashing independently verifies their numerical contents.

## Distinct systems and results

| System/result | Exact identity and scope | Boundary |
| --- | --- | --- |
| Public historical YAML | `03_code_and_replication_sources/bgs_rnk_exo.yaml`; historical hybrid entrant row uses total deviations with bank-held steady weights; historical liquidity helper | Neither the printed-source equation set nor restricted B16 |
| Restricted B16 parity | D139A `d139a_m`: package-local YAML, `d139a_m.mod`, B16 CSV and common 45-parameter mode; 186 loaded rows and 11 observables | One-point engineering comparison; corrected chapter equations were not used |
| Author stored-output replay | D140 `bgs_final0_meta.npz`, `bgs_final0_res.npz`, captured `counterfactuals.py` | Uses stored author model, draws, initial states and shocks; neither fresh inference nor independent corrected-model validation |
| B16 regime diagnostics | D155/D157 path/horizon checks; D160/D162–D165 flagged-event classifications and margins; D167 engine timing replay | Finite event/grid/horizon evidence, distinct from D140's 2,000-draw replay |
| Corrected manuscript reconstruction | Explicit derivatives of the declared level equations, including conditional Euler innovation, weighted C.71, installed-unit payoff and source C.38 solution | Unevaluated as a complete corrected model; no historical results inherit these repairs |

## D139A exact equation and objective identity

Inspection of `local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml` establishes:

- Entry uses `KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1))`, hence **bank-held quantities**. This is not the public YAML hybrid.
- The banker SDF has the negative lagged deposit term `-rd(-1)*OM` and the historical continuation scaling; the survivor row uses `theta/gamma`.
- `NU_CBL = betabar*theta*rho_cbl*(MU*lamb_cbl+OM*R)/(1-betabar*theta*rho_cbl*(1+MU))`, with `betabar=beta*gamma^(-sig_c)` and fixed `lamb_cbl=0.149`. Fixed does not mean inactive liquidity, and this helper is not the source C.38 fixed point derived in the repaired chapter.
- Both sticky and flex capital accumulation rows use the restricted B16 loading `k_1*gamma^2*phiss*eps_i`, without the public/source `(1+betabar*gamma)` factor. The bridge mapping records these two changes relative to D76, along with `rho_z`, `rho_g`, `rho_gz` calibrations. These executed equations must not be silently replaced by the corrected source loading.
- Production, return and other rows remain the historical code equations. Local objective agreement does not establish their derivation from the level model.

The script's `classify_objective` (lines 667–682 at capture) requires finite components and `abs(delta kernel)<5`, `abs(delta likelihood)<1` for its near-bridge label. Retained `d139a_m` components are:

| Quantity | pydsge | Dynare | Difference P−D |
| --- | ---: | ---: | ---: |
| Log kernel | −992.0206707582074 | −993.8438 | 1.8231292417925715 |
| Log likelihood | −952.7910998947327 | −952.8445861069526 | 0.05348621221992289 |
| Log prior | −39.22957086347467 | −40.9992138930474 | 1.7696430295727268 |

The backend-best `d139a_b` point lacks a usable finite Dynare objective. The retained Dynare row has status −11 and uses `FALLBACK_PRIOR_DEFINITION_ONLY` for prior dimension accounting; therefore this is the script's retained local screen, not unrestricted backend success or exact function equality.

D275 records a previous JSON overwrite from running the script in the wrong environment and its later repair in `bgs-pydsge-py38`. The current D139A JSON SHA256 equals D275's reconciled `6cd208dda7321cf6c2d9e1b59d02b3695bc1a6db6b0ad39559cdd57d9a7db3a1`. Its `python_executable` and `python_prefix` identify `bgs-pydsge-py38`; the inherited `conda_prefix` field still says `tfgpu`. That environment-field discrepancy is recorded, not silently harmonized.

## D140 replay identity and units

The retained dependency table points to D140's own `output/bgs_final0_meta.npz` and `output/bgs_final0_res.npz`. Retained shapes are pars `(2000,66)`, init `(2000,85)`, residual shocks `(2000,87,11)`, flags `(2000,)`. The author input uses a 54-dimensional estimated target; 66 stored parameter columns are not a claim of 66 estimated parameters.

For each date, average `sim0−sim4` over all 2,000 stored draws; then take the relevant temporal extremum over 2004Q4–2019Q4. Quarterly inflation is multiplied by four before reporting the annualized percentage-point difference. The recorded extrema are inflation −0.89652922667113 (2014Q1), investment 7.944702638945252 (2014Q3), consumption −1.1551950065782763 (2014Q1). This matches headline rounding. It does not evaluate a new posterior or validate structural lower-bound consistency. D140 reports 8/2000 flags for the no-monetary/no-CBL path and zero for the baseline and final all-LSAP path; these are not the separate B16 flagged-event counts below.

## B16 mask/event identity

D155's retained path/variable tables support the all-state maximum 645.7162202379069 and the approximately 102.26 investment/plotted-variable comparison. D157's stronger `l6,k64` search retains 16 flagged official-mask rows and maximum plotted difference 99.46808934573954. These are diagnostic differences, not effect-size estimates.

D163 exports 74 full event vectors from the family-4-dominated set. D164's first full margin-vector self-check failed. D165 resolves the decision-relevant part: three differing entries in two events belong to inactive family 1 at `l=0`; active margin error and binding margin error are zero, and no accepted exact candidate is found for the 74 events within the scanned grid. D167 verifies exported q is the pre-transition state tail plus current masked shock and reproduces all 74 runtime `(l,k,flag)` tuples. This excludes the tested timing mismatch explanation; it does not prove nonexistence of an exact path beyond the inspected events, grids or horizons.

The family-4 margin is an exit-boundary selector margin and must not be equated with the contemporaneous binding inequality. Historical notes sometimes use “binding margin” for the family-4 field; the candidate chapter now names its actual selector role.

## File identities

All paths below are relative to `/home/chakwong/python/DynareMCP`. SHA256 identifies the bytes inspected or inventoried on 2026-10-21. A hash does not promote an old result to a new scientific claim.

### public YAML

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml` | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` | Public historical equation witness; differs from restricted B16 |

### D139A

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/d139a_phase_result.md` | `0d9c08c860e954e12e0f4e078eac4a72d87739bb53016e2e1bc1dc65a812fe0d` | Historical result narrative |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/bgs_rnk_exo_l68a_d139a_b16_copy.yaml` | `2364e945dd9ad99196c83ba45b030c1d30acc89e115ed9a0e80e8a80364b1580` | Executed restricted B16 equation witness, inspected |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_m.mod` | `5a79733bf9c7fb44360df691e53f36f716ec4f395579c600515d0984e8dab074` | Matched Dynare model identity |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/BGS_est_data_d139a_b16.csv` | `9546cb0e53ee60ca815335b527dff3d41a2b5a6e7681f52e6006c5fd77735715` | Input data identity; no data changes |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/local_inputs/d139a_b16_dynare_mode.mat` | `c1646842f1557d75a7d2bf6ec355bf954a3d94f73d98ad3d1d496aac9d6331f5` | Matched mode identity; retained mapping inspected |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate.py` | `60779c6d62fa629d5696946b91411d8cf3c7c6c121f821bfed424f0cf1a35b6e` | Exact classifier and mapping inspected; not executed |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/d139a_same_surface_replication_gate_result.json` | `6cd208dda7321cf6c2d9e1b59d02b3695bc1a6db6b0ad39559cdd57d9a7db3a1` | Retained objective components inspected |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/same_surface_mapping_table.tsv` | `8fc4fb0bd6f898a8e7861ac94a294cc2c140f5248bba4b4ab5f8dd5c4d5b03d0` | Equation/data/window bridge mapping |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/objective_accounting.tsv` | `6f1a36fcc364ab9a5d002c867f4b3128cd51d3982dbea9da34f33a9002b876e7` | Objective component witness |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/pydsge_component_accounting.tsv` | `b47dfc61595d3517bf7f0b49ffdb8289d56d33a7fa4570c2bb8620919907b78f` | pydsge component witness |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/run/mode_compatibility_table.tsv` | `97d29ca480f043d07499f514cff2d0f1f96b11788103d8834852293e4c7f04c1` | Mode correspondence witness |

### D275

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d275_d139a_evidence_hygiene_reconciliation_2026_07_01/d275_reconciliation_record.md` | `c1f6b47485b1381fdede72b09121378172b84633f68af035cedfe6f0a3786ae4` | Reconciliation of overwritten wrong-environment result, inspected |

### D140

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/d140_phase_result.md` | `df8cf25deed7a2608835bb8ded6fd379100bc9404c03ad90ed544e74f8b05ba0` | Historical replay narrative, inspected |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/author_code_witnesses/counterfactuals.py` | `e3dd5201fe84939b0d707a56fc6ee5b2e1a5a656fc9ebd2a70faf92ffce9b43c` | Captured author ordering and calculation witness |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/author_code_witnesses/bgs_rnk_exo_author_raw.yaml` | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` | Captured author equation witness |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output/bgs_final0_meta.npz` | `ec32c5dce79fcb35f21a535fb1a010b3ae5aa185eb7145e0008a4390672ee04b` | Stored author model/data state; hashed only, not loaded in this repair |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/output/bgs_final0_res.npz` | `ae5fb5c6cf295bf51862bd614263ffe7555dd6acf45ee3e13f018f581a564d5c` | Stored draws/states/residuals; hashed only, not loaded in this repair |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/counterfactual_preflight_result.json` | `34f0e6b79440d175551d19067f143e3c450c5d5ef60a632aef81bfbbe8e4440e` | Retained replay values, shapes, window and environment |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/counterfactual_summary_stats.tsv` | `b07297989d983c5888db48937c236aa7c0917a965ac2f459e3460a1e44d5a5ce` | Retained numerical replay summary |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/author_output_shape_table.tsv` | `254b6f9354604af8d64e50c88442a35ef1a9f126274147778d990a29b9e63b45` | Input shape evidence |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/author_code_dependency_table_d140.tsv` | `3150e3a96c86caa04f917c4cc023b3a10a9ab09ca2439d6a25bfe2b9279fb2a9` | Exact retained author input paths |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/large_output_availability_table_d140.tsv` | `ab73d991a0a87b6f297b20bd730f6c3ac7dbb7f19294ca5fb144e5e7f8d01859` | Output availability record |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/d140_compatibility_shim_report.tsv` | `a8f3a21cbd52834903cf0f51459ebd18b75b3cffad0c91bf6be8acb40e81e213` | Historical compatibility adaptations |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d140_published_counterfactual_target_preflight_2026_06_28/run/d140_counterfactual_author_path_preflight.py` | `03f0d48a0d8a359cd3f6304fbb91b233bc9b830996aa6d4da09eef84857affc4` | Replay construction witness; not executed |

### D155

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29/d155_phase_result.md` | `2cadd9c1a5f9f5b4cfe8b995dca5d1181cec746177e52177da008dbba4dd1610` | Retained event/path diagnostic; no new run |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29/run/d155_forced_closest_regime_path_summary.tsv` | `56ecce2abfa38ce22f60be87aaf2cdb8a8a1ce466cc1d15139cc489c0e8ae39d` | Retained table/vector/check identity; binary vectors hashed only |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29/run/d155_forced_closest_regime_variable_deltas.tsv` | `c743e6f8ab1fc803f4dd1c55b7acdc32049d40294dfb7358014e4b46f6d59adf` | Retained table/vector/check identity; binary vectors hashed only |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d155_b16_official_mask_exact_regime_approximation_diagnostic_2026_06_29/run/d155_flag_event_violation_summary.tsv` | `1325c380160d23980801eb875fc20b97a2c3fdc7ac6d04da91f4c75e2fa5b6ef` | Retained table/vector/check identity; binary vectors hashed only |

### D157

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/d157_phase_result.md` | `b16c61a1a26659556e993d4edd90d2b58bc0387c1d21da7e681fdc81c0edb969` | Retained event/path diagnostic; no new run |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d157_b16_exact_obc_comparator_or_approximation_lane_2026_06_29/senior_pi_readout_d157.md` | `9cf36a2a53ec23668f935210c32229c00c7336a2ff67f4b1bd561d5f16e97227` | Additional inspected limits and numerical detail |

### D160

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d160_official_mask_obc_failure_classifier_2026_06_29/d160_phase_result.md` | `22ee553dd2a05d463443cda0e862fdb6ea3254b80ca0ffb1234a39664dcdbad5` | Retained event/path diagnostic; no new run |

### D162

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d162_event_level_binding_inequality_payload_2026_06_29/d162_phase_result.md` | `61f80a4954912efeb05957603cb12eef3dc9f080a478192e5f8212f4a090076f` | Retained event/path diagnostic; no new run |

### D163

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/d163_phase_result.md` | `0fc3ef3cd83e928318f44b7a451bebd95838833fada33dd12c72ba958b4a26ca` | Retained event/path diagnostic; no new run |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vector_index.tsv` | `7f0ee2ed5e623c56a91e68014fa703a2762904c86baa90f6f575c543f8cd405d` | Retained table/vector/check identity; binary vectors hashed only |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vectors.npz` | `ccf226cc1b1176c4fa880c786677e84a10ff25fc845be72d4a70036cfd13daf1` | Retained table/vector/check identity; binary vectors hashed only |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d163_binding_event_full_vector_export_2026_06_29/run/d163_binding_event_full_vector_selfcheck.json` | `0126c0e32b3a1247b27f5e48f96498ee4ebfdcdfb4d6bfb326f62abc6d6d0393` | Retained table/vector/check identity; binary vectors hashed only |

### D164

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d164_independent_event_binding_sign_comparator_2026_06_29/d164_phase_result.md` | `4321e1df8b4e9e15f1d6c7af5378e98ce5e6a4f38482c436c48da365dec9c990` | Retained event/path diagnostic; no new run |

### D165

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/d165_phase_result.md` | `6b76eff18ae8fe54039e6de6549ad7bb1f226a51e4b9c929edaea7ab3e7508ee` | Retained event/path diagnostic; no new run |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_event_level_reconciliation_summary.tsv` | `568d3ffd6dd429af0a4fb41160d2497f8b8fa42443b22fcbe86a9a371fabe04d` | Retained table/vector/check identity; binary vectors hashed only |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_margin_vector_mismatch_rows.tsv` | `9fd91075ddcf9a182b23950b8d1d0d44da01405d1a9f1bf1ed505de06f55caf0` | Retained table/vector/check identity; binary vectors hashed only |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d165_event_margin_vector_mismatch_reconciliation_2026_06_29/run/d165_event_margin_vector_mismatch_reconciliation_selfcheck.json` | `e3c112f13db67b0ee001617cc5494cc182eddfd46afd7747c518d33ec00c1946` | Retained table/vector/check identity; binary vectors hashed only |

### D167

| Path | SHA256 | Role |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d167_q_vector_timing_source_audit_2026_06_29/d167_phase_result.md` | `c7835d3ff604bd3c5564d61ab1fcb4258ea6b30c7a4ae6f29fab0089f9df7a37` | Retained event/path diagnostic; no new run |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d167_q_vector_timing_source_audit_2026_06_29/senior_pi_readout_d167.md` | `b434799cda731b1059089e18eeb0937221c3f2112687b4089819dd2abce787a1` | Additional inspected limits and numerical detail |

