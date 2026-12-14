# BGS Safe Architecture Experiment

Date: 2026-08-07

Status: `pilot_pass_method_qualified_pending_independent_reading`

## Purpose

The protected fallback is the 523-page release candidate:

`docs/AIpostdoc/finalBGS/bgs_reader_journey_release_candidate_2026_08_07.pdf`

Its source and PDF are not edited by this experiment. The experiment tests a
single architectural hypothesis in a new namespace: the starts-and-stops
problem is caused by competing live narrative routes, not by a shortage of
transition sentences. The candidate must therefore have one cumulative main
route and a clearly optional verification companion.

This is an architecture experiment, not a release decision. The current PDF
remains the sendable fallback while the experiment is running.

## Reader Contract

The target reader is a prepared economist or technically literate committee
member who needs to explain the BGS QE sign pattern and judge what the public
paper, code, and outputs establish. The reader should be able to answer, in
order:

1. Why can a purchase change the real economy when the short rate is at its
   lower bound?
2. Which holder, constraint, capital clock, and policy path carry the proposed
   mechanism?
3. Which source and code ambiguities change the candidate economy?
4. What does each computation establish about those candidates?
5. What positive result survives, what stronger claim fails, and why?

No answer required for the main verdict may live only in the companion.

## Main Route

The main volume follows one chain. Each block enters because the preceding
block leaves a named question open.

| Order | Main block | Reader job | Required exit question |
| --- | --- | --- | --- |
| 1 | QE puzzle and stakes | Make the investment-up/inflation-down/consumption-down pattern concrete and state why holder identity matters | What mechanism could make the three signs one equilibrium? |
| 2 | One purchase and constrained holder | Derive the balance-sheet wedge and incomplete-arbitrage condition | How does the wedge reach a real investment choice? |
| 3 | Capital, capacity, prices, and consumption | Carry the wedge through the capital clock, marginal cost, inflation, and lower-bound real return | What exact source objects must be reconstructed? |
| 4 | Lower-bound path | Distinguish the actual, notional, and observed rates and make regime consistency part of the object | Which BGS candidate economy is being tested? |
| 5 | BGS candidate reconstruction | Map the inherited foundations and the six consequential interfaces into finite branches | Which branch is computationally evaluated? |
| 6 | Mathematical and software diagnosis | Keep the paper-level issue chapter and pydsge issue chapter before numerical evidence; connect each issue to a candidate and test | What evidence can discriminate these candidates? |
| 7 | Computational evidence | Enter computation once: define the economic object, then compare implementations, replay outputs, inspect posterior geometry, and test regime validity | What survives the separate evidence tests? |
| 8 | Integrated interpretation and one committee verdict | Return to the opening purchase and classify positive evidence and boundaries in one landing | What new evidence would move the verdict? |

The main route must contain the mechanism, definitions, assumptions, key
equations, source boundaries, issue diagnosis, evidence interpretation, and
limitations needed to follow that chain. A companion pointer may offer lookup;
it may not repair a missing premise.

## Companion Route

The companion is optional verification material, organized for lookup rather
than first reading:

`source-order derivations -> equation-level alignment -> detailed
implementation and numerical records -> published-object dossiers ->
provenance and notation lookup`

It may retain source-led derivations and technical chronology, but it must state
the main-route chapter and claim that each item supports. It must not introduce
a new conclusion, a new candidate choice, or a premise that the main text uses
without explaining it there.

## Protected-Object Disposition

| Existing route material | Disposition | Safety condition |
| --- | --- | --- |
| `forensic_introduction.tex` and opening puzzle | Main | Keep the observed sign pattern, stakes, answer target, and claim boundary; do not create a second introductory book in front of it. |
| `concept_first_part_i.tex` | Main, recomposed | Use its household, bank, capital, inflation, and lower-bound teaching units once, in the causal order above. Do not follow it with a second foundation retelling. |
| `parts_ii_iii_causal_reader_route.tex` | Main | Retain the source-independent mechanism and lower-bound path where each object becomes necessary. |
| `parts_ii_iii_detailed_derivation_layer.tex` | Companion by default, with decisive derivation excerpts retained in Main | Move only coefficient-level/source-order detail. Any equation needed to understand a main claim must be re-explained or retained in Main. |
| `chapter_7_reader_route.tex`, `mathematical_teaching_bridge.tex`, `part_iv_candidate_and_evidence_route.tex` | Main | This is the candidate surface and branch map. It must follow the mechanism and end with the computational question, not reopen the foundation. |
| `part_iv_detailed_derivation_layer.tex` | Companion by default | Preserve all source-order material and provide exact main-route pointers. Keep any branch-defining equation in Main. |
| `paper_appendix_mathematical_issues_reader_chapter` | Main | Scientific diagnosis remains before the verdict; it is not archive material. |
| pydsge issue chapter | Main | Keep the implementation diagnosis before computation; distinguish runtime failure from model failure. |
| `parts_v_vi_scientific_reader_route.tex` | Main, one computational entry | Use its object definition, evidence classes, result interpretation, and conclusion material once. Do not invoke it once for an early computation and again for a later Part. |
| `part_v_detailed_computational_layer.tex` and `technical_evidence_continuous.tex` | Companion, except decisive result summaries | Move coefficient-level implementation chronology and detailed records after the main verdict. |
| `errors_and_gaps_linear_synthesis.tex` and committee conclusion | Main, merged into one landing | Remove the separate pre-conclusion synthesis and post-synthesis committee landing if they repeat the same answer. |
| technical record, published-object dossiers, provenance, notation guide | Companion | End the main volume before this archive. Every companion section gets a main-route pointer and cannot change the verdict. |

## Pilot Boundary

The first pilot is the difficult transition from the candidate reconstruction
through mathematical/software issues into computational evidence. It is not the
easy opening. The pilot must show a reader:

`candidate branches -> why paper/code issues matter -> named computed object ->
which diagnostic tests which branch`

The pilot fails if Chapter 16/source-led material reopens the foundation, if
computation begins twice, if the issue chapters are delayed until after the
verdict, or if the main route becomes a short summary followed by an opaque
archive.

## Containing-Part Forward Test

After the boundary pilot, apply the same route to the complete block containing
candidate reconstruction, issue diagnosis, and computational entry. The block
passes only if each chapter changes the live explanation and the final chapter
hands a single open question to the next block. A complete-Part test is
required before any whole-document build.

## Reconciliation Contract

For the isolated candidate, compare against the protected release and record:

- labels, citations, display bodies, derivations, figures, numerical values,
  source anchors, ambiguity branches, findings, and limitations;
- every moved object and its main-route pointer;
- the exact main-volume stopping point;
- the number and location of computational entries and conclusions;
- any removed material, with a scientific reason and companion location.

No page-count reduction is a success criterion. A shorter main volume is valid
only when the moved material is traceable and the main route still teaches the
full mechanism and diagnosis.

## Stop Conditions

Discard the experiment and retain the protected fallback if any condition fires:

- the main route becomes a summary and no longer teaches the mechanism;
- a source derivation, assumption, issue finding, or limitation needed by a main
  claim is accessible only in the companion;
- a second foundation, computational beginning, or conclusion remains live;
- the mathematical or pydsge issue chapters move behind the verdict;
- protected labels, citations, equations, figures, branches, findings, or
  source boundaries disappear without a disposition;
- the pilot is materially shorter without a content-preservation explanation;
- the reader must use repository history or source filenames to understand a
  transition;
- compilation or inventory checks pass but the rendered transition still feels
  like a route reset.

## Acceptance Boundary

Passing the pilot and forward test earns only:

`method_qualified_for_scale_pending_independent_human_reading`

It does not establish human acceptance, pleasure in reading, mathematical
truth, exact BGS replication, or product readiness. The 523-page candidate
remains the fallback until an independent reader accepts the isolated main
volume.

## Isolated Pilot Record (2026-08-07)

The main route passed the bounded architecture test after moving the confirmed
duplicate equation-chain bridge to the companion. The resulting artifacts are:

- Main: 191 pages, `/tmp/bgs_safe_architecture_pilot_main4_2026_08_07/bgs_safe_architecture_main.pdf`
- Companion: 256 pages, `/tmp/bgs_safe_architecture_pilot_companion10_2026_08_07/bgs_safe_architecture_companion.pdf`
- Main route: causal foundation -> candidate reconstruction -> paper-level issues -> pydsge issues -> one computational entry -> one committee conclusion.
- Companion route: source-order derivations -> equation-chain bridge -> detailed verification archive.

The pilot did not change the protected 523-page release candidate. It remains
the fallback and the only sendable artifact pending independent human reading.
The pilot result is a method qualification, not a readability or scientific
acceptance claim.

## Navigation-Only Follow-Up (2026-08-07)

The isolated main source received only stale chapter-reference and issue-diagram
repairs. Fresh builds and reconciliation are recorded in
`docs/AIpostdoc/finalBGS/bgs_safe_architecture_experiment_2026_08_07/safe_architecture_reconciliation_2026_08_07.md`.
The resulting status remains
`method_qualified_for_scale_pending_independent_human_reading`; no release
promotion is claimed.

## Permanent Candidate Build (2026-08-07)

The qualified pilot was copied without substantive source changes into the
permanent namespace
`docs/AIpostdoc/finalBGS/bgs_safe_architecture_release_candidate_2026_08_07/`
and built through the repository-level main and companion wrappers.  The
installed artifacts are:

- Main candidate: 191 pages,
  `docs/AIpostdoc/finalBGS/bgs_safe_architecture_release_candidate_2026_08_07.pdf`
- Optional verification companion: 256 pages,
  `docs/AIpostdoc/finalBGS/bgs_safe_architecture_release_candidate_2026_08_07_companion.pdf`
- Consolidated result and handoff:
  `docs/AIpostdoc/results/bgs_safe_architecture_release_candidate_result_2026_08_07.md`

All 50 TeX files are identical to the qualified pilot after normalizing only
the namespace.  Extracted main and companion text is exactly identical to the
qualified pilot, and rendered page comparisons found identical content on all
191 main pages and all 256 companion pages.  The expanded-source inventory and
the six declared route-boundary checks also reproduce the pilot evidence.

The permanent main PDF is therefore ready for independent human reading, but
its status remains
`method_qualified_for_scale_pending_independent_human_reading`.  This build
does not establish human readability acceptance or supersede the protected
523-page fallback before that reading.
