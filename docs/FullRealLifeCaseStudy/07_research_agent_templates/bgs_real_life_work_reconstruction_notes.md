# BGS Real-Life Work Reconstruction Notes

Date: 2026-05-15
Pilot root: `/tmp/dynaremcp_bgs_real_test`
Purpose: preserve what this pilot teaches about real macro-finance work and about the design of
ResearchAssistant, MathDevMCP, DynareMCP, and future helper tools.

## Experiment Charter

The main purpose of this work is not to fix the BGS paper and not to fix the pydsge code. Those may
become useful local test cases, but they are not the objective.

The purpose is to use a difficult real-life macro-finance reconstruction problem as an experiment in
tool design:

- learn how real research work is actually conducted when papers, appendices, parser outputs, and
  code are all imperfect;
- observe where ResearchAssistant, MathDevMCP, and DynareMCP help or fail;
- design better MCP contracts, schemas, prompts, skills, and orchestration programs;
- produce reusable guidance for future users who need to conduct similar forensic model
  reconstruction work.

Therefore every future phase should record not only "what did we find about BGS?" but also "what did
this teach us about building tools?" If those two goals conflict, the tool-design learning goal wins.

## Ongoing Notes Plan

As this work continues, keep adding learning notes under:

- `09_learning_notes/`

Recommended note types:

- `workflow_observations_*.md`: what the human/agent actually had to do and why.
- `tool_gap_notes_*.md`: concrete MCP failures, missing affordances, bad defaults, or good behavior.
- `prompt_experiment_notes_*.md`: prompts that worked, prompts that caused drift, and stop
  conditions that helped.
- `schema_design_notes_*.md`: proposed witness, equation, hypothesis, world, and readiness schemas.
- `guidebook_fragments_*.md`: user-facing explanations, recipes, and examples.
- `case_decision_notes_*.md`: why a phase continued, stopped, narrowed scope, or changed objective.

Each note should include:

- date/time,
- phase or activity,
- sources/artifacts consulted,
- what happened,
- what this says about real-life research workflow,
- what this says about the three MCPs,
- what tool, skill, schema, prompt, or guidebook change follows.

Do not wait until the end of the pilot to write these notes. They should be written incrementally
while the friction is still fresh.

## Status

Yes, the pilot is writing down enough evidence to reconstruct the work, but the record was initially
distributed across phase logs, manifests, ledgers, and per-MCP backlogs. This note consolidates the
lessons so that the experience can be studied as a tool-design case rather than only as execution
history.

The strongest current procedural artifact is:

- `/home/chakwong/python/DynareMCP/docs/plans/dynaremcp_bgs_forensic_reconstruction_procedure_2026-05-15.md`

The strongest execution artifacts are:

- `07_process_logs/run_manifest.md`
- `07_process_logs/tool_call_trace.jsonl`
- `07_process_logs/morning_review_report.md`
- `07_process_logs/final_pilot_report.md`
- `04_model_note/phase3c_auto/hypothesis_issue_ledger.json`
- `04_model_note/phase3d_math/hypothesis_math_tests.json`
- `04_model_note/phase3d_math/mathematical_validation_report.md`
- `08_mcp_improvement_backlog/*.md`

## 1. What This Shows About Real-Life Work

The real task is not "replicate the paper" in a narrow engineering sense. It is forensic model
reconstruction from unreliable witnesses.

The witnesses are:

- the published paper and appendix,
- PDF text extraction and page images,
- YAML/pydsge implementation artifacts,
- repository metadata and file listings,
- related literature,
- algebraic, dimensional, timing, closure, and later Dynare/TFP diagnostics.

The core lesson is that no witness can be treated as ground truth. The paper can contain typos or
derivation mistakes. The code can fail to run or encode a different model. Parser output can be
wrong. A paper-code match can be accidental or can reflect a shared mistake. Therefore the workflow
must build and test competing "worlds" rather than guess the author's intent.

The practical work pattern is:

1. Capture witnesses with provenance and reliability.
2. Transcribe only enough mathematics to formulate testable hypotheses.
3. Derive model blocks from primitives where possible.
4. Create competing worlds: literal paper, derivation-from-primitives, code/YAML,
   standard-literature, implementation shortcut, paper-error/code-bug.
5. Test each world by explicit checks.
6. Reject only tested mappings, not whole papers or implementations.
7. Implement only after a closed surviving world exists, or after a deliberately reduced closed
   world is documented.

This is the real-life pattern the MCP system should support.

## 2. Current Tool Issues

### ResearchAssistant

Observed value:

- Useful for source intake, metadata capture, section finding, equation candidate location, and
  provenance.

Current issues:

- PDF parser output is not review-grade for multi-line macro-finance equations.
- Parser confidence and title/metadata confidence need to be more explicit.
- Equation candidates need page, text, image/crop anchors, nearby prose, and status fields.
- The tool needs a first-class manual transcription worklist export.
- Compatibility issue observed: Python 3.10 can fail on `tomllib` unless `tomli` fallback or
  Python >=3.11 is required.

### MathDevMCP

Observed value:

- Useful once a controlled equation note exists.
- Phase 3d demonstrated that residual-based symbolic checks can prove many mappings and reject
  specific mappings without overclaiming paper error.

Current issues:

- It needs a pre-proof formalization intake mode for low-confidence PDF math.
- It should support hypothesis/world comparison directly, not only single-expression proof checks.
- It needs macro-finance timing, scaling, log-linearization, and normalization templates.
- It should produce machine-readable results such as `proved_equivalent`,
  `mapping_rejected`, `blocked_by_transcription`, and `blocked_by_semantics`.

### DynareMCP

Observed value:

- Correctly avoided implementation when the evidence gate was not met.
- `paper_code_audit` provided diagnostic value without claiming typo authority.

Current issues:

- Needs pre-clone repository metadata triage.
- Needs YAML/model-spec intake with line provenance and status.
- Needs a paper-to-model ledger initializer that combines ResearchAssistant candidates, YAML/code
  snippets, and MathDevMCP results.
- Needs first-class implementation gates: `not_ready`, `reduced_subset_ready`,
  `full_spec_ready`, `dynare_harness_ready`, `tfp_contract_ready`.
- Must treat Dynare/TFP as test harnesses after reconstruction, not as substitutes for
  reconstruction.

### Cross-MCP Orchestration

Current issues:

- No shared evidence-state schema across tools.
- No shared witness registry.
- No shared hypothesis/world ledger.
- No automatic report generator from tool traces and phase logs.
- No standard "overnight safe run" protocol that knows when to continue and when to stop.

## 3. Design Implications For The Three MCPs

The three MCPs should be designed around evidence promotion, not around one-shot conversion from
paper/code to implementation.

Recommended shared schema:

- `witness_recorded`: source captured, no truth claim.
- `parsed_candidate`: parser output, not reviewed.
- `transcribed_candidate`: controlled transcription, still not certified.
- `world_formulated`: candidate model world specified enough to test.
- `world_supported`: at least one test supports the world.
- `world_rejected`: a specific mapping/world failed a named test.
- `surviving_world`: still plausible after current tests.
- `dominant_world`: strongest current reconstruction.
- `paper_error_candidate`: all reasonable paper-correct worlds failed.
- `code_bug_candidate`: all reasonable code-correct worlds failed.
- `implementation_ready_subset`: closed reduced subset ready for Dynare harness.
- `blocked_by_semantics`: needs dates, units, timing, OBC, scaling, missingness, or economic
  convention.

The tools should pass artifacts through this chain:

ResearchAssistant:

- source registry,
- paper sections and equation candidates,
- parser confidence,
- page-image/crop provenance,
- related-literature witness packets.

MathDevMCP:

- formalized equation ledger,
- primitive derivation templates,
- world equivalence/rejection tests,
- timing/dimension/linearization diagnostics.

DynareMCP:

- model-spec ledger,
- paper-vs-YAML/code comparison,
- closure/readiness gates,
- Dynare prototype harness only for surviving closed worlds,
- TFP porting contract only after Dynare/model-spec status is honest.

## 4. Other MCPs, Skill Files, Or Programs To Design

High-value additions:

- `ForensicModelMCP`: coordinates witness registries, world ledgers, claim discipline, and stop
  gates across multiple specialist MCPs.
- `PDFEquationReview` skill: page-image/crop assisted equation transcription with confidence,
  reviewer status, and LaTeX export.
- `MacroFinanceDerivation` skill: standard DSGE/macro-finance block templates, timing conventions,
  normalization checks, and common log-linearization patterns.
- `WitnessLedger` program: shared JSON schema and CLI for evidence promotion, hypothesis testing,
  and report generation.
- `OvernightPilotRunner` program: executes phase plans, enforces allowed scope, records commands,
  writes reports, and stops on veto conditions.
- `ModelWorldComparator` program: compares literal paper, derived, YAML/code, and literature worlds
  by algebraic residuals, dimensions, timing, observables, and closure.
- `DynareHarnessGenerator`: creates minimal diagnostic `.mod` harnesses only from
  `implementation_ready_subset` blocks.
- `TFPContractGenerator`: emits data semantics, state-space shape, parameter transform, and
  likelihood-readiness contracts without claiming production estimation.

## 5. Guidebook Shape For Users

The user guide should not be a simple "run this tool on a paper" document. It should teach users how
to conduct governed forensic reconstruction.

Recommended chapters:

1. How to start a real-life reconstruction case.
2. How to define allowed scope and overnight permissions.
3. How to ingest paper, appendix, code metadata, and related literature as witnesses.
4. How to read parser output without trusting it.
5. How to build a transcription and comparison ledger.
6. How to formulate competing worlds instead of guessing author intent.
7. How to use MathDevMCP to prove mappings and reject hypotheses.
8. How to decide when an author error or code bug is actually supported.
9. How to decide when a reduced Dynare prototype is justified.
10. How to write a TFP porting contract without overclaiming.
11. How to write morning review reports and improvement backlogs.
12. Prompt templates for safe automation.

Useful prompt families:

- source intake prompt,
- permission-limited overnight run prompt,
- transcription worklist prompt,
- hypothesis frontier prompt,
- mathematical validation prompt,
- implementation-readiness gate prompt,
- MCP improvement backlog prompt,
- final case-study report prompt.

## Immediate Missing Note

The remaining missing artifact is a full "case study guidebook draft" that turns this pilot into a
reusable user-facing procedure. The current note is the bridge: it identifies the lessons and the
tool-design implications. A next phase should turn it into:

- a user guide under the repo docs,
- a formal JSON schema for witness/world ledgers,
- a prompt library,
- and implementation tickets for the three MCPs.

## Additional Note: C.75 As A Product-Identity Test Case

The C.75 sign dispute is a compact example for the future guidebook. A sloppy or extracted paper
line can disagree with code by one sign. The correct response is not to guess the author's intent and
not to trust the code. The procedure is:

1. Identify the primitive identity in surrounding text.
2. Derive the linearized implication.
3. Compare each witness world against the derived artifact.
4. Keep the weaker world as review debt if visual or notation uncertainty remains.
5. Continue diagnostic exploration with the dominant derived world, without claiming final
   correction.

This should become a standard guidebook pattern named "derive from identity before sign blame."
