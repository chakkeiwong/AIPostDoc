# D17 Adapter Transfer Contract

Date: 2026-06-18

## Contract

D17 may transfer the D9-D12 OccBin adapter only into isolated D17 package
copies. It must not edit source candidate files, D6 candidate files, or YAML.

Mechanical transfer:

1. Replace the single placeholder constrained-rate equation:

```mod
[name='NRP-028 constrained rate placeholder OBC_ZLB_NO_RUN_GUARD YAML-L143-L144']
r = rn;
```

with two same-name Dynare OccBin alternatives:

```mod
[name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D17 YAML-L143-L144 BGS-C80', relax = 'ZLB']
r = rn;

[name='NRP-028 constrained rate OBC_ZLB_ADAPTER_D17 YAML-L143-L144 BGS-C80', bind = 'ZLB']
r = x_bar;
```

2. Add:

```mod
occbin_constraints;
  name 'ZLB'; bind rn < x_bar; relax rn >= x_bar;
end;
```

3. Replace residual/steady/check/model-diagnostics tail with:

```mod
steady;

shocks(surprise);
  var e_r;
  periods 1, 2;
  values <shock>, 0;
end;

occbin_setup;
occbin_solver(simul_periods=32, simul_check_ahead_periods=32);
```

The two-period shock block is required because D9 diagnosed Dynare/Octave 5.0
one-row surprise-shock indexing failure.

## Stop Conditions

Stop before runtime if:

- parser/full-preprocessor fails for an isolated file;
- the adapter transfer leaves old `resid(1)`, `check`, or `model_diagnostics`
  runtime tails in an OccBin file;
- the transformation requires source candidate or YAML edits;
- the result would be interpreted as branch truth or BGS correctness.

## Non-Claims

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
