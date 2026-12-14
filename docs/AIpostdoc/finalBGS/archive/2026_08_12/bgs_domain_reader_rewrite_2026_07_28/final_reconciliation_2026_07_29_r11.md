# Final Reconciliation: Gaps 2--10 Repair r11

Date: 2026-07-29

Status: `author_audit_complete_independent_reader_pending`

## Bound Artifact

| Item | Final value |
| --- | --- |
| TeX | `bgs_domain_reader_rewrite.tex` |
| TeX SHA-256 | `670d870d2a3718bf0aa64bafa8e54cdf5f4b402321130d76cf67ed591fde61ef` |
| Canonical PDF | `../bgs_domain_reader_rewrite.pdf` |
| PDF SHA-256 | `79ffc6f4f486de12e47e65fee4dc9d8dc62b1f45e832511db9ee48c0ec6c8375` |
| Clean build directory | `/tmp/bgs_gaps_2_10_final_build_r11` |
| Build command | `latexmk -g -pdf -interaction=nonstopmode -halt-on-error -outdir=/tmp/bgs_gaps_2_10_final_build_r11 bgs_domain_reader_rewrite_2026_07_28/bgs_domain_reader_rewrite.tex` |
| Physical pages | 415 |
| Extracted PDF words (Python whitespace count) / bytes / lines | 173,180 / 1,348,298 / 19,539 |
| TeX lines / shell words | 15,160 / 103,352 |
| Source labels / compiled labels | 270 unique / 871 unique |
| Source equation-begin environments / labeled source equations | 288 / 240 |
| Figures / tabular environments / bibliography entries | 27 / 36 / 14 |

The frozen baseline remains in
`bgs_domain_reader_rewrite_baseline_2026_07_28/` and is not overwritten.  Its
TeX hash is `c944fb9608ac6a7d7667701da1e091381ecb8e742df0691b01dfb6029b24ca31`
and its PDF hash is
`c1b914cc972547332e77cb55de5be83e08992a4109321b2380fa9bc03786de2b`.

## Repair Disposition

| Area | Final disposition |
| --- | --- |
| G2 uneven derivations | Repaired in the body for wage setting, QL preprocessing, filtering, SW/GK/BGS choice blocks, C.1--C.96, post-C.96 closure, and parameter/likelihood transformations. Source-compressed Kimball mapping remains explicitly labelled rather than invented. |
| G3 late premises and duplicate verdicts | All reader-needed premises are in Parts V--VI and Chapter 19. Part VI contains the sole rendered scientific landing. Part VII is explicitly technical implementation, numerical, figure/table, and provenance support and states that it introduces no new conclusion. Duplicate late verdict blocks remain source-side under `\iffalse` and are reconciled in `suppressed_block_content_audit_2026_07_29.md`. |
| G4 error-summary completeness | Chapter 19 is organized as prose sections/subsections/subsubsections and includes the wage/C.68, observation/annualization, QL, transformations, synthetic validation, Appendix J/K/L, C.52--C.85 receiver, current/superseded-surface, and post-C.96 issues with routes to detail. |
| G5 equation exposition | Mechanism-bearing equations are introduced from a concrete question, staged through notation and algebra, interpreted in economic units, checked by limits or examples where applicable, and connected to the next question. The r11 source includes the wage limiting cases, generic QL dimensions, and the numerical rank-revealing example. |
| G6 notation | Main conventions distinguish installed/effective capital, levels/logs/absolute quantities, holder classes, return concepts, actual/notional rates, liquidity objects, parameter coordinates, and likelihood/prior/posterior objects. Local source translations return to report notation. |
| G7 typography and routes | Clean r11 build has no fatal error, duplicate label, undefined final reference/citation, or overfull-box diagnostic. Figure paths resolve 27/27 from the actual build root; 16 underfull-box warnings remain in dense rows. |
| G8 rendered pages | All 415 physical pages were rendered exactly once in 70 ordered segments of at most six pages, then sampled at the introduction, derivation transitions, QL/BGS route, evidence, verdict, supplement, and reference close. Pixel diagnostics: 0 blank, 0 margin-contact, 0 tiny-mark pages. |
| G9 domain language | Reader-facing Parts I--VI use economics, finance, statistics, and actual software vocabulary. Internal verdict duplicates are not rendered. Residual historical language is confined to technical/provenance support and is explained locally. |
| G10 limitations | Limitations state the positive result, tempting stronger inference, missing condition/evidence, mistaken inference prevented, and evidence that would change the classification. The r11 wording retains the scientific boundary while using direct evidence language in the post-verdict technical support. |

## Narrative And Content Preservation

The running QE holder-swap example, three-sign puzzle, laboratory-bench
callback, installed-capital clock, lower-bound floor/contact intuition, worked
arithmetic, limiting cases, source-derived equations, pydsge/Dynare software
explanations, figures, tables, numerical premises, and falsifiers remain in the
active reader route. The 37-page reduction relative to the 452-page diagnosis
is not a shortening target: duplicate executive/verdict wrappers are suppressed
only after their unique propositions were mapped to active Chapters 17--19 and
technical destinations. The protected baseline and suppression audit preserve
the source-side material.

## Rendered Reader Path

The page render was produced by
`/home/chakwong/python/MathDevMCP/skills/repair-scholarly-readability/scripts/render_review_pages.sh`.
The final pages were inspected in order with the preceding reader state carried
between segments. Representative checks covered:

- pages 1--6: introduction, QE puzzle, target reader, and contents;
- pages 97--102: SW wage block and the repaired limiting-case transition;
- pages 157--162: BGS candidate mechanism and three-sign interpretation;
- pages 265--270: scientific cross-checks and evidence distinctions;
- pages 283--288: Chapter 19 and the single Part VI landing;
- pages 409--414: notation guide, ambiguity map, equation map, and bibliography.

The final page is sparse but contains the bibliography; it is not blank or
accidentally truncated. The r11 render was produced in 70 six-page segments,
with 415 JPEG pages, zero blank pages, zero margin contacts, and zero tiny-mark
pages.

## Remaining Boundaries

- Mathematical truth of every displayed equation has not been independently rederived; source conflicts and source-compressed boundaries are labelled where they remain.
- Exact full-BGS uniqueness, posterior convergence, exact official-mask OBC effect sizes, and same-object Appendix I--L replication remain unsupported at the stated targets.
- Author-side continuous reading and fresh-Codex review cannot substitute for an unaided chemist/physicist reader.

Strongest final status:

```text
whole_document_candidate_pending_human_reader_verdict
independent_reader_pending
```
