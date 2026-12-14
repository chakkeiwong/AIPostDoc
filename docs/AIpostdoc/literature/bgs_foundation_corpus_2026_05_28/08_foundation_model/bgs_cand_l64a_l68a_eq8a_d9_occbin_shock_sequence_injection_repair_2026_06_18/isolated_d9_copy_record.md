# Isolated D9 Copy Record

Date: 2026-06-18

## Copy Chain

```text
D8 isolated adapter
-> D9 isolated adapter
```

D8 source:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d8.mod
```

D9 isolated copy:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d9.mod
```

## Final Hashes

D8 hash:

```text
3dd6295725b2d6724306d1082ec53ff93685cd01c9d7b42bd0b3c1f95606f44c
```

D9 hash:

```text
02d84471384c1e79849efda94bc90d9391b0d7b73c138f70a827990a7b93c280
```

## Authorized Edit

Only the isolated D9 copy was patched. The material runtime edit was:

```mod
shocks(surprise);
  var e_r;
  periods 1, 2;
  values -2.0, 0;
end;
```

The period-2 zero is a shock-matrix shape repair, not an economic claim.

