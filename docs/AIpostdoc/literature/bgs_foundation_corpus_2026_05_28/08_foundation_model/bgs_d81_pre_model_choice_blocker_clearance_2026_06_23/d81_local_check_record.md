# D81 Local Check Record

Date: 2026-06-23

## Render Check

Command:

```text
pandoc final_report_d81.md -o rendered/final_report_d81.pdf --pdf-engine=xelatex --toc --metadata title="BGS D81 Blockers 2-6 Before Lambda_CBL Model Choice"
```

Result:

```text
exit code: 0
PDF: rendered/final_report_d81.pdf
pages: 5
size: 42K
```

## Rendered Text Sanity Check

`pdftotext` extraction confirmed the PDF contains:

- D81 verdict:
  `D81_PRE_MODEL_CHOICE_BLOCKERS_NARROWED_WITH_EXACT_REMAINING_WORK`;
- explicit statement that D81 does not decide between `lambda_CBL=0` and
  `lambda_CBL=0.149`;
- blocker 2 row audit summary;
- blocker 3 posterior-diagnostics nonclaim;
- blocker 4 objective residual numbers;
- blocker 5 D80 profile replay `-11` quarantine;
- blocker 6 shock/counterfactual readiness gate;
- D82 handoff to two-candidate posterior and economic comparison.

## Artifact Checks

| artifact | status |
| --- | --- |
| `d81_phase_result.md` | present |
| `d81_gap_ledger.md` | present |
| `senior_pi_readout_d81.md` | present |
| `final_report_d81.md` | present |
| `d81_run_manifest.md` | present |
| `rendered/final_report_d81.pdf` | present |
| `docs/plans/bgs_d82_two_candidate_lambda_cbl_posterior_economic_comparison_plan_2026_06_23.md` | present |

## Nonclaim Check

The D81 report and phase result preserve the required nonclaims:

```text
No choice between lambda_CBL=0 and lambda_CBL=0.149.
No posterior convergence or posterior validity.
No shock extraction or counterfactual readiness.
No exact pydsge-Dynare equivalence.
No full 54-row BGS model.
No final unique BGS truth or QE/CBL headline replication.
```
