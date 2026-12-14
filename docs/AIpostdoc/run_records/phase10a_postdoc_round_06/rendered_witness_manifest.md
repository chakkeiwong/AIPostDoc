# Phase 10a Round 6 Rendered Witness Manifest

Date: 2026-05-16T23:21:21+05:00
Status: rendered page/equation-region witnesses from local PDF fixture.

## Purpose

Round 5 upgraded text witnesses and proof obligations, but text extraction garbled hats, subscripts,
and line breaks in key equations. Round 6 creates stable rendered witnesses so future Phase 10a
derivations and the final monograph can cite visual evidence rather than chat screenshots or loose
OCR snippets.

| ID | Page | Crop | Objects | SHA256 prefix | Interpretation |
| --- | ---: | --- | --- | --- | --- |
| `bank_page49_balance_networth_entry` | 49 | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page49_balance_networth_entry.png` | C.22 bank balance sheet, C.24 old-bank net worth, C.25 new-bank net worth | `a5d60a5323f6` | Primitive banking balance-sheet and net-worth witnesses. |
| `bank_page50_incentive_focs` | 50 | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page50_incentive_focs.png` | C.26 aggregate net worth, C.27 incentive constraint, C.28 value function, C.29-C.31 FOCs | `c430d0e8eea7` | Primitive witness for deriving C.71 from the binding incentive-constraint FOC. |
| `household_page54_c52_c56` | 54 | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/household_page54_c52_c56.png` | C.52 Euler equation, C.53 deposit rate, C.54 Fisher equation, C.55-C.56 portfolio FOCs | `40892357eb30` | Household witness for C.52-C.56 and Smets-Wouters reference statement. |
| `real_side_page55_c57_c68` | 55 | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/real_side_page55_c57_c68.png` | C.57 MRS/habit, C.58 investment, C.59 capital accumulation, C.60-C.68 real-side equations | `86e665171654` | Real-side and C.57 growth-normalization witness. |
| `bank_page56_c69_c71` | 56 | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page56_c69_c71.png` | C.69-C.70 banking FOCs, C.71 linearized incentive-constraint FOC | `36975c0ff87a` | Linearized banking witness. This crop is needed because text extraction garbles hats/subscripts. |
| `bank_page57_c72_c81` | 57 | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page57_c72_c81.png` | C.72-C.74 shadow values, C.75 SDF, C.76 old-bank law, C.77 new-bank law, C.80 lower bound | `d56c26e5b444` | Rendered witness for C.75-C.80. Page image clarifies symbols that text extraction muddled. |

## Interpretation

These crops are evidence objects, not equation corrections. They support later proof work by making
the source expressions auditable. A future ResearchAssistant page-crop tool should automate this
with equation bounding boxes, OCR alternatives, and source citations.
