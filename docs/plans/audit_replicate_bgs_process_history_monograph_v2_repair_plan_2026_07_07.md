# BGS Process-History Monograph V2 Repair Plan

Date: 2026-07-07

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Trigger

The first process-history monograph draft built a 156-page PDF by adding a
large witness-plate appendix made of selected D447 report pages. That was the
wrong behavior. The appendix acted as page filler and made the artifact look
more substantial than the original narrative actually was.

Failure label:

```text
page_count_padding_with_nonreader_appendix
```

## Objective

Produce a repaired V2 process-history monograph that is honest about substance:

- no page-image appendix;
- no appendix larger than 10--20 pages;
- appendix must be human-readable and explanatory;
- page count must come from original story, background, scientific explanation,
  failure analysis, and tool-design lessons;
- if the resulting PDF is shorter than the eventual 100--200 page target, label
  it honestly as a substantive V2 repair draft, not as final completion.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can we repair the process-history monograph so it no longer uses appendix filler and instead records the BGS process in human-readable prose? |
| Baseline | V1 process-history monograph and user critique that the appendix was useless filler. |
| Primary pass criterion | A compiled V2 PDF with no page-image filler, bounded human-readable appendix, and expanded original narrative. |
| Veto diagnostics | More than 20 appendix pages; appendix made of page images; artifact list substituted for story; page count described as success when produced by padding; no PDF build. |
| Explanatory diagnostics | PDF page count, text extraction, chapter list, appendix length, phrase checks for core topics. |
| Not concluded | Final 100--200 page narrative completion if V2 is shorter; audit-replicate product readiness; final BGS truth. |
| Preserving artifact | `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/` |

## Skeptical Plan Audit

Verdict:

```text
REPAIR_PLAN_PASS_APPENDIX_PADDING_FORBIDDEN
```

The main risk is repeating the same mistake by moving filler into another
container. The repair forbids page-image appendix material and requires any
appendix to be readable prose or compact tables. The second risk is pretending
that a shorter but honest document meets the long-final standard. The repair
therefore requires a candid status label after build.

## Required Artifacts

```text
bgs_replication_bumpy_ride_monograph_v2.tex
bgs_replication_bumpy_ride_monograph_v2.pdf
bgs_replication_bumpy_ride_monograph_v2_pdf_text.txt
build_log_v2.txt
result_note_v2.md
```

## Local Checks

- Build with `latexmk -pdf`.
- Extract text with `pdftotext`.
- Run `pdfinfo` and record page count.
- Verify no `includegraphics` page-plate usage remains.
- Verify appendix is human-readable and bounded.
- Verify major phrases appear: pydsge, Dynare, OccBin, Appendix I--L,
  MathDevMCP, page-count padding, foundation-first, exact replication,
  best-available reconstruction.

## Stop Condition

Stop only after a repaired PDF and result note exist, or after a genuine build
blocker is documented.
