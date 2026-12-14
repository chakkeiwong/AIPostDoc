# BANK-DEEP-11 Packet: C.75 Inverse-SDF World Certificate

Date: 2026-05-19
Operation id: `OP-072`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C75-INVERSE-SDF-WORLD-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation formulates the strongest surviving sign-convention rescue world for rendered C.75:
the paper-plus sign could be consistent if C.75 uses the inverse SDF ratio rather than the SDF ratio
in the local derivation. The operation does not admit this world; it specifies the exact evidence
needed to promote or prune it.

## Source Witnesses

- Paper SDF identity and rendered C.75:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2354-2362`.
- YAML C.75:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:64`.
- C.75 SDF sign packet:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_03_c75_sdf_sign_packet.md`.

## Competing SDF Worlds

| World | Definition | Deposit-return sign | Current decision |
| --- | --- | --- | --- |
| `SDF-RATIO` | `x_t = log(Lambda_t/Lambda_{t-1})` | `x_t = -r^d_t` | dominant under paper identity and YAML |
| `INVERSE-SDF-RATIO` | `z_t = log(Lambda_{t-1}/Lambda_t)` | `z_t = +r^d_t` | possible convention rescue, not evidenced |
| `DEPOSIT-SIGN-REVERSAL` | paper C.75 uses `r^d` with opposite sign to C.53/C.74 | plus | possible but currently low rank |

## Evidence Needed

To promote the inverse-SDF world, a later run must find one of:

- a source definition that `Omega` in C.75 is tied to `Lambda_{t-1}/Lambda_t` rather than
  `Lambda_t/Lambda_{t-1}`;
- a source-generation rule showing the displayed C.75 uses the inverse local variable;
- a consistent derivation from C.34 to C.75 that produces the plus sign without reversing C.53/C.74.

To prune the inverse-SDF world, it is enough to show that the same `Omega` local variable in C.34/C.75
uses the SDF ratio and that C.53/C.74 define `r^d` with the same sign used in YAML.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| rendered-plus C.75 has no possible sign-convention rescue | `rejected` |
| inverse-SDF rescue world | `specified_not_admitted` |
| YAML-minus primitive world | `still_rank_1_under_current_evidence` |
| final typo claim | `blocked` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C75_inverse_sdf_rescue_world_specified_with_promotion_pruning_tests
```

The branch tree is now fairer: it does not overclaim typo, but it also refuses to treat an unspecified
inverse-SDF convention as already proven.
