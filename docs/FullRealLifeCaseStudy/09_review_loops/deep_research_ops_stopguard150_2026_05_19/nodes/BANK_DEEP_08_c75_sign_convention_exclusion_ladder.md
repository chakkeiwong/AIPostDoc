# BANK-DEEP-08 Packet: C.75 Sign-Convention Exclusion Ladder

Date: 2026-05-19
Operation id: `OP-054`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C75-SIGN-CONVENTION-EXCLUSION`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation creates the next research ladder for the C.75 sign conflict. The rendered paper
witness is plus; the primitive SDF identity and YAML branch are minus under the local convention.
The remaining work is to exclude or admit sign-convention worlds systematically rather than jumping
to a final paper-typo claim.

## Source Witnesses

- Rendered C.75 source packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_05_c75_rendered_source_adjudication.md`.
- Prior C.75 SDF proof packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_03_c75_sdf_sign_packet.md`.
- Paper value-function/SDF source:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2035-2120`.
- Linearized C.75 source:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2344-2362`.

## Exclusion Ladder

| Candidate explanation | Current status | Evidence needed |
| --- | --- | --- |
| OCR/text extraction artifact | `rejected_for_current_pdf` | already excluded by rendered page |
| local log-deviation convention gives minus | `dominant_primitive_branch` | preserve derivation trace from `Lambda_t/Lambda_{t-1} R^d_t=1` |
| paper uses opposite definition of `r^d` in C.75 only | `possible_but_unproved` | source definition showing `r^d` sign reversal relative to C.53/C.74 |
| paper C.75 sign typo | `possible_but_not_admitted` | source TeX, author note, or exhaustive sign-convention exclusion |
| YAML sign bug | `possible_but_low_rank` | evidence that primitive identity is not the intended source for YAML C.75 |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| final C.75 typo claim | `blocked` |
| sign-convention exclusion path | `specified` |
| paper-plus branch | `admitted_rendered_witness` |
| YAML-minus branch | `dominant_under_current_primitive_derivation` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C75_sign_convention_exclusion_ladder_specified
```

This prevents the banking chapter from stopping at an unresolved sign conflict and gives the next
safe research operations.

