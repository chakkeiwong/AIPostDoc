# AI-PostDoc Humorous Retrospective Writing Plan

Date: 2026-05-29

Active artifact class:

```text
educational_retrospective_report
```

This is not a BGS thesis snapshot, not a corrected-model claim, not a product proposal acceptance
surface, and not implementation readiness evidence.

Controlling Decision Kernel record:

```text
docs/plans/ai_postdoc_humorous_bgs_industrial_design_retrospective_decision_plan_2026-05-29.json
```

## Objective

Create a standalone LaTeX/PDF report that explains the BGS experiment and the AI-PostDoc
industrial-design proposal saga to readers with no repo background, using a humorous but
educational voice.

## Reader

Researchers, students, and technical managers who are curious about how to work with coding agents
on scientific or product-design projects.

## Required Tone

- warm, candid, and funny;
- self-contained enough for outsiders;
- respectful of scientific uncertainty;
- focused on operational lessons, not blame;
- no private shorthand unless translated in place.

## Required Lessons

The report must teach:

1. Agents optimize the target you actually enforce, not the one you meant.
2. Governance success, research success, and product success are separate.
3. A clean ledger is not a theorem.
4. A compiled PDF is not a readable document.
5. Review acceptance under a narrow target cannot certify a stronger target.
6. Support evidence must still support a human reader.
7. The human supervisor's most powerful move is often to ask the rude simple question.

## Sources To Ground The Narrative

- `docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/ai_postdoc_master_program_2026-05-25.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_product_proposal_failure_lesson_2026-05-29.md`
- `docs/plans/ai_postdoc_v6_rendered_pdf_failure_recovery_plan_2026-05-29.md`

## Planned Output

Directory:

```text
docs/AIpostdoc/reports/humorous_bgs_industrial_design_retrospective_2026_05_29/
```

Files:

```text
humorous_bgs_industrial_design_retrospective_2026_05_29.tex
humorous_bgs_industrial_design_retrospective_2026_05_29.pdf
build_log.txt
```

## Local Validation

- Decision Kernel JSON validates.
- `latexmk -pdf -interaction=nonstopmode -halt-on-error` passes.
- `pdfinfo` reports a PDF.
- `pdftotext` opening inspection confirms the document declares non-claims and outsider purpose.

## Non-Claims

The report will not claim:

- BGS correctness;
- corrected model status;
- implementation-ready Dynare model;
- production likelihood, filter, posterior, HMC, or TFP readiness;
- AI-PostDoc product-capability acceptance;
- panel approval of the industrial-design proposal;
- thesis or monograph completion.
