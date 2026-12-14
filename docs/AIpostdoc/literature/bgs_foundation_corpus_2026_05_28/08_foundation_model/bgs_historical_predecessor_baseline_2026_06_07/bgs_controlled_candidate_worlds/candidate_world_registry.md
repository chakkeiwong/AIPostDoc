# Candidate World Registry

Date: 2026-06-07

Scope:

```text
branch registry only; no model file, code edit, runtime, posterior, or PDF
```

## Required Source Stack

| stack_item | status | evidence |
| --- | --- | --- |
| SW macro backbone | accepted local substrate | `sw2007_mod_study_copy/`; `docs/plans/reviews/bgs_sw2007_mod_study_copy_2026_06_07/review_round_01_accept.md` |
| GK bank/QE graft | accepted local substrate | `gk_bank_qe_graft_derivation/`; `docs/plans/reviews/bgs_gk_bank_qe_graft_2026_06_07/review_round_01_accept.md` |
| SW-GK interface | accepted local substrate | `sw_gk_interface_contract/`; `docs/plans/reviews/bgs_sw_gk_interface_contract_2026_06_07/review_round_01_accept.md` |
| BGS target witness | static only | BGS Appendix C rows and local `bgs_rnk_exo.yaml` |

## Candidate Worlds

| candidate_id | branch name | SW eq. (8) capital-law branch | BGS line-64 banker-SDF timing branch | BGS line-68 entrant-net-worth branch | intended role | status |
| --- | --- | --- | --- | --- | --- | --- |
| `BGS-CW-A` | source-faithful static candidate | source/paper-corrected coefficient includes `(1+betabar*gamma)` | unresolved line-64 source branch now split: printed C.75 positive lagged term versus C.24/C.34 Euler reconstruction | source-faithful bank-held `kb(-1), bb(-1)` base | tests what the paper/source derivations imply | `contract_only_no_model_file` |
| `BGS-CW-B` | code-faithful static candidate | SW executable-witness coefficient follows Pfeifer `.mod` without the factor | YAML-faithful line 64 with negative lagged `rd(-1)` | YAML-faithful total `k(-1), b(-1)` base | tests what the local code witnesses encode | `contract_only_no_model_file` |
| `BGS-CW-C` | mixed-break diagnostic candidates | one break varied at a time from `BGS-CW-A` or `BGS-CW-B` | one break varied at a time | one break varied at a time | isolates which break drives a future static residual result | `deferred_until_A_B_static_contracts_reviewed` |

## Candidate Admission Rule

Every future candidate file or model row must include:

| required field | required content |
| --- | --- |
| `candidate_id` | `BGS-CW-A`, `BGS-CW-B`, or a registered mixed candidate |
| `break_id` | `BREAK-EQ8-001`, `BREAK-L64-001`, `BREAK-L68-001`, or explicitly added break |
| canonical authority | `SWMOD-SEQ-*`, `SEQ-GK2013-*`, `SEQ-GK2011-*`, or `SEQ-BGS-*` |
| support witness | `GKGRAFT-*`, `SEQ-GK2013-D*`, extension slice, or YAML line |
| smallest diagnostic | static residual first; runtime only under later approved plan |
| non-claim | no corrected model, runtime, empirical, thesis, or PDF claim |

## Registry Verdict

```text
TWO_PRIMARY_CANDIDATE_WORLDS_REGISTERED
MIXED_BREAK_CANDIDATES_DEFERRED
LINE64_TWO_BRANCH_QUARANTINE_REQUIRED_AFTER_C75_LAYOUT_REINSPECTION
STATIC_DIAGNOSTIC_PLAN_REQUIRED_BEFORE_MODEL_FILE
NO_SINGLETON_BGS_MODEL
NO_RUNTIME_AUTHORIZED
```
