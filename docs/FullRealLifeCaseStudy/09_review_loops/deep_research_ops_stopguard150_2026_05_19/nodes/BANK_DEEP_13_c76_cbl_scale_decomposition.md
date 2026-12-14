# BANK-DEEP-13 Packet: C.76 CBL Scale Decomposition

Date: 2026-05-19
Operation id: `OP-074`
Primary node: `BANK-DEEP-01`
Selected node: `CH-BANK-C76-CBL-SCALE-DECOMPOSITION-01`
Target chapter: Banking mechanism
Target class: `chapter_package`

## Operation Summary

This operation decomposes the CBL term in the old-banker net-worth law C.76. Earlier work identified
that paper C.71 treats central-bank liquidity as an absolute-deviation object and YAML C.76 scales
`cbl(-1)` by `(R-RCBL)/Y`. This packet isolates the exact additive contribution of CBL to the
linearized net-worth law.

It does not derive the measurement normalization from raw data. It proves the algebraic placement of
the CBL term inside the YAML-style C.76 expression.

## Source Witnesses

- CBL scale boundary:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/nodes/BANK_DEEP_09_cbl_liquidity_scale_boundary.md`.
- YAML old-banker net-worth law:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:66`.
- Paper C.71 note and C.76 source:
  `/tmp/dynaremcp_qe_bgs_layout.txt:2328-2370`.

## Decomposition

Write the YAML-style old-banker law as:

```text
n*N_Y = theta/gamma*(core_terms + (R-RCBL)/Y*cbl(-1)) + nn*N_N.
```

Then the CBL contribution is:

```text
theta/gamma * (R-RCBL)/Y * cbl(-1).
```

MathDevMCP certified the decomposition identity after replacing `gamma` by `g` for backend safety.

Backend: `sympy`.
Status: `equivalent`.

## Claim Status Delta

| Claim | Status |
| --- | --- |
| CBL can be ignored in C.76 normalization | `rejected` |
| CBL contribution to old-banker net worth | `proved_as_additive_scaled_term` |
| raw/data measurement normalization for `cbl` | `blocked` |
| source-calibrated `.mod` CBL badge | `blocked_pending_scale_and_OBC_regime` |

## Chapter Readiness Delta

Banking readiness improves to:

```text
C76_CBL_additive_scaled_contribution_certified_measurement_still_blocked
```

The banking chapter can now state exactly where the liquidity scale enters C.76, while still handing
the data-unit normalization to the data/OBC frontier.
