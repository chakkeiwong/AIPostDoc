# Deletion And Suppression Audit

Date: 2026-07-29

Status: `author-side comparison complete; human reader decision pending`

## Scope And Baseline

This audit answers a narrow question: which material from the frozen baseline
stopped appearing in the rendered report, and is each removal justified for a
long, reader-facing forensic reconstruction?

The comparison is between:

| Object | Frozen baseline | Current final |
| --- | --- | --- |
| TeX | `bgs_domain_reader_rewrite_baseline_2026_07_28/tex_inputs/bgs_domain_reader_rewrite.tex` | `bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex` |
| TeX SHA-256 | `c944fb9608ac6a7d7667701da1e091381ecb8e742df0691b01dfb6029b24ca31` | `670d870d2a3718bf0aa64bafa8e54cdf5f4b402321130d76cf67ed591fde61ef` |
| PDF | `bgs_domain_reader_rewrite_baseline_2026_07_28/bgs_domain_reader_rewrite_baseline.pdf` | `bgs_domain_reader_rewrite.pdf` |
| PDF SHA-256 | `c1b914cc972547332e77cb55de5be83e08992a4109321b2380fa9bc03786de2b` | `79ffc6f4f486de12e47e65fee4dc9d8dc62b1f45e832511db9ee48c0ec6c8375` |
| Physical pages | 452 | 415 |
| Extracted whitespace tokens | 188,191 | 172,912 |
| TeX lines | 14,850 | 15,160 |

The source diff contains approximately 882 inserted lines and 572 removed
lines. The net source is longer, even though the final PDF is 37 pages
shorter. This is a replacement-and-recomposition, not a mass source deletion.

## Preservation Checks

These checks do not prove readability or mathematical truth. They do establish
that the usual catastrophic-collapse signatures were not found.

| Protected class | Finding |
| --- | --- |
| Baseline compiled labels | All 815 baseline label names occur in the final auxiliary file. |
| Labeled equations | All baseline labeled equations remain; the final adds 56 labeled explanatory equations. |
| Labeled figures | All 20 baseline figure labels remain. |
| Figure inclusions | 27 in the baseline and 27 in the final. |
| Bibliography keys | The 14-key set is unchanged. |
| Tabular environments | 36 in the active baseline and 36 in the active final source. |
| Core scientific chain | Safe return, constrained bank capacity, portfolio substitution, investment, installed capital, marginal cost, inflation, consumption, and lower-bound path logic remain in the active route. |
| BGS ambiguity branches | C.59, C.62, C.75, C.77, C.79, C.81/C.96, post-C.96 closure, and the active-liquidity branches remain. |
| Numerical evidence | Cross-software likelihood comparisons, synthetic-data repairs, posterior-ridge evidence, author-output replay, official-mask lower-bound failures, and Appendix I--L candidate reconstructions remain in the active source. |

The important qualification is that label preservation is not prose
preservation. A repeated paragraph can disappear without losing a label, and a
unique explanatory paragraph can disappear without changing any equation count.
The suppression review below therefore checks the actual text and not only
structural counts.

## What Stopped Rendering

### Duplicate introductory routes

| Baseline material | Current disposition | Judgment |
| --- | --- | --- |
| `A Panel Reader's Route Into Quantitative Easing` and its sections, source lines 96--372 | Remains in the final source under `\iffalse`, as it did in the baseline. The rendered Introduction and `Building the Conceptual Model` carry the same reader job. | Reasonable. This is not a new PDF deletion in the rewrite; it is source-side archival retention. Rendering both would create two openings. |
| `A Reader's Invitation`, `The journey in six questions`, and `A four-line notation compass`, source lines 1175--1300 | Remains source-side under `\iffalse`. Its purpose is supplied by the rendered Introduction, Part I, and the final notation guide. | Reasonable as duplicate orientation. The four distinctions must remain available; the final notation guide does retain them. |
| `Preface` and the old `How To Use The Detailed Report` wrapper, source lines 1301--1396 | The useful reading-route explanation is recomposed in the rendered Introduction, Part I guide, Part VI landing, and supplement preface. | Reasonable if the reader-facing report has one introduction and one route. Not reasonable to call the old prose “deleted science”; it was orientation and workflow prose. |

### Source-notation and guide wrappers

The baseline rendered several wrapper headings that announced a second division
of material:

- `Part II in the Original Source Notation`;
- `Detailed Derivation Division: Building the Economic Mechanism`;
- `Guide to Part II: From Bank Net Worth to the Cost Channel`;
- `Part III in the Original Solution Notation`;
- `Detailed Derivation Division: Solving the Lower Bound Before Using It`;
- `Guide to Part III: A Regime Is a Path, Not a Label`;
- `Detailed Computational Division: From Equations to Computational Evidence`;
- `Guide to Part V: Make Each Check Answer Its Own Question`.

The final renames or combines these as `Source-led continuation`, `From Bank
Net Worth to the Cost Channel`, `A Regime Is a Path, Not a Label`, and the
technical supplement headings. The underlying source-led derivations remain.
The final also adds local explanations before those derivations instead of
presenting them as a second book.

Judgment: reasonable. This is a heading and route recomposition, not deletion
of the GK, SW, OccBin, efficient-OBC, or computational material. It is aligned
with the teaching contract's requirement to teach the full argument once rather
than create an easy route followed by a separate technical dump.

### Replaced derivations

Several apparent deletion hunks are actually replacements in which the final
contains more mathematical material than the baseline:

| Baseline location | Final replacement | Judgment |
| --- | --- | --- |
| SW household budget, capital law, and compressed FOCs around baseline lines 4468--4520 | Complete household Lagrangian, consumption/labor/bond/capital/utilization FOCs, the two-date investment derivative, and an interpretation of each multiplier. | Reasonable and beneficial. The old signs were not merely compressed; some were inconsistent with the intended budget. |
| SW wage block around baseline lines 5754--5891 | Labor-packer demand, reset-wage objective, reset FOC, indexation, elasticity, recursion, and the C.57/C.68 sign bridge. | Reasonable and required by the stated readability standard. |
| Efficient-OBC/Q L material around baseline lines 7027--7174 | Matrix dimensions, a New Keynesian row map, a singular two-equation example, orthogonal transformation, and the rank-preserving interpretation. | Reasonable and an expansion. |
| Part V filtering and observation material | Prediction moments, measurement prediction, innovation, Kalman update, vector likelihood, annualization, GDP scaling, bounded transforms, prior Jacobian, derived parameters, and covariance transformation. | Reasonable and required. These are reader prerequisites, not optional software decoration. |
| BGS receiving-block material in `chapter_7_reader_route.tex` | Choice-to-level-to-linear-receiver derivations for C.1--C.96, including bank constraints, liquidity units, policy/actual rates, clearing, shock units, and post-C.96 closure. | Reasonable and a substantive expansion. |
| `errors_and_gaps_reader_chapter.tex` | Additional prose sections for C.57/C.68 wage ownership, observations, transformations, and receiver ownership. | Reasonable and directly addresses the gap list. |

These replacements explain why source line count and equation-label count rise
despite the shorter PDF.

### Language and governance cleanup

The final removes or translates reader-facing process language, including
ordinary uses of `gate`, `ledger`, `status`, `certificate`, `receiving rows`,
`paper-closed reading standard`, and similar workflow terms. Examples include
the changes from “five bureaucratic gates” to “five scientific questions” and
from “one ledger” to “one scientific object.”

Judgment: reasonable and required by the domain-language policy. The report is
about economics, finance, statistics, mathematics, and software where software
is actually under discussion. Internal orchestration vocabulary should not be
the metaphorical language of the argument. This cleanup must not remove real
financial uses of words such as “claim,” “ledger,” or “authorization”; the audit
found no scientific equation or result removed for that reason.

## Large Suppressed Blocks

The following blocks were rendered in the baseline but are source-side only in
the final. The line ranges refer to the current final source, which includes the
same material shifted by later insertions.

| Suppressed block | Approximate baseline PDF location | What it contains | Judgment |
| --- | ---: | --- | --- |
| `Earlier Technical Summary Of The Same Evidence` and its `Executive Summary`, six-statement table, nonclaims, and reading guide, current lines 9353--9507 | 336--338 | Executive orientation, claim-level distinctions, and a route through the report. No unique displayed equations or figures. | Reasonable to suppress from the main route. The final Introduction, Parts V--VI, and Chapter 19 provide the same reader-facing distinctions in causal order. |
| `Replication And Non-Replication Verdict`, current lines 10851--10893 | About 359 | Ten-item split verdict: author-output replay, restricted bridge, OBC boundary, active liquidity, full model, Dynare regeneration, posterior limits, and no paper-error accusation. | Reasonable as a duplicate verdict. Each item is stated in the active numerical chapters and Part VI. |
| `The Restricted Active-Lambda Model And What A Full BGS Model Still Needs`, current lines 10894--11573 | About 360--369 | A long older gap/status account, including predecessor-surface chronology and synthetic-validation history. | Mostly reasonable to suppress from the main route, but not all of its numerical chronology is visibly repeated. The final keeps the current evidence and stronger conclusions, not every obsolete D-number step. |
| `Implication For The Current Verdict`, current lines 12685--12744 | About 391 | Repeated positive/negative published-object summary and “partial replay, not full replication” conclusion. | Reasonable duplicate suppression. The current published-object chapter and Part VI carry the same classification. |
| `Why This Final Chapter Is Needed` and the old consolidated chapter opening, current lines 12753--13013 | About 394 onward | Framing for the cross-reference chapter, object classes, and a repeated final surface discussion. | Reasonable recomposition. The active technical cross-reference begins with the same purpose and then gives the issue-by-issue account. |
| `What The Committee Can Rely On`, current lines 13401--13505 | About 414--415 | Six evidence classes: Figures 1--5, tables/sampler, appendix triage, OBC boundary, restricted model, and final nonclaims. | Reasonable only because the same six classes are restated in the active Part V/Chapter 19 route. The evidence itself must remain; only the duplicate list should be suppressed. |
| `Final Committee-Facing Verdict`, current lines 13506--14392 | About 416--423 | A second executive verdict plus extensive Appendix I--L detail, reopening conditions, and older candidate descriptions. | The second verdict is reasonably suppressed. The unique Appendix I--L details are safe only because the final Chapter 19 contains the current D430--D444 reconstructions and figures. Older superseded values need not be retained in the main report, but they remain provenance rather than proof. |
| `Provenance Of The Scientific Interpretation`, current lines 14394--14841 | About 424--432 | D379--D446 chronology, old evidence-state transitions, seven conclusions, a clean gap list, and D446 closure language. | **Not automatically safe.** This is not merely a duplicate title. It contains unique historical diagnostics and reopening logic, including values and identifiers not found elsewhere in the rendered final. Suppression is reasonable only if this chronology is explicitly optional external provenance. It is not reasonable to describe the final PDF as a complete technical record while leaving this material only inside `\iffalse`. |

## Unique Material Not Found In The Final PDF

The source-side suppression audit found no missing baseline labels, equations,
figures, or citations. It did find older, source-history-only details whose
exact strings do not occur outside the hidden blocks. Examples include:

- D193, D206, D227, D228, D231, D232, and D254 references in the older
  synthetic-validation chronology;
- D351, D353, D377, D392, D413, D414, D430--D434, D436--D441, D443, and D444
  references in the old Appendix I--L chronology;
- older Appendix J endpoint diagnostics such as the 40.99 and 49.90 log-unit
  gains, the 0.421 residual improvement, and the 67.92/78.29 curvature values;
- the older Appendix I 24.92 and 11.21 log-unit profile updates;
- the exact historical wording of the D379--D381, D445, and D446 interpretation
  changes.

These values are not necessarily needed for the main scientific conclusion.
Several are superseded by later measurements or are implementation-history
coordinates. Nevertheless, they are unique evidence-history content, not
duplicates in the strict textual sense. A reader cannot inspect them in the
current PDF.

## Overall Judgment

The rewrite did not suffer a catastrophic scientific-content collapse. The
active report is still a 415-page derivation monograph, its source is longer,
all baseline compiled labels survive, and the main equations, figures,
branches, numerical objects, and teaching examples remain or are expanded.

The page reduction is largely explained by:

1. one introduction rather than multiple introductions;
2. one scientific landing in Part VI rather than repeated verdicts;
3. recomposed source-led headings;
4. removal of internal governance/workflow language from reader-facing prose;
5. suppression of older chronological summaries after their current scientific
   conclusions were integrated into the active route.

The deletion is therefore **reasonable for the duplicate orientation, duplicate
verdict, obsolete wrapper, and governance-language classes**.

The deletion is **not fully justified for the provenance class without an
additional disposition**. The current report should choose one of these two
honest positions:

- treat D379--D446 as optional research provenance and provide a clearly named,
  accessible sidecar/archive reference; or
- restore a compact compiled “Evidence History” appendix containing the unique
  numerical diagnostics and the source-to-conclusion chronology that a reader
  may need to audit the final classifications.

Until that choice is made, the strongest accurate description is:

```text
main reader-facing scientific route preserved and expanded;
duplicate summaries and verdict wrappers suppressed;
some unique provenance diagnostics remain source-side only;
independent human reader acceptance pending.
```

This audit does not authorize restoring every old summary. Restoration should be
targeted to unique scientific diagnostics that are still used by a conclusion,
not to process language or historical repetition.
