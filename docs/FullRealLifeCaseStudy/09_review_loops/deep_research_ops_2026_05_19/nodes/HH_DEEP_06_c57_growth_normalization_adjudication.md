# HH-DEEP-06 Packet: C.57 Growth-Normalization Adjudication

Date: 2026-05-19
Primary node: `HH-DEEP-01`
Child node: `CH-HH-C57-SOURCE-01`
Target chapter: Household block
Target class: `chapter_package`

## Operation Summary

This operation adjudicates the current C.57 normalization conflict without claiming final paper-error
certainty. It compares the paper-text witness, YAML implementation, and algebraic equivalence checks.

## Source Witnesses

- Paper linearized household block:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:3026-3032`.
- YAML household wage/MRS equations:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:29-30`.
- Prior habit/SDF packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_01_habit_sdf_packet.md`.

## Evidence

The YAML uses `h/gamma` in both actual and flexible wage/MRS equations:

```text
wh = 1/(1-h/gamma)*(c_r-h/gamma*c_r(-1)) + sig_l*l_r
```

The paper-text extraction around C.57 instead displays a term consistent with `h*gamma`.
The extraction is not enough to declare a typo because the rendered equation should still be
checked against the original page image/crop before a final paper-text claim is made.

MathDevMCP did not certify generic equivalence:

```text
h/gamma == h*gamma
```

under only `gamma != 0`; the residual remains proportional to `h*(1/gamma - gamma)`.
It also did not certify generic equivalence between:

```text
1/(1-h/gamma)
1/(1-h*gamma)
```

under denominator nonzero assumptions.

## Claim Status

| Claim | Status |
| --- | --- |
| YAML C.57 uses `h/gamma` | `source_witness_admitted` |
| paper text extraction appears to use `h*gamma` | `text_extraction_witness_admitted_but_visual_check_required` |
| `h/gamma` and `h*gamma` are generically equivalent | `rejected_without_extra_restriction` |
| final paper typo claim | `blocked_pending_rendered_equation_or_pdf_crop_review` |

## Hypothesis-World Consequences

| World | Decision |
| --- | --- |
| `HH-C57-YAML-H-OVER-GAMMA` | remains the implementation/source-code world. |
| `HH-C57-PAPER-H-TIMES-GAMMA` | remains a paper-text witness world but cannot be promoted until visual witness review. |
| `HH-C57-EQUIVALENT-NORMALIZATIONS` | rejected generically. |
| `HH-C57-TYPO-CERTAINTY` | blocked. |

## Chapter Readiness Delta

The household chapter gains a sharper C.57 claim boundary:

```text
generic_equivalence_rejected_but_final_typo_claim_blocked
```

This prevents the chapter from using a vague "C.57 typo" claim while preserving the important
hypothesis split for future work.
