# BGS Real Test Phase 3c Subplan: Automatic Evidence Triangulation And Hypothesis Frontier

Date: 2026-05-15
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: ResearchAssistant, MathDevMCP, DynareMCP
Status: governed planning artifact; ready for safe execution

## Goal

Measure how far the three-MCP workflow can proceed without human involvement after Phase 3b, while
treating paper and code as noisy witnesses rather than authorities.

The phase is a tool-design experiment in automatic research salvage. Its job is to convert messy
problems into hypotheses and tests, not to rescue the BGS paper or pydsge implementation for their
own sake.

The phase replaces the previous "human review next" gate with an automatic hypothesis-testing
frontier. For every transcription, notation, OBC/ZLB, and measurement ambiguity, formulate multiple
candidate worlds:

- literal paper world,
- derivation-from-primitives world,
- code/YAML implementation world,
- standard-literature world,
- implementation-shortcut world,
- paper-error/code-bug world.

Start charitably, but do not assume any witness is correct. Enumerate plausible interpretations and
test each against available evidence and model consistency. Classify a candidate author error or
code bug only when the relevant reasonable worlds fail under recorded tests.

## Governance

Allowed:

- write only under `/tmp/dynaremcp_bgs_real_test`;
- use existing downloaded artifacts under the pilot root;
- inspect local repo source read-only for available MCP command capabilities;
- use local parser outputs, page snippets, page images, Phase 3a YAML, Phase 3b ledgers, and
  existing metadata;
- run ResearchAssistant, MathDevMCP, and DynareMCP diagnostics that do not clone, install, execute
  pydsge, run replication code, or create production model/runtime claims;
- produce automatic evidence grades and hypothesis test ledgers.

Forbidden:

- cloning repositories;
- installing packages;
- downloading additional source files, data, or large artifacts;
- running `pydsge`, replication scripts, MCMC, HMC, posterior jobs, or long numerical jobs;
- editing any MCP source repository;
- committing, tagging, pushing, or copying pilot artifacts back into a repo;
- generating Dynare implementation code from untested or merely guessed hypotheses;
- claiming a definitive paper typo or author error before all plausible author-correct hypotheses
  represented in the ledger are rejected.
- drifting into local repair work that does not improve the witness ledger, hypothesis frontier,
  test design, or MCP improvement backlog.

## Automatic Status Vocabulary

- `auto_certified`: independent evidence and deterministic checks support the claim for the stated
  scope.
- `auto_high_confidence`: multiple evidence channels agree and no contradiction is known, but a
  documented convention/parser limitation remains.
- `auto_hypothesis`: plausible interpretation that survives some checks but lacks enough support for
  implementation readiness.
- `blocked_no_human`: automatic evidence cannot safely decide among surviving hypotheses.
- `candidate_author_error`: all plausible author-correct hypotheses tested in the pilot fail; still
  requires publication-quality review before external accusation.
- `candidate_code_bug`: the code/YAML world fails against derivation, paper/literature witnesses,
  or internal consistency; still requires source/runtime review before external accusation.
- `surviving_world`: a candidate world remains plausible after current evidence tests.
- `unresolved_crossworld`: multiple worlds survive and need stronger tests.
- `unsafe_to_claim`: evidence conflicts, provenance is insufficient, or the claim would overstate
  support.

## Inputs

- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3b/transcription_ledger.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3b/reviewed_comparison_ledger.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3b/bgs_manual_transcription_note.tex`
- `/tmp/dynaremcp_bgs_real_test/01_research_assistant/paper_text_extract.txt`
- `/tmp/dynaremcp_bgs_real_test/01_research_assistant/equation_candidate_index.json`
- `/tmp/dynaremcp_bgs_real_test/01_research_assistant/page_*_extract.txt`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3b/page_images/*.png`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/yaml_structural_index.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/paper_vs_yaml_worklist.json`
- `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3a/license_reuse_caveats.json`
- `/tmp/dynaremcp_bgs_real_test/03_dynaremcp/replication_triage.json`
- `/tmp/dynaremcp_bgs_real_test/00_sources/*metadata*.json`

## Execution Instructions

1. Create `/tmp/dynaremcp_bgs_real_test/04_model_note/phase3c_auto/`.
2. Inventory available evidence channels:
   - PDF text extraction,
   - page-specific snippets,
   - page images,
   - ResearchAssistant equation candidates,
   - Phase 3b manual transcription note,
   - YAML structural index and comparison worklist,
   - repository metadata and README snippets already downloaded.
3. Build `evidence_channel_inventory.json`.
4. For transcription quality:
   - compare Phase 3b LaTeX/plain transcription with page snippets and equation candidates;
   - detect lossy markers, malformed parentheses, missing superscripts/subscripts, ambiguous
     symbols, and page-image-only cases;
   - assign an automatic grade to each item;
   - write `auto_transcription_confidence_report.md`.
5. For economic and notation conventions:
   - create hypotheses for each ambiguous equation:
     - H0 literal paper equation is internally consistent;
     - H1 derivation-from-primitives world explains the equation;
     - H2 notation alias/transcription convention explains the difference;
     - H3 log-linearization/scaling/steady-state normalization explains the difference;
     - H4 implementation specialization explains the difference;
     - H5 standard-literature convention explains the difference;
     - H6 candidate author/source error or code bug if reasonable worlds fail;
   - test each hypothesis with available evidence, YAML links, dimensional clues, timing markers,
     and model-block consistency;
   - write `hypothesis_issue_ledger.json`.
   - for each nontrivial ambiguity, write or update a problem card with:
     - anomaly,
     - witnesses,
     - competing worlds,
     - primitive derivation target,
     - tests attempted,
     - tests still needed,
     - tool-design lesson.
6. For C.80 OBC/ZLB:
   - test whether YAML `r = rn` can be an interior equation, a separately constrained rate, an
     inactive specialization, or a variable alias;
   - inspect only existing local metadata/YAML/worklist records;
   - write `obc_zlb_hypothesis_tests.md`.
7. For Appendix A data semantics:
   - test literal Appendix A measurement equations against YAML observables, observable order,
     variable names, rates/log transformations, and metadata;
   - classify units, scaling, sample windows, and missing-data policy as automatic findings or
     `blocked_no_human`;
   - write `measurement_semantics_hypothesis_tests.md`.
8. Use MathDevMCP/DynareMCP diagnostics only as traceable aids:
   - MathDevMCP may index/search/audit labels already in the Phase 3b note.
   - DynareMCP may run paper-vs-YAML audit diagnostics on structured comparison records.
   - No Dynare model generation or run is allowed in Phase 3c.
9. Write:
   - `candidate_author_errors.md`,
   - `auto_frontier_stop_report.md`,
   - `problem_cards.json`,
   - `07_process_logs/phase3c_auto_hypothesis_frontier.md`.
10. Update:
   - `07_process_logs/run_manifest.md`,
   - `07_process_logs/tool_call_trace.jsonl`,
   - `07_process_logs/morning_review_report.md`.

## Checks

- All Phase 3c JSON/JSONL files parse.
- Every hypothesis has evidence, tests, outcome, and a conservative status.
- Every unresolved problem has an explicit next forensic action rather than a vague request for
  review.
- Candidate author errors exist only where all represented author-correct hypotheses fail.
- The report distinguishes transcription uncertainty, notation aliases, implementation
  specialization, derivation worlds, OBC syntax, data semantics, and actual inconsistency.
- No Dynare implementation, TFP readiness, production data, or posterior/HMC claim is made.
- No repo source files are modified except this plan update.

## Success Criteria

- The automatic frontier is explicit: the report says exactly which items are `auto_certified`,
  `auto_high_confidence`, `auto_hypothesis`, `blocked_no_human`, `candidate_author_error`, or
  `unsafe_to_claim`.
- At least one substantive ambiguity is resolved automatically or narrowed to a small set of
  surviving hypotheses.
- The phase records what the MCPs would need to make the next ambiguity less painful.
- If a Phase 4 subset is proposed, it is limited to `auto_certified` or tightly scoped
  `auto_high_confidence` items and excludes `blocked_no_human` and `candidate_author_error` items.

## Veto Conditions

- Stop if evidence provenance cannot be traced.
- Stop if the automatic system would have to guess author intent rather than test hypotheses.
- Stop if a candidate author error or code bug would be claimed without rejecting plausible
  author-correct/code-correct worlds.
- Stop if Phase 4 would require undocumented equations, closures, wedges, normalizations, or data
  transformations.

## Handoff To Phase 4

Proceed to Phase 4 only for an `auto_certified` or tightly scoped `auto_high_confidence` subset.
Otherwise write a blocked handoff explaining what additional evidence or human review would be
needed.
