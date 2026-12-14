# BANK-DEEP-06 Packet: C.77 Rendered Source And YAML Runtime Split

Date: 2026-05-19
Operation id: `OP-036`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C77-SOURCE-RUNTIME-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation adds rendered source evidence to the C.77 fork. The prior branch-pruning packet
proved that the paper-style bank-held new-banker entry law and YAML aggregate-asset law are not
generically equivalent under market clearing. This operation verifies that the rendered PDF page
itself prints the bank-held variables `kb` and `bb` in C.77, while YAML line 68 uses aggregate
variables `k` and `b`.

The result is not a code-bug claim. It is a source/runtime split that forces the surviving YAML
aggregate world to be explained as an implementation shortcut, special-case alias, source-generation
artifact, or bug only after additional evidence.

## Source Witnesses

- Rendered page image:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/source_witnesses/qe_bgs_appendixC_page-057.png`.
- Layout text extraction:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2374`.
- Prior residual proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_02_c77_branch_pruning_packet.md`.
- YAML C.77:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:68`.

## Rendered/YAML Comparison

Rendered paper C.77:

```text
N_N n_{n,t} = omega/gamma * (K_b(q_{t-1}+k_{b,t-1}) + Q^b B_b(q^b_{t-1}+b_{b,t-1}))
```

YAML line 68:

```text
nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))
```

The difference is not merely notation. The rendered paper witness uses bank-held asset deviations
`kb, bb`; the YAML witness uses aggregate asset deviations `k, b`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| rendered paper C.77 uses bank-held variables | `admitted_rendered_witness` |
| YAML C.77 uses aggregate variables | `admitted_yaml_witness` |
| paper/YAML C.77 are generic aliases | `rejected_by_prior_residual_proof` |
| YAML aggregate C.77 is a code bug | `not_admitted` |
| YAML aggregate C.77 is an implementation shortcut or special-case alias | `survives_pending_runtime/source_generation_evidence` |

## Chapter Readiness Delta

Banking readiness improves from:

```text
C77_generic_non_equivalence_with_source_runtime_explanation_open
```

to:

```text
C77_rendered_bankheld_vs_yaml_aggregate_split_with_runtime_worlds_explicit
```

The next safe child operation is to formulate the exact runtime/source-generation worlds that would
make YAML aggregate C.77 defensible without claiming generic equivalence.

