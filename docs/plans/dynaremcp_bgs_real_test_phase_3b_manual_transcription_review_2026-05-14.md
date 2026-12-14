# BGS Real Test Phase 3b Subplan: Manual Transcription And Reviewed Comparison Gate

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: ResearchAssistant, MathDevMCP, DynareMCP
Status: governed planning artifact; no execution yet

## Goal

Turn the Phase 3a raw-YAML worklist into a reviewable equation ledger by manually transcribing a
small, high-value set of paper equations and comparing them against the YAML/model-spec evidence
without claiming paper typos, corrected equations, Dynare implementability, or TFP readiness.

Phase 3a established that `bgs_rnk_exo.yaml` is useful source evidence, but it is an executable
`pydsge` specification rather than a literal transcription of the paper. Phase 3b is therefore a
witness-quality seed packet for forensic world reconstruction. It is not a terminal human-review
gate unless no usable provenance can be established.

## Governance

Allowed:

- write only under `/tmp/dynaremcp_bgs_real_test`,
- use existing downloaded artifacts from Phases 1, 2, and 3a,
- inspect the already-downloaded BGS PDF and text extraction,
- create a controlled LaTeX transcription note,
- create structured transcription and comparison ledgers,
- use MathDevMCP only on equations that have been manually transcribed into the note,
- use DynareMCP only for paper-vs-YAML comparison records, not for implementation.

Requires later human review before correction, implementation, or public claim:

- treating a candidate difference as a paper typo,
- accepting any proposed correction as economically intended,
- choosing timing, signs, normalizations, units, or reduced-model conventions,
- moving any block from transcription/review into implementation-ready status.

Does not require prior human approval:

- recording candidate differences as hypotheses or review debt,
- creating problem cards from ambiguous timing/sign/normalization/unit issues,
- using ResearchAssistant-style extraction and page-image comparison to improve provenance,
- running MathDevMCP/DynareMCP diagnostic checks on reviewed/transcribed expressions,
- proceeding to Phase 3c/3d automatic world testing when the witness packet is usable.

Downloading additional bounded public source/documentation evidence is governed by the master
program external-evidence rule. Clones, large data, external runtime, and package installs still
require separate approval.

Forbidden:

- cloning repositories,
- installing packages,
- running `pydsge`, replication scripts, MCMC, HMC, or posterior jobs,
- downloading data or large artifacts,
- editing any MCP source repository,
- copying pilot artifacts back into a repo,
- starting Dynare implementation,
- claiming corrected equations, implementability, or TFP readiness.

## Inputs

- `/tmp/dynaremcp_bgs_real_test/00_sources/qe_bgs.pdf`
- `/tmp/dynaremcp_bgs_real_test/01_research_assistant/paper_text_extract.txt`
- `/tmp/dynaremcp_bgs_real_test/01_research_assistant/equation_candidate_index.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/paper_vs_yaml_worklist.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/manual_transcription_checklist.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/yaml_structural_index.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/license_reuse_caveats.json`

## Execution Instructions

1. Create `04_model_note/phase3b/bgs_manual_transcription_note.tex`.
2. Create `04_model_note/phase3b/transcription_ledger.json`.
3. Create `04_model_note/phase3b/reviewed_comparison_ledger.json`.
4. Transcribe only a bounded set of high-priority targets:
   - Appendix C.5 linearized equilibrium equations, starting with C.52-C.77;
   - Appendix A measurement equations;
   - key main-text banking/QE equations needed to interpret C.69-C.77;
   - Appendix M AR(2) QE normalization only if needed for QE process interpretation.
5. For every transcribed item record:
   - paper equation label and page/line/source anchor,
   - transcription confidence,
   - exact source of the transcription,
   - whether the source is PDF text, page image/manual read, or cross-reference,
   - linked Phase 3a YAML worklist IDs,
   - status using only `quoted`, `parsed`, `needs_review`, `hypothesis`, or `blocked`.
6. For comparison records:
   - compare notation, timing, signs, scaling, normalization, shocks, and observables;
   - classify records as `needs_review`, `hypothesis`, or `blocked` unless a deterministic textual
     match is present;
   - record RANK/exogenous-QE implementation conventions separately from possible paper issues.
7. Run MathDevMCP only for labels that exist in the controlled LaTeX note and are marked as
   manually transcribed. Record MathDevMCP output as diagnostic evidence, not proof.
8. Run DynareMCP paper/code comparison only on structured records that include both a transcribed
   paper expression and a YAML counterpart. Record the comparison as an audit aid, not an
   implementation approval.
9. Write `07_process_logs/phase3b_manual_transcription_review.md`.
10. Update `07_process_logs/run_manifest.md`, `tool_call_trace.jsonl`, and `human_decisions.md`
    if a later human decision is required for claim or implementation use.
11. For every ambiguity that would previously have stopped the run, create a problem-card seed or
    review-debt item for Phase 3c/3d instead of stopping, unless provenance is unusable or a true
    safety boundary is crossed.

## Checks

- All Phase 3b JSON and JSONL files parse.
- Every ledger item has provenance and one of the allowed Phase 3b statuses.
- No item claims a paper typo or corrected equation.
- MathDevMCP is not run on untranscribed parser output.
- DynareMCP is not used to generate or run a Dynare model.
- The Phase 3a license/reuse caveat remains visible.

## Outputs

- `04_model_note/phase3b/bgs_manual_transcription_note.tex`
- `04_model_note/phase3b/transcription_ledger.json`
- `04_model_note/phase3b/reviewed_comparison_ledger.json`
- `02_mathdev/phase3b_mathdev_audit_manifest.json`
- `03_dynaremcp/phase3b_paper_yaml_audit.json`
- `07_process_logs/phase3b_manual_transcription_review.md`
- updated `07_process_logs/run_manifest.md`
- updated `07_process_logs/tool_call_trace.jsonl`
- updated `07_process_logs/human_decisions.md` when needed

## Success Criteria

- A bounded set of high-priority equations has manual transcriptions with source anchors.
- Each selected paper equation is linked to YAML/model-spec evidence when a counterpart exists.
- Ambiguities are explicit and assigned to `needs_review`, `hypothesis`, `review_debt`, or
  `hard_blocked` as appropriate.
- Any MathDevMCP or DynareMCP output is traceable to transcribed/reviewed inputs.
- The next-phase decision is explicit: proceed to Phase 3c/3d world testing if the witness packet is
  usable; do not proceed directly to implementation.

## Veto Conditions

- Stop if PDF extraction/page evidence is too poor to create source-anchored witness records.
- Do not stop merely because comparison requires economic judgment about timing, signs,
  normalization, units, or model reduction. Record review debt, create competing hypotheses, and
  hand them to Phase 3c/3d.
- Do not stop merely because a proposed correction would need later human review. Keep it as a
  hypothesis or paper-error candidate only after author-correct worlds are tested.
- Stop if any tool output cannot be traced back to source evidence.
- Stop if any downstream phase would need to claim corrected equations, Dynare implementability, or
  TFP readiness from unreviewed items.

## Handoff To Phase 4

Proceed from Phase 3b to Phase 3c/3d automatic world testing when the witness packet is usable. Do
not proceed directly to Phase 4/5 merely because a paper/YAML link exists.

## Post-Phase-3b Pivot

The user clarified that the key experiment is how far the tool stack can proceed without human
involvement. Phase 3b should therefore be treated as the seed evidence packet for a new Phase 3c
automatic hypothesis-testing frontier, not as a terminal human-review request. Human-review needs
become review-debt records unless they would force an unsupported claim or unsafe action.

Phase 3c should:

- use ResearchAssistant-style multi-source evidence triangulation from available artifacts,
- treat paper and code as fallible witnesses and test competing worlds,
- reject hypotheses only by recorded evidence/model-consistency checks,
- classify candidate author errors or code bugs only when no plausible paper/code-correct world
  survives,
- decide whether an `auto_certified` or scoped `auto_high_confidence` subset can safely enter Phase
  4 without human involvement.
