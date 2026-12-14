# BGS Snapshot 08 Benchmark Primary Foundation Choice

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Primary-foundation substrate inherited from:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/selected_primary_foundation.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/primary_foundation_selection_review.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/foundation_candidate_registry.md
```

Authority status: audit substrate only. This decision does not authorize equation inventory,
foundation prose, Snapshot 08 prose, BGS correctness claims, local executable baseline claims, or
AI-PostDoc product-capability acceptance.

## Primary Foundation Decision

| field | value |
| --- | --- |
| benchmark_primary_foundation_id | BGS-PF-001 |
| inherited_primary_foundation_id | PF-001 |
| benchmark_primary_source_ids | BGS-SRC-001 and BGS-SRC-002 |
| inherited_primary_source_ids | SRC-001 and SRC-002 |
| benchmark_primary_code_source_ids_or_certificate | BGS-CODE-001 and BGS-CODE-002, with no-run caveat |
| exact source/model selected | Guerrieri-Iacoviello OccBin New Keynesian ZLB model, Section 5 plus companion `occbin_20130531/model_dnk` code pair `dnk.mod`/`dnk_zlb.mod` and `runsim_dnk.m` constraints. |
| scope controlled by primary foundation | Baseline macro foundation for representative-household Euler logic, teachable sticky-price NK structure, notional Taylor rule, actual lower-bound policy rate, two-regime OBC interpretation, and source-to-code correspondence. |
| reason this is the closest teachable spine | It is a standard NK/ZLB/OBC source with inspectable companion code. The BGS benchmark needs a reader-teachable baseline before QE, banking, pydsge, data, and medium-scale complications. |
| reason project-specific variations are not the baseline | BGS adds QE, banking, Smets-Wouters medium-scale blocks, pydsge estimation, data, and OBC complications. Those are benchmark/project variations to map, not the primary foundation. |

## Extension And Variation Roles

| benchmark_extension_id | inherited_id | benchmark_source_id | role | why not primary | mapping to primary scope |
| --- | --- | --- | --- | --- | --- |
| BGS-EXT-001 | EXT-001 | BGS-SRC-003 | Sims-Wu QE-at-ZLB and endogenous QE rule extension | closer to QE policy but larger and no inspected executable code was accepted for local run | map QE rules to notional-policy and binding-ZLB objects |
| BGS-EXT-002 | EXT-002 | BGS-SRC-004 | Smets-Wouters medium-scale real/nominal block extension | anchors many BGS non-financial equations but lacks the OBC code spine | map habit, investment, price/wage Phillips, and Taylor-rule extensions to BGS-PF-001 |
| BGS-EXT-003 | EXT-003 | BGS-SRC-005 | BGS project-specific QE/banking/estimation variation | BGS is the benchmark target and cannot serve as its own canonical foundation | map BGS equations and code blocks to BGS-PF-001 plus BGS-EXT-001/BGS-EXT-002, or record extension gaps |

## Hard Veto Checks

| veto | status | evidence |
| --- | --- | --- |
| More than one `benchmark_primary_foundation_id` | PASS | Only BGS-PF-001 is declared. |
| Primary source is a family label rather than one inspected source/model | PASS | BGS-PF-001 names Guerrieri-Iacoviello Section 5 plus `model_dnk` code pair. |
| Primary lacks accepted source/code rows | PASS_WITH_NO_RUN_CAVEAT | MS01 accepted BGS-SRC-001/BGS-SRC-002; MS02 accepted BGS-CODE-001/BGS-CODE-002 as cited-not-run. |
| Project-specific BGS/QE/banking material is treated as baseline | PASS | BGS is BGS-EXT-003 project variation only. |
| Composite foundation without one primary | PASS | BGS-EXT-001 through BGS-EXT-003 are extensions/variation, not co-primary. |

## Inherited Review Status

| inherited artifact | inherited verdict | benchmark use | limitation |
| --- | --- | --- | --- |
| `primary_foundation_selection_review.md` | `ACCEPT_AS_SUBSTRATE` | MS03 starting substrate | non-authoritative for prose/readiness |
| `selected_primary_foundation.md` | substrate decision | primary choice source of truth | cannot certify later micro-steps |
| `foundation_candidate_registry.md` | candidate summary | extension role cross-check | exact source evidence remains in source registry |

## Non-Claims

- This decision does not certify equation inventory acceptance.
- This decision does not certify foundation prose readiness.
- This decision does not certify BGS banking correctness or QE estimation validity.
- This decision does not certify local executable baseline or pydsge runtime behavior.
- This decision does not authorize Snapshot 08.
- This decision does not certify AI-PostDoc product capability.

## Next Safe Frontier

If MS03 review accepts, proceed to:

```text
MS04 source equation inventory
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
