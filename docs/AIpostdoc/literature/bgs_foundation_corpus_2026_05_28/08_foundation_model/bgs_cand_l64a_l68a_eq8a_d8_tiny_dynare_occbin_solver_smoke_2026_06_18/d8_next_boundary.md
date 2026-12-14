# D8 Next Boundary

Recommended next boundary:

```text
BGS_CAND_L64A_L68A_EQ8A_D9_OCCBIN_SHOCK_SEQUENCE_INJECTION_REPAIR
```

Purpose:

```text
Use a fresh isolated copy to feed a nonzero shock path into Dynare OccBin's simulation interface,
then rerun the tiny solver smoke and inspect regime history.
```

Required D9 checks:

```text
identify Dynare 5.0 OccBin shock-sequence interface from local docs/source/example
do not change economic equations except if the isolated smoke requires an explicit supported shock block
verify saved oo_.occbin.simul.shocks_sequence is nonzero
verify rn path moves below x_bar or record why it does not
inspect regime_history for any binding period
preserve all non-claims
```

Possible D9 verdicts:

```text
D9_SHOCK_SEQUENCE_INJECTION_PASS_BINDING_SPELL_DEMONSTRATED
D9_SHOCK_SEQUENCE_INJECTION_PASS_NO_BINDING_UNDER_TEST_SHOCK
D9_SHOCK_SEQUENCE_INTERFACE_BLOCKED
D9_OCCBIN_SOLVER_RUNTIME_FAILURE_AFTER_NONZERO_SHOCK
```

Forbidden D9 claims:

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS_BEYOND_SMOKE_CLASSIFICATION
```

