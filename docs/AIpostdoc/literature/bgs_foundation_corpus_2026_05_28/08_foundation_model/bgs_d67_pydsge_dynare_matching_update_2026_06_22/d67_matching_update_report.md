# D67 Pydsge-Dynare Matching Update Report

Date: 2026-06-22

## Verdict

```text
D67_METADATA_MATCHING_PASS_WITH_EQUIVALENCE_NONCERTIFICATE
D67_D63_D64_OBSERVABLE_DATA_CONTRACT_MATCHED
D67_D63_D64_RESTRICTED_SURFACES_NOT_PYDSGE_EQUIVALENCE
```

D67 updates the earlier D56D matching harness for the current D63 and D64
finite-family candidates. It improves the D66 mapping status from a generic
`PARTIAL` to a precise statement:

1. D63 and D64 preserve the pydsge observable/data contract at the
   name/column/row-count level.
2. D63 and D64 include a D56F-style dynamic-parafunc bridge inside the Dynare
   model equations.
3. D63 and D64 remain restricted 43-estimated-row Dynare surfaces, while the
   pydsge YAML prior surface has 54 prior rows.
4. No pydsge likelihood/filter parity run has been performed, so pydsge-Dynare
   likelihood/posterior equivalence remains uncertified.

## Evidence Artifacts

| artifact | path |
| --- | --- |
| harness | `run/d67_matching_harness.py` |
| summary JSON | `run/d67_matching_summary.json` |
| source inventory | `run/source_artifact_inventory.tsv` |
| observable/data mapping | `run/observable_data_mapping.tsv` |
| parameter restriction mapping | `run/candidate_parameter_restriction_mapping.tsv` |
| parafunc/equivalence status | `run/parafunc_and_equivalence_status.tsv` |
| readout | `run/matching_harness_readout.md` |

## Core Diagnostics

| diagnostic | D63 | D64 |
| --- | --- | --- |
| role | active `phi_y`/`LEV` family | active `pac`/`theta` family |
| estimated rows | `43` | `43` |
| pydsge YAML prior rows | `54` | `54` |
| pydsge observables | `11` | `11` |
| candidate data rows | `187` | `187` |
| pydsge data rows | `187` | `187` |
| observable/data columns matched | `11/11` | `11/11` |
| finite mode vector | `43/43` | `43/43` |
| finite Hessian/covariance | `1849/1849` | `1849/1849` |
| Cholesky | pass | pass |
| D56F dynamic parafunc bridge | present, 58 `DYN_*` definitions | present, 58 `DYN_*` definitions |

## What Changed Since D56D

D56D already showed that the broad D56-C bridge matched pydsge at the
observable/data-column level, but the posterior/mode bridge was blocked by
boundary Hessian failures and by concern that Dynare might not recompute
pydsge-style `calibration: parafunc:` quantities for each parameter vector.

D63 and D64 improve the current Dynare-side candidate status:

- both have finite/PD mode/covariance evidence;
- both have bounded 40-draw mechanics evidence;
- both include model-local `DYN_*` expressions, so derived quantities in the
  Dynare equations are recomputed inside the model block rather than used only
  as static pre-estimation assignments.

This mitigates the old parafunc concern on the Dynare-candidate side. It does
not certify pydsge likelihood/filter parity.

## Why Equivalence Is Still Not Certified

| issue | D67 status |
| --- | --- |
| restricted surfaces | D63 and D64 estimate 43 rows, not the pydsge YAML's 54 prior rows |
| active/fixed differences | D63 and D64 fix different key dimensions; neither is the full pydsge surface |
| active `lamb_cbl` | fixed in both D63 and D64; active pydsge-style estimation remains blocked by D65 |
| pydsge likelihood/filter parity | not run in D67 |
| posterior validity/convergence | not run in D67 |

The D67 claim is therefore:

```text
metadata/name/data mapping passes for D63 and D64, but likelihood/posterior
equivalence remains a non-certificate.
```

## Next Legitimate Frontiers

| frontier | purpose | requires senior PI? |
| --- | --- | --- |
| `D68-PYDSGE-SETUP-LOGLIKE-PARITY-PREFLIGHT` | create package-local pydsge candidate YAMLs mirroring D63/D64 restrictions and run bounded setup/loglike feasibility, if technically possible | no, if restricted to package-local copies and non-posterior diagnostics |
| `D68-CBL-MEASUREMENT-BOUNDARY` | investigate `lamb_cbl` measurement or boundary-aware parameterization | yes if changing scientific policy; no for source audit only |
| finite-family report/paper draft | convert D66 into a polished reader-facing document | yes if accepting restricted-family framing as the deliverable |

## Nonclaims

```text
D67 does not certify pydsge-Dynare likelihood equivalence.
D67 does not certify posterior validity or convergence.
D67 does not produce final BGS truth.
D67 does not authorize shock extraction or counterfactuals.
D67 does not edit source YAML/data/model files.
```

