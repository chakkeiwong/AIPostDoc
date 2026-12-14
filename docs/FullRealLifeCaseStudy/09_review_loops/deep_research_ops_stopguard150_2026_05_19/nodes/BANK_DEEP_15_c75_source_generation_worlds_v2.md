# BANK-DEEP-15 Packet: C.75 Source-Generation Worlds V2

Date: 2026-05-19
Operation id: `OP-116`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C75-SDF-SOURCE-GENERATION-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation updates the C.75 sign-world ranking after the household OP-111 to OP-115 batch. It
does not make a final paper-error or corrected-model claim.

## Source Witnesses

- Banker value function uses the household multiplier ratio:
  `/tmp/dynaremcp_qe_bgs_layout.txt:1997-2005`.
- Prior C.75 SDF-household link:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_10_c75_sdf_household_link_packet.md`.
- Household section boundary V2:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/HH_DEEP_20_household_section_boundary_v2.md`.
- Rendered C.75 plus witness and YAML minus witness:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_05_c75_rendered_source_adjudication.md`;
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:63-64`.

## World Ranking

| World | Status | Evidence | Missing promotion evidence |
| --- | --- | --- | --- |
| `C75-YAML-MINUS-SDF-RATIO` | `dominant_local_world` | C.23 uses `Lambda_{t+1}/Lambda_t`; local SDF-ratio algebra gives negative deposit-return contribution. | full source-generation path from C.23/C.74 to C.75. |
| `C75-PAPER-PLUS-RENDERED` | `source_witness_survives` | rendered C.75 source shows plus. | convention/source evidence explaining why plus is not a typo. |
| `C75-INVERSE-SDF-RATIO` | `survives_as_rescue_world` | would reverse the sign if C.75 uses inverse ratio. | source line identifying inverse ratio in C.75. |
| `C75-DEPOSIT-SIGN-REVERSAL` | `survives_as_rescue_world` | possible if `rd` is defined with opposite sign. | source line defining C.75 `rd` differently from C.53/YAML. |
| `C75-FINAL-TYPO` | `blocked_strong_candidate` | YAML minus plus household/SDF route is strong. | author/source TeX or complete primitive source-generation proof. |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| household updates decide C.75 alone | `rejected` |
| C.75 YAML-minus world | `strengthened_as_dominant_local_world` |
| C.75 rendered-plus world | `source_witness_survives` |
| final typo/paper-error claim | `blocked` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C75_source_generation_worlds_reranked_after_household_v2
```

The chapter can now connect the household multiplier/C.57 work to banking C.75 without collapsing
the surviving plus-world rescue branches.
