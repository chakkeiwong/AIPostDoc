# BGS Domain-Reader Model-Preflight Repair Program

Date: 2026-07-29

Status: `execution_complete_model_preflight_complete_human_panel_pending`

## Objective

Repair the complete BGS committee report so that a technically trained reader
from chemistry or physics, with calculus but without prior DSGE knowledge, can
follow the QE problem, construct the model, reconstruct the important
derivations, understand the evidence, and reach the verdict without looking
ahead or reverse-engineering omitted steps.

This is a whole-document readability repair. It is not a synopsis, a shorter
front introduction, a governance exercise, or a claim that model review can
replace the committee's final judgment.

## Frozen Baseline

The working baseline is the current 415-page candidate:

- TeX: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex`
- PDF: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite.pdf`
- TeX SHA-256 at start: `670d870d2a3718bf0aa64bafa8e54cdf5f4b402321130d76cf67ed591fde61ef`
- PDF SHA-256 at start: `79ffc6f4f486de12e47e65fee4dc9d8dc62b1f45e832511db9ee48c0ec6c8375`
- Frozen comparison inputs: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_baseline_2026_07_28/`
- Findings source: `docs/AIpostdoc/finalBGS/bgs_domain_reader_rewrite_2026_07_28/section_by_section_gaps_2_10_and_language_audit_2026_07_28.md`

The frozen baseline is not edited. The current candidate is edited only in its
active TeX inputs. A body delta must be demonstrated from the files, not
self-reported.

## Reader And Scientific Standard

Every important mechanism-bearing unit should follow this sequence:

```text
concrete puzzle or decision
-> insufficiency of the preceding object
-> verbal mechanism
-> small worked example
-> notation and assumptions
-> staged derivation
-> interpretation of every important term
-> limiting case, sign check, or counterexample
-> source/evidence boundary
-> next question earned by the result
```

The report must preserve all substantive derivations, negative results,
qualifications, source boundaries, numerical evidence, figures, tables, and
technical support needed for its scientific conclusions. Length is allowed to
increase when teaching requires it. No premise required for the verdict may
appear only after the verdict or only in an appendix.

Reader-facing language must use economics, finance, statistics, mathematics,
and actual software vocabulary. Internal orchestration terms must not be used
as metaphors in ordinary exposition. A limitation must state the positive
result, the stronger inference a reader might be tempted to make, why the
available evidence is insufficient for that inference, and the mistaken
conclusion the warning prevents.

## Repair Units

The repair is executed in document order and must cover all of these units:

1. Cost-to-inflation bridge in `concept_first_frontmatter.tex` near line 580.
2. Statistical bridge in `concept_first_frontmatter.tex` near line 1165.
3. GK foundation opening in `bgs_domain_reader_rewrite.tex` near line 1951.
4. BGS candidate branches in `part_iv_candidate_and_evidence_route.tex`.
5. Bridges before inherited technical blocks beginning near line 8938.
6. Source-compressed derivations identified by the findings audit.
7. Chapter 19 error summary and all routes to detailed derivations.
8. Whole-document notation, typography, and reader-facing language pass.

For each unit, record the concrete reader interruption, make the TeX repair,
and preserve the relevant source and mathematical classification. A memo or
inventory without a same-artifact TeX change is not completion.

## Intermediate Model Preflight

Human panel members are too costly for iterative testing. Intermediate testing
therefore uses two independent model reads:

- a fresh Codex context with no repair history or author diagnosis;
- a Claude read-only review with a self-contained packet and no edit authority.

Both read the same rendered pages and answer:

1. Why does this section appear now?
2. What concrete problem requires the new object?
3. Why is the preceding object insufficient?
4. What do the new symbols mean physically?
5. Why is the equation needed?
6. Can the derivation be followed without looking ahead?
7. Which assumption drives the result?
8. What does the result not establish?
9. Why does the next section follow?

Model disagreement is a repair trigger, not a vote. Model agreement can produce
`model_preflight_pass` only for the bounded unit under review. It cannot produce
human acceptance, panel acceptance, publication readiness, or pleasure in
reading.

## Execution Sequence

### 1. Baseline and preservation

Run the mission-control and surface validators, compile from the package's
parent directory, bind hashes, and verify the active include graph. Confirm
that the candidate contains the complete report before editing.

### 2. Repair the cost-to-inflation unit

Stage price setting as a choice problem: desired price, reset decision,
partial adjustment, aggregation, and limiting cases. Add one small numerical
example. Explain why marginal cost affects inflation only through the stated
pricing rule.

### 3. Preflight and repair

Compile and render the repaired pages. Run a fresh Codex local reader test and a
Claude read-only local review. Repair every comprehension-blocking finding,
then record the four separate ledgers: reader comprehension, mathematical
integrity, source fidelity, and rendering.

### 4. Repair the statistical unit

Separate hidden state, measurement, prediction/update, likelihood, prior,
posterior, MCMC, and identification ridge. Use a small numerical filtering and
ridge example. Define each object before it is used and state what convergence
and identification evidence can and cannot establish.

### 5. Cumulative preflight

Read from the beginning through both repaired units in ordered page segments.
Use fresh Codex and Claude reviews. If the new material makes an earlier
transition abrupt, repair the earlier transition before proceeding.

### 6. Repair the GK opening

Lead with one bank holding one long asset: household pricing, bank balance
sheet, diversion constraint, excess return, QE purchase, and portfolio-balance
consequence. Move notation and dependency aids after that story as lookup aids.

### 7. Repair BGS branches

For every ambiguity use:

```text
two readings
-> first changed economic object
-> first changed equation
-> small numerical consequence
-> surviving interpretation
-> discriminating test
```

Do not collapse unresolved branches into a definitive claim.

### 8. Repair the technical supplement

Precede each major inherited block with a short bridge stating which prior
conclusion it supports, what the reader should inspect, and whether it adds a
new conclusion. Move any verdict-essential premise earlier. Keep exhaustive
implementation and provenance material after the scientific landing only when
it adds no new premise or conclusion.

### 9. Complete derivations and error summary

Fill omitted derivatives, substitutions, timing steps, coefficient collection,
and unit conversions where they are needed for local understanding. Keep
source-compressed or unresolved boundaries explicitly labelled. Review Chapter
19 against the complete report and add a prose route for every consequential
paper/code problem, with accurate section/equation destinations.

### 10. Whole-document language and notation pass

Unify the report's main notation and explain source translations at first use.
Remove internal governance metaphors from reader-facing prose. Correct typos,
signs, indices, references, captions, and terminology. Rewrite limitations so
their relevance is explicit.

### 11. Cumulative and full preflight

After every two repair units, perform a cumulative read in document order. At
the end, run fresh Codex and Claude reads over the complete candidate in
ordered segments of at most six normal-resolution pages. Contact sheets,
extracted text, page counts, and build success are diagnostics only.

### 12. Final audit and human boundary

Recompile cleanly, inspect every rendered page in order, run focused mathematical
checks on mechanism-bearing equations, compare the body against the frozen
baseline, and write a final four-ledger audit. The final status may be
`model_preflight_complete_human_panel_pending`; it may not be labelled accepted
until the actual committee reads the finished report.

## Skeptical Preflight Audit

This plan is safe to execute because:

- it uses the current 415-page candidate, not a stale synopsis or old draft;
- it has no page-count, word-count, or shortening target;
- preservation and body-delta checks prevent catastrophic content collapse;
- the units span the conceptual opening, model foundations, candidate branches,
  technical supplement, and error summary rather than locally optimizing one
  paragraph;
- model reviews are explicitly diagnostic and cannot promote readability or
  human acceptance;
- missing derivations and notation changes are repaired in the active TeX;
- build, inventory, and model agreement are veto-support evidence only;
- unresolved source or mathematical ambiguity remains visible rather than
  being silently normalized;
- the only final acceptance boundary remains the real human panel.

## Stop And Repair Conditions

Stop the current unit and repair before continuing when:

- a formal object appears before the reader's need for it;
- either model cannot reconstruct the local argument without looking ahead;
- a derivation requires omitted algebra that changes the interpretation;
- a notation translation is ambiguous;
- a limitation does not explain the mistaken inference it prevents;
- a technical supplement block introduces a new verdict premise after the
  verdict;
- the body delta removes substantive source material;
- a clean build hides a new rendering or reference defect.

Stop the program only at a genuine source, mathematical, permission, or human
decision boundary. A failed model preflight is evidence for the next repair,
not a reason to abandon the report.

## Deliverables

- the repaired active TeX and rebuilt PDF;
- a body-delta and preservation record;
- bounded Codex and Claude preflight notes;
- cumulative and complete-document read records;
- updated mathematical/source/language/rendering audits;
- a final status note that keeps human panel acceptance pending.

## Completion Note

Execution closed on 2026-07-30 with the full report preserved and expanded
from 415 to 423 rendered pages.  Fresh Codex preflight rounds repeatedly found
reader interruptions and triggered same-artifact TeX repairs.  The final r8
bounded read passed the nine teaching questions for Chapter 12 and the active
Technical Record, and is bound to PDF SHA-256
`a42bc92f7ce3424b62a790b8cf2cab3fe1e75ca7f42b6e11d7d4739e0cc165d0`.
Claude's substantive bounded review returned no output and is not counted as
agreement.  Structural tests, mission-control validation, a settled LaTeX-log
scan, source-delta preservation checks, and normal-resolution inspection of
the final changed pages also passed.

This closes the authorized model-preflight repair program at
`model_preflight_complete_human_panel_pending`.  It does not establish that the
committee understands or accepts the report.
