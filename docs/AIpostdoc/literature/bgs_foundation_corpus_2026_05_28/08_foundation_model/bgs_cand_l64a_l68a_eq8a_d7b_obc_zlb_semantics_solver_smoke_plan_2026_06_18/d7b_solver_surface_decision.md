# D7b Solver Surface Decision

## Decision

```text
D8_SHOULD_USE_DYNARE_OCCBIN_FIRST_AS_A_TINY_SOLVER_SMOKE
```

## Rationale

D7 already created a Dynare OccBin-style isolated adapter and Dynare's preprocessor accepted the
bind/relax surface. D7b now finds that the adapter's threshold and inequality direction are coherent
with the YAML/pydsge/max-rule source semantics. The next smallest discriminating action is therefore
not a pydsge/YAML migration. It is a tiny Dynare OccBin smoke on a new isolated D8 copy.

The pydsge source remains important because it explains the original YAML placeholder semantics:
the constrained equation can appear as equality to the notional/shadow variable while the bound is
named `x_bar`. But running pydsge first would add a second runtime stack before the existing
Dynare adapter has even had a minimal solver smoke.

## D8 Scope

D8 should create a fresh isolated copy from the D7 adapter and only add:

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

The shock is deliberately crude and diagnostic: it is large enough to push the notional rate below
`x_bar` at impact under the inherited policy-shock process. It is not a calibrated policy
experiment.

## D8 Pass/Fail Meaning

| D8 outcome | interpretation |
| --- | --- |
| solver exits 0 and emits OccBin output with a binding spell | Dynare OccBin surface can run a tiny constrained-regime smoke |
| solver exits 0 but no binding spell | shock/surface did not activate the bound; repair shock design before stronger claims |
| solver/parser fails | implementation/surface failure to debug; not evidence against BGS economics |

## Explicit Non-Claims

```text
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_ESTIMATION_VALIDATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS
NO_EXECUTABLE_READINESS
```

