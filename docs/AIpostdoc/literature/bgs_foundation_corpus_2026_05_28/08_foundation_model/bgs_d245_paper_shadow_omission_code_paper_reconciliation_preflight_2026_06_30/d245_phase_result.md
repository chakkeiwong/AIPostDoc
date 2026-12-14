# D245 Phase Result: Paper-Shadow-Omission Code-Paper Reconciliation Preflight

Date: 2026-06-30

## Verdict

```text
D245_PAPER_SHADOW_OMISSION_PREFLIGHT_BUILT_NO_RUNTIME
```

## Result

D245 translated the D244 paper-shadow-omission design hypothesis into exact
package-local pydsge YAML and Dynare `.mod` candidate files. It did not edit
source YAML/data/model files and did not run pydsge, Dynare, posterior,
optimizer, or MCMC.

The candidate delta is deliberately narrow:

1. In pydsge YAML, the bank incentive CBL term changes from
   `(lamb_cbl+NU_CBL)*cbl` to `lamb_cbl*cbl`.
2. In pydsge YAML, `NU_CBL` is set to `0` as a non-propagating shadow value.
3. In Dynare `.mod`, global `NU_CBL` and model-local `DYN_NU_CBL` are set to
   `0` as non-propagating shadow values.
4. In Dynare `.mod`, the bank incentive CBL term changes from
   `(lamb_cbl+DYN_NU_CBL)*cbl` to `lamb_cbl*cbl`.

The lagged old-bank CBL cashflow, CBL AR(1) state, and CBL observable are
preserved. The candidate inherits the limited-B16 convention that `lamb_cbl` is
fixed at `0.149`; it does not reactivate `lamb_cbl` as an estimated parameter
or claim to preserve an active `lamb_cbl` prior row. D245 also removes the
inherited Dynare `estimation(...)` command and runtime-authorization residue
from the D245 MOD copies, so the files are no-runtime preflight surfaces.

## Artifacts

```text
local_inputs/bgs_rnk_exo_l68a_d245_b16_base_copy.yaml
local_inputs/bgs_rnk_exo_l68a_d245_paper_shadow_omission.yaml
local_inputs/d245_b16_base_copy.mod
local_inputs/d245_paper_shadow_omission.mod
local_inputs/BGS_est_data_d245_b16.csv
local_inputs/d245_b16_dynare_mode.mat
run/d245_yaml_shadow_omission_delta.diff
run/d245_mod_shadow_omission_delta.diff
run/d245_five_object_delta_ledger.tsv
run/d245_artifact_manifest.tsv
run/build_d245_preflight.py
run/validate_d245_preflight.py
run/d245_preflight_result.json
run/d245_validation_result.json
```

## Validation

The D245 validator passes:

```text
verdict: PASS
missing_files: []
failed_checks: []
bad_ledger: {}
ledger_rows: 5
```

## Committee-Submission Implication

D245 creates the first exact package-local code-paper reconciliation surface
for the D244 paper-shadow-omission hypothesis. It does not close active CBL.
It merely makes the next runtime-preflight question well-posed:

```text
Can this package-local paper-shadow-omission candidate pass a separately
authorized parse/setup/loglike preflight and enter a same-surface pydsge/Dynare
bridge without breaking the five-object CBL contract?
```

That question requires a separate bounded runtime plan.

## Nonclaims

- No runtime.
- No active-CBL repair.
- No final-BGS code.
- No source YAML/data/model edit.
- No posterior validity.
- No exact OBC validation.
- No structural effect-size validation.
- No synthetic/known-truth validation.
- No paper-error accusation.
