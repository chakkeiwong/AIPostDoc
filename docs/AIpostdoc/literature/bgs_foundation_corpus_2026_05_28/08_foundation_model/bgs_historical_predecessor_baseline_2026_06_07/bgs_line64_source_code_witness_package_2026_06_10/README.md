# BGS Line-64 Source/Code Witness Package

Date: 2026-06-10

Status:

```text
LOCAL_LINE64_WITNESS_PACKAGE_CREATED
```

## Scope

This package consolidates local source/code witnesses for the BGS C.75/YAML line-64 sign conflict.
It is a no-run, documentation-only witness package. It does not create or edit `.mod` files, edit
YAML, run pydsge/Dynare, resolve line 64, or certify BGS correctness.

## Question

```text
Do local source/code witnesses resolve the line-64 fork, or must L64-A, L64-B, and L64-C remain
visible for future no-run planning?
```

## Package Files

| file | purpose |
| --- | --- |
| `witness_registry.md` | local witness inventory |
| `witness_comparison_table.md` | side-by-side source/code/absence comparison |
| `local_source_absence_and_access_note.md` | local source/TeX/erratum/access limitations |
| `branch_consequence_table.md` | consequence for L64-A/L64-B/L64-C |
| `non_claims.md` | explicit non-claims and blocked actions |
| `close_record.md` | diagnostics, decision table, next frontier |

## Upstream Artifacts

| artifact | role |
| --- | --- |
| `../line64_c75_pdf_layout_reinspection_2026_06_08.md` | rendered C.75/PDF layout witness |
| `../node_derivations_2026_06_09/BGS-NODE-L64-C75-SIGN/source_anchor_card.md` | node-level source anchor card |
| `../bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | ambiguity and branch ledger |
| `../path_b_no_run_model_file_plan_review_pi_checkpoint_2026_06_09.md` | prior PATH-C witness-frontier contract |
| `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/BANK_SG300_077_c75_local_tex_absence_certificate.md` | local TeX/source absence certificate |
| `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/nodes/BANK_SG300_078_c75_candidate_mod_sign_census.md` | historical diagnostic branch sign census |
| `../bgs_candidate_variant_dossier_2026_06_10/` | current no-run three-world dossier |
| `../bgs_no_run_authoring_template_2026_06_10/` | current comments-only no-run authoring template |

## Boundary

Allowed:

```text
local witness inventory
source/code comparison table
source-absence certificate
branch consequence table
non-claims
```

Blocked:

```text
.mod creation
YAML edit
pydsge/Dynare execution
empirical replication
line-64 sign certification
singleton BGS model claim
corrected BGS model claim
thesis/product/implementation/funding readiness claim
```
