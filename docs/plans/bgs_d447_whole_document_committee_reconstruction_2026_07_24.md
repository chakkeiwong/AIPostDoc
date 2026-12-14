# BGS D447 Whole-Document Committee Reconstruction

Date: 2026-07-24

Status: `checkpoint_failed_shortening_substituted_for_readability`

> Superseded failure record. The 36-page output is an executive synopsis, not
> a readability replacement for the 311-page D447 report. The full-content
> recovery program is
> `docs/plans/bgs_d447_full_content_reader_edition_authoring_2026_07_24/master_program.md`.

## Objective

Replace the reader path of the 311-page D447 committee candidate with a
coherent committee report that answers one question:

> What is the strongest BGS reconstruction supported by the inspected public
> and package-local evidence, what does it reproduce, and what remains
> unresolved?

D447 remains an immutable technical archive. The new candidate is not a
line-edit of D447 in its inherited order. It is a layered reconstruction whose
main report contains the scientific argument and whose archive map points to
retained derivations, diagnostics, provenance, and development detail.

## Frozen Reader And Claim Boundary

- **Primary reader:** a macroeconomist who understands DSGE models, Bayesian
  estimation, and occasionally binding constraints but does not know the local
  D-number history, file tree, or tool vocabulary.
- **Reader task:** explain the BGS mechanism, why the public objects do not
  determine one unambiguous executable model, how candidate reconstructions
  were discriminated, what the best-supported candidate reproduces, and why
  stronger claims remain unavailable.
- **Document purpose:** committee scientific judgment, not project history,
  runtime documentation, or governance certification.
- **Positive claim boundary:** strongest defensible restricted reconstruction
  and replication-status verdict under inspected public and package-local
  evidence.
- **Permanent nonclaims:** no final full-BGS truth; no proof that the paper is
  wrong; no publication-grade posterior convergence; no exact structural OBC
  validation of the official masks; no exact same-object Appendix I--L
  replication; no upstream pydsge correctness claim.
- **Editorial boundary:** scientific conclusions change only when a checked
  source, derivation, or artifact requires it. Such a change is recorded as a
  scientific repair, not hidden as copyediting.

## Canonical Artifacts

- Baseline TeX:
  `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex`
- Baseline PDF:
  `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf`
- Candidate TeX:
  `docs/AIpostdoc/finalBGS/bgs_committee_reconstruction_2026_07_24/bgs_committee_reconstruction.tex`
- Candidate PDF:
  `docs/AIpostdoc/finalBGS/bgs_committee_reconstruction_2026_07_24/bgs_committee_reconstruction.pdf`
- Consolidated diagnosis, preservation map, and result:
  `docs/AIpostdoc/finalBGS/bgs_committee_reconstruction_2026_07_24/`
- External baseline copies:
  `/tmp/bgs_d447_readability_baseline_2026_07_24.{tex,pdf}`

The baseline hashes at plan activation are:

```text
TeX c5cfc66061ce90b053cf7e1df6eb770bababfcda85aa54c26546437037da0690
PDF e38dfcbdc65f93fa1d20c4326b5c73c7573856517f8346d4874a3672a5b5a7b7
```

## Research Intent Ledger

| Field | Declaration |
| --- | --- |
| Main question | What BGS object is defensibly reconstructed, and what scientific conclusions follow from the available sources, code, and numerical evidence? |
| Mechanism under test | The banking-friction/QE channel embedded in the medium-scale model and solved at the lower bound. |
| Expected failure mode | Paper, appendix, code, and stored outputs may support different timing, scaling, liquidity, or lower-bound interpretations. |
| Promotion criterion | A candidate may be called the best-supported restricted reconstruction only if source, equation, code, and evidence boundaries agree at the stated claim level. |
| Promotion veto | A verdict-bearing equation is wrong or unsupported; a source claim is overstated; the candidate surface is not defined; or evidence from another surface is transferred silently. |
| Continuation veto | Baseline corruption, missing required source/evidence artifacts, unrecoverable build failure, or a discovered mathematical defect that invalidates the report's central target. |
| Repair trigger | Reader cannot explain a Part's necessity; notation changes meaning; a claim lacks its source/evidence class; a display lacks assumptions or interpretation; or governance language displaces scientific reasoning. |
| Explanatory diagnostics | Page/word counts, surface flags, density, overfull boxes, label counts, and tool findings. |
| Must not be concluded | Final model truth, exact full-paper replication, posterior convergence, exact OBC validity, universal AI authorship, or committee acceptance. |

Candidate rejection is not rejection of the reconstruction program. A failed
candidate triggers a named repair or a ranked alternative unless a continuation
veto fires.

## Evidence Contract

| Role | Evidence |
| --- | --- |
| Exact baseline | Hash-bound D447 TeX/PDF and ordered rendered-page diagnosis. |
| Primary reader criterion | A cold reader can answer the seven frozen questions below from the candidate alone. |
| Mathematical vetoes | Wrong target, missing term, inconsistent timing or units, unsupported equality, or evidence transferred across model surfaces. |
| Source vetoes | Material source statement without inspected anchor, source/code conflict presented as author error, or conjectural repair presented as recovered fact. |
| Readability vetoes | No live question, section order still follows project chronology, repeated conclusions, abrupt formal objects, or unexplained specialist exit. |
| Typography vetoes | Material typo, notation conflict, broken reference, clipped display, or unreadable table remains after final audit. |
| Explanatory only | Compilation, shorter length, fewer warnings, counts, tool validation, and author self-review. |
| Result artifact | Candidate TeX/PDF, preservation map, four-ledger audit, and consolidated result record. |

### Frozen Cold-Reader Questions

1. What economic question makes BGS worth reconstructing?
2. What is the banking/QE mechanism, and what role does the lower bound play?
3. Why do the paper, appendix, code, and output objects fail to identify one
   unambiguous executable model?
4. Which ambiguities materially change the reconstructed object?
5. Which checks discriminate among candidate reconstructions?
6. What does the best-supported restricted candidate reproduce, and what does
   it fail to reproduce?
7. What should the committee conclude now, and what evidence would overturn
   that conclusion?

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Layered replacement rather than line edit | D447 genre collision and readability skill | Allows one main argument while retaining technical evidence | Overcompression could hide assumptions or negative results | Complete content-preservation map before drafting | Reviewed route |
| D447 retained as technical archive | Existing accepted restricted package | Prevents destructive loss and keeps exact provenance | Reader may still be sent to D447 for essentials | Candidate must answer frozen questions without D447 | Baseline |
| Seven-Part maximum main architecture | Argument-first authoring discipline | Keeps the scientific journey memorable | Parts may become overloaded | Prototype and Part-entry interruption tests | Hypothesis |
| Selective deep math audit | Readability skill and MathDevMCP limits | Deep review targets verdict-bearing equations; every display still gets exposition review | A nonselected equation could contain a material error | Risk classification of every display and escalation of suspicious rows | Reviewed route |
| No fixed page target | User's readability verdict and anti-shrink rule | Length is subordinate to comprehension and fidelity | Candidate could remain bloated | Each Part must have a distinct belief update and removal test | Reviewed route |
| D-number history outside main prose | Vocabulary firewall | D-numbers encode provenance, not economic logic | Provenance could become hard to recover | Archive map and restrained endnotes | Hypothesis |
| No new experiments | Editorial/reconstruction scope | Existing evidence is sufficient to repair presentation and claim boundaries | A missing scientific fact might be papered over | Mark `not checked` and stop at the scientific boundary | Reviewed boundary |

## Pre-Mortem

The run could appear successful while failing if:

1. the new report is merely shorter and loses qualifications;
2. project chronology is renamed but still determines the section order;
3. governance vocabulary moves to boxes or footnotes yet remains the argument;
4. equations are copied with smoother prose but their timing or target remains
   unchecked;
5. one attractive candidate is called best because alternatives were omitted;
6. the technical archive becomes required reading for the main conclusion;
7. the loop generates repeated reviews and version suffixes without repairing
   the same manuscript;
8. a clean PDF or validated ledger is mistaken for a human readability pass.

The earliest checks are the content-preservation map, three-to-five-page
narrative prototype, candidate comparison table, equation risk inventory,
Part-entry interruption tests, and frozen cold-reader questions.

## The Rewrite Loop

The loop is mandatory, but it is not a new controller or approval ladder:

```text
complete baseline diagnosis
-> freeze argument and preservation map
-> draft one Part in the same candidate
-> build and inspect its rendered pages
-> run reader-state, source, math, notation, and copyedit checks
-> repair the same Part
-> complete-Part regression
-> after every two Parts, cumulative regression from page 1
-> continue only when the Part creates the next necessary question
-> final complete-document read
-> independent-reader_pending
```

### Loop Rules

- A failed check returns to the affected Part in the same candidate.
- Do not append a new closure chapter, version-history section, or governance
  explanation to compensate for a failed narrative.
- Do not advance while a verdict-bearing mathematical or source defect is open.
- Do not repeat a complete read merely because a checklist says so; repeat it
  after a material repair or at a declared cumulative boundary.
- If a Part can be removed or swapped without changing the argument, relocate
  it, merge it, or give it a real evidentiary role.
- If three repairs at the same boundary fail for the same reason, revise the
  architecture rather than adding more transition prose.
- The loop stops at `author_repaired_and_regressed_independent_reader_pending`.
Only an actual independent reader and the PI can advance beyond that state.

## Template Transfer Audit

The scholarly-research-proposal template release `2026-07-24.1` was audited
before drafting. Its central diagnosis transfers: one claim spine, one reader
coalition, a prose-first narrative prototype, a content-preservation map, and
alternating composition/review are the right antidotes to D447's start--stop
history. The proposal-specific scoring and feasibility modules do not transfer.
This is a reconstruction report, so the loop substitutes source fidelity,
equation integrity, evidence-class separation, notation stability, and
complete-document reader-state regression.

The transferred coherence contract is:

- **Reader coalition:** macroeconomist as the common reader; mathematical,
  computational, and replication specialists may exit into appendices, but all
  return to the same committee verdict.
- **Main proposition:** the inspected evidence supports a restricted,
  source-bounded reconstruction and substantial author-object reproduction,
  but not a unique full-BGS model or independently validated exact structural
  lower-bound counterfactual.
- **Supporting claims:** the economic mechanism is coherent; several printed
  or cross-surface ambiguities generate materially different executable
  objects; and the evidence ladder separates what is reproduced from what is
  structurally validated.
- **Principal rival:** the attractive inference that reproducing the headline
  stored outputs and printed posterior summaries is already full structural
  replication.
- **Running example:** the paper's counterintuitive result that QE raises
  investment while lowering inflation and consumption at the lower bound.
- **Final request:** accept the report as a restricted forensic reconstruction,
  retain exact structural OBC validation and full-BGS recovery as nonclaims,
  and reopen a branch only when its named falsifying evidence appears.

Template-transfer verdict:

```text
ADOPT_THE_LOOP_AND_COHERENCE_CONTRACT
DO_NOT_ADOPT_PROPOSAL_SCORING_OR_A_NEW_AUTHORING_RUNTIME
```

## Execution Phases

### Phase 0: Preserve And Diagnose

1. Copy the exact baseline to `/tmp` and verify hashes.
2. Initialize whole-document and hierarchy inventories.
3. Read the rendered PDF in ordered segments of no more than six pages.
4. Record reader-state continuity, contradictions, repeated introductions,
   terminology drift, promise/payoff failures, and governance intrusion.
5. Classify all displays as mechanism-bearing or support and select the
   verdict-bearing/suspicious subset for deep audit.
6. Produce the complete content-preservation map.

Pass: the full baseline is accounted for, and no source unit is silently
discarded. This is diagnosis, not readability progress.

### Phase 1: Freeze The Argument

1. Write the live puzzle, rival interpretations, evidence turns, verdict, and
   falsifiers in ordinary language.
2. Write a three-to-five-page narrative prototype with minimal notation.
3. Derive the candidate architecture from reader belief changes.
4. Freeze the notation and claim-class contract.
5. Review the prototype against the seven cold-reader questions.

Pass: the scientific story is coherent before technical material is expanded.

### Phase 2: Iterative Main-Report Reconstruction

Construct the candidate through the rewrite loop. The intended architecture is
provisional until the prototype passes:

1. question, stakes, and answer;
2. the mechanism in one pass;
3. why reconstruction is necessary;
4. candidate construction and material ambiguities;
5. discriminating mathematical, code, and empirical evidence;
6. best-available reconstruction and published-object results;
7. committee verdict, uncertainty, and falsifiers;
8. technical appendices for notation, derivation, evidence, and archive mapping.

Pass: every Part changes the reader's explanation and passes its local and
cumulative regressions.

### Phase 3: Whole-Document Integrity Repair

1. Perform the dedicated notation, grammar, typo, citation, reference, and
   rendered-interface audit.
2. Deep-check verdict-bearing and suspicious equations against source,
   assumptions, timing, units, and code/evidence scope.
3. Remove residual D-number/governance narration from the main path.
4. Verify the conclusion answers the opening without adding a new claim.

Pass: every material finding has a TeX repair or an explicit unresolved
disposition that bounds the associated claim.

### Phase 4: Final Regression And Audit

1. Rebuild from the canonical command.
2. Rerun surface, hierarchy, body-delta, reference, and warning checks.
3. Inspect every rendered page at normal resolution and complete one ordered
   read of the candidate.
4. Answer the frozen cold-reader questions from the candidate alone.
5. Produce the four-ledger decision table and run manifest.

Pass: `author_repaired_and_regressed_independent_reader_pending`.

## Exact Environment And Commands

Environment: current repository Python and TinyTeX/pdfTeX; CPU only; no GPU,
network, package installation, model execution, MCMC, or external API calls.

Core commands:

```bash
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/validate_scholarly_readability_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 scripts/scholarly_whole_document_audit.py init --tex <tex> --pdf <pdf> --output <ledger>
python3 scripts/scholarly_hierarchical_readability.py init --tex <tex> --pdf <pdf> --baseline-tex <baseline> --output <manifest>
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_committee_reconstruction.tex
pdftotext -layout bgs_committee_reconstruction.pdf bgs_committee_reconstruction_pdf_text.txt
python3 /home/chakwong/.codex/skills/repair-scholarly-readability/scripts/scholarly_surface_audit.py <tex> --pdf <pdf> --output-json <json> --output-md <md>
```

## Skeptical Plan Review

### Baseline And Comparator

Pass. The comparator is the exact D447 TeX/PDF, not D446, the senior-PI
readout, or a selected-page proxy. The immutable archive avoids destructive
replacement.

### Proxy-Metric Risk

Pass with guard. Page reduction, build success, warning counts, validator
acceptance, and author confidence are explanatory only. The primary criterion
is answerability of the frozen questions with source/math fidelity.

### Stop Conditions

Pass. Continuation vetoes are distinct from candidate repair triggers. A poor
Part does not stop the program; it returns to the loop. A central mathematical
target invalidation stops editorial execution for a scientific decision.

### Fair Candidate Treatment

Pass with required artifact. The candidate comparison must include the printed
paper interpretation, relevant code witness, restricted reconstruction, and
unresolved alternative branches. The selected reconstruction cannot win by
omission.

### Hidden Defaults

Revised. No fixed page count is used. The layered architecture and seven-Part
shape are hypotheses tested by reader continuity, not inherited defaults.

### Environment And Artifact Fitness

Pass. Commands are local, bounded, CPU-only, and produce the actual TeX/PDF and
coverage artifacts needed to answer the task. No new authoring runtime, schema
family, or controller is introduced.

### Strongest Remaining Risk

The main risk is false preservation: pointing to D447 while omitting material
qualification from the committee report. The preservation map must therefore
state not only where a unit lives, but whether the main report needs its claim,
assumption, warning, or result to remain self-contained.

Plan-review verdict: `PASS_AFTER_LAYERING_AND_FALSE_PRESERVATION_REPAIR`.

## Completion And Nonclaims

The author can close only at:

```text
author_repaired_and_regressed_independent_reader_pending
```

This state does not certify readability, mathematical truth, exact replication,
committee acceptance, publication readiness, or general AI Junior PI writing
capability.

## Rejected Execution Result

Phases 0--4 produced a 36-page synopsis after removing most of the technical
content from the reader artifact. Preserving D447 as a separate archive did not
preserve the full report. The result is therefore rejected for the requested
task. The failure evidence is recorded in:

```text
docs/AIpostdoc/finalBGS/bgs_committee_reconstruction_2026_07_24/final_audit.md
```

Final plan outcome:

```text
checkpoint_failed_shortening_substituted_for_readability
```
