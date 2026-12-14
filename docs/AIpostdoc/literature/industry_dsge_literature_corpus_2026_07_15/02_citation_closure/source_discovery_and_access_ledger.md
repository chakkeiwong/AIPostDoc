# Source Discovery And Access Ledger

Date: 2026-07-15

Status: `BOUNDED_L1_DISCOVERY_RECORD_NOT_TECHNICAL_READING`

## Purpose

This ledger records how candidate sources were found, what was durably
captured, and what failed. Search results and abstracts nominate sources only;
they do not establish a paper's model, correctness, relevance, or code state.

ResearchAssistant was checked but no ResearchAssistant MCP resources or
templates were configured. Discovery therefore used references in the durable
papers, exact DOI metadata, public NBER pages, author/repository records, and a
bounded GitHub repository search.

## Search Routes

| Route | Scope | Result | Non-claim |
| --- | --- | --- | --- |
| references in FSW2008, AOT2012, CARVALHO2014 | real multisector ancestry and network debate | LONGPLOSSER1983, HORVATH1998, ATALAY2017 lineage | citation is not endorsement or technical reading |
| references in BCRM2009 and NS2010 | sectoral pricing, inputs, durability, and factor specificity | AOKI2001, HUANGLIU2004, HUANG2006, BHK2003, BGIM2009 | inclusion does not make monetary transmission the selected mission |
| references in RUBBO2023 | modern network NK ancestry and neighboring mechanisms | PSW2017, PSW2020, BF2020, BFS2021, ATALAY2017 | Rubbo is one network-NK anchor, not an oracle or benchmark choice |
| exact DOI queries to OpenAlex/Crossref | identity, authors, year, and public-access records | corrected identifiers and access states for nominal, fiscal, energy, finance, labor, trade, and empirical papers | metadata does not count as reading |
| public NBER landing pages | exact working-paper identity and PDF URL | six small working papers captured | working papers are not automatically identical to published versions |
| LSE/Birkbeck repository pages | AOKI2001 and PETRELLA2011 | records found; no tractable document links exposed | repository record is not local full text |
| GitHub repository title/author queries | eight model-bearing sources | zero matching repositories in this bounded query | zero hits do not prove that code does not exist |

## Durable Captures In This Pass

| Source | Stable source | Local PDF | SHA-256 | Access note |
| --- | --- | --- | --- | --- |
| PSW2017 | https://doi.org/10.3386/w23750 | `source_papers/pasten_schoenle_weber_2017_price_rigidity_origins_aggregate_fluctuations_nber_w23750.pdf` | `f24aaea302b8aa08119b0ec7bed9177be02368170efb9fc753314e4ce64797e0` | 64-page NBER working paper; distinct from PSW2020 |
| BF2020 | https://doi.org/10.3386/w27152 | `source_papers/baqaee_farhi_2020_supply_demand_disaggregated_keynesian_nber_w27152.pdf` | `37f7f2c10355b1a86662e4016c19a7f200eb279573769346ad3eb69de6c0188e` | 66-page NBER working paper, revised February 2021 |
| BFS2021 | https://doi.org/10.3386/w28345 | `source_papers/baqaee_farhi_sangani_2021_supply_side_effects_monetary_policy_nber_w28345.pdf` | `2d5f4d1933729a437f58b9ca5fcd4aa556ae25c6f81c8712a6e4024510e83e94` | 93-page NBER working paper, downloaded revision dated December 2025 |
| BHK2003 | https://doi.org/10.3386/w9832 | `source_papers/barsky_house_kimball_2003_durable_goods_nber_w9832.pdf` | `5a33199d41f35d0d80ab27408357641d7f54f906580eaa949dbc85aba70e883f` | 51-page 2003 precursor; not mislabeled as the 2007 AER article |
| NEKARDARAMEY2011 | https://doi.org/10.3386/w15754 | `source_papers/nekarda_ramey_2011_industry_evidence_government_spending_nber_w15754.pdf` | `00c0be7d59a35b1bb6dd54c3e6c908c6bbcc0c0da52d58404a16774d2a6388fc` | 31-page 2010 precursor; PDF parser reconstructs an xref entry but text extraction succeeds |
| NEKARDARAMEY2011 final article | https://doi.org/10.1257/mac.3.1.36 | `../../03_code_and_replication_sources/nekarda_ramey_2011_official_author_materials/govindustry_published.pdf` | `197640e674e93be30502e8ddc0ccdf94582fcf9da9234e887a4a569ec3e1c56a` | 24-page author-hosted final article; technically read |
| NEKARDARAMEY2011 author replication | author research page | `../../03_code_and_replication_sources/nekarda_ramey_2011_official_author_materials/AEJMacro-2010-0019-data.zip` | `babbb333a4873636d44830718a66a578781349e4e67e5ba1c898781c8ffae029` | seven-file submitted estimation archive; static audit only |
| NEKARDARAMEY2011 construction package | author research page | `../../03_code_and_replication_sources/nekarda_ramey_2011_official_author_materials/govindustry_data_construction.zip` | `a69edc1374b3f4617f7312ce1121c8ece31138e0d19c5641646c52a5abc1e978` | 141-entry circa-2010 source/construction archive with 2021 warning about later public-data revisions; static audit only |
| NEKARDARAMEY2011 official appendix | AEA materials record `1004` | `../../03_code_and_replication_sources/nekarda_ramey_2011_official_supplement/2010-0019_app.zip` | `ea9ca2334cf21c5475d1a98af14879f4441526b414d52411ac3748d6106c4db5` | public web appendix and IO--SIC concordances; now supplemental to the fuller author packages |
| OW2020 | https://doi.org/10.3386/w24221 | `source_papers/ottonello_winberry_2020_financial_heterogeneity_investment_channel_nber_w24221.pdf` | `ef33297a54b5f978eea46aaf54d21595adaacd3185b56995029a511750ef1ce9` | 84-page NBER working paper revised June 2020 |
| OW2020 final article | https://doi.org/10.3982/ECTA15949 | `../../03_code_and_replication_sources/ottonello_winberry_2020_official_materials/ottonello_winberry_2020_main_text.pdf` | `073c3da7f537cea90fcc8db3fa5cf8a30a8b422d36dffa74fc161f4810f36153` | 31-page author-hosted final Econometrica article; primary claim authority |
| OW2020 author full version | author research page | `../../03_code_and_replication_sources/ottonello_winberry_2020_official_materials/ottonello_winberry_2020_full.pdf` | `71a330f65d83ee1d1944d9326a2d78d6edeb553c49e4128447c0ef9d6e2863bb` | 83-page submitted version containing online appendix and supplemental materials; technically read |
| RAMEY2011 final article | https://doi.org/10.1093/qje/qjq008 | `../../03_code_and_replication_sources/ramey_2011_official_author_materials/Ramey-Identifying-QJE-published.pdf` | `ca0bc380735a9460675af8bbb5a928ab20929b411616c7dac3eb28d053573b7b` | 50-page final QJE article; corrects the stale DOI and is the primary technical source |
| RAMEY2011 working paper | https://doi.org/10.3386/w15464 | `source_papers/ramey_2011_identifying_government_spending_shocks_nber_w15464.pdf` | `d49e0dc90f67dd133e85937a00730d3896d1c9cfbbda5360580ae4352d4a45f4` | precursor used only for the explicit two-quarter-foresight simulation |
| RAMEY2011 author data/code | author research page | `../../03_code_and_replication_sources/ramey_2011_official_author_materials/` | hashes in local README | workbook, current CSV, and three Stata programs; post-publication changes recorded, static audit only |
| HLPN2023 | https://doi.org/10.3386/w25978 | `source_papers/huo_levchenko_pandalai_nayar_2023_international_comovement_nber_w25978.pdf` | `c666a12f9eaf931a148c643170e32e362d7a590083191ba5555f15a7313ecd9f` | 83-page NBER working paper revised March 2023 |
| CANTELMOMELINA2021 | https://doi.org/10.48550/arXiv.2010.14668 | `source_papers/cantelmo_melina_2021_sectoral_labor_mobility_arxiv_2010_14668.pdf` | `d4f026cd9ff403bd3d81bdff15fa28a423a938d0558f701d97f713f5461da88e` | 54-page arXiv study copy; IMF route was WAF-blocked |
| BLOOM2009 | https://doi.org/10.3386/w13385 | `source_papers/bloom_2009_impact_uncertainty_shocks_nber_w13385.pdf` | `1354a7c3357ecd3d5be55ecdf5aff99b82e6930c24e667c02871d392fc5f4191` | 63-page NBER working-paper precursor |
| BEA-IO-METHODS | official BEA methods PDF | `../03_code_and_replication_sources/bea_concepts_and_methods_us_input_output_accounts_2006.pdf` | `286177fae66d45e1f2de575631e39690409b1f76f5b23d4d753dd2522f73c5b3` | 266-page manual updated April 2009; based mainly on 1997 benchmark methods |
| BCT2023 | https://doi.org/10.3386/w31680 | `source_papers/barattieri_cacciatore_traum_2023_government_spending_production_network_nber_w31680.pdf` | `ec3c5759726906e559cc68678a20632a1533a7672ec48b99b40a06018d197082` | 48-page September 2023 NBER working paper; supplementary L4 closest-neighbor, not part of frozen L2 |
| CC2025 | https://doi.org/10.3386/w33953 | `source_papers/cacciatore_candian_2025_uncertainty_through_production_network_nber_w33953.pdf` | `e63ccc90adb5fb0926b5d41c970bc1d96014dd8f0dcd12bbc1e6266986f74e16` | 53-page June 2025 NBER working paper; supplementary L4 uncertainty closest-neighbor, not part of frozen L2 |
| AGDDGQ2026 | https://doi.org/10.53479/42526 | `source_papers/aguilar_dominguez_diaz_gallegos_quintana_2026_foreign_shocks_networked_economy_bde2607.pdf` | `03ec2e115ae6391dfeeaa1877b9113c5332030ec3f7646471c6e84f76c82151c` | 92-page February 2026 Banco de Espana working paper; supplementary L4 foreign-price/open-economy neighbor, not part of frozen L2 |
| DHYNEETAL2022 | https://doi.org/10.2139/ssrn.4216233; duplicate `4218221` | `dhyne_kikkawa_komatsu_mogstad_tintelnot_2022_foreign_demand_access_record.md` | metadata/access record only | exact-title foreign-demand production-network neighbor; SSRN Cloudflare gate and OpenAlex no-PDF state; not technically read |
| BIGG2024/2020 | final https://doi.org/10.1086/730426; replication https://doi.org/10.7910/DVN/8RCMZP; analytical https://doi.org/10.3386/w27034 | `source_papers/cox_muller_pasten_schoenle_weber_2020_big_g_nber_w27034.pdf`; `source_papers/cox_muller_pasten_schoenle_weber_2020_big_g_cleveland_wp2015_with_appendix.pdf`; selected official package files under `../../03_code_and_replication_sources/cox_muller_pasten_schoenle_weber_2024_official_materials/` | NBER `6f014f7c...b81993f`; Cleveland `92dbbde5...a80b5d`; Dataverse metadata `7157fe7a...06b39` | final main text closed; final identity/abstract, final package, and 2020 derivation sources kept as three separate evidence layers; selected files statically read and nothing executed |

Each PDF has a corresponding searchable layout extract in
`04_text_extracts/`. These extracts support navigation for later technical
reading; they do not count as reading notes.

## Access And Identity Corrections

| Candidate | What was checked | Decision |
| --- | --- | --- |
| AOKI2001 | exact DOI and LSE record `eprints.lse.ac.uk/3166` | retain as canonical blocked source; no tractable file exposed |
| PSW2020 | exact DOI and author/publisher routes | retain as blocked; the durable PSW2017 paper answers a different real-shock question |
| BCRM2014 | exact DOI metadata | retain metadata-only; do not substitute BCRM2009 |
| PETRELLA2011 | exact DOI and Birkbeck record | retain blocked; no usable file link exposed |
| ATALAY2017 | Crossref title lookup | corrected DOI to `10.1257/mac.20160353`; the earlier guessed `10.1257/mac.20150048` was wrong |
| LEENI2002 | Crossref title lookup | corrected DOI to `10.1016/S0304-3932(02)00114-9`; the earlier guessed DOI resolved to an unrelated asset-price paper |
| BHK2003 | NBER page verification | `w9832` is the 2003 precursor, not a paper numbered `w12787`; `w12787` is unrelated housing work |
| ATALAY2017 NBER guess | NBER page verification | `w18613` is unrelated mobile-scientist work and was rejected |
| OpenAlex full-text search | broad title queries | rejected as a selection surface after false-positive-heavy results |
| Semantic Scholar | bounded title/branch queries | HTTP 429; no evidence extracted |
| OpenAlex/Crossref | repeated exact queries | intermittent HTTP 429 recorded; successful exact metadata only was used |
| HLPN final identity | Crossref, OpenAlex, RePEc, and OUP routes | correct DOI is `10.1093/restud/rdae033`, online 2024 and print 2025, 92(1), 365--403; stale `rdac056` resolves to an unrelated paper and is rejected |
| HLPN final text/code | OUP final/accepted PDF, NBER, RePEc, and exact-title GitHub routes | OUP returned 403; March 2023 NBER source remains technical authority; no accessible replication package found on checked routes |
| Bloom final identity | Crossref, OpenAlex, Wiley, and LSE routes | final article verified as `Econometrica` 77(3), 623--685, DOI `10.3982/ECTA6248`; final PDF and accepted copy are closed |
| Bloom historical code | 2007 source claim, current author research page, and exact-title GitHub route | source says Stata/Matlab files existed at former Stanford URL; no matching current package exposed; route-specific blocker only |
| BEA IO official methods and data surface | official concepts page, PDF link, and input-output data page checked 2026-07-16 | exact 266-page handbook remains official; current Supply-Use, Make-Use-Import before redefinitions, and Total/Domestic Requirements tables are routed to BEA interactive data; no current table selected or downloaded |
| OW2020 supplement | OpenAlex official supplement URL, Society redirect, and Wiley route | Society endpoint stalled after redirect and Wiley returned Cloudflare 403; author full version supplies the needed appendix/supplement content |
| OW2020 author page | final-paper entry and adjacent links | final main text and full submitted version captured; no OW2020 data/code/archive link exposed; route-specific absence only |
| Unpaywall exact DOI queries | eight blocked/model-bearing sources plus Kilian | distinguished closed records from missed repository routes; exposed Cantelmo-Melina arXiv | access metadata does not establish paper content |
| Kilian energy sources | SSRN, author, AEA, Annual Reviews, OpenAlex content, and exact search routes | SSRN/author/review routes returned 403 or challenges; AEA returned HTML gate; OpenAlex content required authorization | energy branch remains a required L2/L3 access blocker |
| BLS PPI methods | official handbook route | HTTP 403 | price-method claims remain blocked; no bypass attempted |
| NBER `w21087` guess | exact landing-page verification | rejected as unrelated geography paper | false identifier is not reused |
| BF2020 final publication | AEA article page, Crossref DOI metadata, and NBER published-version link | final source is Baqaee--Farhi (2022), *AER* 112(5), DOI `10.1257/aer.20201229`; final abstract reports at most 6% Keynesian unemployment rather than the working paper's approximately 7% | working-paper mechanics remain technically usable, but final numerical claims require the published article |
| BF2022 supplement | AEA additional-material record `16527` | official 20-page supplement identified; one retrieval reached a 183,760-byte PDF response, but the host then became DNS-unreachable and refused its resolved address before durable capture | supplement contents are not claimed as read |
| BF2022 replication | AEA link plus DataCite DOI `10.3886/E152801V1` | official 2022 aggregate/census data and program-source archive verified; ICPSR landing page Cloudflare-blocked and metadata exposes no size or file list | package existence is not code fidelity; no blind or broad download attempted |
| BHK2007 final publication | AEA article/PDF routes, Crossref, OpenAlex, and RePEc preprint record | Crossref verifies *Sticky-Price Models and Durable Goods*, *AER* 97(3), 984--998, DOI `10.1257/aer.97.3.984`, and exposes an abstract plus a publisher PDF link; AEA returned an HTML gate, the PDF host later failed DNS, OpenAlex reports closed/no repository full text, and the listed RePEc route returned 404 | the 2003 NBER paper is the technical source; the final abstract's small-sticky-durable-sector and durable-price-calibration framing is metadata evidence only |
| Cantelmo--Melina final publication | DOI, Cambridge Core, Crossref, OpenAlex, and exact-title GitHub route | Crossref verifies online publication 12 November 2021 and print publication in *Macroeconomic Dynamics* 27(1), 1--26, January 2023; Cambridge exposed the abstract but the content route later failed DNS, OpenAlex exposed no open final PDF, and the exact-title GitHub query was DNS-blocked | the November 2020 arXiv v2 is the technical source; final abstract-level agreement does not certify final equations, tables, supplement, or code |
| Nekarda--Ramey final publication and materials | AEA, author research page, DataCite, and ICPSR DOI | AEA verifies the final identity; the author page publicly exposes the final PDF, submitted estimation archive, and construction package; all are durably hash-bound and statically inspected | final article now controls equations/estimates; author code closes static alignment but no regression was executed and the ICPSR route remains blocked |
| Ramey final publication and materials | Crossref/OUP identity and author research page | correct DOI is `10.1093/qje/qjq008`, not the stale `10.1086/658053`; final PDF, workbook, CSV, and three Stata programs are durably captured | final QJE is primary; current CSV/code include 2013/2018 changes, so exact publication-vintage replication is unclaimed |
| BCT2023 identity and code | Crossref, NBER, RePEc, exact-title GitHub repository/code, and three author Google Sites routes checked 2026-07-16 | Crossref confirms NBER identity; NBER HTML returned 500; RePEc exposed metadata but no package; repository search returned zero; unauthenticated code search returned 401; author routes redirected to sign-in | paper is technically read as the fiscal L4 closest neighbor; no replication package was found on checked routes, which is not a no-code claim |
| CC2025 identity and code | NBER paper/page and exact-title GitHub repository route checked 2026-07-16 | NBER Working Paper 33953 is durably captured and technically read; the checked routes exposed no public replication package | route-specific absence is not proof that code does not exist; OptionMetrics is proprietary and no empirical or model result was reproduced |
| AGDDGQ2026 identity and code | Banco de Espana paper/DOI and exact-title public repository routes checked 2026-07-17 | DOI and 92-page official PDF are durably captured and technically read; no public replication package was exposed on checked routes | printed analytical and calibrated results are source evidence only; no code/data/model execution |
| DHYNEETAL2022 identity and access | Crossref duplicate SSRN records, SSRN landing routes, and OpenAlex checked 2026-07-16 | title/authors/year verified under `4216233` and duplicate `4218221`; SSRN returned Cloudflare HTML and OpenAlex exposed no PDF | metadata establishes only a close-title source, not its treatment, estimates, mechanism, code, or conclusions |
| BRS2023 final identity and appendix | AEA article page, Crossref, OpenAlex, and official materials endpoint checked 2026-07-17 | final article is *AEJ: Macroeconomics* 15(1), 209--239, DOI `10.1257/mac.20200213`; accepted main PDF and official 30-page appendix are hash-bound and technically read | BRS is the aggregate composition-preserving fiscal comparator; it is not a granular procurement treatment or evidence for a unique BCT friction |
| BRS2023 replication | final AEA page and corrected DOI/openICPSR routes checked 2026-07-17 | AEA identifies `10.3886/E147524V1`; accepted-paper bibliography's `10.38886` prefix is wrong; corrected repository routes return Cloudflare 403 | package existence is verified, but file list, archive size, code, data, mathematical fidelity, and executable feasibility remain not checked |
| FPS2024 revision identity | NBER W29619/DOI record and hash-bound paper checked 2026-07-17 | cover identifies December 2021, revised June 2024; local filename retains 2021 but technical claims use the 2024 revision; 93-page PDF SHA-256 `7796a575...1b3104` | do not attribute revised equations, calibration, or Appendix F results to the first 2021 version without a version-delta audit |
| FPS2024 code and replication | NBER, public author/institutional surfaces, and exact-title GitHub repository route checked 2026-07-17 | paper exposed, but no verified public code archive, repository, file list, or data package located | route-specific absence is not proof of no code; printed equations and results are not locally reproduced |
| FFS2015 identity and later-version search | NBER, Crossref, OpenAlex, RePEc, SSRN, NBER author records, guessed author domains, and exact-title GitHub checked 2026-07-17 | routes verify NBER W21219/DOI `10.3386/w21219`; no journal successor exposed; two guessed author domains were DNS-unreachable and one old Finan route returned 404 | 2015 working paper is current technical authority in this corpus; absence of a final version is route-specific, not definitive |
| FFS2015 code/data | NBER paper/author pages, RePEc/SSRN, and exact-title repository search checked 2026-07-17 | no public package or file list exposed; source uses public auction HTML plus internal Ministry fields and administrative RAIS data | exact reproduction is not feasible from captured artifacts; no inference that private code/data do not exist |
| BRS2025 identity and final source | Crossref, OpenAlex, SSRN-title lineage, and Universidad Loyola repository checked 2026-07-17 | stale `2022 unpublished` record corrected to *Journal of Public Economics* 248 (2025), 105404, DOI `10.1016/j.jpubeco.2025.105404`; open 42-page final article SHA-256 `7d21449e...46d671` captured | final paper technically read; it supersedes the old title for result claims and directly enters Candidate 1's sectoral-origin branch |
| BRS2025 code/data | final article, repository record, and scholarly metadata routes checked 2026-07-17 | article states data are available on request; no public replication DOI, file list, code, data, README, or model file exposed on checked routes | no author contact or execution; source is technical/comparator evidence rather than a locally executable benchmark |
| BIGG2024 identity and version boundary | JPE/Crossref/RePEc, author pages, NBER/Cleveland, and exact scholarly routes checked 2026-07-18 | final article is JPE 132(10), 3260--3297, DOI `10.1086/730426`; final main text is closed; 2020 NBER and 92-page Cleveland versions are open and materially differ from the final abstract/calibration | final identity/abstract, final code, and draft derivations are separately attributed; no 2020 fact/equation is silently promoted to final text |
| BIGG2024 official replication | Harvard Dataverse DOI `10.7910/DVN/8RCMZP` metadata and selected files checked 2026-07-18 | official version 1.0 has 154 files and about 1.276 GB; full inventory/metadata plus selected model, driver, VAR, data/table, and output files captured | full archive and approximately 30 GB raw transactions not downloaded; README requires a PostgreSQL setup and retains `[INSERT URL FOR SITE HERE]`; package existence/static inspection is not reproduction |
| BIGG2024 mechanism audit | 2020 propositions plus final `modelG.mod`, drivers, HTM extension, VAR, duration and BLS figures checked 2026-07-18 | production is linear with no IO/capacity state; final symmetric arm changes sector size, spending composition, and both Calvo parameters; labor segmentation lacks a comparator; VAR is recursive | remove paper from capacity branch; retain as nominal-composition comparator with bundled-attribution and structural-news vetoes; nothing executed |
| PROEBSTING2022 identity and accepted-version access | Crossref, OpenAlex, RePEc/EconPapers, Handle, Semantic Scholar, OpenAIRE, KU Leuven Lirias, author Google Sites, EPFL, CORE, DataCite, and BASE routes checked 2026-07-18 | correct final DOI is `10.1016/j.jmoneco.2022.02.008`, JME 128, 1--19; OpenAlex exposes KU Leuven handle `20.500.12942/710953` and accepted-version endpoint, but repeated trusted retrieval failed at TLS with `unexpected eof while reading`; no manuscript bytes captured | exact identity/access record `5dbd0e8f...fa9fa2a0` is durable; abstract is a labor-segmentation novelty warning only, not a technical reading or completed source unit |
| CTU2025 final article access | DOI, Crossref, OpenAlex, Semantic Scholar, Unpaywall, OpenAIRE, University of Padua, and Bank of Canada author routes checked 2026-07-17 | final *JBES* article DOI `10.1080/07350015.2025.2473907` remains closed; Padua exposes a submitted-version record without a bitstream | no full-paper reading claim; official appendix and code support only a partial technical unit |
| CTU2025 official supplement | Taylor & Francis Figshare API record `28580891`, DOI `10.6084/m9.figshare.28580891.v1`, checked 2026-07-17 | 53-page appendix SHA-256 `bc2758cc...22cc7` and 2.4 MB code/data archive SHA-256 `420df49a...86ef2` durably captured under CC BY 4.0 | official materials expose sampler, robustness, BVAR, data, and code alignment; code availability is not correctness and nothing was executed |
| CTU2025 code audit | official archive readme, `Main.m`, `BVAR.m`, upload and BVAR/FEVD functions inspected statically 2026-07-17 | measurement specifies 60,000 draws/10,000 burn-in; BVAR defaults to 50 draws, two lags, Minnesota prior and Cholesky ordering; called function clock-reseeds; initialization loop permits 5,000 attempts | defaults are hypotheses/diagnostics, not inferential evidence; no MCMC, BVAR, IRF, or FEVD run |
| GS2026 author materials | Gill Segal research page and three linked Google Drive records checked 2026-07-17 | current author main `40bb9bd0...107bdc`, Internet Appendix `a98fd490...c567`, and corrections `bec25e09...c63559` captured; PDF metadata dated 2026-01-23 | technically read author set; publisher byte identity is not claimed and Wiley PDF/XML routes returned 403 |
| GS2026 code/data | author research page and bounded exact-title repository route checked 2026-07-17 | no model, estimation, data, file list, README, or replication package exposed beside the PDFs | route-specific absence only; no value-function iteration, calibration, firm regression, IV, smooth LP, or asset-pricing result reproduced |
| GS2026 source consistency | current main, Internet Appendix, and January 2026 correction note compared 2026-07-17 | Section III.F says IV establishes upstream positive/downstream negative, opposite all tables, hypotheses, appendix prose, and conclusions; correction note fixes three other typos but not this sentence | classify as a likely unresolved reporting typo; do not silently harmonize or treat it as a competing result |
| SAIJO2025 identity and current source | current author page, official website repository, old SSRN DOI, and repository history checked 2026-07-17 | current author source is *Volatility Shocks in Networks*, dated 2025-01-21, 51 pages, SHA-256 `5c37dca0...62e7e4`; old SSRN metadata uses *Uncertainty Shocks in Networks* | current author PDF controls technical claims; title/year lineage is preserved rather than silently treating the 2020 record as the same version |
| SAIJO2025 version lineage | official repository commits for `files/volatility_network.pdf` checked 2026-07-17 | `draft_21.pdf` was renamed on 2025-01-11; current binary uploaded 2025-01-21; pre-update 52-page author PDF SHA-256 `de113259...b03bd` captured | current version contains exposition/framing revisions; the pre-update copy is a lineage witness, not a competing result or source authority |
| SAIJO2025 code/data | current author page and full 60-entry repository tree at commit `fb0b78f460c3912d3a3cded1b9b1878782e8ae05` checked 2026-07-17 | repository exposes the paper but no matching appendix, source code, model file, data, README, or replication archive | route-specific absence only; no MCMC, particle smoother, LP, risk-adjusted solution, calibration, or IRF was reproduced |
| USPROCLOCK2026 official field package | SAM.gov/GSA Opportunities API, USAspending data dictionary, API contracts, FPDS transaction schema, and reporting/accounting documentation checked 2026-07-17 | ten hash-bound official files captured under `03_code_and_replication_sources/us_federal_procurement_clock_official_sources/`; technical note separates event, schedule, accounting, and publication clocks | public fields make opportunity/solicitation/action/modification comparisons potentially feasible; field existence is not coverage, surprise, linkage, or causal identification |
| USPROCLOCK2026 history and revision state | SAM API documentation and USAspending update-frequency notes checked 2026-07-17 | SAM API exposes only the latest active notice version; archived versions are separate; ordinary actions generally publish within about five days, DOD/USACE after 90 days, with a 30-day urgent-action exception | retrospective latest-version records and legal action dates cannot be treated as the contemporaneous public information set without archive/publication-time reconstruction |
| USPROCLOCK2026 delivery/payment search | FPDS model, data dictionary, award/transaction API contracts, File C, and obligation/outlay documentation checked 2026-07-17 | no invoice-level delivery, acceptance, or vendor-payment event date found; performance dates are contractual bounds; File C contains monthly cumulative outlay and delivered/undelivered, paid/unpaid accounting states, with broad mandatory award outlays only from FY2022 | remove exact delivery/payment from Candidate 2's presumed public event ladder; retain schedule/accounting objects only as coarse state checks unless a new source supplies actual timestamps |
| LWY2013 final identity and source boundary | DOI, Wiley route, Econometric Society article page and official attachments checked 2026-07-17 | final *Econometrica* identity/abstract verified; final main text closed; 32-page official supplement `ff8305a1...f71df71f2`, 59-entry official code ZIP `6419b4e3...3b184f`, and 2008 NBER analytical precursor `9acf56ba...041e2cb` captured | final headline identity, precursor derivations, final supplement, and code are separately attributed; no 2008 equation or result is silently promoted to the inaccessible final main text |
| LWY2013 official code | article attachment passed archive-integrity test and was statically inspected 2026-07-17 | RBC, NK posterior-mode, NK identified-VAR, `gensys`, Kalman, invertibility, data, and four information-flow arms found; ten-observable 1984Q1--2007Q4 mode search seeds legacy RNGs at 26 and uses ten starting points | code is implementation evidence for aggregate tax foresight only; no Dynare, industry network, procurement data, execution, or reproduced result |
| LWY2008 PDF parser/lineage | NBER PDF and independent Indiana working copy compared 2026-07-17 | NBER malformed XRef makes `file` underreport pages, but `pdfinfo` reconstructs 48 pages and full text/appendices extract; independent 47-page copy is complete | record parser limitation; technical source is tractable and not classified as corrupted or incomplete |
| FISHERPETERS2010 final identity and technical copy | Crossref, OUP, EconPapers/IDEAS, University of Pennsylvania repository, and Chicago Fed routes checked 2026-07-17 | final *Economic Journal* identity and military-spending multiplier headline verified; final PDF returns an HTML challenge; 34-page repository copy `bab7b8a3...b4df` is explicitly labeled peer reviewed; official earlier WP `e2b1ca3c...e17079` retained | technical claims use the peer-reviewed repository copy; exact inaccessible final-main-text wording and its total-spending multiplier remain unchecked |
| FISHERPETERS2010 multiplier version conflict | August and September 2009 working copies line-compared 2026-07-17 | both derive military multiplier 1.5; August says total-spending multiplier 0.6, September says it is also 1.5; final metadata confirms only military 1.5 | preserve both versions; do not attribute either total-spending number to final publication |
| FISHERPETERS2010 code/data search | final article, UPenn, Chicago Fed, exact-title GitHub repository, and unauthenticated code routes checked 2026-07-17 | no public package found; code search requires authentication; source requires CRSP, COMPUSTAT, Haver, historical DoD/DD350/private listings, and manual missing-year reconstruction | route-specific absence only; no portfolio, data, VAR, multiplier, or decomposition executed |
| BENZEEVPAPPA2017 identity and version | exact Crossref DOI and UAB repository checked 2026-07-17 | final *Economic Journal* identity verified; tractable 49-page PDF `ce67a88c...c9ba44` explicitly says July 2014 submitted version and repository labels it preprint/version submitted for review | technical claims are version-bounded to submitted manuscript; final-text equivalence is not claimed |
| BENZEEVPAPPA2017 code/data search | Crossref, UAB record, final OUP route, and exact-title GitHub repository query checked 2026-07-17 | no public package/supplement found; exact-title repository search zero; final OUP page returns 403; empirical data attributed to Ramey website | route-specific absence only; no VAR, rotation, bootstrap, DSGE solution, or Monte Carlo executed |
| BENZEEVPAPPA2014 table inconsistency | submitted-manuscript Table 4 body and notes visually compared 2026-07-17 | notes describe included-narrative and excluded-narrative rows; rendered table has one row, mean 0.84 and interval [0.78,0.88] | record missing row; do not infer which unprinted comparison or final-text repair exists |

## Large Or Unexecuted Artifacts

- Rubbo's official `18654_Data_and_Programs.zip` is approximately 291 MB. A
  prior bounded attempt was incomplete and was not persisted. No retry occurred.
- No retrieved paper code was executed.
- Leeper--Walker--Yang's official 59-entry MATLAB/data archive was captured and
  inspected statically, but no RBC/NK solution, posterior-mode search,
  invertibility diagnostic, identified VAR, multiplier, or narrative simulation
  was run.
- Fisher--Peters' peer-reviewed repository copy and official earlier working
  copy were technically read and version-compared, but no proprietary data,
  contractor-list reconstruction, return portfolio, VAR, response, multiplier,
  or historical decomposition was run.
- Ben Zeev--Pappa's submitted manuscript and final metadata were inspected, but
  no data, MFEV rotation, bootstrap, model solution, mechanism counterfactual,
  or Monte Carlo was run.
- BCT's paper was captured and technically read, but no procurement data,
  network construction, first-stage, LP-IV, or GIV code was captured or run.
- FPS's June 2024 revision was captured and technically read, but no BEA/CFS/
  PSID/CEX/ACS/IRS construction, generalized-multiplier matrix, validation
  regression, or counterfactual was reproduced.
- FFS's 2015 working paper was captured and technically read, but no
  ComprasNet scrape, internal Ministry merge, RAIS match, close-auction sample,
  IV, selection correction, event study, or job-origin decomposition was
  reproduced.
- Cacciatore--Candian's paper was captured and technically read, but no
  OptionMetrics data, residual-shock construction, network LP, third-order
  solution, or model simulation was captured or run.
- Castelnuovo--Tuzcuoglu--Uzeda's official appendix and small code/data archive
  were captured and inspected statically, but no MATLAB code, 60,000-draw
  measurement MCMC, 50-draw BVAR default, data transformation, IRF, or FEVD was
  executed. The final article remains closed.
- Grigoris--Segal's author main paper, Internet Appendix, and correction note
  were captured and technically read. No model code or data package was exposed,
  and no calibration, simulation, firm regression, generated-regressor IV,
  smooth local projection, or GMM asset-pricing calculation was executed.
- Aguilar et al.'s official paper and appendices were captured and technically
  read, but no ICIO/FIGARO transformation, concordance, calibration, model
  solution, IRF, or policy counterfactual was captured or run.
- Dhyne et al. has no tractable paper or package in the corpus; it remains a
  metadata/access blocker and was not technically read.
- Proebsting (2022) has an exact final identity and accepted-version endpoint,
  but the endpoint failed during TLS negotiation and no alternate manuscript or
  code route succeeded. It was not technically read; its abstract is not used
  for equations, calibration, empirical claims, or mechanism attribution.
- The BF2022 AER article, supplement, and official replication archive are
  metadata-verified. The final files were not durably captured after AEA DNS and
  connection failures and an ICPSR Cloudflare challenge. The known final-versus-
  working-paper headline delta vetoes quantitative promotion.
- The BHK2007 AER successor is metadata-verified but not captured. Its final
  abstract changes the emphasis while remaining compatible with the 2003
  simulations; exact final derivations and magnitudes remain unclaimed.
- The Cantelmo--Melina final journal identity is metadata-verified but not
  captured. The local arXiv v2 includes the technical appendices and is the only
  version supporting equation, posterior, rule, and welfare claims.
- The Nekarda--Ramey final article, official web appendix/concordances, exact
  submitted estimation archive, and construction package are captured. Static
  inspection was completed; no regression or data construction was executed.
- The Ramey final QJE article and current author data/programs are captured and
  statically inspected. Post-publication changes are recorded; no VAR or
  bootstrap was executed.
- No repository was cloned, no package was installed, and no data table was
  selected or calibrated.
- The third-party `github.com/Sugarkhuu/rubbo_2024` record remains uninspected
  and is not author code.

## Forni--Gambetti Version And Access Correction

The May 6, 2010 UAB Working Paper 851.10 PDF is the technically read source,
with parallel CEPR DP 7840 and RECent WP 049 records. A 2015 BSE WP 460 record
has the same title, authors, and abstract, but its current file URL returned the
unrelated 2024 BSE Working Paper 1460, "Gender Choice at Work." The returned
file is preserved only as access-defect evidence. It is not a later version of
Forni--Gambetti.

No verified journal successor was found on the checked Crossref, RePEc, and
registered-author routes. DOI `10.1111/obes.12036` is a false near-title match:
Crossref identifies Matteo Fragetta and Emanuel Gasteiger, not Forni and
Gambetti. Exact-title GitHub repository queries returned zero results; a broader
query returned generic or unrelated dynamic-factor repositories. The bounded
search establishes no matching public package on those routes, not absence of
all public or private code.

Durable package:
`03_code_and_replication_sources/forni_gambetti_2010_official_working_paper_materials/`.
The source PDF hash is `0cdaba9f8ae75902699836af1495c39c304ddda755d6395e76d06230f8f2042d`;
the misbound file hash is
`2422dfd324b53f691fa5d3ed6cba6dba13054aa7589d9c24a1889595cf8deffc`.
No source data, code, factor model, root diagnostic, rotation, bootstrap,
Granger test, or IRF was executed.

## Next Discovery Frontier

No generic L4 discovery frontier remains before the PI decision. The candidate
trees are saturated for choosing the research question, with named access and
version limits. Proebsting becomes a required source-recovery and technical-
reading obligation if the selected program later claims labor-market
segmentation as its contribution. Aoki/PSW2020, BLS price methods, current BEA
tables, and executable packages become question-specific L5 obligations only
after the PI selects a tuple. Do not infer no-code from route-specific search
failures and do not restart broad retrieval without a named decision-changing
gap.
