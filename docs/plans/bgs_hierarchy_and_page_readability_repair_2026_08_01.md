# BGS Hierarchy And Page-Readability Repair

Date: 2026-08-01

Status: `candidate_built_human_reader_pending`

## Target

Repair the reader-facing structure of the isolated candidate
`docs/AIpostdoc/finalBGS/bgs_continuous_single_volume_repaired_2026_08_01.pdf`.
The reported defect is that many `\chapter*` bridge headings appear as
stand-alone chapters even though their following material is not visibly owned
by them. The second defect is page-level: paragraphs, headings, captions, and
equations can be stranded at page boundaries or appear without the prerequisite
that makes them intelligible.

The new candidate must be built under a new isolated namespace. The current
512-page candidate is the protected baseline and must not be overwritten.

## Reader Standard

The target reader is a technically serious chemist, physicist, or researcher
who can read equations but does not begin with DSGE vocabulary. The report must
teach a continuous chain:

```text
QE puzzle
-> economic object
-> reason the object is needed
-> staged derivation
-> interpretation and limiting case
-> source/code consequence
-> next necessary question
```

Shortness, compilation, source coverage, and a contents page are not evidence
of readability. Every formal object must be motivated before use, every
mechanism-bearing equation must be interpreted, and every limitation must say
which mistaken inference it prevents.

## Ownership Rules

Every active top-level heading must receive exactly one disposition:

1. `front_matter`: introduction or reader preface before the first Part;
2. `part_opening`: a short unnumbered introduction immediately after a Part,
   styled and labelled as a Part opening, not as a chapter;
3. `chapter_opening`: a short opening paragraph owned by the following
   numbered chapter and rendered inside that chapter's first section;
4. `numbered_chapter`: a substantive body with its own sections and a clear
   entry question;
5. `reference_layer`: lookup material after the scientific conclusion; or
6. `obsolete_duplicate`: retained in source history but excluded from the
   active reader route.

No `chapter*` heading may remain in the active route merely because it sounds
like a chapter. It must either become a Part opening, become the opening of an
owning numbered chapter, or be removed from the active route as a duplicate.
The scientific prose following it must remain in the owning body.

## Proposed Ownership Map

| Current heading | New ownership |
| --- | --- |
| `Introduction: The Purchase That Seems Too Small To Matter` | front matter, retained as the report introduction |
| `The Same Mechanism In The Source Models` | Part II/III opening paragraph before the source-led derivation chapters |
| `From Published Rows to Candidate Models` | Part IV opening paragraph before Chapter 12 |
| `The Complete Applied Derivation Before The Diagnosis` | opening section of Chapter 16, before the complete Appendix C derivation |
| `Where To Look For The Problems` | Part V opening paragraph before Chapters 19--20 |
| `The Evidence That Can Distinguish The Candidates` | Part VI opening paragraph before Chapter 21 |
| `From The Calculations Back To The QE Question` | Part VI concluding section before the committee Part |
| `How To Use The Verification Record` | opening section of the Verification Record Part |
| `How To Check The Detailed Computational Evidence` | opening section before Chapter 21, not a chapter |
| `Current Numerical Evidence: What Each Check Establishes` | section in Chapter 21 or Chapter 23, depending on its evidence body |
| `Published-Object Dossier: Exact Matches, Replays, And Reconstructions` | section in the published-object evidence chapter |
| `Make Every Computation Answer A Scientific Question` | Part VI opening paragraph |
| `Make Each Check Answer Its Own Question` | obsolete duplicate unless its prose is not present elsewhere |
| `Earlier Technical Summary Of The Same Evidence` | obsolete duplicate, retained only in source history |
| `Complete Parts II--III Source-Led Derivation Record` | reference/archive opening, not an active chapter |
| `Complete Parts V--VI Computational and Verdict Record` | reference/archive opening, not an active chapter |

The exact final owner may be revised after reading the surrounding pages. Any
revision must preserve the body text and state why the revised owner gives the
reader a clearer entry and exit question.

## Skeptical Plan Audit

Before editing, test the plan against the failure modes that caused earlier
regressions:

- Wrong baseline: bind the new source and PDF to the 512-page candidate hashes.
- Content collapse: compare displayed-equation starts, labels, citations,
  figures, extracted words, paragraph hashes, and source-body text after
  namespace normalization.
- Heading-only success: require every active Part opening and numbered chapter
  to have rendered body text before the next heading.
- Artificial shortening: no deletion based on page count, density, or word
  count; obsolete duplicates may be excluded only when the same scientific
  paragraphs remain in the active route.
- Orphan paragraphs: inspect the page before and after every heading, displayed
  equation, figure, table, and Part boundary; a paragraph may not depend on a
  later page to explain why it appears.
- Navigation regression: require the contents to show Parts, numbered chapters,
  and owned sections without unnumbered bridge chapters masquerading as peers.
- Register drift: keep economics/finance language in the reader route and
  software language only for actual software, data, or reproducibility objects.
- False acceptance: structural and page audits do not substitute for a human
  continuous read; final status remains `human_reader_pending`.

The plan passes this audit because it treats hierarchy, scientific content,
reader transitions, and rendering as separate ledgers and has explicit
stop conditions for content loss or unresolved ownership.

### Execution-stage plan review

The first candidate build exposed one plan-compliance defect rather than a
scientific-content loss.  Chapters 26--28 have substantive rendered bodies,
but an archive-only `\addcontentsline` suppression remained active in the
reader-facing route.  This made the contents jump from Chapter 25 to Chapter
29 and could reasonably make the intervening chapters look empty or detached.
The execution sequence therefore cannot close until the suppression is
conditional, the three chapters and their sections reappear in the contents,
and the rebuilt PDF is subjected to a new all-page ledger.  No prose or
mathematics may be removed to make that repair.

This review does not identify a wrong baseline, proxy acceptance criterion, or
permission mismatch.  It does identify stale archive behavior in the active
route and unresolved automated page classifications.  The revised execution
therefore remains within the original plan but treats both as completion
vetoes: restore navigation first, then replace every `requires_rendered_review`
row with a page-specific rendered disposition.

## Execution Sequence

1. Copy the protected candidate source into a new namespace and record hashes.
2. Build a source hierarchy inventory with file, line, Part, chapter, section,
   and display ownership.
3. Extract the PDF page by page and create a page ledger with page text,
   heading status, paragraph starts/ends, display boundaries, figure/table
   boundaries, and suspected orphan indicators.
4. Apply the ownership map to the active TeX route. Convert bridge headings to
   Part openings, chapter-opening sections, or explicit reference-layer text.
5. Restore any bridge prose that was previously hidden by a conditional or
   duplicate wrapper. Do not rederive or alter scientific conclusions during
   this structural pass.
6. Build the isolated candidate with `latexmk` until references stabilize.
7. Run source and PDF preservation checks. Stop if any unique scientific
   paragraph, equation label, citation, figure, or issue heading is lost.
8. Run the page ledger over all rendered pages. Classify every suspected orphan
   as `confirmed_defect`, `acceptable_page_break`, or `not_a_defect`, with a
   page-specific reason.
9. Repair confirmed page-level defects in TeX, prioritizing heading ownership,
   widow/orphan control, equation explanation, caption placement, and page
   breaks that separate a result from its qualification.
10. Rebuild and rerun the complete preservation and page audit. Inspect contact
    sheets and readable-resolution samples at every Part boundary, every
    numbered chapter opening, every bridge conversion, every equation-dense
    transition, and every confirmed repair.

## Page-Level Audit Contract

For each rendered page, record:

- page number and owning Part/chapter/section;
- first and last paragraph or display;
- whether a heading appears without its opening explanation;
- whether the final paragraph continues on the next page without a harmful
  split;
- whether a displayed equation is separated from its motivation or reading;
- whether a figure/table caption is separated from its object;
- whether a paragraph begins with a pronoun, conjunction, or numerical result
  whose antecedent is on a later page;
- whether the page introduces a symbol, acronym, or method before definition;
- whether the page has excessive blank space caused by a displaced heading;
- classification and exact repair or reason for no repair.

The ledger is evidence of inspection, not a readability score. A page with a
short paragraph is not automatically defective, and a dense page is not
automatically unreadable. The question is whether the page preserves the
reader's inference path.

## Preservation Gates

The candidate is rejected if any of these occurs:

- a scientific paragraph or displayed equation disappears without an explicit
  duplicate disposition;
- a Part or numbered chapter has no substantive body;
- a bridge heading remains a chapter-like peer without an owner;
- a derivation is moved after the issue it is needed to explain;
- a page-level repair deletes an assumption, limitation, source qualification,
  or mathematical step;
- the contents no longer gives a usable route to the mathematical and pydsge
  issue chapters;
- LaTeX reports fatal errors, undefined references, duplicate labels, clipped
  displays, or unacceptable overfull boxes; or
- the final report claims reader acceptance from the agent's own inspection.

## Final Deliverables

- a new isolated PDF and TeX namespace;
- a complete ownership map;
- a page-by-page readability/orphan ledger;
- a preservation and build comparison against the 512-page baseline;
- a rendered boundary inspection record; and
- an honest status of `candidate_built_human_reader_pending` unless the user
  supplies a genuine reader verdict.

## Execution Result

The reviewed plan was executed against a protected 512-page baseline in a new
source namespace.  The final candidate is
`docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01.pdf`, a 507-page
PDF with 207,976 extracted words.  It retains all 1,231 auxiliary labels, all
1,523 displayed-math starts, all 269 visual placements, and all 54 included
graphics found in the protected baseline.

The hierarchy repair gives every bridge heading an owner, places `The Complete
Applied Derivation Before The Diagnosis` inside Chapter 16, and restores
Chapters 26--28 and their section hierarchy to the contents.  Every numbered
chapter has rendered body text.

The complete rendered-page review classified all physical pages 1--507.  It
found and repaired 20 orphan-heading or separated-teaching-unit defects.  The
final dispositions are 20 `confirmed_defect_repaired`, 103
`acceptable_page_break`, and 384 `not_a_defect`, with zero unresolved rows.
The final repair moved Section 19.3 from the bottom of printed page 336 to
printed page 337, where its question, diagram, level payoff, sign explanation,
and source boundary now form one teaching unit.

The full deleted-line audit found only namespace substitutions, demoted
hierarchy wrappers, duplicate contents commands, route conditionals, one
premature transition replacement, and prose relocated intact into its owner.
No scientific paragraph, display, qualification, limitation, or figure was
deleted.

The final build is clean under the stated fatal-error, undefined-reference,
duplicate-label, destination-collision, and overfull-box checks.  The detailed
comparison and four-ledger verdict are recorded in
`docs/AIpostdoc/finalBGS/bgs_hierarchy_repaired_2026_08_01/final_comparison_and_audit_2026_08_01.md`.

The plan is complete at the author-repair boundary.  Human reader acceptance,
pleasure in reading, and independent mathematical revalidation remain pending;
they have not been inferred from compilation, inventories, or this agent's
rendered review.
