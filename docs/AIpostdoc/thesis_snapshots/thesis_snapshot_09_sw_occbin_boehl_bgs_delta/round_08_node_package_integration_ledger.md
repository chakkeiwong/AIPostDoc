# Round 8 Node Package Integration Ledger

Date: 2026-06-17

Plan record:

```text
docs/plans/bgs_expanded_source_led_derivation_chapter_plan_2026_06_15.md
ROUND8_SOURCE_SURPASSING_CHAPTER_INTEGRATION_FROM_NODE_PACKAGE
```

Baseline:

```text
Round 6 main PDF: 83 pages
Round 7 per-node package: 11 pages
```

Artifact:

```text
thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf
```

## Integration Ledger

| node | same-TeX integration | local verdict |
| --- | --- | --- |
| C.75/SDF timing/sign | existing branch equations preserved and kept as branch consequences | pass |
| C.77/L68 asset base | existing bank-held versus total-asset branches preserved | pass |
| C.79 long-bond coefficient | added level-return derivation, positive-form row, and sign/name boundary row | pass |
| liquidity level/log/measurement | added absolute-level and measurement-bridge rows | pass |
| EQ8/C.59 investment shock | existing BGS/YAML factor and SW/Pfeifer comparator preserved | pass |
| C.62 capital return | added level-payoff derivation and effective-capital timing guard | pass |
| post-C.96 YAML boundary | added printed-appendix subset relation against the full BGS equation system | pass |

## Checks

| check | result | evidence |
| --- | --- | --- |
| plan patched | pass | execution record added to chapter plan |
| `latexmk -pdf` | pass | main PDF rebuilt |
| PDF page count | pass | 84 pages |
| `pdftotext` refresh | pass | `pdf_text_extract.txt` refreshed |
| rendered target phrases | pass | rendered text contains C.79 source-level timing, liquidity absolute-deviation bridge, C.62 timing, and printed Appendix C/YAML boundary |
| leakage search | pass | no `AUDIT_VERDICT`, `ROUND8`, `CURRENT_LIVE_BRANCH`, `round_07`, `round_08`, `governance`, `sidecar`, `file_manifest`, `NO_RUNTIME`, or `execution record` markers in rendered PDF text |
| MathDevMCP C.79 algebra | pass | SymPy verified rearrangement |
| MathDevMCP C.62 algebra | pass | SymPy verified rearrangement |

Build notes: the log contains minor overfull boxes already consistent with
prior builds. They do not block the Round 8 PDF.

## Verdict

```text
ROUND8_NODE_PACKAGE_INTEGRATED_INTO_MAIN_PDF_ACCEPTED_FOR_SLICE
NOT_FULL_SOURCE_SURPASSING_BGS_DERIVATION
NO_RUNTIME_AUTHORIZATION
```

This is a meaningful reader-facing thesis delta. It does not certify final
BGS correctness, singleton branch truth, executable readiness, or runtime
debugging.
