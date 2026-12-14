# BGS Real Test Phase 3 Subplan: Equation, Notation, And Assumption Ledger

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: MathDevMCP and DynareMCP
Status: governed planning artifact; no execution yet

Update after Phase 3a:

- A narrow Phase 3a raw-YAML intake has been completed under `/tmp/dynaremcp_bgs_real_test`.
- The approved raw YAML worklist is useful evidence, but it is not a reviewed equation ledger.
- Execute `docs/plans/dynaremcp_bgs_real_test_phase_3b_manual_transcription_review_2026-05-14.md`
  before treating any paper-vs-YAML comparison as reviewed enough for Phase 4.

Update after Phase 3b and user clarification:

- Phase 3b showed that a human-review gate is too conservative for the pilot's main experiment.
- The next step is Phase 3c automatic evidence triangulation and hypothesis testing, not immediate
  human review.
- The governing rule is charitable and scientific: assume the author is correct, enumerate
  plausible interpretations, test them against evidence and model consistency, and classify a
  candidate author error only if all plausible author-correct hypotheses fail.

## Goal

Create a reviewable ledger that links paper equations, notation, assumptions, code counterparts,
suspected issues, and proposed corrections. The purpose is research salvage and tool design: decide
whether a useful economic mechanism can be reconstructed from unreliable witnesses, not whether the
pilot can locally repair one equation or make the original code look better.

## Governance

Allowed:

- manually transcribe equations into a pilot LaTeX note with provenance,
- use MathDevMCP to index and inspect the note,
- use DynareMCP `paper_code_audit` for comparison records,
- mark issues as `requires_review`, `hypothesis`, `blocked`, or `checked`.

Requires human approval:

- promoting `auto_hypothesis` or `blocked_no_human` items into publication-level corrected
  equations,
- deciding economic conventions when the automatic hypothesis tests cannot identify a surviving
  interpretation,
- excluding a paper equation from the full model when no automatically defensible reduced subset is
  declared.

Forbidden:

- claiming a typo solely from parser disagreement,
- hiding ambiguity by choosing a convention without recording it,
- treating "author intent" as guessed truth; the pilot must test consistency hypotheses instead,
- calling an error before all plausible author-correct hypotheses represented in the ledger fail,
- proceeding to implementation while blocking equations remain unresolved unless a reduced-model
  subset is explicitly approved.
- optimizing locally for a neat equation table if unresolved problems have not been converted into
  hypotheses, primitive derivations, and tests.

## Inputs

- Phase 1 paper evidence bundle.
- Phase 2 source/code triage if available.
- Phase 3a raw-YAML artifacts, if present:
  - `04_model_note/phase3a/paper_vs_yaml_worklist.json`,
  - `04_model_note/phase3a/manual_transcription_checklist.json`,
  - `04_model_note/phase3a/yaml_structural_index.json`.
- Issue ledger schema from the master program.

## Execution Instructions

1. Create `04_model_note/bgs_annotated_model_note.tex`.
2. Create `04_model_note/issue_ledger.json`.
3. For each core model block:
   - record paper location,
   - transcribed expression,
   - code/YAML counterpart if available,
   - variables and timing,
   - assumptions,
   - suspected issue,
   - proposed correction,
   - status.
4. Run MathDevMCP:
   - `search_latex`,
   - `latex_label_lookup`,
   - `audit_derivation_v2_label` where applicable,
   - `audit_temporal_contract` for timing-sensitive equations.
5. Run DynareMCP `paper_code_audit` on structured comparison records.
6. Update the ledger with tool statuses, world-test outcomes, and any remaining human-decision
   needs.

Forensic problem-resolution requirement:

- For every mismatch, missing counterpart, low-confidence transcription, timing ambiguity,
  normalization ambiguity, data ambiguity, or paper/code disagreement, create or update a problem
  card using the master-program schema.
- Each problem card must include:
  - anomaly and witness locations,
  - competing hypotheses/worlds,
  - the primitive mathematical artifact to derive,
  - tests that can distinguish the worlds,
  - current surviving/rejected status,
  - tool-design lesson if the MCP workflow made the problem easier or harder.
- Before stopping for human review, try all allowed non-runtime forensic steps: compare witnesses,
  formulate hypotheses, derive the relevant block, design tests, and mark exactly what evidence is
  missing.
- Do not ask "what did the author intend?" Ask "which worlds survive the tests we can run?"

Phase 3b refinement:

- Start from the Phase 3a manual transcription checklist.
- Create a bounded Phase 3b transcription note and comparison ledger before broadening the full
  issue ledger.
- Use only `quoted`, `parsed`, `needs_review`, `hypothesis`, or `blocked` for Phase 3b evidence
  statuses.
- Do not run MathDevMCP on parser-only paper equations.
- Do not run DynareMCP implementation tools in Phase 3 or Phase 3b.

Phase 3c automatic-frontier refinement:

- Start from Phase 3b ledgers.
- Use ResearchAssistant-style evidence triangulation from existing local artifacts: PDF text,
  page snippets, page images, equation candidates, bibliography/source hints, approved YAML, and
  metadata records.
- For transcription, compare independent extraction channels and YAML/source counterparts when
  available; assign `auto_certified`, `auto_high_confidence`, `auto_hypothesis`, or
  `blocked_no_human`.
- For notation/timing/normalization, create explicit hypotheses:
  - H0 literal paper equation is internally consistent;
  - H1 notation alias/transcription convention explains the difference;
  - H2 log-linearization, scaling, or steady-state normalization explains the difference;
  - H3 implementation specialization explains the difference;
  - H4 candidate author/source error if H0-H3 fail.
- For C.80 OBC/ZLB, test paper max/ZLB notation against YAML constraint representation and any
  local pydsge/projectlib metadata already available; do not run pydsge.
- For Appendix A, test measurement semantics hypotheses against paper equations, YAML observables,
  observable ordering, units/rates/log transformations, and available metadata; do not silently
  choose missing-data or sample-window policy.
- Produce an automatic-frontier ledger that records tests, outcomes, rejected hypotheses, surviving
  hypotheses, and any candidate author errors.

## Checks

- Every issue has an ID and provenance.
- Every proposed correction states whether it is mathematical, notational, timing, code, or data
  related.
- MathDevMCP outputs preserve certification boundaries.
- DynareMCP audit does not overclaim typo authority.

## Outputs

- `04_model_note/bgs_annotated_model_note.tex`
- `04_model_note/issue_ledger.json`
- `04_model_note/problem_cards.json`
- `04_model_note/phase3c_auto/hypothesis_issue_ledger.json`
- `04_model_note/phase3c_auto/auto_transcription_confidence_report.md`
- `04_model_note/phase3c_auto/obc_zlb_hypothesis_tests.md`
- `04_model_note/phase3c_auto/measurement_semantics_hypothesis_tests.md`
- `04_model_note/phase3c_auto/candidate_author_errors.md`
- `04_model_note/phase3c_auto/auto_frontier_stop_report.md`
- `02_mathdev/equation_label_map.json`
- `02_mathdev/assumption_manifest.json`
- `02_mathdev/temporal_contract_audits/`
- `03_dynaremcp/paper_code_audit.json`
- `07_process_logs/mathdev_phase_3.md`
- `07_process_logs/dynaremcp_phase_3.md`

## Success Criteria

- Core equations have stable labels.
- Blocking ambiguities are explicit.
- Proposed corrections are evidence-backed or marked as hypotheses.
- Every substantive problem has a problem card with hypotheses, derivation target, and test plan.
- Phase 3c either identifies an `auto_certified` or tightly scoped `auto_high_confidence`
  implementable subset/full path, or explicitly blocks Phase 4 without human involvement.

## Veto Conditions

- Stop if transcription quality is too low for implementation.
- Stop if unresolved economic choices block the core system.
- Stop if tools return outputs that cannot be traced to source locations.
- Stop if the automatic system would need to guess author intent rather than testing recorded
  hypotheses.
- Stop if a candidate error would be claimed before plausible author-correct hypotheses are tested
  and rejected.

## Handoff To Phase 4

Proceed only after Phase 3c identifies an `auto_certified` subset or a tightly scoped
`auto_high_confidence` subset with explicit hypotheses and failure modes. A raw YAML worklist,
parser-only equation index, untested comparison, or guessed author intent is not sufficient.
