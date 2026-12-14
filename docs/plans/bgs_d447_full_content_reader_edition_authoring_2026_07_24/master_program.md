# BGS D447 Full-Content Reader Edition Master Program

Date: 2026-07-24

Status: `author_repaired_draft_independent_reader_pending`

## 1. Program Binding

| Field | Binding |
| --- | --- |
| Purpose | Repair the complete D447 monograph into a readable, teachable committee report without replacing it with a synopsis. |
| Authoring route | Long-document reconstruction. |
| Baseline TeX | `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex` |
| Baseline PDF | `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf` |
| Version 0 baseline TeX | `docs/AIpostdoc/finalBGS/bgs_full_content_reader_edition_2026_07_24/bgs_full_content_reader_edition.tex` |
| Version 0 baseline PDF | `docs/AIpostdoc/finalBGS/bgs_full_content_reader_edition_2026_07_24/bgs_full_content_reader_edition.pdf` |
| Final candidate TeX | `docs/AIpostdoc/finalBGS/bgs_full_content_reader_edition_2026_07_24/bgs_full_content_reader_edition_v1.tex` |
| Final candidate PDF | `docs/AIpostdoc/finalBGS/bgs_full_content_reader_edition_2026_07_24/bgs_full_content_reader_edition_v1.pdf` |
| Rejected synopsis | `docs/AIpostdoc/finalBGS/bgs_committee_reconstruction_2026_07_24/` |
| Template system | `scholarly-research-proposal`, release `2026-07-24.1` |
| Template source commit | `8c14517a8509afa9cfa57025f41fd648666b1461` |
| Vendored template | This directory. |
| Scientific profile | Structural. |
| Synthetic-closure modifier | False for this editorial program. Existing synthetic evidence is reported, not rerun. |
| Implementation-bearing modifier | True. The report teaches pydsge/Dynare alignment without authorizing model edits or runs. |
| Decision authority | The PI. |
| Scientific implementation authorized | False. |
| Network, model, data, or experiment work | Not authorized or required. |

Baseline hashes:

```text
TeX c5cfc66061ce90b053cf7e1df6eb770bababfcda85aa54c26546437037da0690
PDF e38dfcbdc65f93fa1d20c4326b5c73c7573856517f8346d4874a3672a5b5a7b7
```

Final-candidate hashes:

```text
TeX f6bc869bcf10f6c0bc6bb4c93c9aeade86b27ff3bc63411693db02f2dc1ab331
PDF e3004bd1e677582308b8d422ca2aa81afaae7351b0719d6cc23027992ad5b748
Pages 346
```

The five template files are vendored beside this program. Their source hashes
are recorded in `template_binding.sha256`.

## 2. Failure Reset

The 36-page reconstruction is rejected as a replacement for D447. It may be
used only as an executive synopsis and as a source of candidate prose for
openings, transitions, synthesis, and the verdict.

Failure label:

```text
checkpoint_failed_shortening_substituted_for_readability
```

The failed candidate removed 88.4 percent of pages, 93.3 percent of rough TeX
words, 96.7 percent of displayed equations, and all 27 figures. Its seven
cold-reader questions tested synopsis comprehension rather than full technical
learnability. The previous claim of author-side completion is withdrawn.

## 3. Reader Coalition

| Reader | Shared destination | Specialist depth | Decision or challenge |
| --- | --- | --- | --- |
| Committee macroeconomist | Understand the surprising QE result, evidence boundary, and verdict | Main Parts and synthesis | Decide whether the restricted reconstruction is useful and honestly classified. |
| Junior macro-finance researcher | Learn how the mechanism is assembled step by step | Foundation, BGS derivation, examples, notation | Reconstruct the economic chain without keeping the source papers open. |
| DSGE/OBC specialist | Audit timing, regime logic, equations, and lower-bound claims | Full derivations and equation guide | Identify a wrong target, missing assumption, or unjustified solution claim. |
| Quantitative reviewer | Separate code parity, posterior evidence, output replay, and structural validity | Evidence and published-object Parts | Challenge transfers across model or evidence surfaces. |
| Research implementer | Recover the declared pydsge/Dynare objects and boundaries | Implementation chapters | State what can be implemented without inventing a scientific choice. |

Entry floor: graduate macroeconomics and basic DSGE familiarity. The report may
teach banking frictions and OBC logic; it may not assume knowledge of local
D-numbers, file paths, mission-control vocabulary, or the development history.

Shared destination: every reader should understand why QE can raise investment
while lowering inflation and consumption, why reconstructing the structural
object is nontrivial, what the strongest candidate reproduces, and why exact
full-BGS replication remains unestablished.

## 4. Non-Negotiable Full-Content Contract

Version 0 begins as a literal copy of D447. Before the first complete author
loop it must satisfy all of the following:

1. Every D447 chapter and substantive section remains in the candidate.
2. Every D447 displayed equation remains unless a row-level disposition proves
   exact duplication, supersession, or correction.
3. Every figure and `includegraphics` path remains.
4. Every citation, bibliography entry, worked example, source qualification,
   mathematical warning, evidence result, and implementation boundary remains.
5. Development chronology may move to an optional provenance Part, but it may
   not be used as the main scientific spine.
6. The 36-page synopsis cannot satisfy preservation by pointing to D447.
7. No page target is imposed. Added teaching and navigation may make the report
   longer.

For Version 0, the strongest guard is source monotonicity: edits are additive
and every original D447 line must remain an ordered subsequence of the candidate
source. Any later deletion requires a stable source anchor and a disposition in
the preservation record.

Fail closed as `full_content_preservation_failed` if any baseline line,
equation, figure, citation, label, or example disappears without such a
disposition.

## 5. Scale and Density Sanity Check

| Artifact | Pages | Rough words | Displays | Figures | Reader job |
| --- | ---: | ---: | ---: | ---: | --- |
| D447 baseline | 311 | 105,473 | 909 | 27 | Complete derivation, implementation, evidence, and provenance corpus. |
| Rejected synopsis | 36 | 7,073 | 30 | 0 | Committee-level synopsis only. |
| Full-content Version 0 | No target; cannot be radically smaller | At least baseline before justified deletion | All baseline displays initially retained | All 27 retained | Teach the entire technical object through a coherent route. |

A large reduction is a veto, not a success metric. Later consolidation is
allowed only where the rendered candidate still teaches the same useful object
and the preservation record establishes the reason unit by unit.

## 6. Claim Spine and Running Example

Main proposition: the inspected evidence supports a coherent restricted BGS
reconstruction and substantial author-object reproduction, but not a unique
full-BGS executable model, publication-grade posterior validation, or an
independently validated exact structural OBC counterfactual.

Supporting claims:

1. The counterintuitive result is economically intelligible through a
   constrained-bank cost channel combined with lower-bound real-rate logic.
2. Timing, sign, stock-base, scaling, measurement, and regime choices create
   genuinely different executable models; they are not typographical trivia.
3. Mathematical reconstruction, implementation parity, table reproduction,
   author-output replay, posterior diagnosis, and exact OBC checking support
   different claim levels and must not be pooled.

Principal rival: reproducing the headline outputs and printed posterior tables
already constitutes an independent full structural replication.

Running example: purchases raise investment by roughly eight percent while
annual inflation falls by roughly 0.9 percent and consumption falls by roughly
1.2 percent relative to the no-purchase author-output path.

Final request: accept the report as a restricted forensic reconstruction with
explicit limits, not as a final full-BGS replication or evidence that the paper
is wrong.

Belief-change chain:

```text
the headline result reverses ordinary demand-stimulus intuition
-> constrained bank balance sheets can generate a cost channel
-> a medium-scale macro carrier turns cheaper finance into capacity and prices
-> lower-bound duration turns lower inflation into a consumption force
-> compressed source rows leave several consequential model branches
-> source, code, posterior, output, and OBC checks discriminate different claims
-> the restricted reconstruction is useful and reproducible on declared objects
-> stronger structural and posterior conclusions remain unsupported
```

## 7. Voice, Humor, and Pedagogy Contract

The voice is a patient senior researcher reasoning beside a capable junior
colleague. It should be candid, concrete, technically exact, and generous about
what a new reader cannot yet know.

Pedagogy rules:

- establish the economic need before notation;
- move from a concrete case to words, notation, equation, interpretation, and
  limiting case;
- introduce one conceptual burden at a time where possible;
- explain what each major equation can and cannot establish;
- end each chapter with what the reader now knows and why the next chapter is
  necessary;
- use the three-number QE result as a recurring compass, not as a substitute
  for derivation;
- provide committee, model-reader, quantitative, and implementer routes that
  rejoin at the same verdict.

Humor rules:

- use no more than one light line in a dense local teaching sequence;
- use humor to release cognitive load or expose a category mistake;
- never joke about authors, suspected errors, uncertainty, failed replication,
  or the committee;
- never let a metaphor replace a definition or derivation;
- prefer gentle lines such as “a max operator is a doorman, not a detective”
  or “symbols receive name tags before the reception”;
- remove any line that draws more attention than the scientific point.

## 8. Full-Content Architecture

The baseline chapters remain. Parts change the route, not the corpus.

| Part | Baseline content | Reader belief update |
| --- | --- | --- |
| I. The Question and the Reader's Toolkit | Preface and Chapter 1 | The report asks one consequential question, gives reading routes, and teaches the notation grammar needed later. |
| II. Building the Economic Mechanism | GK and SW chapters | The banking friction and medium-scale carrier jointly make the reported result possible. |
| III. Solving the Lower Bound Before Using It | OccBin and efficient-OBC chapters | A max-clamped rate is only a candidate; equilibrium requires a consistent regime path. |
| IV. Reconstructing the BGS Object | Applied bridge, BGS Appendix C, candidate construction, scientific cross-check chapters | Published rows and executable witnesses define a candidate family, not one automatic model. |
| V. From Equations to Computational Evidence | pydsge, Dynare, numerical, and published-object chapters | Code, posterior, output, and figure evidence answer distinct questions. |
| VI. What the Committee Can Conclude | Consolidated issues and final verdict | The restricted reconstruction is supported with named falsifiers; full replication is not established. |
| VII. Development Record, optional | D379--D446 closure history | Provenance is available without controlling the scientific story. |
| Reference guide | notation, ambiguity, equation-family maps, bibliography | Specialists can recover symbols and source families without rereading the development record. |

Each Part begins with a reader-facing invitation: inherited question, running
example, smallest new object, route through the chapters, expected payoff, and
one gentle moment of relief. Each scientific chapter receives a compact
“where we are / why now / what to carry forward” box where its existing opening
does not already perform that work.

## 9. Applicable Scholarly Obligations

| Module | Destination | Pass condition |
| --- | --- | --- |
| Claims and evidence | Parts I, V, VI | Every positive claim is paired with its actual evidence class and nearby boundary. |
| Sources and rivals | Parts II--IV | GK, SW, OccBin/Boehl, printed BGS, public code, and local candidates retain separate authority. |
| Model and mathematical closure | Parts II--IV and equation guide | Actors, timing, state/control roles, equations, and OBC conditions are teachable and source-bounded. |
| Measurement and identification | Parts IV--V | Zero-steady-state liquidity, observables, posterior ridges, and recovery limits remain explicit. |
| Estimation and uncertainty | Part V | Table reproduction and posterior convergence are never conflated. |
| Counterfactual semantics | Parts III, V, VI | Author-output replay and exact structural OBC validation remain distinct. |
| Implementation traceability | Part V | Same-surface pydsge/Dynare requirements and unresolved scientific choices are recoverable. |
| Equation exposition | All mechanism-bearing displays | Every display is classified; mechanism-bearing displays receive role, notation, assumptions, interpretation, and transition coverage. |
| Navigation and preservation | Entire artifact | Complete corpus retained, routes reconnect, and the conclusion answers the opening. |

## 10. Execution Loop

```text
literal D447 copy and hash check
-> add full-document Parts and human opening
-> add early notation and route guidance without deleting technical content
-> repair one complete Part in the same TeX
-> build and inspect changed pages
-> story/pedagogy/source/math/notation/copy review
-> repair the same Part
-> complete-Part regression
-> cumulative regression after every two scientific Parts
-> six-position complete author loop
-> final full-document read
-> independent_reader_pending
```

The loop returns to the manuscript. It does not generate a new closure chapter
to compensate for a reader failure. Three failed repairs at the same boundary
trigger an architecture review.

## 11. Author Reads

All six positions from `review-and-reader-rubrics.md` apply to the complete
rendered candidate:

1. story, stakes, and persuasion;
2. teaching and cognitive load;
3. scholarship and rivals;
4. mathematics, measurement, and identification;
5. engineering, feasibility, and decision use;
6. whole-document voice, rhythm, and payoff.

After each read, answer:

1. Is useful D447 material missing, stranded, or excluded without a reason?
2. What source, example, diagram, derivation, limiting case, or explanation
   would make the full story easier to learn?

Any body repair requires rebuild and affected-Part regression. A body change
during Read 6 requires a seventh complete read.

## 12. Frozen Reader Questions

Synopsis questions are insufficient. The full-content candidate must support
both committee and technical questions:

1. Why is the QE result surprising and consequential?
2. Starting from a bank balance sheet, how do purchases reach investment,
   marginal cost, inflation, and consumption at the lower bound?
3. Which GK and SW assumptions carry that mechanism, and where does BGS depart?
4. Why does `max(0,r^s_t)` not by itself solve an OBC model?
5. How do C.59, C.62, C.71, C.75, C.77, C.79, and C.80 alter the executable
   object?
6. Can a reader reconstruct the source-order Appendix C blocks and identify
   what is still needed after C.96?
7. What exactly is held fixed in a same-surface pydsge--Dynare comparison?
8. Which printed tables and author-output objects reproduce, and what does that
   evidence not establish?
9. Why are posterior table identity, posterior convergence, synthetic parity,
   and exact OBC validity distinct?
10. What can be learned from each Appendix I--L reconstruction, and what
    evidence would overturn its current verdict?
11. Can an implementer identify every scientific choice that remains open?
12. What should the committee conclude, and why is that verdict neither evasive
    nor an accusation that the paper is wrong?

## 13. Deterministic and Preservation Checks

Before each cumulative read and at final freeze:

- build with `latexmk -pdf -interaction=nonstopmode -halt-on-error`;
- extract ordered text and inspect changed/dense rendered pages;
- run the scholarly surface audit;
- check undefined citations/references, duplicate labels, missing targets,
  placeholders, repeated words, punctuation spacing, and boxes;
- compare baseline and candidate labels, equations, figures, bibliography
  entries, citations, chapter/section anchors, and examples;
- verify source monotonicity for additive Version 0;
- refresh whole-document and hierarchy inventories only after substantive
  judgments exist;
- treat every count and validator result as diagnostic only.

## 14. Stop, Repair, and Completion States

Immediate vetoes:

```text
shortening_or_deletion_substituted_for_readability
synopsis_substituted_for_full_report
full_content_preservation_failed
development_record_still_controls_scientific_spine
humor_obscures_scientific_boundary
equation_exposition_replaced_by_summary
author_review_substituted_for_independent_reader
pending_coverage_treated_as_completion
```

Valid states:

```text
program_review_failed
full_content_version_0_written
author_loop_in_progress
author_repaired_draft_independent_reader_pending
independent_review_in_progress
candidate_repaired_after_independent_review
human_accepted_reader_edition
```

## 15. Skeptical Pre-Execution Review

### Baseline and target

Pass after revision. The exact D447 TeX/PDF is the baseline. The candidate is a
literal full-content descendant. The 36-page synopsis is not a comparator that
can become the target.

### Scale failure

Pass after fail-closed guard. No planned page reduction exists. Version 0 must
retain all baseline content. Future reduction requires row-level justification.

### Preservation-map weakness

Pass after revision. A 13-row chapter summary is explicitly insufficient.
Source monotonicity supplies the first preservation proof; subsequent
substantive-unit dispositions cover any deletion or relocation.

### Wrong acceptance test

Pass after revision. Twelve questions now test mechanism learning, derivation,
source-order reconstruction, computational boundaries, and implementation, not
only verdict retelling.

### Proxy metrics

Pass. Page count, build success, clean warnings, hashes, coverage tools, and
author confidence cannot promote the candidate.

### Incomplete inventories

Pass after veto. Blank contracts, pending global audits, unreviewed equation
rows, or an empty reader-facing delta prevent an author-repaired state.

### Story versus technical completeness

Pass after architecture revision. Parts and introductions carry the story;
technical chapters remain in the same artifact. Specialist exits deepen the
shared journey and return to the same verdict.

### Pedagogy

Pass with required local test. Every mechanism-bearing chapter must establish
why it appears now, the smallest new object, symbol meanings, burden budget,
interpretation, and exit understanding.

### Humor

Pass with restraint. Humor is sparse explanatory relief, never evidence,
never ridicule, and never a substitute for mathematics.

### Governance language

Pass with relocation rule. D-number history remains only in an optional
development Part. Process vocabulary elsewhere survives only when it names a
scientific evidence boundary more clearly than ordinary subject language.

### Mathematical and source fidelity

Pass with four-ledger separation. All displays receive exposition
classification; only decisive or suspicious equations receive deeper
rederivation. Scientific conclusions do not change under editorial authority.

### Environment

Pass. Local TeX/Python/text/render commands answer the authoring question. No
network, GPU, package install, model edit, simulation, MCMC, or external API is
needed.

### Strongest pre-mortem

The program could retain every byte yet merely add decorative Part pages and
transitions, leaving the reader trapped in the same chronology. The defense is
semantic: Part and chapter entries must inherit a question, teach the smallest
new object, state the payoff, and pass the local interruption test. Additive
preservation is necessary but not sufficient.

Review verdict:

```text
PASS_AFTER_FULL_CONTENT_SCALE_PRESERVATION_AND_TEACHING_REVISIONS
```

## 16. Current Execution Frontier

Full-content Version 0 remains the immutable 331-page diagnosis baseline,
bound to TeX hash
`92278e23d617f8e7a4693269ca2d4dda53b1c576a88dee923246b8fa3d5fdb0d`
and PDF hash
`4536b19ad86f2f9f220b29e9597f92c848ecb3b6517fd0fd260aa0df4f6ea26d`.
Version 1 is the final author candidate, bound to TeX hash
`f6bc869bcf10f6c0bc6bb4c93c9aeade86b27ff3bc63411693db02f2dc1ab331`
and PDF hash
`e3004bd1e677582308b8d422ca2aa81afaae7351b0719d6cc23027992ad5b748`.
It is 346 pages and preserves the complete technical corpus while replacing
the first reader path with mechanism -> lower bound -> BGS reconstruction ->
target-specific evidence -> one committee verdict. The full original
technical material remains in the same PDF as a labeled archive, followed by
optional provenance and a notation/equation reference guide.

The final author loop is complete. The seventh, final-candidate read restarted
from physical page 1 after discarding an out-of-order extraction, then covered
all 346 pages in 58 ordered segments of at most six pages. It produced no body
repair trigger. Part regressions, cumulative Parts I--II, I--IV, and I--VI
regressions, the complete-artifact regression, and answers to all twelve frozen
reader questions are recorded in
`docs/AIpostdoc/finalBGS/bgs_full_content_reader_edition_2026_07_24/final_read_7_ledger.md`.

The exhaustive inventories now pass at process scope: Version 0 is
`diagnosis_complete`, and Version 1 is
`author_repaired_and_regressed_independent_reader_pending`. Their 903 display
rows carry source-local exposition and nonclaim evidence, not a claim of 903
independent rederivations. The valid closure state is therefore:

```text
author_repaired_draft_independent_reader_pending
independent_reader_pending
pi_acceptance_pending
```

The next frontier is an independent low-context reader coalition followed by
the PI verdict. Author review, compilation, counts, inventories, and this
program cannot satisfy either boundary.
