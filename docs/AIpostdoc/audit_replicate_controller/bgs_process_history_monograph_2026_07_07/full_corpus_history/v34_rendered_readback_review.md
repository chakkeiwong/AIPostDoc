# V34 Rendered Readback Review

Date: 2026-07-09

Artifacts reviewed:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v34.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v34_pdf_text.txt
```

## Checks

```text
latexmk: passed
pdfinfo: 107 pages
pdftotext: passed
wc -w: 30552 extracted PDF-text words
anchor scan: V34, V33 Substrate, Concrete Validators, Powerful Model,
Sustained Run, anti-shrink, objective-delta, final-response packet,
invalid stop, safe-work continuation, frontier queue all present
stale V32-final-boundary scan: no stale "This is V32" or "V32 is a longform
recovery candidate" anchors in V34 rendered text
```

## Senior PI Read

Verdict:

```text
candidate_materially_improved_with_phase_close_not_final_acceptance
```

V34 directly answers the complaint that V33 was a substrate-only repair. The
new chapters explain why V33 could not close the memoir, what concrete
validators would have caught the repeated failures, why a powerful model still
stopped early, and what a sustained run should look like.

Remaining limit: this is still a candidate for the PI to read. It should not
be called final acceptance before the PI/target reader accepts the rendered
artifact.

## First-Year PhD Student Read

Verdict:

```text
more_teachable_than_v32_on_process_and_controller
```

The scientific chapters from V32 remain intact. V34 adds a clearer explanation
of traceability, substrate, body delta, exact-route blockage, and
best-available reconstruction. It also explains the "three clocks" problem in
plain language, which helps a student understand why the agent kept stopping.

Remaining limit: the document is still technical and BGS-specific; a final
polish pass could simplify long code/verdict strings.

## Future Tool Developer Read

Verdict:

```text
substantially_stronger_controller_design_memory
```

Chapter 29 is the main improvement. It gives validator inputs, verdicts,
failure caught, kill tests, and residual risks for invalid stops, anti-shrink,
objective delta, artifact-list regression, final-response packets, and
safe-work continuation.

Remaining limit: these are design requirements, not implemented controller
fixtures. Product implementation remains a separate lane.

## Skeptical Reviewer Read

Verdict:

```text
nonclaims_preserved_and_body_delta_real
```

The body delta is real: V34 grows from V32's 26.2k extracted words to 30.6k
and adds four substantive chapters. The final boundary correctly says V34 is a
candidate and does not claim final BGS truth, committee acceptance, product
readiness, runtime execution, public retrieval, or full corpus absorption.

Remaining limit: V34 has not received independent Claude/external review in
this phase.

## Tired Non-BGS Reader Read

Verdict:

```text
new_chapters_reduce_private_project_mystery
```

The new chapters reduce mystery around V33, validator design, model behavior,
and sustained execution. They avoid dropping the reader into raw file lists.

Remaining limit: some earlier chapters still contain dense BGS/D-series
history. A later polish pass could improve transitions and reduce code-string
layout debt.

## Readback Decision

```text
V34_ACCEPTED_AS_BODY_ABSORPTION_CANDIDATE_NOT_FINAL_MEMOIR_ACCEPTANCE
```

Safe next work, if the target remains final memoir acceptance, is PI readback,
optional explicit V34 traceability refresh, layout polish for long
code/verdict strings, and optional independent review.
