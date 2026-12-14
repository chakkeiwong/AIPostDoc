# BANK-DEEP-05 Packet: C.75 Rendered Source Adjudication

Date: 2026-05-19
Operation id: `OP-035`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C75-SOURCE-ADJUDICATION`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation resolves one prior ambiguity about C.75. The earlier state allowed two explanations
for the C.75 sign conflict: lossy text extraction or a genuine rendered paper/YAML/primitive
branch. The rendered page witness rules out the first explanation for the current PDF: the published
page visibly prints a plus deposit-return term in C.75, while the YAML and local SDF derivation use
a minus term.

This is not a final paper-typo claim. It is a source-adjudication result that makes the branch tree
more precise.

## Source Witnesses

- Rendered page image:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/source_witnesses/qe_bgs_appendixC_page-057.png`.
- Layout text extraction:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2360-2362`.
- Prior local proof:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_03_c75_sdf_sign_packet.md`.
- YAML C.75:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:64`.

## Rendered Witness Reading

The rendered PDF page 57 shows equation C.75 as a banker SDF equation with a positive
`Omega * r^d_{t-1}` contribution. The same rendered page also shows the preceding paper identity:

```text
Lambda_t / Lambda_{t-1} * R^d_t = 1
```

The prior local derivation from that identity gives the log-linear SDF component:

```text
hat X_t + r^d_t = 0,
hat X_t = -r^d_t.
```

Therefore the rendered page witness and the primitive identity witness are in tension under the
local log-deviation convention.

## Branch Consequences

| World | Previous status | New status |
| --- | --- | --- |
| `BANK-C75-TEXT-EXTRACTION-NOISE` | live possible explanation | `rejected_for_current_pdf_page_57` |
| `BANK-C75-RENDERED-PAPER-PLUS` | live | `admitted_as_rendered_source_witness` |
| `BANK-C75-YAML-MINUS-PRIMITIVE` | dominant local derivation | `still_dominant_under_sdf_identity` |
| `BANK-C75-FINAL-PAPER-TYPO` | blocked | `still_blocked_pending_author_source_or_sign_convention_exclusion` |

## Claim Status Delta

The C.75 branch no longer has a cheap "OCR artifact" exit. The conflict is now:

```text
rendered paper plus sign
vs
primitive SDF identity plus YAML minus sign
```

The remaining safe child work is not more extraction; it is sign-convention adjudication and, if
available, source-TeX or authorial/source-generation evidence.

## Chapter Readiness Delta

Banking readiness improves from:

```text
C75_sdf_minus_branch_strengthened_with_paper_source_adjudication_blocked
```

to:

```text
C75_rendered_plus_vs_primitive_minus_branch_isolated
```

This is thesis-useful because a reader can see exactly why the chapter cannot honestly collapse the
branch into either "paper typo" or "YAML bug" without further source evidence.

