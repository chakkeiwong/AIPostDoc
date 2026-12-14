# Round 4 Close Record

Date: 2026-06-16

Subplan:
`docs/plans/bgs_round4_source_surpassing_forensic_derivation_execution_plan_2026_06_16.md`

## What Changed

The current derivation TeX/PDF was rewritten in the same artifact family:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex
  thesis_snapshot_08_sw_occbin_boehl_bgs_delta.pdf
  pdf_text_extract.txt
```

New reader-facing mathematical material:

| addition | purpose |
| --- | --- |
| `Scalar Asset-Price Example: Why Duration Matters` | shows why OccBin/Boehl OBC solution is not a static max rule |
| `Scalar Spell Check In Boehl Notation` | translates scalar spell verification into `(l,k)` inequalities |
| BGS source-order map for C.39-C.43 | connects notional rule, actual lower-bound rate, liquidity, and QE processes |
| BGS spell-index derivation | writes the BGS max row as a Boehl/OccBin selector and spell check |
| source-order derivation of C.78-C.85 | derives fiscal, long-bond, purchase residual, and observable-scaling rows |
| `Coherence Rules That The Delta Must Preserve` | records notional/actual, gross/net, bank/total, level/log, liquidity, and measurement conventions |
| expanded final stop section | states what is now solved and what remains forensic |

New sidecars:

```text
round_04_source_copy_map.md
round_04_five_loop_rewrite_ledger.md
round_04_consistency_and_self_containment_audit.md
round_04_common_sense_persona_read.md
round_04_claude_review_status.md
round_04_close_record.md
```

## Checks

| check | result |
| --- | --- |
| `latexmk -pdf` | pass |
| PDF page count | 81 pages |
| `pdftotext` refresh | pass |
| rendered procedural-leakage search | pass |
| undefined-reference search | pass |
| overfull warnings | two minor warnings remain, both pre-existing/small formatting issues |
| local five review/rewrite loops | pass, all produced same-TeX deltas |
| Claude review | unavailable; two attempts timed out/hung with no output |

## Honest Verdict

This is a real source-led derivation improvement. It is not a final BGS model
and not a model-debugging authorization. The document is more self-contained
for lower-bound/OBC logic and for BGS policy, liquidity, fiscal, purchase, and
measurement rows. It still does not surpass the best possible source package
for every BGS Appendix C row.

## Next Frontier

```text
COMPLETE_SOURCE_ANNOTATED_BGS_APPENDIX_C_ROW_TABLE
```

Before runtime/model debugging, create a row-by-row BGS Appendix C table that
assigns every remaining equilibrium, observable, shock, and measurement row to
one of:

```text
copied source row
source-compressed derivation filled in the TeX
source ambiguity requiring branch node
implementation-only witness
deferred because not needed for the first candidate family
```

Then convert the unresolved rows into per-node derivation files and review the
branch tree against the source-surpassing foundation.

## Non-Claims

No final debugged BGS model, no singleton corrected model, no branch truth, no
runtime readiness, no executable readiness, no estimation/replication, and no
Claude acceptance are claimed.
