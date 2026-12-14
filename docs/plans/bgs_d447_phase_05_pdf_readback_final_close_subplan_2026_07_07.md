# BGS D447 Phase 05 Subplan: PDF Readback, Final Re-Audit, And Close

Date: 2026-07-07

Status: `DRAFT_UNDER_REVIEW`

## Phase Objective

Build the D447 PDF, refresh text extraction, run targeted re-audits on repaired
sections, and close the D447 MathDevMCP audit with a committee-readable status.

## Entry Conditions Inherited From Previous Phase

- D447 TeX exists and passed Phase 4 source-delta review.
- Repairs are tied to Phase 2/3 audit evidence.

## Required Artifacts

- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf`
- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447_pdf_text.txt`
- `docs/AIpostdoc/finalBGS/bgs_final_mathdevmcp_audit_close_record_d447.md`
- `docs/AIpostdoc/finalBGS/bgs_final_senior_pi_readout_d447.md`
- `docs/plans/bgs_d447_phase_05_pdf_readback_final_close_result_2026_07_07.md`

## Required Checks, Tests, Reviews

- Build PDF from `docs/AIpostdoc/finalBGS/`.
- Refresh text extract.
- Compare D446 and D447 text/PDF evidence for reader-facing delta.
- Re-run targeted MathDevMCP search/lookup/audit on repaired labels/sections.
- Local Codex fallback final review if material final-claim language changed.
  Do not use Claude for D447 private workspace content after the recorded
  disclosure block.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the D447 PDF a materially improved, safer committee-report candidate relative to D446? |
| Baseline/comparator | D446 PDF/text extract and D447 TeX/PDF/text extract. |
| Primary criterion | PDF builds, text extract refreshes, repaired sections survive readback, and close record states remaining nonclaims clearly. |
| Veto diagnostics | Build failure, stale text extract, no material body delta, unsupported final claims, missing close record. |
| Explanatory diagnostics | Build logs, page count if available, repaired-label re-audit, dangerous-term search. |
| Not concluded | Committee acceptance, exact replication, or final scientific truth. |

## Forbidden Claims And Actions

- Do not call D447 final submission unless all gates pass.
- Do not delete D446.
- Do not hide build warnings that affect readability or content.
- Do not commit/push unless separately requested.

## Exact Next-Phase Handoff Conditions

There is no next phase in D447. Close with either:

- `D447_PDF_REPAIRED_AND_AUDITED` if all gates pass; or
- `D447_BLOCKED_WITH_REPAIR_QUEUE` if actionable gaps remain.

## Stop Conditions

- PDF cannot build.
- Text extraction is unavailable and no alternate readback artifact exists.
- Final claim language cannot be made safe without senior PI direction.
