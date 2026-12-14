# D8 Input Manifest

| artifact | role | sha256 |
| --- | --- | --- |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_2026_06_18/run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod` | D7 adapter source copied into D8 | `243c5a404fb6b1129374c196ff62a1d69bd4fe4bc5bb89c8c4e97ee9d6ad2f19` |
| `run/cand_l64a_l68a_eq8_occbin_d8.mod` | final D8 isolated smoke copy | `f438f49d861535e4368b5c45c46c0c14ac2100fb92a58790a11d695922e2ee52` |
| `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` | Dynare OccBin syntax/runtime witness | local official-style example; full Dynare run exited 0 |

The D8 copy differs from the D7 adapter only by:

```text
same equation name for the bind/relax alternatives
active steady;
one surprise e_r shock declaration
occbin_setup;
occbin_solver(simul_periods=8, simul_check_ahead_periods=8);
```

