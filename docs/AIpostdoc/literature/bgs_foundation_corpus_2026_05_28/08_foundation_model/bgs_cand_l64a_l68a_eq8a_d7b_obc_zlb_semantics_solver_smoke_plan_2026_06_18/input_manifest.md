# D7b Input Manifest

| artifact | role | sha256 |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_2026_06_18/run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod` | D7 isolated adapter | `243c5a404fb6b1129374c196ff62a1d69bd4fe4bc5bb89c8c4e97ee9d6ad2f19` |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | BGS YAML source witness | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| `docs/FullRealLifeCaseStudy/00_sources/external_docs/pydsge_modules.html` | pydsge constraint witness | `ef84d4f343f5f127203f73ad25fa91c33252d524b20c5b87edcba52c72a16695` |
| `docs/FullRealLifeCaseStudy/03_research_dossiers/policy_qe_obc_c80/proposition_packet.md` | prior max/complementarity semantics packet | `9acdcb5a7601d5d310154fb3f0ebce63bfcf04ff5d7336080c193aa498fbf006` |
| `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/nodes/ON-OBC-01_typed_obc_runtime_fixture.md` | prior typed OBC fixture | `a0d305cba9c5ee944917a582ca13459771a6e074f92d99677ebf5dda74825154` |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` | Dynare OccBin syntax witness | `76cbdbbf09a172653164c9c16fcdc9b0968873213a2228db547a31f57b55c8b3` |

Source line anchors used:

| anchor | content |
| --- | --- |
| YAML lines 139-144 | notional rule `rn = ...` and constraint block `r = rn` |
| YAML line 153 | FFR measurement row `(PI/(beta*gamma^(-sig_c))-1)*100 + r` |
| YAML line 205 | `x_bar = -(PI/(beta*gamma^(-sig_c))-1)*100 + elb_level` |
| YAML line 231 | `elb_level = .05` |
| pydsge docs lines 447-452 | max constraint represented as equality to shadow variable; bound named `x_bar` |
| D7 adapter lines 440-449 | `r=rn` relax, `r=x_bar` bind, `bind rn < x_bar`, `relax rn >= x_bar` |

