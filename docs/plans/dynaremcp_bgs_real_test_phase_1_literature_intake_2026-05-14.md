# BGS Real Test Phase 1 Subplan: Literature Intake And Evidence Bundle

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tool: ResearchAssistant
Status: governed planning artifact; no execution yet

## Goal

Use ResearchAssistant to create a provenance-rich evidence bundle for the BGS paper before any
equation correction, code triage, or model implementation.

## Governance

Allowed after Phase 0 approval:

- download or register the public PDF,
- parse PDF text,
- run parser readiness and parser capability checks,
- create local paper/equation candidate records under the pilot workspace.

Requires human approval:

- marking any extracted equation as reviewed/approved,
- using a manually transcribed equation as ground truth rather than a witness,
- downloading additional related papers or source packages.

Forbidden:

- claiming parser output is mathematically correct,
- classifying paper expressions as typos,
- proceeding to code triage if equation provenance is unusable and no manual transcription plan is
  accepted.

## Inputs

- Phase 0 manifest and permission record.
- Public BGS PDF URL.
- ResearchAssistant root and current local commit.

## Execution Instructions

1. Run ResearchAssistant diagnostics:
   - `ra doctor --matrix`
   - `ra parser-tool-matrix`
2. Download/register the PDF into the pilot workspace after approval.
3. Run:
   - `ra parse-pdf --pdf <pilot-pdf-path>`
   - `ra ingest --pdf <pilot-pdf-path> --query "A Structural Investigation of Quantitative Easing Boehl Goy Strobel"`
4. Extract or assemble:
   - metadata,
   - section outline,
   - equation candidates,
   - bibliography/source hints,
   - parser limitations.
5. Export a context bundle for downstream tools:
   - `approved_context_export.json` if records are reviewed,
   - otherwise `unreviewed_context_export.json` with `needs_review` status.
6. Write `07_process_logs/research_assistant_phase_1.md`.

## Checks

- Parser output records parser/tool limitations.
- Every equation candidate has page, section, or extraction provenance.
- Every unavailable extraction is marked `blocked` or `needs_review`.
- Tool-call trace records commands and outputs.

## Outputs

- `01_research_assistant/paper_record.json`
- `01_research_assistant/parser_capability_report.json`
- `01_research_assistant/paper_text_extract.txt`
- `01_research_assistant/section_index.json`
- `01_research_assistant/equation_candidate_index.json`
- `01_research_assistant/approved_or_unreviewed_context_export.json`
- `07_process_logs/research_assistant_phase_1.md`

## Success Criteria

- Paper metadata and parser limitations are recorded.
- Equation candidates are usable enough to start a ledger, or the output clearly says manual
  transcription is needed.
- No mathematical correctness claim is made from parser output alone.

## Veto Conditions

- Stop if the PDF cannot be obtained or parsed and no manual fallback is approved.
- Stop if equation extraction lacks usable provenance for the core model equations.
- Stop if ResearchAssistant writes outside the pilot workspace unexpectedly.

## Handoff To Phase 2

Proceed only if the paper evidence bundle is usable or a manual transcription subplan is accepted.
