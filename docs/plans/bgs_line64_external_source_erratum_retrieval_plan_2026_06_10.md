# BGS Line-64 External Source / Erratum Retrieval Plan

Date: 2026-06-10

Status:

```text
READY_TO_EXECUTE_AFTER_SKEPTICAL_AUDIT
```

## Objective

Run the authorized option 1 before any model-file/runtime work: retrieve bounded external public
source, erratum, author, and official replication witnesses that could adjudicate the BGS C.75 /
YAML line-64 sign conflict.

This plan starts from the accepted local line-64 witness package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_source_code_witness_package_2026_06_10/
```

## Evidence Contract

| field | value |
| --- | --- |
| scientific question | Can bounded external source, erratum, author, or official replication evidence adjudicate the BGS C.75 line-64 sign conflict? |
| baseline/comparator | local witness package preserving `L64-A_CODE_EULER_NEGATIVE_RD_LAG`, `L64-B_PRINTED_C75_POSITIVE_RD_LAG`, and `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| primary criterion | retrieval package with access log, downloaded/stable public witnesses, witness registry, C.75 comparison table, branch consequence update, close record |
| promotion/pass criterion | only a direct source/erratum/author-code witness that addresses C.75 or the official model equation can downgrade a branch; otherwise all `L64-A/B/C` remain live |
| veto diagnostics | downloaded YAML treated as mathematical truth; repo listing treated as erratum; absence of search hit treated as proof no source exists; branch collapsed without direct evidence; `.mod`/YAML/runtime action started during retrieval |
| explanatory diagnostics | HTTP status, hashes, exact URLs, file inventory, search terms, line-level comparison with local YAML line 64 and printed C.75 witness |
| artifact preserving result | retrieval package under `bgs_line64_external_source_erratum_retrieval_2026_06_10/` and this plan |
| not concluded | BGS correctness, singleton BGS model, corrected model, executable `.mod`, pydsge/Dynare readiness, empirical replication, thesis/PDF progress, product/funding readiness |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: baseline is the accepted local witness package, not a blank reconstruction or pydsge behavior |
| proxy metric drift | pass: number of downloads/search hits is not resolution; only source relevance can change branch status |
| missing stop conditions | pass: stop after retrieval closeout, branch update, and review; do not enter model-file/runtime lane until retrieval verdict is recorded |
| unfair comparison | pass: paper/PDF-positive, YAML-negative, unresolved timing/source hazard, and external access failures all remain visible |
| hidden assumptions | pass with limit: public web retrieval cannot prove no private author source exists |
| stale context | pass: follows `STOP_FOR_HUMAN_SCIENTIFIC_DIRECTION_OR_RUNTIME_MODEL_FILE_SOURCE_GENERATION_AUTHORIZATION`, and user authorized option 1 then 3 |
| environment mismatch | pass: network retrieval uses bounded public URLs/searches; no package installs, clones, pydsge, Dynare, GPU, or long jobs |
| artifact mismatch | pass: outputs answer the retrieval question and do not produce model files |

Audit verdict:

```text
PASS_TO_EXECUTE_BOUNDED_EXTERNAL_RETRIEVAL
```

## Retrieval Scope

Allowed:

```text
public web searches
curl of public source/author/replication/erratum pages
raw GitHub/public source file retrieval
hashing and line-level static inspection
documentation-only branch consequence update
Claude read-only review
```

Blocked until a separate plan:

```text
git clone
package installation
pydsge or Dynare runtime
YAML edit
`.mod` creation
empirical or posterior replication
singleton/corrected model claim
thesis/product/funding progress claim
```

## Initial Seed URLs

| seed_id | purpose | URL |
| --- | --- | --- |
| `EXT-SEED-001` | primary BGS PDF | `https://gregorboehl.com/papers/qe_bgs.pdf` |
| `EXT-SEED-002` | projectlib BGS folder | `https://github.com/gboehl/projectlib/tree/master/bczlb_BS` |
| `EXT-SEED-003` | projectlib BGS readme | `https://raw.githubusercontent.com/gboehl/projectlib/master/bczlb_BS/readme.md` |
| `EXT-SEED-004` | official YAML model spec | `https://raw.githubusercontent.com/gboehl/projectlib/master/bczlb_BS/code/bgs_rnk_exo.yaml` |
| `EXT-SEED-005` | current recommended estimation script noted by readme | `https://raw.githubusercontent.com/gboehl/projectlib/master/bczlb_BS/estimation_scipt.py` |
| `EXT-SEED-006` | author website paper page fallback | `https://gregorboehl.com/` |

## Required Package Files

| step | output |
| --- | --- |
| `EXT-L64-001` | `README.md` |
| `EXT-L64-002` | `retrieval_log.md` |
| `EXT-L64-003` | `external_witness_registry.md` |
| `EXT-L64-004` | `external_c75_comparison_table.md` |
| `EXT-L64-005` | `branch_consequence_update.md` |
| `EXT-L64-006` | `non_claims.md` |
| `EXT-L64-007` | `close_record.md` |

## Decision Rule For Option 3

After retrieval:

| retrieval verdict | model-file/runtime consequence |
| --- | --- |
| direct erratum/source adjudicates C.75 | option 3 may use the adjudicated branch as a named source-supported branch, with non-claims preserved |
| official code confirms YAML-negative but no erratum/source explains printed C.75 | option 3 must preserve `L64-A` as leading official-code branch and `L64-B/C` as stress/unresolved branches |
| no relevant external evidence found | option 3 must preserve all `L64-A/B/C` branches and treat line 64 as unresolved |
| contradictory external evidence found | option 3 must branch on all live worlds and stop before singleton authoring |

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
NO_PRIVATE_SOURCE_ABSENCE_PROOF
```
