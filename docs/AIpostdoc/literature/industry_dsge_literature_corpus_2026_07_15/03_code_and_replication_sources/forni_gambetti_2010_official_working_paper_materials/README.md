# Forni--Gambetti Fiscal-Foresight Materials

Date captured: 2026-07-17

Status: `2010_WORKING_PAPER_TECHNICALLY_READ_LATER_LISTING_MISBOUND_NO_CODE_NO_EXECUTION`

## Source And Version Contract

The technically read source is Mario Forni and Luca Gambetti, "Fiscal
Foresight and the Effects of Government Spending," UFAE and IAE Working Paper
851.10, dated May 6, 2010. The same work is registered as CEPR Discussion Paper
7840 and RECent Working Paper 049. The checked PDF is 34 pages and has SHA-256
`0cdaba9f8ae75902699836af1495c39c304ddda755d6395e76d06230f8f2042d`.

RePEc also links a 2015 Barcelona School of Economics Working Paper 460 record
with the same authors, title, and abstract. Its current public file URL is
misbound: on 2026-07-17 it returned Enriqueta Aragones, "Gender Choice at
Work," BSE Working Paper 1460, September 2024. That PDF is retained only as
evidence of the access defect. It is not a Forni--Gambetti source and was not
used for technical claims.

No verified journal successor was found. The registered RePEc author records
list the 2010/2015 working-paper family without a `published as` relation.
Crossref exact-title/author search returned no Forni--Gambetti journal article.
DOI `10.1111/obes.12036`, which has the near title "Fiscal Foresight, Limited
Information and the Effects of Government Spending Shocks," belongs to Matteo
Fragetta and Emanuel Gasteiger. That DOI is a different paper and must not be
merged with this source.

## Durable Files

| File | Role | SHA-256 |
| --- | --- | --- |
| `forni_gambetti_2010_uab_working_paper.pdf` | 34-page technically read May 2010 working paper | `0cdaba9f8ae75902699836af1495c39c304ddda755d6395e76d06230f8f2042d` |
| `uab_repec_record.html` | UAB Working Paper 851.10 identity and date | `46b3332c1c4bd2b1ca2bfdbc4d8640364d7f72fe2336ee7008b4aad5dbc2b74b` |
| `cepr_repec_record.html` | CEPR DP 7840 identity and linked versions | `b6dfe93750749e023a201cf57a0c9b8a08d12e7d9992d28a6c5f6bea1777a08e` |
| `recent_repec_record.html` | RECent WP 049 identity and 34-page status | `580275df4a1068f766a67a437104a65e39f848e867fc811de5983f65856c1547` |
| `bse_2015_repec_record.html` | 2015 BSE WP 460 listing and current file route | `08877684e187b312d0f4b2f2dca592388155b61f86680235617505b1e41435cd` |
| `bse_current_misbound_download.pdf` | unrelated 2024 paper returned by the BSE route; access-defect evidence only | `2422dfd324b53f691fa5d3ed6cba6dba13054aa7589d9c24a1889595cf8deffc` |
| `crossref_precise_title_search.json` | exact bibliographic search; no verified Forni--Gambetti journal successor | `ef0269f5ee6f915ecbc88cf679fe1fe8127c9b7f1d39fc3764f81683197e5d4f` |
| `false_near_title_doi_record.json` | proof that DOI `10.1111/obes.12036` belongs to Fragetta--Gasteiger | `90a48e16744704703e6f9a95544c387c7b8d25f7555f171bc227e3406f01e56e` |
| `github_exact_title_repository_search.json` | zero-result exact-title public repository query | `08c082fdf7ca87ba911a2aabb0f0cf2d3e482a6feeaac9713e4578c20b2600b2` |
| `mario_forni_repec_author_record.html` | registered-author output record | `bb6cf765a37dba9c3d59fa32b5f447cdf6df60393c0181ea53650c9e1cb8bbc0` |
| `luca_gambetti_repec_author_record.html` | registered-author output record | `bbc5691e08fcef2a309b04ed49b49bce20daed92d048a1d34e4faed1dfae3484` |

The searchable extract is
`04_text_extracts/forni_gambetti_2010_uab_working_paper_layout.txt`, SHA-256
`a8d83fbc01a65c2938f84454d89c33fdfc30fc302d8af2a6ad0d57d880372071`.

## Stable Routes

- CEPR/RePEc: `https://ideas.repec.org/p/cpr/ceprdp/7840.html`
- RECent/RePEc: `https://ideas.repec.org/p/mod/recent/049.html`
- UAB/RePEc: `https://ideas.repec.org/p/aub/autbar/851.10.html`
- later BSE listing: `https://ideas.repec.org/p/bge/wpaper/460.html`

## Code And Data State

The checked paper/version records and registered-author records expose no code,
data archive, replication package, or software link for this work. Exact-title
public GitHub repository searches returned zero results. A broader author/topic
search returned generic dynamic-factor and unrelated replication repositories,
not a matching official package. This is route-specific evidence, not proof
that no public or private implementation exists. Nothing was executed.

The paper says its 106 quarterly series come from FRED and span 1959Q1--2007Q4,
but it does not supply a vintage date, machine-readable dataset, or complete
mnemonics for series 102--106. Its transformation legend assigns code 5 to both
first and second log differences. Exact reconstruction is therefore blocked by
source reporting and vintage gaps even though the named public series are in
principle recoverable.

## Scientific Boundary

The source estimates common macroeconomic components with a large dynamic
factor model and uses delayed sign restrictions to retain a set of aggregate
fiscal rotations. This changes the observable span relative to a compact VAR.
It does not add a dated policy event, observe a contract, recover the first date
at which firms learned about procurement, or prove that the chosen rotation is
an exogenous government-spending shock.

The factor argument is conditional on a zeroless tall common-component system,
pervasive loadings, and weak cross-sectional dependence of idiosyncratic terms.
Industry-specific variation is explicitly assigned in part to the idiosyncratic
component and averaged away. The method is therefore an aggregate information-
sufficiency and latent-shock comparator, not an industry-response design. No
factor, root, rotation, bootstrap, Granger test, impulse response, multiplier,
or variance decomposition was reproduced.

