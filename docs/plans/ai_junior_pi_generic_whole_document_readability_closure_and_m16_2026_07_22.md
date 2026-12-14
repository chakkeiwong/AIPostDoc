# Generic Whole-Document Readability Closure And M16 Test Plan

Date: 2026-07-22

Status: `EXECUTED_M16_AUTHOR_AUDIT_COMPLETE_WITH_LIMITS_INDEPENDENT_READER_PENDING`

## Product Objective

Repair AI Junior PI's reusable long-document scholarly-authoring behavior. The
industry-DSGE report is the developmental test, not the product. Success means
that a future Codex run cannot turn a local or structural inspection into a
whole-document readability claim without traversing the complete argument,
classifying every displayed equation, repairing recorded failures in the
reader-facing artifact, and rerunning the required parent regressions.

The current test remains inside R1. It authorizes no benchmark selection,
DSGE/Dynare authoring, project derivation, calibration, simulation, estimation,
or research-question promotion.

## Diagnosis Of The Reusable Tool Failure

| Gap | Evidence from the M15 execution | Required product behavior |
| --- | --- | --- |
| Strong instructions are optional | The skill says that a bounded pass cannot certify a whole document, but the M15 plan explicitly declined the existing harness and still marked whole-report inspection complete. | Whole-document work must invoke one coverage/evidence validator before a completion claim. |
| Page presence is confused with reading | M15 used overlapping rendered slices. That can expose clipping and hierarchy but does not show a normal-resolution, sequential scholarly read. | Bind every PDF page, in order, to a small read segment with an entry belief, open question, belief update, exit question, and exact findings. |
| No durable reader-state coverage | M15 has prose summaries of Parts but no exhaustive section ledger. | Extract stable Part, section, subsection, and equation IDs and require a verdict for every required argument unit. |
| Weak claim-scope control | "All pages were inspected" was literally true under a visual-overview method but pragmatically stronger than the evidence. | Use explicit states: not reviewed, structurally reviewed, continuously read, repaired and regressed, independent-reader pending, and human accepted. |
| Equation pedagogy is selective | M15 preserved and counted 116 displays but did not record a purpose/exposition verdict for every display. | Classify every display. Require the full exposition rubric for every mechanism-bearing display and an exact reason for every non-mechanism display. |
| Semantic drift is not searched systematically | Surface tools check labels and typography, not repeated introductions, broken promises, terminology drift, or contradictory conclusions. | Require whole-document contradiction, repetition, terminology, promise, and introduction/conclusion comparisons with exact anchors. Automation may nominate; a reader decides. |
| Author self-review can impersonate independence | The skill offers cold-reader questions but does not prevent the author from answering them as the reader. | Record reviewer class and keep independent-reader and PI states unavailable to an author-run audit. |
| Diagnosis and repair can collapse together | M15 was recomposed while being reviewed, encouraging confirmation bias and local closure. | Freeze a baseline hash and complete the diagnosis ledger before copying/editing the candidate. |
| Failures do not force repair/regression | A failed row can remain in a note while the report is called ready. | Each failed row must point to a TeX repair or remain explicitly unresolved; every repair requires Part and cross-Part regression. |
| Content preservation is mistaken for teaching | Equal equation/citation counts veto deletion but do not show that retained material is motivated or interpretable. | Keep preservation as a veto ledger separate from reader-comprehension and equation-exposition ledgers. |
| Nonempty boilerplate can impersonate judgment | The first complete M15 ledger passed because title-substitution sentences and stock equation phrases satisfied nonempty-field checks, despite the evidence contract explicitly vetoing placeholders. | Reject known title-substitution templates, require a rationale for every anti-local verdict, detect large-scale duplicated evidence, and revalidate the frozen diagnosis under the current evidence-quality rules before a final candidate can pass. |

## Minimal Generic Repair

Implement only two reusable controls:

1. A generic whole-document audit program that extracts the document
   structure, creates one consolidated JSON ledger, and validates exhaustive
   coverage, sequential rendered reading, equation classification, failure to
   repair mapping, parent regressions, evidence hashes, claim scope, and a
   narrow evidence-quality veto against known boilerplate and unsupported
   anti-local verdicts.
2. A mandatory whole-document branch in `repair-scholarly-readability` that
   invokes the program, separates diagnosis from editing, and prohibits a
   whole-document claim until the ledger validates.

The validator certifies process and evidence completeness only. It cannot
certify readable prose, mathematical truth, source truth, or pleasure in
reading.

## Generic Execution Loop

```text
freeze mission, reader, baseline hashes, and claim boundary
-> extract complete Part/section/subsection/equation inventory
-> normal-resolution sequential read and diagnosis only
-> validate exhaustive diagnosis coverage
-> copy to a new candidate
-> repair failed argument units in document order
-> compile and inspect the changed rendered pages
-> regress the complete Part after every repair
-> regress from the opening after every two Parts
-> complete-document continuous read
-> contradiction/repetition/terminology/promise comparison
-> independent low-context reader
-> PI verdict
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Product question | Do the repaired tools prevent incomplete inspection and local repair from being reported as whole-document scholarly success? |
| Baseline | Current `repair-scholarly-readability` workflow plus the actual M15 execution trace; not a synthetic style score and not H7. |
| Primary engineering criterion | Planted omissions, skipped pages/units/equations, unregressed repairs, missing evidence, author-as-independent-reader, and over-scoped claims are rejected by focused tests. |
| Primary scholarly criterion | Applying the repaired workflow produces reader-facing M16 TeX changes caused by exact whole-document findings, followed by complete Part and document regression. |
| Promotion vetoes | Metadata without TeX repair; nonempty placeholder strings accepted as scholarly evidence; contact sheets called continuous reading; equation counts called exposition; author self-review called independent; M16 called R1-accepted without the PI. |
| Continuation vetoes | Protected M7 or frozen M15 changes; overlapping edit to M16/tool files; unrepairable source or mathematical contradiction; inability to compile/render M16. |
| Explanatory only | Page/word/equation counts, compilation, warning counts, schema validity, and author self-assessment. |
| Nonclaims | Universal authorship, scientific correctness, source completeness, R1 acceptance, research-question selection, product readiness, or human pleasure in reading. |
| Preserved artifact | One generic plan, the reusable tool/skill changes and tests, M16 TeX/PDF, and one consolidated M16 result/audit record. |

## M16 Developmental Test

1. Freeze M15 TeX/PDF hashes and generate the complete diagnosis inventory.
2. Read M15 sequentially at normal resolution. Record every required Part and
   section state, classify every display, and audit promises, terminology,
   repetition, contradiction, and the introduction/conclusion relationship.
3. Validate the diagnosis before any candidate edit.
4. Copy M15 to M16. Repair the actual TeX in argument order. Preserve technical
   content and source/claim boundaries.
5. Compile serially. Inspect changed pages, then complete Parts, two-Part
   cumulative spans, and the complete report. Never inspect a PDF while it is
   being written.
6. Validate the final ledger and issue a standards audit. Keep independent
   reader and PI states pending unless genuinely supplied by another reader.

## Skeptical Plan Audit

Verdict: `PASS_AFTER_REMOVING_AUTOMATED_READABILITY_SCORE_AND_CONTROLLER_LADDER`.

| Risk | Audit result |
| --- | --- |
| Wrong baseline | PASS. The diagnosis uses the actual M15 workflow and artifact. M7 remains only the protected content baseline. |
| Proxy promoted | PASS. Structural validation is a veto only; reader judgment remains the primary scholarly criterion. |
| Missing stop condition | PASS. Continuation vetoes protect source/math integrity, shared work, and buildability; ordinary failed prose rows trigger repair rather than stopping the program. |
| Hidden assumption | PASS WITH LIMIT. A prepared macroeconomist is the target reader. The author-run audit can establish candidate evidence only, never human acceptance. |
| Stale context | PASS. All evidence binds exact TeX/PDF hashes and is invalidated by later edits. |
| Environment mismatch | PASS. The tool uses Python's standard library plus installed TeX/PDF utilities already used by the repository. |
| Artifact does not answer question | PASS. Tests prove enforcement; M16 TeX/PDF changes prove the controls reach the reader-facing product. The JSON ledger alone cannot count as progress. |
| Governance proliferation | PASS. One ledger replaces scattered coverage/readback notes. No runtime, database, model-call harness, authorization ladder, or new mission is added. |
| Local optimization | PASS. Diagnosis coverage freezes before editing; Part, cumulative, and global regressions are mandatory after repairs. |
| Genericity | PASS. The tool parses ordinary LaTeX structure and contains no industry-DSGE topics, source names, or section-specific rules. M16 is only the forward test. |
| Semantic-evidence quality | PASS AFTER REPAIR. The initial validator checked presence but not content and therefore accepted templated M15 rows. The revised narrow veto rejects the observed title-substitution patterns, missing anti-local rationales, and excessive exact duplication without claiming to score prose quality. |

The amended plan closes the identified enforceable gaps, including the
boilerplate-evidence failure discovered during the M16 forward test. It cannot mechanically solve
the irreducibly human part of readability; it closes that gap by preventing
author-run evidence from being mislabeled as independent or PI acceptance.
