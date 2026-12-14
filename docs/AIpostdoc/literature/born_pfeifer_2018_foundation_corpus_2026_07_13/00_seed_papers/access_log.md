# Seed-Source Access Log

Retrieval date: 2026-07-13 Asia/Hong_Kong

| Source ID | Stable route | Durable artifact | Access status | Role | Boundary |
| --- | --- | --- | --- | --- | --- |
| `BP-WP51` | `https://www.dynare.org/wp-repo/dynarewp051.pdf` | `born_pfeifer_2016_dynare_working_paper_51.pdf` | public, captured | full working-paper study copy | not the final published bytes |
| `BP-SUPP` | Cambridge static supplementary-material URL exposed by the article record | `born_pfeifer_2018_cambridge_supplement.pdf` | public, captured | extended derivations and welfare appendix | supplement is not the main article |
| `BP-CORR` | OpenAlex/Cambridge public corrigendum PDF route | `born_pfeifer_2025_corrigendum.pdf` | public, captured | coding correction and corrected Tables 4-6 | corrected table text is not runtime evidence |
| `BP-ARTICLE` | DOI `10.1017/S1365100518000615` | publisher HTML, OpenAlex, Crossref, RePEc records | article PDF endpoint and advertised `citation_pdf_url` both returned HTML access pages; metadata captured | published identity and author-designated repository footnote | no claim that the final main-text PDF or its equation (5.6) was directly inspected |
| `BP-SSRN` | OpenAlex/SSRN abstract `2850410` | access attempt recorded in screening/result note | HTTP 403 during bounded retrieval | alternate working-paper route | public-index OA label did not produce a durable PDF |
| `BP-CEPR` | CEPR DP11568 | RePEc record captured | CEPR direct PDF attempts returned HTTP 520/route failure | alternate working-paper route | no private or paywalled route used |

The accessible Dynare working paper removes the need to infer the main model
from an abstract. The final published article remains a distinct version whose
byte identity with the working paper is not claimed.

`born_pfeifer_2018_published_article.pdf` is retained as a failed-access witness
because its bytes are HTML. It is `access_record_only` in the corpus manifest
and cannot support an equation or technical-reading claim.
