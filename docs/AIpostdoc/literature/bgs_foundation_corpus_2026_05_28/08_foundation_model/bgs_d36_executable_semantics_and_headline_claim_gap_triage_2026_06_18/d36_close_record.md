# D36 Close Record

Date: 2026-06-18

## Close Verdict

```text
CLOSED_PASS_WITH_LIMITS_D36_EXECUTABLE_SEMANTICS_AND_HEADLINE_CLAIM_GAP_TRIAGE
MOVE_TO_ISOLATED_PYDSGE_PREFLIGHT_BEFORE_MORE_LOCAL_DYNARE_EXPANSION
PYDSGE_ENVIRONMENT_MISSING_FOR_EXECUTABLE_SEMANTICS_PREFLIGHT
LOCAL_DYNARE_DIAGNOSTICS_NO_LONGER_NEAREST_ENDPOINT_BLOCKER
NO_MORE_DYNARE_LOCAL_SIGN_EXPANSION_BY_DEFAULT
NO_SOURCE_YAML_EDIT
NO_SOURCE_MODEL_EDIT
NO_DEFAULT_CHANGE
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_PYDSGE_VALIDATION
NO_POSTERIOR_COUNTERFACTUAL_REPLICATION_CLAIM
NO_HEADLINE_QE_DISINFLATION_CLAIM
```

## Decision

D36 chooses `BGS_D37_ISOLATED_PYDSGE_IMPORT_PARSE_DATA_PREFLIGHT` as the next
concrete debugging block.

## Authorization Boundary

D37 may require creating an isolated environment and installing pydsge-related
packages from public repositories. That crosses a package-install/network
boundary. If no already-installed pydsge environment is found, execution should
request authorization rather than installing into `tfgpu` or silently switching
back to local Dynare diagnostics.

