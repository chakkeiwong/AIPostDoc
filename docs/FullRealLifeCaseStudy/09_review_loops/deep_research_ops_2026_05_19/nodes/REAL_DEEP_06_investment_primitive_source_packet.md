# REAL-DEEP-06 Packet: Investment Primitive Source And Trend-Adjusted Beta Mapping

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child node: `CH-REAL-INVESTMENT-PRIMITIVE-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation strengthens the real-side investment chapter by tying the YAML investment Euler and
capital-accumulation equations to the paper's capital-producer primitive source. It certifies the
trend-adjusted beta algebra that links the source expression to the YAML coefficient form, while
leaving the full adjustment-cost derivation blocked.

## Source Witnesses

- Capital-producer primitive text:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2413-2450`.
- Linearized investment and capital equations:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:3033-3058`.
- YAML investment Euler and capital law:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:22-24,45`.
- YAML `betabar` definition:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:166`.

## Certified Algebra

The paper states that the investment dynamics use a trend-adjusted discount factor of the form:

```text
beta * gamma^(1-sigma_c)
```

YAML defines:

```text
betabar = beta*gamma^(-sig_c)
```

and uses `betabar*gamma` in the investment equation. MathDevMCP certified:

```text
beta*gamma^(-sig_c)*gamma = beta*gamma^(1-sig_c)
```

under `gamma != 0`.

## Primitive Source Boundary

The source text admits:

- capital producers buy and restore used capital;
- investment adjustment costs make the investment decision dynamic;
- steady state has `S = 0`, `S' = 0`, and `S'' > 0`;
- the linearized C.58 coefficient on Tobin's q is governed by the adjustment-cost curvature.

This strengthens the interpretation:

```text
YAML phiss <-> source S''
YAML betabar*gamma <-> trend-adjusted beta
```

but it still does not prove the full FOC because the extracted source does not provide a clean
machine-checkable derivation from the nonlinear capital-producer objective to every YAML term.

## Claim Status

| Claim | Status |
| --- | --- |
| trend-adjusted beta mapping | `certified` |
| `phiss` as adjustment-cost curvature candidate | `source_witness_strengthened` |
| C.58 coefficient template | `candidate_derivation_strengthened` |
| full primitive investment FOC | `blocked_pending_complete_nonlinear_to_linear_derivation` |

## Chapter Readiness Delta

Real-side readiness improves to:

```text
investment_primitive_source_linked_with_beta_mapping_certified
```

This is a real chapter-package improvement because it replaces a vague "investment FOC blocked"
with a certified coefficient mapping plus a precise remaining derivation debt.
