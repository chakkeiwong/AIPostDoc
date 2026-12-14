# Fisher--Peters Stock-Return Materials

Date captured: 2026-07-17

Status: `PEER_REVIEWED_REPOSITORY_VERSION_TECHNICALLY_READ_FINAL_METADATA_CHECKED_VERSION_CONFLICT_PRESERVED_NO_CODE_NO_EXECUTION`

## Source And Version Contract

The final article is Jonas D. M. Fisher and Ryan Peters, "Using Stock
Returns to Identify Government Spending Shocks," *The Economic Journal*
120(544), 414--436, May 2010, DOI
`10.1111/j.1468-0297.2010.02355.x`. Crossref, EconPapers, and IDEAS records
agree on the final identity. The final OUP PDF route returned an HTML access
challenge rather than article bytes.

Technical reading uses the 34-page September 16, 2009 copy deposited in the
University of Pennsylvania repository. The repository explicitly labels it the
peer-reviewed version of the final article and links the final DOI. An official
Chicago Fed working-paper attachment dated August 24, 2009 is retained as a
version witness.

The two working copies contain a material multiplier conflict. Both derive a
five-year military-spending multiplier of 1.5. The August copy then reports a
total-government-spending multiplier of 0.6; the September peer-reviewed copy
changes that sentence to say the total-spending multiplier is the same, 1.5.
Final journal metadata confirms only the military-spending headline of about
1.5. The final article's total-spending multiplier is therefore `not checked`.
Neither working-copy value is silently attributed to the inaccessible final
text.

## Durable Files

| File | Role | SHA-256 |
| --- | --- | --- |
| `fisher_peters_2010_peer_reviewed_repository_version.pdf` | 34-page technically read peer-reviewed repository copy | `bab7b8a3120a05f584acccfd5a75bfe23dc630884f014f63abceea011888b4df` |
| `fisher_peters_2009_chicago_fed_wp_09_03.pdf` | 40-page official earlier working-paper attachment and version witness | `e2b1ca3c7af554acf0bdfc94667ec507f54936f8b538fbeb3646774930e17079` |
| `crossref_final_doi_record.json` | final DOI, journal, date, volume, issue, and pages | `2954915ac092e1694e4d73e5c4401b2bded6f4a23eb0911d62408e8f1b7977fc` |
| `econpapers_final_article_metadata.html` | publisher-supplied final identity and military-multiplier abstract | `ce760521301b7fc61490afeb44b77c8b40e24c91afc92e3e24861f32509c830a` |
| `ideas_final_article_metadata.html` | independent RePEc rendering of final metadata | `b123e83a3077995144a5c1c29014d2fd8b3e21aa892780233654c145acd788d1` |
| `upenn_repository_item_metadata.json` | repository identity, peer-reviewed status, DOI, and rights record | `edc512141cc3670fbdff10dfc1da25c0e2a264acdea02ce4a9f7d865db7ab783` |
| `upenn_repository_item_metadata.xml` | second local serialization of repository metadata | `4959c35e8830c794b0633e3845d45035fbc2d8aee49dc3c137718fdfdbad1c58` |
| `upenn_repository_page.html` | repository landing-page capture | `d0c8aa39c5c3216c8faf2765c5a167454a29202a6d8af8e9abfb4165bb37891d` |
| `chicago_fed_working_paper_page.html` | official working-paper route | `cfe358e50b6c2a2a6106b32cafaece916f9f38eb305a76dbad09a1abc84efab1` |
| `oup_final_article_access_challenge.html` | durable final-PDF access blocker, not article content | `828bd4e8fdb9cb38f642b5a650cb3b2b0fcc737836b23206539198f1897f20d4` |
| `github_exact_title_repository_search.json` | zero-result exact-title repository query | `08c082fdf7ca87ba911a2aabb0f0cf2d3e482a6feeaac9713e4578c20b2600b2` |
| `github_code_search_auth_blocker.json` | authenticated-code-search blocker | `b7dbd173f33b19650f61b1c528737e2037cf768d90076fdfce5d32541765e29e` |

Searchable layout extracts are stored at:

- `04_text_extracts/fisher_peters_2010_peer_reviewed_repository_layout.txt`,
  SHA-256 `47a21d66eb60238cbefdac1fe5cf6c3f02997955936ff221034c62a8c9df0cab`;
- `04_text_extracts/fisher_peters_2009_chicago_fed_wp_layout.txt`, SHA-256
  `c22010e3b649095e8b0bbc45a8fcdf623964df186f6140a28235f38e8a12dfbc`.

The Unix `file` utility misreports the repository PDF as three pages because
of its old PDF structure; `pdfinfo` and complete text extraction recover 34
pages. The reading covers those 34 pages.

## Official And Stable Routes

- DOI: `https://doi.org/10.1111/j.1468-0297.2010.02355.x`
- final article: `https://academic.oup.com/ej/article/120/544/414-436/5089580`
- University of Pennsylvania repository item:
  `https://repository.upenn.edu/handle/20.500.14332/34406`
- Chicago Fed working paper: `https://www.chicagofed.org/publications/working-papers/2009/wp-03`
- RePEc final record: `https://ideas.repec.org/a/ecj/econjl/v120y2010i544p414-436.html`

## Code And Data State

No public replication package was found on the checked final-article,
repository, Chicago Fed, exact-title GitHub repository, or unauthenticated code
routes. This is a route-specific result, not proof that no public or private
package exists. The source construction uses CRSP returns, COMPUSTAT sales,
Haver macro series, annual Department of Defense contractor reports, DD350
records, private historical listings, and manual reconstruction of missing
contractor years. No data, VAR, multiplier, or historical decomposition was
reconstructed or executed.

## Scientific Boundary

The source establishes that contractor excess returns can contain information
about expected future military spending and can be entered as the last variable
in a recursive VAR. It does not establish that the reported portfolio is
available in real time: membership uses firms that appear among the top three
contractors at any point over 1958--2007. It also does not establish that a
Cholesky innovation to accumulated excess returns is fiscal news rather than
contractor technology, markup, risk-premium, private-demand, foreign-contract,
space-program, regulatory, or political news. Predicting future spending is a
relevance result, not an exclusion result.

For Candidate 2, market returns remain a potentially useful information proxy,
not an automatically valid fiscal shock or instrument. A real-time
interpretation requires recursive or otherwise time-available portfolio
membership, a predeclared return transformation, incremental information tests,
and direct-channel diagnostics.

