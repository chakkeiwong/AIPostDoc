# Ben Zeev--Pappa Anticipated-Defense-Spending Materials

Date captured: 2026-07-17

Status: `FINAL_IDENTITY_VERIFIED_SUBMITTED_MANUSCRIPT_TECHNICALLY_READ_NO_CODE_NO_EXECUTION`

## Source And Version Contract

The final article is Nadav Ben Zeev and Evi Pappa, "Chronicle of a War
Foretold: The Macroeconomic Effects of Anticipated Defence Spending Shocks,"
*The Economic Journal* 127(603), 1568--1597, 2017, DOI
`10.1111/ecoj.12349`. Crossref controls the final title, authors, journal,
volume, issue, pages, online date, and print date.

The tractable technical source is a 49-page University of Barcelona repository
PDF. Its wrapper associates it with the final article, but the PDF explicitly
says "submitted version," is dated July 8, 2014, and the repository labels it a
preprint/version submitted for review. Technical equations, empirical numbers,
robustness checks, model details, and internal inconsistencies are attributed to
this submitted manuscript. Exact equivalence to the inaccessible 2017 final
text is not claimed.

## Durable Files

| File | Role | SHA-256 |
| --- | --- | --- |
| `ben_zeev_pappa_2014_submitted_manuscript.pdf` | 49-page technically read submitted manuscript | `ce67a88cfcbed6e988fcf06306595f7f32ba7ac41623fa09e15a2b1dc7c9ba44` |
| `uab_repository_record.html` | repository identity, version label, rights, and final bibliographic linkage | `822ba2d66ed8e380ce82691b55d6e8e8cebcf728a5c14c5845ff10faf7a6e4b2` |
| `crossref_final_doi_record.json` | exact final DOI and bibliographic metadata | `7d32cb9a4555e586354365113c4a675ecc9a607f21aaed8972cef676519a8952` |
| `github_exact_title_repository_search.json` | zero-result public exact-title repository query | `08c082fdf7ca87ba911a2aabb0f0cf2d3e482a6feeaac9713e4578c20b2600b2` |

The searchable extract is
`04_text_extracts/ben_zeev_pappa_2014_submitted_manuscript_layout.txt`, SHA-256
`c7bbfd3aa63495e4764e7b82eade493eadb3cda9629b53b1aac099d623937623`.
As with several older PDFs in this corpus, the Unix `file` utility underreports
pages; `pdfinfo`, rendering, and full text extraction recover all 49 pages.

## Stable Routes

- DOI: `https://doi.org/10.1111/ecoj.12349`
- final article route recorded by Crossref:
  `https://academic.oup.com/ej/article/127/603/1568-1597/5068886`
- UAB repository: `https://ddd.uab.cat/record/203794`
- repository PDF:
  `https://ddd.uab.cat/pub/artpub/2017/203794/ecojou_a2017v127n603p1568iENG.pdf`

## Code And Data State

No code, data archive, supplement, model file, or replication package is linked
from the checked UAB record or Crossref record. An exact-title public GitHub
repository query returned zero results. This is route-specific evidence only,
not proof that no public or private implementation exists. The empirical data
are described as coming from Ramey's website; no data or code was downloaded or
executed for this unit.

## Scientific Boundary

The submitted manuscript identifies a unit-variance rotation of aggregate VAR
innovations that has zero impact on current defense spending and maximizes the
cumulative forecast-error variance of future defense spending through a chosen
horizon. This is a reproducible mathematical target on paper. It is not an
observed announcement, procurement event, industry shock, or external
instrument. Its larger defense-spending forecast-error share is partly true by
construction and cannot independently validate the fiscal-news label.

The Monte Carlo exercise supports recovery inside a favorable data-generating
process with one anticipated defense shock, one unanticipated defense shock,
and measurement errors. It does not test omitted structural predictors of
future defense spending or unknown information delays. The source model uses a
one-quarter implementation lag while the empirical objective uses a five-year
horizon. No empirical result, model, bootstrap, or Monte Carlo was reproduced.

