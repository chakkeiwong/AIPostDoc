# V32 Anti-Regression Gate Result

Date: 2026-07-09

Candidate:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v32_pdf_text.txt
```

## Verdict

```text
V32_BUILT_LONGFORM_RECOVERY_CANDIDATE_WITH_FINAL_MEMOIR_LIMIT
```

V32 fixes the V31 shrink-to-safety problem by restoring the longform V29 body
and adding the post-V29 target-class correction. It is a material document
candidate, not merely a plan or control packet.

It should not be called the final accepted memoir. It is 94 pages and about
26.2k extracted words, still below the originally discussed 100--200 page
longform standard and still short of a demonstrated full 37k-file absorption.

## Build And Size Checks

```text
latexmk -pdf: passed
pdftotext: passed
pdfinfo pages: 94
PDF size: 462140 bytes
TeX words: 22061
Extracted PDF text words: 26186
V29 extracted words: 24155
V31 extracted words: 10310
```

Residual layout debt: LaTeX reports overfull/underfull boxes from long
math/code/verdict strings. They do not block the PDF build, but they remain
polish debt before any final memoir claim.

## Gate Table

| Gate | Status | Evidence |
| --- | --- | --- |
| Evidence gate | pass with limits | V32 uses the V29 longform body plus V30/V31 failure-recovery records and seed episode dossiers. |
| Dossier gate | partial | Ten final-memoir seed dossiers exist, and older deep dossiers exist, but the ten seed dossiers remain concise rather than 1--3 page final dossiers. |
| Traceability gate | pass with limits | Existing chapter/design matrices cover the V30/V31 scaffold; V32 adds a new recovery chapter that should receive a refreshed row. |
| Design-mechanism gate | pass with limits | V32 restores detailed validator/kill-test chapters and adds V29--V32 anti-shrink/anti-ledger analysis; implementation examples remain prose-level. |
| Reader-background gate | pass | V32 explains BGS, pydsge, Dynare, OBC, Appendix I--L, D447, and the stop-go failure before relying on internal labels. |
| Anti-artifact-list gate | pass | V32 is mostly explanatory prose and avoids witness-page padding. |
| Anti-short-document gate | partial/fail for final | V32 repairs V31 shrinkage and exceeds V29 scale, but remains below the 100--200 page final-memoir target. |
| Why-controls-failed gate | pass with limits | V32 contains substantial analysis of prompt, goal, governance, local-completion, artifact-reward, context-loss, proxy-promotion, and invalid-stop failures. More concrete implementation logs could still deepen it. |
| Corpus-honesty gate | pass | V32 states that it does not prove full 37k-file absorption. |
| Positive-explanation gate | pass | V32 gives positive scientific/process/tool lessons rather than only nonclaims. |
| Rendered-persona gate | pending companion readback | See `v32_rendered_readback_review.md`. |
| Invalid-stop gate | fail for overall final completion | Safe next work remains if the endpoint is the final 100--200 page memoir. V32 may close this phase only as a candidate with gaps. |

## Main Repair Relative To V31

V31 was a clean control-scaffold candidate but only 38 pages and about 10.3k
extracted words. V32 explicitly rejects latest-version bias and restores V29's
longform body. The new Chapter 27, "The V29--V32 Recovery As A Test Case",
turns that failure into a tool-design rule:

```text
merge the strongest body with the strongest gate;
do not accept latest-version shrinkage unless missing substance is proven to
be padding or irrelevant.
```

## Remaining Repairs Before Final-Memoir Acceptance

1. Refresh the chapter-to-episode and design-traceability matrices for the new
   V32 recovery chapter.
2. Expand the ten seed final-memoir dossiers toward the intended 1--3 page
   standard or cite the older deep dossiers as the accepted substrate with a
   clear merge map.
3. Add more concrete examples from actual run logs/state files for the design
   mechanisms, especially invalid-stop and objective-delta validators.
4. Polish long code/verdict strings to reduce overfull boxes.
5. Decide whether the final target remains 100--200 pages; if yes, continue
   expansion from the deep dossiers rather than claiming V32 final.

## Nonclaims

This gate result does not claim final memoir acceptance, product readiness,
universal audit-replicate capability, final BGS truth, committee acceptance,
runtime execution, public retrieval, or total corpus absorption.
