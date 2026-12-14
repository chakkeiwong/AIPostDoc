# Authorization Boundary

Date: 2026-06-17

## What This Package Authorizes

This package authorizes only:

```text
document-mode planning-leading candidate debug contract drafting
```

It does not authorize executing the contract.

## What Remains Forbidden

```text
NO_RUNTIME
NO_DYNARE_OR_PYDSGE_RUN
NO_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_GENERATION
NO_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_DATA_CLAIM
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_DEBUG_EXECUTION_AUTHORIZATION_CLAIM
```

## What Future Authorization Must Name

A future PI/runtime authorization must state:

| field | required content |
| --- | --- |
| target package | exact plan/package path |
| target candidate | `cand_l64a_l68a_eq8a` or named comparator |
| allowed files | exact isolated runtime copy paths |
| allowed commands | exact command set, starting with the smallest ladder stage |
| disallowed commands | simulation/estimation/extra solvers unless separately authorized |
| evidence ladder | stages D0-Dn authorized for this run |
| fallback policy | which comparator candidate may be inspected and under what condition |
| artifact paths | where logs, manifests, matrices, and close record will be stored |
| non-claims | no final BGS model or branch truth from one run |

## Boundary Verdict

```text
DEBUG_CONTRACT_DRAFT_COMPLETE_ONLY
RUNTIME_EXECUTION_REQUIRES_SEPARATE_EXPLICIT_AUTHORIZATION
```

