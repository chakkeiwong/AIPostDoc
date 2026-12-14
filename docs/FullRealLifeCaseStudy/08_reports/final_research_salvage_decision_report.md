# Final Research-Salvage Decision Report

Date: 2026-05-15T08:47:52+08:00
Pilot root: `/tmp/dynaremcp_bgs_real_test`
Status: completed through Phase 10 as a governed research-salvage/tool-design pilot

## Phases Completed

- Phase 0: baseline, permissions, and scope completed earlier.
- Phase 1: literature/PDF intake completed with parser-quality warnings.
- Phase 2: replication-code/data metadata triage completed without clone/runtime.
- Phase 3a: approved raw YAML intake completed.
- Phase 3b: transcription/comparison packet completed.
- Phase 3c: automatic evidence triangulation and hypothesis frontier completed.
- Phase 3d: mathematical hypothesis validation completed.
- State reconciliation: problem-card ledger created.
- Phase 4: partial annotated evidence packet and salvage decision completed.
- Phase 5: Dynare prototype blocked; no `.mod` generated.
- Phase 6: data/measurement contract blocked; formula mapping only.
- Phase 7: state-space/likelihood readiness blocked; no validation run.
- Phase 8: TFP porting plan blocked; no scaffold generated.
- Phase 9: MCP backlogs, anti-drift report, and guidebook fragment updated.
- Phase 10: final decision report completed.

## Exact Commands Run In This Continuation

Representative commands from this continuation:

- `sed -n ...` over master/subplans and current reports.
- `find /tmp/dynaremcp_bgs_real_test/...` to inventory artifacts.
- `git status --short` to ensure repo files were not modified/staged unexpectedly.
- `python3 -m json.tool` on Phase 3c/3d JSON artifacts for structured review.
- `date --iso-8601=seconds` for timestamps.
- `apply_patch` to write pilot artifacts under `/tmp/dynaremcp_bgs_real_test`.

No clone, install, pydsge, replication runtime, Dynare run, TFP run, commit, tag, or push was
performed.

## Artifacts Produced Or Updated

New or updated key artifacts:

- `04_model_note/problem_cards.json`
- `04_model_note/phase4_salvage_decision.md`
- `05_dynare_model/blocked_dynare_status.md`
- `03_dynaremcp/data_contract_draft.json`
- `03_dynaremcp/data_contract_approved_or_blocked.json`
- `03_dynaremcp/transform_preview.json`
- `04_model_note/data_measurement_appendix.tex`
- `03_dynaremcp/state_space_skeleton.json`
- `03_dynaremcp/reference_likelihood_validation.json`
- `06_tfp_contract/tfp_port_contract.md`
- `06_tfp_contract/blocked_items.json`
- `06_tfp_contract/final_tfp_port_decision.md`
- `06_tfp_contract/tfp_module_plan.md`
- `06_tfp_contract/generated_scaffold_manifest.json`
- `06_tfp_contract/tfp_test_plan.md`
- `07_process_logs/state_reconciliation_before_phase4.md`
- `07_process_logs/data_contract_decisions.md`
- `07_process_logs/state_space_likelihood_readiness.md`
- `07_process_logs/tfp_porting_plan_status.md`
- `07_process_logs/anti_drift_report.md`
- `09_learning_notes/when_paper_and_code_are_bad_guidebook_fragment.md`
- `08_mcp_improvement_backlog/*.md`

## Current Surviving Worlds

- Partial paper/YAML mapping world for selected equations.
- Normalization/scaling convention world for C.58/C.59/C.62-C.68-style mappings.
- Return/spread sign-convention or transcription-sign world for C.75.
- Shadow-rate/OBC world for C.80, unresolved.
- Banking net-worth normalization/transcription world for C.76, unresolved.
- Formula-level measurement mapping world for Appendix A, with production data semantics blocked.

## Rejected Worlds Or Mappings

- Generic equivalence between C.57 `h gamma` and `h/gamma`.
- Raw beta-bar mapping for C.58/C.59 without `betabar*gamma` convention.
- C.75 same-sign `rd` mapping.
- C.76 literal same-bracket gamma-scaling mapping.
- Full-model-ready-from-auto-subset world.
- Production data contract from formula mappings alone.

Rejected mappings are not paper-error or code-bug claims.

## Unresolved Problem Cards

See `04_model_note/problem_cards.json`.

Highest blockers:

- `bgs-problem-0001`: C.80 OBC/ZLB semantics.
- `bgs-problem-0002`: C.76 banking net-worth law.
- `bgs-problem-0003`: C.56 candidate YAML line 35 counterpart found; mapping unvalidated.
- `bgs-problem-0004`: data/source/date/missingness semantics.
- `bgs-problem-0005`: no closed full or reduced model world.

Update after Tree Search Iteration 1: C.56 should no longer be treated as a pure
missing-counterpart problem. Approved YAML line 35 is a candidate counterpart, but no mapping,
derivation, or implementation claim is made.

## Is A Useful Economic Idea Salvageable?

Tentative yes, but only as a continued forensic reconstruction candidate.

The visible mechanism is worth further work because several mappings can be reconciled
mathematically under explicit conventions, and the QE/intermediation structure appears coherent
enough to justify deriving the unresolved blocks. This is not a claim that the paper or code is
correct.

## Is A Dynare Prototype Justified Now?

No.

The current evidence does not define a closed surviving model or approved reduced model. Generating
Dynare code would require undocumented closures, OBC semantics, banking equations, or data choices.

## Is TFP Porting Justified Now?

No.

TFP work is blocked by lack of a closed model, lack of state/observation ordering, lack of approved
data contract, and lack of fixed-parameter likelihood/filter readiness.

## What The Three MCPs Handled Well

- ResearchAssistant-style artifacts were useful for PDF/source intake, equation location, and
  provenance.
- MathDevMCP-style residual validation was valuable for proving mappings and rejecting only
  specific worlds.
- DynareMCP-style readiness gates prevented premature `.mod` and TFP scaffold generation.

## What The Three MCPs Failed To Support

- Review-grade equation extraction from difficult PDFs.
- Shared witness/problem/hypothesis schemas.
- Primitive derivation templates for DSGE/macro-finance blocks.
- OBC/ZLB semantics inspection.
- Data semantics contracts for source/date/missingness.
- Automatic anti-drift orchestration.
- Decision-package generation from problem cards and phase logs.

## Additional MCPs, Skills, Schemas, Or Programs To Build

- Forensic orchestration MCP or skill.
- Shared witness ledger and problem-card schema.
- PDF equation-crop review skill.
- Macro-finance primitive derivation skill.
- Data Semantics MCP.
- Model-world comparator.
- Prototype-readiness gate.
- Safe overnight runner/report generator.
- Guidebook/prompt pack for bad-paper/bad-code salvage.

## Recommended Next Prompt

```text
Continue the BGS research-salvage pilot with a narrow primitive-derivation phase. Use only existing
pilot artifacts unless additional source inspection is separately approved. Focus on problem cards
bgs-problem-0001 through bgs-problem-0003: derive C.80 complementarity/OBC representation, derive
C.76 banker net-worth law from primitives, and derive/test whether C.56 is required or specialized
away. Do not generate Dynare/TFP code. Update problem cards, tests, and tool-design learning notes.
```


## Update After C.76/C.77 Derivation And Diagnostic Branch Pass

Date: 2026-05-15T14:12:00+08:00

A targeted continuation changed the blocker picture:

- C.76 leading-factor mismatch is no longer a live contradiction. Rendered PDF page 57 shows `theta/gamma`, matching YAML line 66; the prior `gamma*theta` mismatch came from lossy text extraction/low-confidence transcription.
- C.76 old-banker sub-block is diagnostically supported against YAML line 66 under the recorded mapping.
- C.77 is now the active branch node. Paper C.77 uses bank-held `kb/bb`, while YAML line 68 uses aggregate `k/b`. Equality requires alias or market-clearing/implementation closure; literal equality without that closure is rejected.
- Two diagnostic branch `.mod` files were generated under `05_dynare_model/branches/` and passed source/timing/residual-smoke diagnostics. They remain diagnostic instruments only.

Updated decision:

- A full Dynare prototype is still not justified.
- Another Phase 4 loop is justified, focused on market-clearing and QE asset-distribution closure for `k`, `kb`, `b`, and `bb`.
- The tool-design lesson is strong: page-image evidence, explicit branch nodes, and diagnostic source microscopes should become default behavior in the three-MCP workflow.


## Update After C.77 Market-Clearing Closure Pass

Date: 2026-05-15T14:25:00+08:00

C.77 branch ranking improved:

- The dominant primitive branch is now paper-bank-held C.77: new bankers receive startup funds tied to previous banking-sector/intermediated asset holdings.
- The YAML aggregate `k/b` branch is not generically equivalent after market-clearing substitution. It survives only as a special-case alias, implementation shortcut, or potential code/source issue requiring later explanation.
- No final paper typo or code bug is claimed.

Full Dynare readiness remains blocked, but the banking-block reconstruction is materially closer: C.76 leading factor is closed, and C.77 now has a dominant primitive branch plus a documented YAML discrepancy.


## Update After C.75 Sign And Banking-Block Reconstruction Iteration 4

Date: 2026-05-15T20:29:29+08:00

The banking-block reconstruction is now materially clearer:

- C.75 has a dominant primitive/YAML-minus sign world. The paper-plus sign remains review debt, not a paper-error claim.
- C.72/C.73 diagnostic branch drift was caught and corrected: the branch files now include the paper/YAML `betabar*OM` factor.
- The dominant diagnostic banking branch is `bgs-branch-iter03-a`: primitive/YAML-minus C.75, visual/YAML C.76 old-banker law, and paper-bank-held C.77.
- The YAML aggregate C.77 branch survives only as shortcut/special-case evidence.
- A Phase 4 banking-block reconstruction packet and iteration-4 closure plan were written.

Decision update:

- Full Dynare readiness remains blocked.
- Phase 5 may continue only as diagnostic branch testing and closure-gap analysis.
- The next useful action is a bounded closure-oriented loop around the banking block, not a final `.mod` or TFP port.

## Update After Iteration 8 OBC/Data Gate

Date: 2026-05-15T22:21:54+08:00

- Broadest diagnostic branch: `bgs-branch-iter07-b` with source parity, still diagnostic only.
- OBC semantics: supported source-level mapping (`r` constrained, `rn` shadow/interior, `x_bar`
  lower bound); runtime complementarity not validated.
- Data contract: upgraded to exploratory partial evidence using Appendix A and YAML observables;
  production likelihood remains blocked.
- TFP readiness: still blocked by no decision rules, no OBC runtime, no production data contract,
  no fixed parameter vector, and no solve evidence.

The next phase should not add more source equations. It should test constrained-regime runtime
semantics, actual data transform/missingness, or harvest tool-design requirements.
