# REAL-DEEP-07 Packet: Calvo Primary Source Mapping For Price And Wage Blocks

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child node: `CH-REAL-CALVO-PRIMARY-SOURCE-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation upgrades the real-side Calvo work from "primary template missing" to "BGS local
primary source mapped, full coefficient derivation still blocked." It maps the local BGS source text
for price and wage setting to the YAML C.67/C.68 terms.

## Source Witnesses

- Price-setting primitive and indexation source:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2480-2525`.
- Wage-setting primitive and indexation source:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:2578-2670`.
- Linearized price/wage Phillips curve explanation:
  `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/qe_bgs_pdftotext.txt:3098-3152`.
- YAML C.67/C.68 and `kappa` formulas:
  `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:41-43,184-185`.

## Mapping

| Primitive source object | YAML/linearized object | Status |
| --- | --- | --- |
| Calvo price adjustment probability `zeta_p` | `zeta_p` in `kappa` and price Phillips curve | `source_mapped` |
| price indexation degree `i_p` | lagged inflation coefficient in C.67 | `source_mapped` |
| Kimball price aggregator curvature `epsilon` and markup `Phi_p/lamb_p` | denominator of `kappa` and marginal-cost loading | `source_mapped_but_not_fully_derived` |
| wage Calvo probability `zeta_w` | `zeta_w` in `kappa_w` and wage Phillips curve | `source_mapped` |
| wage indexation degree `i_w` | wage/inflation lag terms in C.68 | `source_mapped` |
| wage markup `lamb_w` and labor aggregator curvature `epsilon` | denominator of `kappa_w` and wage markup term | `source_mapped_but_not_fully_derived` |
| household MRS `wh` | wage markup driver `(wh-w)` | `source_mapped` |

## What This Operation Does Not Prove

It does not derive the full Calvo FOCs from the nonlinear maximization problems. It does not prove
the exact `kappa` or `kappa_w` formulas from first principles. It does not remove the need for a
coefficient side-condition ledger.

## Claim Status

| Claim | Status |
| --- | --- |
| local BGS price-setting primitive source exists | `admitted` |
| local BGS wage-setting primitive source exists | `admitted` |
| source-to-YAML object map for C.67/C.68 | `partial_pass` |
| exact coefficient derivation for `kappa`, `kappa_w` | `blocked` |
| recognizable-Calvo shortcut to thesis-grade | `rejected` |

## Chapter Readiness Delta

Real-side readiness improves from:

```text
blocked_pending_primary_template_mapping
```

to:

```text
calvo_primary_source_mapped_coefficient_derivation_blocked
```

This is a real chapter improvement because the next frontier is now exact coefficient derivation,
not merely finding whether a primary source exists.
