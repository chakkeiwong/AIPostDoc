# Isolated D8 Copy Record

Source copied from:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d7_obc_zlb_adapter_preflight_2026_06_18/run/cand_l64a_l68a_eq8a_d7_obc_adapter.mod
```

Isolated D8 copy:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d8.mod
```

Initial D8 footer added:

```text
steady;

shocks(surprise);
  var e_r;
  periods 1;
  values -2.0;
end;

occbin_setup;
occbin_solver(simul_periods=8, simul_check_ahead_periods=8);
```

Focused repair:

The slack and binding equations were changed from distinct names to a shared name:

```text
[name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D8 YAML-L143-L144 BGS-C80', relax = 'ZLB']
r = rn;

[name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D8 YAML-L143-L144 BGS-C80', bind = 'ZLB']
r = x_bar;
```

Reason:

The official Dynare OccBin example uses the same equation name for bind/relax alternatives. With
distinct names, Dynare transformed the two alternatives into two dynamic-only equations and failed
full preprocessing with a static/dynamic equation-count mismatch.

