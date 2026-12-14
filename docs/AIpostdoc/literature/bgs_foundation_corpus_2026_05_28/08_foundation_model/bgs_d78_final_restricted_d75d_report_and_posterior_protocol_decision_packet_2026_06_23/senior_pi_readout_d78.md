# Senior PI Readout: D78

Date: 2026-06-23

## Bottom Line

D75-D is now the best restricted BGS candidate we have.

It jointly activates `phi_y`, `LEV`, `pac`, and `theta`, fixes
`lamb_cbl=0.149`, has a finite/PD 45-parameter Dynare mode, maps cleanly to a
45-row restricted pydsge surface, has near-matched pydsge-Dynare objective
accounting, and passes MH200 mechanics.

This is not full BGS truth.

## Read This First

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d78_final_restricted_d75d_report_and_posterior_protocol_decision_packet_2026_06_23/rendered/final_restricted_d75d_report_d78.pdf
```

Markdown source:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d78_final_restricted_d75d_report_and_posterior_protocol_decision_packet_2026_06_23/final_restricted_d75d_report_d78.md
```

## Key Numbers

| evidence | value |
| --- | ---: |
| D75-D estimated dimension | 45 |
| D75-D Hessian finite entries | 2025 / 2025 |
| D75-D mode `fval` | 1052.2718610901754 |
| pydsge `lprob` | -1050.2603826704933 |
| Dynare matched-H objective | -1052.2719 |
| objective residual | 2.0115173295066597 |
| likelihood residual | 0.24187429993378373 |
| MH200 finite draws | 9000 / 9000 |
| MH200 finite log posterior | 200 / 200 |

## Remaining Blockers

Active `lamb_cbl`, the full 54-row surface, posterior convergence,
shock/counterfactual replication, and unique final BGS truth remain unresolved.

## Decision Needed

Choose one:

```text
Option A: accept restricted D75-D report as the current documentation endpoint.
Option B: authorize a real posterior protocol from D75-D.
Option C: return to source-backed active-lamb_cbl/full-54 repair.
```

My recommendation: accept D75-D as the current leading restricted candidate,
but do not use it for posterior/counterfactual claims unless Option B is run.
