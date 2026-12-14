# V34 Anti-Regression Gate Result

Date: 2026-07-09

Candidate:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v34.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v34.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v34_pdf_text.txt
```

Plan:

```text
docs/plans/bgs_process_history_v34_body_absorption_subplan_2026_07_09.md
```

## Verdict

```text
V34_BUILT_BODY_ABSORPTION_CANDIDATE_WITH_FINAL_MEMOIR_LIMITS
```

V34 is a material body rewrite from V32, not a metadata-only rebuild and not a
substrate-only checkpoint. It copies V32 forward, absorbs the V33
evidence-substrate repair into reader-facing chapters, and rebuilds the PDF.

It should not be called final memoir acceptance. It is a stronger longform
candidate and now crosses the crude 100-page PDF count, but final acceptance
still requires human/target-reader judgment and any chosen final polish/review
frontier.

## Build And Size Checks

```text
latexmk -pdf: passed
pdftotext: passed
pdfinfo pages: 107
PDF size: 493444 bytes
TeX words: 25692
Extracted PDF text words: 30552
V29 extracted words: 24155
V31 extracted words: 10310
V32 extracted words: 26186
V34 extracted words: 30552
```

Known layout debt remains: the log contains overfull/underfull boxes from long
math/code/verdict strings. These do not block the build, but they remain polish
debt before a final typeset memoir claim.

## Body Delta

New V34 material includes:

```text
Executive-story V34 repair rule
Chapter 28: The V33 Substrate And What It Actually Bought
Chapter 29: Concrete Validators, Not Helpful Slogans
Chapter 30: Why A Powerful Model Was Not Enough
Chapter 31: What A Sustained Run Should Look Like
Updated Final Boundary
```

The V34 body adds about 4.4k extracted rendered-text words over V32 and moves
the PDF from 94 to 107 pages.

## Gate Table

| Gate | Status | Evidence |
| --- | --- | --- |
| Evidence gate | pass with limits | V34 uses V32 longform body plus V33 deep merge, chapter traceability, and design traceability. |
| Dossier gate | pass with limits | V33 mapped the ten seed dossiers to deep dossiers; V34 translates that substrate into prose. |
| Traceability gate | pass with limits | V33 chapter/design matrices cover current V32 structure; V34 adds chapters 28--31 and this result records their role. A future matrix refresh can index them explicitly. |
| Design-mechanism gate | improved/pass with limits | Chapter 29 gives six validator examples with input, verdict, failure caught, kill test, and residual risk. |
| Reader-background gate | improved/pass | Chapter 28 explains what V33 bought in plain language before using traceability labels. |
| Anti-artifact-list gate | pass | V34 summarizes matrices in prose rather than pasting raw paths/tables into the body. |
| Anti-short-document gate | pass for V34 candidate | V34 preserves V32 longform body and grows to 107 pages/30.6k extracted words. |
| Why-controls-failed gate | improved/pass | Chapter 30 explains conversation clock, command clock, research clock, natural-language plan weakness, and review-scope weakness. |
| Sustained-run gate | improved/pass | Chapter 31 specifies before/during/stop behavior for sustained runs and the V32/V33/V34 example. |
| Corpus-honesty gate | pass | V34 does not claim full 37k-file absorption. |
| Positive-explanation gate | pass | V34 gives positive design conclusions, not only nonclaims. |
| Rendered-persona gate | companion complete | See `v34_rendered_readback_review.md`. |
| Invalid-stop gate | pass for phase close, fail for final memoir endpoint | V34 closes this body-absorption phase with a candidate and gap report. It does not close the broader final memoir target if the PI still wants further polish/review. |

## Remaining Repairs Before Final-Memoir Acceptance

```text
final_memoir_acceptance: not claimed
human_PI_read_acceptance: pending
full_37k_corpus_absorption: not claimed
layout_polish_for_long_code_strings: pending
explicit V34 chapter traceability matrix refresh: optional next polish
implemented validator code fixtures: not part of this memoir body phase
external/Claude review of V34: not run in this phase
```

## Nonclaims

This gate result does not claim product readiness, universal paper replication,
final BGS truth, committee acceptance, runtime execution, public retrieval,
full corpus absorption, or implementation of the described validators.
