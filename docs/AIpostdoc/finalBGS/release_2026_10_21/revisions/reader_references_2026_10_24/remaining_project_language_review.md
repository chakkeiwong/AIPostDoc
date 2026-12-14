# Remaining project language in the v114 manuscript

Date: 2026-10-24. This note answers the user's follow-up while committing the
completed reference revision. It does not modify the v114 manuscript or claim
that the remaining problems are repaired.

Reviewed PDF: build_evidence/recurrence_exec_v114/bgs_release_candidate_2026_10_21.pdf.
SHA256: 8aef817cb378dc2c267d25009125a714b37521a21d69719b9cfe220fefde841e.
Locations below use printed page numbers, with physical PDF pages in brackets.

## Finding

Yes. The manuscript still contains internal workflow and review language that
an outside reader may not understand. The preceding revision substantially
improves source-equation ownership and the meaning of local record labels,
but does not finish the broader prose cleanup. The remaining problem is
especially visible in Chapters 23–30 and the technical history. Defining an
internal phrase can make it decipherable without making it a good choice for
a monograph.

This bounded review searched extracted text from the actual 632-page PDF,
inspected surrounding passages, and reopened rendered pages 567, 572 and 573.
It is not a fresh continuous whole-book review. No research calculations,
model files or manuscript equations were changed.

## Concrete remaining repairs

| Printed page [PDF page] | Current wording | Reader-facing remedy |
| --- | --- | --- |
| 463–465 [479–481] | “candidate surface” | Use “specified model, observation equations and prior distribution”. It is already explained locally, but the historical label need not lead the argument. |
| 478 [494] | “matched raw-mode surface” | Say that both programs evaluate the same model at the recorded parameter vector, in the original parameter coordinates. Preserve the qualification that a filename saying “mode” does not establish a maximum. |
| 485 [501] | “limited-B16 substrate” | Use “early restricted implementation”, with B16 retained only as its explained historical name. |
| 502–503 [518–519] | “Published-Object Dossier” / “The Dossier In One View” | Name the subject: “Reproducing the Published Tables and Figures” and “Comparison of the Published Results”. |
| 551–552 [567–568] | “mode-readiness ladder”, “posterior frontier” | Describe the actual sequence of probability evaluations and parameter searches, and what numerical calculation can be attempted next. Keep the reported finite-probe counts and unresolved stationarity findings. |
| 555 [571] | “predeclared promotion threshold” | State the historical decision rule directly: a new parameter vector had to increase the log posterior kernel by at least 0.5 before further sampling was attempted. Do not turn that local rule into a theorem or universal threshold. |
| 556 [572] | “source-contract follow-up”, “contracts underclosed” | Say which assumptions or equations remain unspecified: the private-loan scale, aggregation of observables, debt stabilization and the private-loan measurement relation. |
| 556 [572] | “same-object replication is not established pending I–L variant artifacts” | State that the matching model specifications, samples, posterior draws and plotting inputs for Appendices I–L are still missing. The adjacent explanation already helps, but the displayed administrative sentence should itself be rewritten. It contains prose, not a mathematical relation. |
| 557 [573] | “borrower-household and private-loan contract closure” | Name the borrower budget, loan scale and measurement assumptions that must be specified before estimation; retain the actual uncertainty about those choices. |
| 580 [596] | “Published Objects Without Same-Object Evidence”, “author-style sampler artifacts” | Name the tables and figures whose matching inputs are unavailable; describe reconstructed figures using the authors' sampling and plotting procedure. |

“Same-object” recurs elsewhere. It should normally be expanded into the
specific requirement in that passage: the same model equations, parameter
values, data sample, policy experiment, or posterior draws. These requirements
are not interchangeable, so a global replacement would be misleading.
“Dossier”, “frontier” and “promotion” should likewise be replaced according
to the calculation or conclusion at issue.

## What should remain

Do not delete legitimate domain language merely because it matches a search:
financial contracts, wage contracts, a likelihood surface, MCMC acceptance
rates, and a numerical artifact caused by an incorrectly specified generating
vector all have ordinary technical meanings. A software filename or local
record identifier may remain where it supports reproducibility, provided the
calculation is explained independently of that identifier.

The scan found no matches in the body for the explicit terms “governance”,
“mission control”, “Codex”, “Claude”, or “Tier A/B/C”. That is a limited lexical
observation, not evidence that all AI-governance habits have disappeared.
Administrative phrases such as “promotion threshold” and “contract closure”
still make parts of the book sound like an internal review log.

## Consequence for acceptance

The broader outside-reader language requirement remains unfinished. A further
contextual prose pass should repair the confirmed passages, including
prose-only displays, followed by preservation checks and rendered-page
inspection. Preserve the equations, numerical findings, source distinctions,
useful recurrence and scientific limitations. No new model execution is
needed for these editorial repairs. The queued Chapter 7 mathematical review
is a separate outstanding task; this note does not certify either task.
