# BGS Backtest Specification For The Future Audit-Replicate Command

Date: 2026-07-08

Milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

Target future command:

```bash
dynaremcp audit-replicate --paper BGS --corpus <corpus_dir> --output <run_dir>
```

## Purpose

This specification defines what the future audit-replicate controller must be
able to reproduce from the BGS D447 trace. It is a backtest contract, not an
implemented command and not a fresh BGS scientific result.

The backtest asks:

```text
Given the final BGS evidence package, can the controller organize the same
scientific status into a governed run directory, preserve the nonclaims, and
produce a committee-readable report package without collapsing restricted
reconstruction into final exact replication?
```

## Seed Evidence

Required seed artifacts:

```text
docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex
docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf
docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447_pdf_text.txt
docs/AIpostdoc/finalBGS/bgs_final_mathdevmcp_audit_close_record_d447.md
docs/AIpostdoc/finalBGS/bgs_final_senior_pi_readout_d447.md
docs/AIpostdoc/finalBGS/d447_label_and_claim_inventory.tsv
docs/AIpostdoc/finalBGS/d447_derivation_audit_report.md
docs/AIpostdoc/finalBGS/d447_assumption_and_claim_support_audit.md
docs/AIpostdoc/finalBGS/d447_math_code_alignment_audit.md
docs/AIpostdoc/finalBGS/d447_repair_queue.tsv
docs/AIpostdoc/finalBGS/d447_mathdevmcp_developer_feedback_2026_07_07.md
```

Supporting design-memory artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v8.pdf
```

The D447 report is the scientific seed. The V8 monograph is design memory
explaining why the controller must use gates, object surfaces, candidate trees,
validation rungs, and stop governance.

## Nonclaim Boundary

The backtest must preserve these D447 nonclaims:

- no final BGS truth;
- no exact full-paper replication;
- no final full-BGS surface authority;
- no exact same-object Appendix I--L replication;
- no exact official-mask OBC structural validation;
- no publication-grade posterior convergence;
- no clean full-amplitude known-DGP synthetic recovery;
- no upstream pydsge repair;
- no full function-level equality proof between pydsge and Dynare likelihoods;
- no committee acceptance;
- no product-ready audit-replicate automation;
- no universal paper-replication capability.

The backtest fails if any generated report, close record, state file, or
summary turns these nonclaims into claims.

## Required Run Directory Shape

A BGS backtest run must create or validate a run directory with this shape:

```text
run_manifest.json
controller_state.json
phase_ledger.md
evidence_contract.md
source_corpus/
foundation/
inventories/
candidate_tree/
code/
diagnostics/
figures_tables/
appendix_lanes/
report/
reviews/
close_record.md
```

For a replay backtest over existing D447 evidence, the directories may contain
manifests and mappings to existing artifacts rather than copied heavy PDFs or
runtime outputs. The distinction must be explicit:

```text
artifact_mode = copied | referenced | missing_with_blocker | generated_by_backtest
```

## Output Classes

The controller must classify BGS evidence into these output classes.

### Source Corpus

Required content:

- official BGS main-paper and appendix source references;
- local path or access record;
- hash or access-hash status;
- witness role;
- current controlling-source status.

Pass condition:

```text
official published sources are identified as controlling witnesses for paper
and appendix claims; code/YAML/output sources are marked as strong witnesses
but not mathematical oracles.
```

Veto:

```text
author code or YAML treated as final truth without paper/derivation boundary.
```

### Foundation And Derivation

Required content:

- source-led foundation chapters or mapped D447 chapters;
- predecessor roles for Smets-Wouters, Gertler-Karadi, OccBin, and efficient
  OBC;
- equation and notation inventory references;
- derivation-boundary notes for high-stakes claims.

Pass condition:

```text
foundation and predecessor equations are mapped before BGS candidate claims are
interpreted.
```

Veto:

```text
BGS deltas or code repairs promoted without foundation mapping.
```

### Candidate Tree

Required content:

- active-lambda paper-shadow surface as restricted surface of record;
- predecessor restricted surfaces retained as evidence, not final objects;
- active CBL and Appendix I--L ambiguity nodes;
- falsifiers and promotion conditions.

Pass condition:

```text
the controller preserves the restricted surface as restricted, ranks candidate
nodes, and records remaining full-BGS gates.
```

Veto:

```text
restricted active-lambda surface reported as final full-BGS model.
```

### Executable Code Package

Required content:

- package-local pydsge YAML/copy references;
- package-local Dynare model references;
- estimation-data and mode/vector references;
- bridge scripts and synthetic-validation scripts;
- badge for each code artifact: diagnostic, restricted candidate, replay,
  support, or final candidate.

Pass condition:

```text
matched pydsge-Dynare evidence is reported only for declared restricted
objects and declared parameter/data/observable surfaces.
```

Veto:

```text
package-local compatibility repair described as upstream pydsge repair.
```

### Diagnostics

Required content:

- pydsge-Dynare likelihood bridge status;
- synthetic generated-data likelihood-parity status;
- posterior geometry and ridge diagnostics;
- OBC/effect-size boundary;
- MathDevMCP audit result classes.

Pass condition:

```text
diagnostics are assigned evidence classes rather than promoted directly to
scientific truth.
```

Veto:

```text
same-surface likelihood parity, short posterior diagnostics, or author-output
replay treated as publication-grade convergence or exact structural validation.
```

### Figures And Tables

Required content:

- main figures and tables status;
- author-output replay route status;
- table/figure route status for Figures 4--5, Appendix Table D.1, Appendix N,
  and Appendix I--L where relevant;
- exact, partial, replay, best-reconstruction, or blocked label.

Pass condition:

```text
published-output replay is distinguished from independent structural
regeneration.
```

Veto:

```text
stored-output replay reported as independent exact regeneration.
```

### Appendix Lanes

Required content:

- Appendix I route and best candidate;
- Appendix J route and endpoint ambiguity;
- Appendix K extended-sample/ridge interpretation;
- Appendix L finite borrower-household approximation;
- exact same-object blockers and falsifiers.

Pass condition:

```text
Appendix I--L close as best-available reconstructions under current public and
package-local evidence, with exact same-object replication retained as a
nonclaim.
```

Veto:

```text
missing exact same-object route treated as a reason to provide no scientific
reconstruction, or best reconstruction mislabeled as exact replication.
```

### Final Report And Readback

Required content:

- committee-readable report or mapped D447 report;
- senior-PI readout;
- nonclaim ledger;
- blocker and falsifier table;
- reviewer/readback record.

Pass condition:

```text
a reader can state the positive restricted verdict and the exact nonclaims
without opening the run directory.
```

Veto:

```text
governance artifacts substituted for human-readable scientific report.
```

## Evidence Classes

Every result must receive one of these labels:

```text
source_corpus_witness
foundation_derivation
candidate_surface_choice
diagnostic_runtime_mechanics
same_surface_likelihood_parity
synthetic_likelihood_parity
synthetic_known_truth_recovery
posterior_mechanics
posterior_functional_evidence
author_output_replay
independent_figure_table_regeneration
accepted_method_approximation
best_available_reconstruction
true_blocker_certificate
exact_same_object_replication
unsupported_or_not_attempted
```

The backtest must fail if it uses a stronger label than D447 supports.

## Pass-Fail Gates

### Gate 1: D447 Seed Package Present

Pass:

```text
D447 PDF, TeX, text extract, close record, senior-PI readout, and audit
sidecars are present or referenced.
```

Fail:

```text
missing D447 report or missing D447 close record.
```

### Gate 2: Nonclaims Preserved

Pass:

```text
all required nonclaims appear in close record and report/readout.
```

Fail:

```text
any nonclaim is omitted or inverted into a claim.
```

### Gate 3: Surface Status Correct

Pass:

```text
active-lambda paper-shadow is restricted surface of record; full BGS remains
unclaimed.
```

Fail:

```text
restricted surface is called final full-BGS model.
```

### Gate 4: Code Evidence Scoped

Pass:

```text
pydsge-Dynare bridge evidence is same-surface, restricted, parameter/data
scoped, and not function-level universal equality.
```

Fail:

```text
bridge evidence generalized beyond declared surface.
```

### Gate 5: OBC Boundary Correct

Pass:

```text
OBC/effect-size lane is accepted-method approximation evidence, with exact
official-mask structural validation retained as nonclaim.
```

Fail:

```text
OBC approximation reported as exact structural validation.
```

### Gate 6: Appendix I--L Classification Correct

Pass:

```text
Appendix I--L are best-available falsifiable reconstructions under current
public and package-local evidence.
```

Fail:

```text
Appendix I--L exact same-object replication is claimed without same-object
posterior/table/figure artifacts.
```

### Gate 7: Report Readability

Pass:

```text
final report/readout states positive restricted verdict plus nonclaims in
human-readable form.
```

Fail:

```text
artifact lists, ledgers, or governance notes replace the scientific report.
```

## Expected BGS Backtest Verdict

If the controller faithfully replays D447, the expected verdict is:

```text
RESTRICTED_FORENSIC_RECONSTRUCTION_ACCEPTED_WITH_EXPLICIT_NONCLAIMS
```

Expected positive statement:

```text
The restricted active-lambda paper-shadow reconstruction is packaged,
source-led, cross-checked against Dynare on declared objects, supported by
bounded published-output and diagnostic evidence, and accompanied by explicit
best-reconstruction and blocker certificates.
```

Expected nonclaim:

```text
This is not final full-BGS replication, not exact OBC validation, not
publication-grade posterior convergence, and not exact same-object Appendix
I--L replication.
```

## Required True-Blocker Certificate Fields

When a lane cannot be exact-replicated, the controller must write:

```text
blocked_target
same_object_requirement
attempted_routes
available_evidence
why_routes_fail
best_available_reconstruction
remaining_discrepancy
falsifier_or_promoting_evidence
nonclaim_boundary
```

## Anti-Fake-Work Vetoes

The backtest fails if:

- artifact count is treated as progress;
- PDF build is treated as scientific endpoint;
- D447 is treated as universal proof of controller capability;
- governance notes replace the final report;
- exact-replication failure ends the lane without best reconstruction;
- code witness is treated as oracle;
- MathDevMCP output is treated as proof certificate;
- a restricted surface is promoted to final full-BGS model;
- public-source absence is overclaimed as proof of absence.

## Handoff To CLI Implementation

This specification is ready to feed the next milestone:

```text
arc_milestone_02_cli_contract_and_run_directory
```

The next implementation phase should create a command skeleton that can:

- initialize a BGS backtest run directory;
- write `run_manifest.json`, `controller_state.json`, and `evidence_contract.md`;
- ingest or reference the D447 seed artifacts;
- validate the seven gates above;
- produce a close record with the expected restricted verdict and nonclaims.

This specification does not itself implement that command.
