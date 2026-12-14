# BGS monograph recurrence execution result

## Current continuation — 2026-10-24, v114

The 632-page working draft explains source equations and local research
records for readers without project history. C.75 is identified as the
published BGS bank discount-factor approximation; C.20 is explained as the
union's labor-demand constraint. Existing display sequences, labels, citations
and decimal tokens are preserved against the committed v105 checkpoint.
The build has 825 valid internal links, 367 outlines, no LaTeX warnings or
overfull boxes and 17 underfull diagnostics. See R/revisions/
reader_references_2026_10_24/plan_and_result.md for rendered review and limits.

The user's identifier feedback temporarily superseded the Chapter 7 household
frontier. That review remains queued at physical page 159 / printed page 143,
equation 7.11 onward. Whole-book source/version/errata work, continuous reading,
independent review and human acceptance remain pending. Protected v105 and v15
files are unchanged. Next tag: v115. Historical entries below retain their
original meaning and are not the live frontier.

Current continuation: v84 (2026-10-24),607 pages, Chapter4 review/repair complete at author level. Chapter5 is next; next build tag v85. See ch4_v84_result_and_reading.md in the recurrence directory and the live execution-plan opening. Earlier dated status below is historical. Human/release acceptance remains open.

## Current continuation — v81, 2026-10-24

Latest working candidate: **v81, 605 pages**, SHA256
0f0779f68414c6e359550b298c087ed699886cb92dca68f49a173aeff606ecce.
[Chapters 2–3 result and reading](ch2_ch3_v81_result_and_reading.md) records
expanded financial-unit and inference derivations, the dated payoff comparison,
and the bank-capacity recurrence. All 38 current display environments have
individual author judgments; 23 source spans have semantic dispositions.
All old numbered equations, labels and citations survive. The Chapter 1 v78
record and earlier preservation chain retain their own version and scope.

[Current PDF](../../build_evidence/recurrence_exec_v81/bgs_release_candidate_2026_10_21.pdf).
Next: Chapter 4 source/equation review, then remaining universal review and
whole-book checks. Independent and human acceptance remain pending. Packaged
v15 is untouched. Historical records below are not fresh v81 reviews.

V43 adds shock variance, state substitution, rescaling, roots and covariance.
V44 derives growth observations and bank coefficients, works through dated QE
feedback, and supplies dimensions and centering before the ensemble update.
Seventeen v43 and18 v44 focused checks pass. All287 numbered display
environments,300 labels and citations remain. V44's23 changed/reflowed pages
and context were individually read at120dpi. The546 equal body rasters carry
earlier evidence only. See the [shock review](ch14_shocks_v42_review.md) and
[closure review](ch14_closure_v43_review.md). The latter records the next
layout-only repair and its skeptical preflight before Chapter15 continues.

Chapter 13 now restates price/quantity units, household marginal values and
bank multiplier logic before use; follows the twenty-claim transaction into
funded payoffs; shows two-period and terminal-matrix substitutions; and recalls
the scalar filter before its vector update. Eighteen existing numbered
displays and labels remain. Thirteen focused algebra/arithmetic checks pass.
V32 retains all 32 v31 display bodies. See the
[version-bound review](ch13_v30_reader_review.md). This is an actual manuscript
expansion, not evidence that the complete BGS model is correct or newly run.

The October consolidation preservation review is now reconciled to v15:
[source dispositions](v15_source_disposition_reconciliation.md). Every changed
input has a semantic disposition and checked follow-up; no known unaccounted
substantive removal remains in that comparison. This closes that preservation
step only. Equation exposition, exact-source support, remaining pacing and the
final whole-book reading remain active work.

- [Historical working PDF, v44](../../build_evidence/recurrence_exec_v44/bgs_release_candidate_2026_10_21.pdf)
- [Latest packaged PDF, v15](../../bgs_monograph_candidate_2026_10_23_v15.pdf)
- [Matching source archive](../../bgs_monograph_source_recurrence_2026_10_23_v15.tar.gz)
- [Delivery manifest](../../recurrence_manifest_2026_10_23_v15.json)
- [Refreshed execution plan](../../../../../plans/bgs_monograph_recurrence_execution_plan_2026_10_22.md)

## What changed for the reader

The manuscript restores useful recurrence at the point of need and decompresses
transitions without treating repeated explanation as waste. The QE purchase
remains a continuing example, while filtering, regime selection and inference
retain distinct numerical cases where forcing the purchase analogy would
mislead. This result concerns actual TeX/PDF changes, not plan or review files
alone.

| Chapters | Concrete teaching change |
|---|---|
| 1–13 | Preserve the expanded reset-price product rule, exponentiated productivity shock and local deviation definitions. Retrieve the familiar Euler and Phillips-curve relations when the richer SW model needs them. Reconnect the scalar duration example to vector and source-specific solutions. |
| 14 | Restore economic orientation to the habit Euler and direct-holding derivations. Add dated bond, shock-memory, unit-conversion and observation reminders beside the source equations. Keep intermediate algebra and source/code disagreements explicit. |
| 16, 18 | Revisit the 170-total/100-bank asset example and twenty-unit holder transfer. Show the next-period entrant contribution and distinguish it from the complete equilibrium response. Connect faulty terms, derived replacements and historical implementation status. |
| 19–21 | Explain curvature through a scalar Gaussian example; connect scalar filtering to the vector likelihood; retrieve the banker-survival and investment channels before the ridge illustration. Keep software agreement, posterior exploration, author-output replay and regime validation separate. |
| 24 | Show an actual equation-to-YAML-to-Dynare liquidity-process comparison and a separate observable mapping. This is a translation example, not a new model run. |
| 27–28, 30 | Identify the model, sample, path and evaluation reference used by historical results. Correct the backward reference to Chapter 22. V15 removes the contradiction that described an incorrect full-sigma reference as the generating parameter before explaining its error later. |

The last repair teaches three successive states: failed shock-name lookup with
unit fallback; correct names but `0.15 × sigma` generation evaluated against
`sigma`; then matched generating and evaluation scales. Measurement noise is
aligned separately. Matching pydsge–Dynare evaluations survives as a numerical
comparison at identical inputs. The earlier objective gaps cannot establish
recovery failure, and neither a bounded search nor a finite-sample posterior
requires its maximum to be the generating parameter. The existing numerical
results, displays and useful repeated summaries remain.

The v14-to-v15 [source diff](v14_v15_source_delta.patch) changes only
`technical_evidence_archive.tex`. Its [preservation diagnostics](v14_v15_source_delta.json)
show identical numerical-token multisets and citation/label/reference commands,
with no added or removed display bodies. That supports preservation without
certifying all mathematical claims. No model, data, estimates or historical
experiments were changed or rerun.

## Restoration decisions and scope

Repetition is retained when it retrieves a premise after a long gap, changes
representation or applies an earlier relation to a new consequence. The
manuscript does not restore the compressed original derivations, obsolete
recovery interpretations, inactive duplicate text, or adjacent copied question
lists. Nor does it remove a callback merely because its topic appeared earlier.

The passage decisions are documented in:

- [Foundation dispositions](foundations_deletion_dispositions.md), supplemented by the [75-hunk final foundation comparison](final_foundations_recurrence_regression.md).
- [Central chapter dispositions](central_deletion_dispositions.md), including source-order Chapter 14 and dated consequences in Chapters 15–18.
- [Tail dispositions](tail_deletion_dispositions.md) and [tail recurrence follow-through](final_tail_recurrence_regression.md).
- [Wrapper, opening and follow-up repairs](root_source_dispositions.md).

These are scoped semantic comparisons with named active destinations. The
[v15 reconciliation](v15_source_disposition_reconciliation.md) now binds all
24 changed October consolidation inputs and 29 identical inputs, with no
known unaccounted substantive removal in that comparison. It does not close
August-to-current preservation. Older records retain their source versions;
they are not silently relabelled as fresh v15 reviews.
[The current source-hash comparison](v7_v15_source_hash_delta.json) reports
12 changed and 41 unchanged manifest inputs, with none added or removed.
Those inputs include inherited inactive TeX and the wrapper: hash differences
locate work and do not measure active manuscript changes.

## Review evidence and its limits

The plan received a [bounded independent review](central_plan_review.md): pass
with bounded revisions. The reviewer checked the frozen comparators, active
routes and example arithmetic, while keeping full deletion and whole-book
obligations open. The subsequent [independent recurrence review](final_independent_review.md)
found a false Chapter 2 callback and a holder-swap precision issue; later
builds repaired them.

Frozen v10 received overlapping ordered review over physical pages 1–60,
55–192, 187–354 and 349–532. This was distributed model review. Parts of the
tail used continuous extracted text and selected page images rather than a
complete sequence of rendered pages, so it cannot establish a full rendered
whole-book read. Successor evidence is separately bound:

| Evidence | Actual coverage and current relevance |
|---|---|
| [Root regression](root_final_changed_page_regression.md) | v11 physical 25–43, carried to successors only where the stated equality checks support it. |
| [Foundation regression](foundations_final_changed_page_regression.md) | 91 v13 physical pages in named windows. It verifies local repairs, not all foundation or book pages. |
| [Central regression](central_final_changed_page_regression.md) | v13 physical 229–247 and 316–324. The orphaned policy-transition page was subsequently repaired and rendered in v14; notation overload and sparse pages remain noted. |
| [Tail regression](tail_final_changed_page_regression.md) | Named v13 windows including the final Chapter 30/reference-guide transition. Its backward-reference finding was then repaired and inspected in v14. |
| [Chapter 18–19 regression](chapters_18_19_v14_rendered_review.md) | v14 physical 325–351; unchanged full text and raster in v15. Sparse chapter endings remain. |
| [v14 changed-page review](v14_changed_page_review.md) | 40 individual 120-dpi pages, including every one of the 32 changed/reflowed pages plus context. It found the historical-reference contradiction and triggered v15. |
| [v15 changed-page review](v15_changed_page_review.md) | 29 individual 120-dpi pages: physical 13–15, 439–444 and 451–470. These include all 23 changed/reflowed pages and show the repaired historical account. |

[v13-to-v14 exact comparisons](v13_v14_exact_carry.json) find 499 identical
body rasters in the recorded crop, of which 239 also have identical full text
and full raster. [v14-to-v15 comparisons](v14_v15_exact_carry.json) find all
508 mapped carries identical in both full text and full raster at 72 dpi.
No unexpected body-raster differences remain. Equality carries earlier
evidence within its original scope; it does not constitute fresh reading,
independent review or human acceptance.

## Four separate findings

| Aspect | Established in this revision | Still unresolved |
|---|---|---|
| Reader comprehension | Named gaps now have local prerequisites, examples, intermediate algebra and clearer historical references in the manuscript. Changed pages were inspected. | Fresh whole-book reading, human comprehension and pleasure; dense numerical history, repeated schematic openings and sparse endings. |
| Mathematical integrity | Original reported corrections remain. The latest repair preserves displays and numbers and removes an invalid recovery interpretation. | Universal equation exposition/source audit, independent checking of every derivation, and validation of the complete corrected BGS model. |
| Source and historical fidelity | D139A translation and local evidence identities were checked; historical values are not promoted to runs of corrected equations. | Every source mapping and required technical reading of successors, versions and possible errata. Metadata searches cannot close those obligations. |
| Typography and reproducibility | V15 and a clean archive rebuild agree on all 531 page texts, 72-dpi full-page rasters, navigation and 58 compiled project inputs. Zero overfull boxes and LaTeX warnings; 16 underfull boxes. | Equality and compilation cannot establish correctness or a coherent monograph. |

## Frozen delivery and reproducibility

The locally delivered v15 PDF has 531 pages and SHA256
`429c9fd09e83639dad51c05df90cd80304c1c369cf1463ab4511eb2e868a889f`.
The matching archive has SHA256
`1cee2a467ab69f14d5c97d16e2b4beb8cc4357107a1c8aa43ea5cb9df3db38e0`.
The frozen [build manifest](../../build_evidence/recurrence_exec_v15/manifest.json)
records unchanged source during the build. All current source-manifest inputs
also match the freeze at delivery.

The [clean verification](../../build_evidence/recurrence_exec_v15_package_verification/verification.json)
extracted the source into a new directory and built it with TeX Live 2026.
The archive contains 73 inputs, 58 of them compiled project inputs. All compiled
input hashes match; no undeclared project dependency was used. Rebuilt PDF
bytes have their own hash, so the result is content/render/navigation
reproducibility in the recorded environment rather than a byte-identical PDF
claim. Exact commands, environment and diagnostics are in that record.

V15 is two pages longer than the 529-page v7 comparator and 23 pages shorter
than the 554-page pre-consolidation v16. These differences neither measure
restoration nor establish quality. All earlier frozen builds, named PDFs and
historical manifests remain intact. The source package reproduces the
manuscript and its figures; it does not run the economic experiments.

## Remaining release work

The latest local repair and package follow-through are complete. The release
program remains open. The refreshed plan prioritizes reconciliation of the
remaining old/new deletion dispositions, then the equation/source obligations
and remaining technical-literature checks, with manuscript repair wherever a
confirmed gap appears. Dense chronology and adjacent repeated schematic
framing need further reader-focused work without deleting unique results or
useful retrieval. A fresh complete rendered read and independent whole-book
judgment must follow the final substantive changes; human acceptance remains
a separate final decision. No publication, commit or push occurred.
