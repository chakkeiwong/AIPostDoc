# V29 Failed Final-Memoir Baseline

Date: 2026-07-09

Plan:

```text
docs/plans/bgs_process_history_v29_failure_recovery_master_plan_2026_07_09.md
```

Baseline artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v29.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v29.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v29_pdf_text.txt
```

## Target-Class Correction

Earlier records accepted V29 under this narrow target class:

```text
chronological_scene_expansion_checkpoint
```

The user's readback evaluates the stronger target class:

```text
final_human_readable_forensic_process_history_and_tool_design_monograph
```

Under the stronger target class, V29 fails. The earlier checkpoint acceptance
does not transfer.

## Measured Baseline

Local checks on 2026-07-09:

```text
pdfinfo pages: 87
PDF size: 448148 bytes
TeX word count: 20239
Extracted PDF text word count: 24155
Existing shallow episode dossier files: 20
Existing deep episode dossier files: 18
```

These measurements are explanatory only. The failure is not just length. The
main failure is that the document did not turn the available dossier substrate
into a complete human-readable forensic narrative and an engineered tool-design
argument.

## Failure Findings

1. V29 is a checkpoint, not a final memoir. It says this itself in its boundary
   note.

2. V29 is too small for the intended 100--200 page longform standard, but page
   count alone is not the core issue.

3. V29 mentions the large BGS artifact universe without showing enough
   concrete artifact archaeology in the main narrative.

4. V29 often states concepts such as local completion bias, artifact reward,
   invalid stops, and evidence classes without enough scene-level evidence.

5. V29's design chapters are still template-shaped. They name validators and
   kill tests, but they do not yet read like an engineering design forced by a
   set of concrete failure episodes.

6. V29 does not deeply explain why the previous controls failed: prompts,
   visible plans, subplans, goal feature, reviews, runbooks, user
   authorizations, and local checkpoint acceptance.

7. V29 still assumes too much familiarity with BGS, D-series labels, pydsge,
   Dynare, Appendix I--L, OBC, and the history of the conversation.

8. V29 optimized for bounded defensibility. It avoided many false claims, but
   it did not provide enough positive explanation.

## What Must Change Before Another Candidate PDF

The next candidate may not start as a v29 patch. It must start from:

1. an evidence-backed episode ledger;
2. expanded episode dossiers for underused or missing episodes;
3. a fresh chapter architecture;
4. chapter-to-episode traceability;
5. design-recommendation-to-failure traceability;
6. anti-regression checks before PDF build;
7. rendered persona readback after PDF build.

## Nonclaims

This failed-baseline record does not claim the monograph is repaired. It does
not claim all 37k files were read. It does not claim product readiness,
universal audit-replicate capability, final BGS truth, or committee
acceptance.

## Gate To Next Phase

Proceed to the anti-regression gate checklist. Do not write new TeX prose until
the gate and episode-ledger seed exist.
