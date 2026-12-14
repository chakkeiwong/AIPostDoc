# Industry DSGE Code And Replication Registry

Date: 2026-07-15

Status: `L4_STATIC_CODE_AND_ACCESS_AUDIT_CLOSED_FOR_PI_DECISION_NO_EXECUTION`

## Evidence Boundary

Code discovery can reveal model structure, data choices, and practical
assumptions. It cannot select a benchmark, certify mathematical fidelity, or
substitute for technical reading. No downloaded external model code has been
executed.

## Registry

| Source | Official/author code state | Local state | Interpretation and next check |
| --- | --- | --- | --- |
| Rubbo (2023) | official Econometric Society page links `18654_Data_and_Programs.zip` | not stored; approximately 291 MB prior bounded attempt incomplete | strongest official code witness currently known; size requires a later broad-download decision; do not treat existence as correctness |
| Rubbo (2023) appendix | official online appendix | durable hash-bound PDF | derivation/data witness, not executable code |
| Bouakez-Cardia-Ruge-Murcia (2009) | no repository found in bounded title/author GitHub search | paper only | search author pages, journal supplements, and archives if it enters L2 core |
| Nakamura-Steinsson (2010) | no repository found in bounded title/author GitHub search | paper only | computational implementation search remains open |
| Pasten-Schoenle-Weber (2017) | no repository found in bounded title/author GitHub search | working paper only | source may have data/code outside GitHub; search author and NBER supplemental surfaces |
| Pasten-Schoenle-Weber (2020) | no repository found in bounded title/author GitHub search | neither full paper nor code captured | access blocker; absence of generic search hits proves nothing |
| Foerster-Sarte-Watson (2008/2011) | working paper names author replication files and a separate technical appendix at Mark Watson's former Princeton surface | neither recovered; current bounded NBER/Princeton/Crossref check temporarily DNS-blocked | preserve the paper's existence claim; generalized solution and exact filter/code alignment remain unresolved |
| Acemoglu-Ozdaglar-Tahbaz-Salehi (2010) precursor / Acemoglu-Carvalho-Ozdaglar-Tahbaz-Salehi (2012) | analytical precursor needs no software to inspect its printed theorems; published four-author source route unresolved | hash-bound three-author NBER precursor only; no published PDF or code | do not attribute precursor details to the published article or treat the local S1 toy as replication |
| Baqaee-Farhi (2020/2022) | AEA final article links official replication DOI `10.3886/E152801V1`; DataCite identifies aggregate/census data and program source code | hash-bound February 2021 working paper only; AER article/supplement not captured; ICPSR file list and size blocked | official package exists, correcting the generic GitHub zero-hit record; do not download blindly or claim final-version/code fidelity until archive metadata and size are inspectable |
| Barsky-House-Kimball (2003/2007) | working paper names the Anderson--Moore solution algorithm but exposes no implementation; no official/author code located in bounded DOI, AEA, OpenAlex, or RePEc inspection | hash-bound 2003 paper only; 2007 AER successor metadata-only | printed analytical and simulation results can support the durability veto; executable or final-version fidelity is not established |
| Cantelmo-Melina (2020/2023) | arXiv v2 states that the Ramsey system uses a Dynare second-order solver; no model files or replication package were exposed by the bounded Cambridge, Crossref, OpenAlex, or exact-title repository checks | hash-bound 2020 arXiv v2 only; final journal article metadata-only | printed equations, posterior table, and robustness tables support source interpretation; numerical optimum, MCMC, determinacy, and final-version code fidelity remain unverified |
| Baqaee-Farhi-Sangani (2021) | no repository found in bounded title/author GitHub search | working paper only | empirical/model materials search remains open |
| Nekarda-Ramey (2011) | author page exposes the final article, submitted replication data/programs, and a construction archive; AEA also exposes appendix/concordances and ICPSR DOI `10.3886/E114192V1` | final article, 3.0 MB exact estimation archive, 96.2 MB circa-2010 construction archive, and AEA appendix/concordances are hash-bound locally | static audit confirms 274-industry 1960--2005 FE/IV, lag/current/lead exposure, marginal-wage construction, and conventional nonclustered `xtreg`/`xtivreg`; nothing executed and common-shock inference remains unresolved |
| Ramey (2011) | author page exposes the final QJE article, summary workbook, current CSV, and three Stata VAR programs | all six files are hash-bound locally under `ramey_2011_official_author_materials/` | static audit confirms four-lag quadratic-trend narrative, PDV-news, and SPF VAR routes; the CSV has a 2013 deflator update and `varspf.do` records a 2018 correction, so exact 2011 vintage and numerical reproduction remain unclaimed |
| Ottonello-Winberry (2020) | author page exposes the final article and a full submitted version containing online appendix and supplemental materials; final article refers to a replication file, but no data/code/archive link is exposed on the author page and the journal route stalled/returned 403 | final article, full appendix version, author-page access record, and NBER version are hash-bound locally | source/equation inspection is complete; no replication code or data were found on checked routes, nothing was executed, and the single-production-sector model cannot certify an industry mechanism |
| Huo-Levchenko-Pandalai-Nayar (2023/2025) | corrected final DOI `10.1093/restud/rdae033`; exact-title GitHub, NBER, RePEc, and OUP checks exposed no accessible replication archive; OUP final/accepted text returned 403 | March 2023 NBER revision and final-identity/access record are hash-bound; no code or data captured | model, proofs, estimation, shock recovery, and extensions are technically inspected from the working paper; final-version delta and executable fidelity remain unresolved, and no recovery/model/data code was executed |
| Bloom (2007/2009) | working paper names public Stata data files and a 64-bit Matlab value-function/SMM program at a former Stanford URL; current author page and exact-title GitHub search exposed no matching package; final Wiley PDF is closed | September 2007 NBER precursor and final-identity/code access record are hash-bound; final article and executable package absent | full printed data, model, estimation, simulation, and numerical appendices are inspected; no VAR, SMM, value function, or simulation was executed, and exact final-version/code fidelity remains unresolved |
| BEA IO methods (2009) | official concepts page links the 266-page handbook; current data page routes Supply-Use, Make-Use-Import before redefinitions, and Total/Domestic Requirements tables to BEA interactive data | official PDF and current access record are hash-bound; no current data table or concordance captured | definitions, construction, balancing, and requirements algebra are inspected; the methods are primarily 1997-benchmark based, and no data vintage was selected, transformed, calibrated, or executed |
| Barattieri--Cacciatore--Traum (2023) | Crossref confirms NBER Working Paper 31680; NBER HTML returned 500, RePEc exposed no package, exact-title GitHub repository search returned zero, unauthenticated code search returned 401, and checked Google Sites author routes redirected to sign-in | 48-page NBER PDF and bounded access record are hash-bound; no code or replication package captured | supplementary L4 neighbor is technically read; route-specific package absence is not proof of no code, and no first stage, network construction, LP-IV, or GIV was reproduced |
| Bouakez--Rachedi--Santoro (2023) | final AEA page exposes the 30-page official appendix and replication DOI `10.3886/E147524V1`; the accepted-paper reference's `10.38886` prefix is wrong; corrected openICPSR routes return Cloudflare 403 | accepted main paper and official appendix are hash-bound and technically read; replication archive file list, size, code, and data are not captured | printed model, calibration, counterfactuals, sensitivity, and empirical design support the L4 comparator; package existence is verified but code fidelity and executable feasibility are not checked, and nothing was run |
| Bouakez--Rachedi--Santoro (2025) | open final article is available through the Universidad Loyola repository; article says data are available on request and exposes no public replication DOI or package on checked routes | 42-page final article and search extract are hash-bound and technically read; no code, data, archive, or model file captured | printed analytical, quantitative, empirical, calibration, and robustness evidence supports the sectoral-origin comparator; no result is independently reproduced and route-specific package absence is not a no-code claim |
| Cox--Mueller--Pasten--Schoenle--Weber (2024), *Big G* | Harvard Dataverse DOI `10.7910/DVN/8RCMZP` exposes a 154-file, approximately 1.276 GB official package containing FiveFacts, ModelSimulation, and VAR trees | complete package metadata/inventory, official README, two 2020 technical PDFs, selected final `.mod`/MATLAB/Stata/data/table files, and two inspected output figures are hash-bound under `cox_muller_pasten_schoenle_weber_2024_official_materials/`; full archive not mirrored | static audit confirms linear two-sector production, heterogeneous Calvo blocks, segmented labor, final calibration overrides, a bundled symmetric comparison, and a recursive monthly VAR; raw-data start requires an approximately 30 GB PostgreSQL build and the README retains a missing-URL placeholder; nothing executed |
| Proebsting (2022) | exact JME DOI and KU Leuven accepted-version endpoint verified; manuscript retrieval failed during TLS negotiation and no alternate public code/package route succeeded | hash-bound access record under `proebsting_2022_access_record/`; no paper, appendix, code, data, or model file captured | not technically read; no code-state or mechanism-fidelity claim is permitted; labor-segmentation novelty requires source recovery during L5 if that margin remains active |
| Flynn--Patterson--Sturm (June 2024 revision) | NBER W29619, public author/institutional surfaces, and exact-title GitHub repository search exposed the paper but no verified public replication package | 93-page revised working paper, searchable extract, and bounded access record are hash-bound; no code, data, or archive captured | printed fixed-price multiplier, calibration, decompositions, and Appendix F regressions support the L4 allocation/incidence comparison; no matrix construction, regression, counterfactual, or code-fidelity claim was reproduced |
| Ferraz--Finan--Szerman (2015) | NBER/Crossref/OpenAlex/RePEc/SSRN/NBER-author and exact-title GitHub routes expose the working paper but no journal successor or public replication archive; guessed current author domains were inaccessible/404 | 56-page NBER paper, searchable extract, and bounded access record are hash-bound; internal Ministry procurement fields, RAIS microdata, code, and archive absent | close-auction design and printed estimates support award-resolution/recipient-growth evidence only; no data merge, IV, dynamic path, mechanism, or aggregate/network result was reproduced |
| Cacciatore--Candian (2025) | NBER paper/page and exact-title GitHub repository search exposed no public replication package on the checked routes | 53-page NBER PDF and searchable extract are hash-bound; no data or code captured | supplementary L4 uncertainty neighbor is technically read; OptionMetrics is proprietary, route-specific package absence is not a no-code claim, and no residual construction, panel LP, third-order solution, or simulation was reproduced |
| Castelnuovo--Tuzcuoglu--Uzeda (2025) | official Taylor & Francis Figshare DOI `10.6084/m9.figshare.28580891.v1` exposes a 53-page appendix and 2.4 MB MATLAB/data archive under CC BY 4.0 | appendix and `Code.zip` are hash-bound under `castelnuovo_tuzcuoglu_uzeda_2025_official_materials/`; archive statically inspected | public measurement implementation is feasible, but final article is closed; 60,000/10,000 measurement setting, 50-draw BVAR default, Cholesky ordering, clock reseed, `parfor`, and initialization retries require review before any run or inference; nothing executed |
| Grigoris--Segal (2026) | author page exposes current main paper, Internet Appendix, and correction note; checked routes expose no model, data, or replication package | all three PDFs are hash-bound under `grigoris_segal_2026_official_author_materials/`; no code or data captured | printed Bellman/build-state model, calibration, firm regressions, IV, macro LPs, and correction record are technically inspected; missing first-stage/exclusion reporting and no executable witness prevent causal or reproduction claims; nothing executed |
| Saijo (2025) | current author page and full official website-repository tree expose the paper but no matching appendix, code, data, model file, README, or replication archive | current and pre-update PDFs, author page, repository tree, and commit history are hash-bound under `saijo_2025_official_author_materials/` | printed TFP/stochastic-volatility estimation, panel LP, fixed-network NK model, risk-adjusted solution, calibration, and counterfactuals are technically inspected; no executable alignment, posterior diagnostics, or numerical result was reproduced |
| U.S. federal procurement clock (official SAM/FPDS/USAspending sources) | official public opportunity API, USAspending data dictionary, FPDS schema, award/transaction API contracts, and reporting/accounting documentation expose multiple event and state fields | ten official files and a static-audit README are hash-bound under `us_federal_procurement_clock_official_sources/`; no bulk observations or historical notices captured | opportunity/solicitation/action/classified-modification clocks are potentially constructible; performance dates are schedules and File C is monthly accounting; no invoice-level delivery/payment event date was found, so current field availability cannot be promoted into a completed timing dataset |
| Leeper--Walker--Yang (2008/2013) | Econometric Society final article page exposes the official 59-entry MATLAB/data ZIP and 32-page supplement; 2008 NBER precursor supplies the analytical derivation | final page, supplement, ZIP, static inventory, NBER/Indiana lineage PDFs, and extracts are hash-bound under `leeper_walker_yang_2013_official_materials/`; final main text closed | static code confirms RBC/NK true-versus-identified multiplier arms, four information processes plus no foresight, state-space invertibility test, `gensys`, Kalman likelihood, and seeded ten-start mode search; no `.mod`, industry model, procurement data, or execution, and source versions remain separate |
| Fisher--Peters (2010) | final DOI/OUP, UPenn peer-reviewed repository, Chicago Fed working-paper, RePEc, and exact-title repository routes checked | both working copies, final/repository metadata, access blocker, query records, and extracts are hash-bound under `fisher_peters_2010_official_repository_materials/`; no package captured | exact historical reconstruction requires CRSP, COMPUSTAT, Haver, DoD/DD350 and private listings plus manual missing-year work; no code/data/VAR executed, and zero exact-title repositories is not proof of absence |
| Ben Zeev--Pappa (2014/2017) | final Crossref identity, UAB submitted manuscript/record, OUP route, and exact-title GitHub repository checked | submitted PDF, final DOI metadata, repository record, query result, README, and extract are hash-bound under `ben_zeev_pappa_2017_official_repository_materials/`; no package captured | printed MFEV, aggregate DSGE, 2,000-replication Monte Carlo, and robustness evidence is static only; final text/code fidelity and missing Table 4 row are unresolved |
| Forni--Gambetti (2010) | UAB/CEPR/RECent/BSE RePEc records, registered-author records, Crossref exact search, and exact-title GitHub repository search checked | May 2010 PDF, records, false-near-title DOI record, misbound later download, README, and extract are hash-bound under `forni_gambetti_2010_official_working_paper_materials/`; no matching package captured | printed factor/rank system, root diagnostics, sign restrictions, bootstrap, and aggregate results are static only; later listing is not technically available, FRED vintage/mnemonics/transform code are incomplete, and nothing was executed |
| Aguilar--Dominguez-Diaz--Gallegos--Quintana (2026) | official Banco de Espana paper/DOI and exact-title public repository routes exposed no public replication package on checked routes | 92-page official PDF, full appendices, extract, and bounded access record are hash-bound; no data or code captured | supplementary L4 foreign-price neighbor is technically read; no ICIO/FIGARO transformation, calibration, log-linear solution, IRF, or policy counterfactual was reproduced |
| Dhyne--Kikkawa--Komatsu--Mogstad--Tintelnot (2022) | full text is access blocked under duplicate SSRN metadata records | metadata/access record only; no paper, appendix, data, or code captured | not technically read; no code-state inference is permitted from inaccessible source metadata |
| Aoki (2001), Atalay (2017), BCRM (2014), Petrella-Santoro (2011) | paper access not yet resolved or technically triaged | metadata/access records only | paper retrieval precedes code promotion; targeted code search later |
| third-party Rubbo extension | `github.com/Sugarkhuu/rubbo_2024` | not cloned or inspected | third-party extension, not author code and not an oracle |
| local `examples/medium_nk_fixture/main.mod` | repository integration fixture | available but unrelated to source models | syntax/runtime smoke fixture only; cannot serve as scholarly benchmark |

## Bounded Search Record

Public GitHub repository searches using exact titles/authors returned zero
matches for PSW2017, BF2020, BFS2021, Nekarda-Ramey, Ottonello-Winberry,
BCRM2009, NS2010, and PSW2020. This is a route-specific negative result, not a
claim that code is absent. Author websites, journal supplements, Dataverse,
Zenodo, OSF, NBER/AER data pages, and institutional archives remain unchecked
for most sources.

The BF2020 zero-hit inference has now been superseded: the 2022 AER page and
DataCite metadata verify an official replication archive. Its landing page is
Cloudflare-blocked and exposes neither archive size nor file list, so nothing
was downloaded or executed.

The BHK check found a named solution algorithm but no source implementation.
Absence on the bounded publisher/index routes does not establish that author
code never existed.

The Cantelmo--Melina source names Dynare and reports two MCMC chains, but the
tractable paper supplies neither executable files nor standard chain diagnostics.
This is an executable-alignment blocker, not evidence against the analytical
mobility mechanism.

The Nekarda--Ramey generic GitHub zero-hit and no-code record is superseded. The
author page provides the final article, exact submitted estimation archive, and
circa-2010 construction package. Static inspection closes the equation-to-script
and sample-count boundary, while making the nonclustered published inference and
full-sample exposure risks more concrete. The separate ICPSR route remains
Cloudflare-blocked but is not needed to establish that author programs/data exist.

Ramey's author materials likewise close code discovery, not replication. The
current public data/code have explicit post-publication changes. Their use here
is static implementation inspection only.

Ottonello--Winberry's author materials close final-source and appendix access,
not executable alignment. The final text says supplementary materials are in a
replication file, but the checked author page provides no such link and the
journal route was inaccessible. Absence on those bounded routes is not proof
that replication files do not exist.

HLPN's bounded search closes neither code existence nor final-version fidelity.
The corrected publication identity replaces an unrelated stale DOI. The March
2023 NBER paper is the technical authority for this L2 unit, while all reported
recovery, estimation, exact-solution, and counterfactual results remain static
source evidence.

Bloom's source explicitly claims code availability at its historical author
URL, so the live registry preserves that claim rather than converting a failed
current search into code absence. The final article identity and abstract are
verified, but technical results remain attributed to the 2007 NBER precursor.

The BEA methods unit has no replication-code question in the paper sense. Its
official data surface is live, but selecting and transforming a current table is
downstream empirical design, not L2 reading. The registry therefore records the
official access route and the historical-methods boundary without downloading a
dataset under the no-build gate.

BCT's bounded public audit found no package on the checked routes. The paper is
an empirical closest-neighbor witness, not an executable DSGE source. Missing
public first-stage tables and replication code limit promotion of the aggregate
GIV and median-split heterogeneity estimates; they do not erase the paper's
reported industry-level result.

Cacciatore--Candian's bounded public audit likewise found no package on the
checked routes. Its printed model is a mechanism comparator, while the
proprietary option data prevent an open-data reproduction path. Matching the
reported PPI signs with a third-order model does not equate the empirical option
residual with the model's productivity-volatility innovation.

Berger--Dew-Becker--Giglio's open NBER working paper is captured and technically
read. The final OUP PDF route returned 403, the checked journal page exposed no
usable public replication link, and an exact-title GitHub query returned no
repository. These route results do not prove code absence. No option data,
VAR, bootstrap, FEVD, variance-forward return, or model simulation was executed.

Kopytov et al.'s official Econometrica supplement is captured and technically
inspected. The main article and separate additional material remain gated. The
publisher verifies an open Zenodo replication package at
`10.5281/zenodo.12004835`: one 276,823,958-byte zip with MD5
`1173fa44d8568b4adbfd5aa7a14114a8`. The archive was not downloaded because
the broad package exceeds the bounded pre-decision static-inspection scope.

Aguilar et al.'s bounded public audit found no package on the checked routes.
The PDF contains a complete printed log-linear system and calibrated results,
but this is not executable alignment. Its network-shutdown definitions and
policy metrics must be reconstructed exactly before any numerical comparison.

Dhyne et al. is not a code-audit source at present because the full paper is
access blocked. Metadata cannot establish whether code or data exist.

## Execution State

- no external code cloned;
- no package installed;
- no downloaded code executed;
- official Stata programs and data were downloaded and inspected statically;
- Ottonello--Winberry final and appendix PDFs were inspected, but no executable
  package was obtained;
- HLPN's model and technical appendices were inspected, but no shock recovery,
  elasticity estimation, exact solution, or counterfactual was executed;
- Bloom's data/model/numerical appendices were inspected, but no VAR, SMM,
  value-function iteration, parameter search, or uncertainty simulation was run;
- BEA's official handbook and access pages were inspected, but no interactive
  table, API result, workbook, concordance, or requirements matrix was selected
  or computed;
- BCT's public access routes and printed empirical design were inspected, but no
  procurement data, first stage, network exposure, LP-IV, or GIV was executed;
- Cacciatore--Candian's public access routes, printed empirical design, and
  model appendices were inspected, but no OptionMetrics data, residual shock,
  network LP, third-order solution, or simulation was executed;
- Berger--Dew-Becker--Giglio's working paper, empirical framework, structural
  validation, risk-premium evidence, and appendices were inspected, but no
  volatility series, VAR, regularization, bootstrap, asset-pricing calculation,
  or model simulation was executed;
- Kopytov et al.'s official supplement, proofs, calibration description, fit,
  counterfactuals, publisher package metadata, and access routes were inspected,
  but the main article/additional material remain incomplete and no archive,
  data, particle-swarm optimization, model solution, or counterfactual was run;
- Castelnuovo--Tuzcuoglu--Uzeda's official appendix and complete small
  MATLAB/data archive were inspected statically, but no data transformation,
  measurement MCMC, BVAR, IRF, or FEVD was run; the 50-draw BVAR default is not
  accepted for inference and the called sampler clock-reseeds;
- Saijo's current and pre-update author papers, full appendices, version history,
  and official repository tree were inspected, but no data construction,
  particle filter/smoother, MCMC, panel LP, risk-adjusted solution, calibration,
  IRF, sector ranking, or counterfactual was run;
- the official SAM/FPDS/USAspending procurement schema and documentation were
  inspected, but no endpoint, bulk download, notice-history linkage, contract
  action sequence, reporting-lag reconstruction, or event study was run;
- Leeper--Walker--Yang's official MATLAB/data archive and final supplement were
  inspected, but no posterior mode, RBC/NK solution, information-flow arm,
  invertibility diagnostic, identified-VAR multiplier, present-value test,
  Granger-causality result, or narrative simulation was run;
- Aguilar et al.'s official paper and appendices were inspected, but no
  ICIO/FIGARO data transformation, concordance, calibration, solution, IRF, or
  policy comparison was executed;
- Dhyne et al. was not technically read and no code/data state was inferred;
- Forni--Gambetti's 2010 factor paper and version records were inspected, but no
  dataset, factor estimation, root calculation, rotation draw, block bootstrap,
  SPF Granger regression, IRF, multiplier, or variance decomposition was run;
  the current 2015 BSE link is misbound and was rejected;
- *Big G* final-package metadata, selected model/driver/VAR files, selected data,
  and two official output figures were inspected, but no SQL setup, R/Stata
  transformation, Dynare/MATLAB model, Cholesky VAR, IRF, or result was run; the
  full 1.276 GB package and approximately 30 GB raw transactions were not
  downloaded, and the closed final main text remains uninspected;
- no `.mod` file authored or selected;
- no model or data calibrated;
- Rubbo's large official bundle not retried.

The next code or data action follows the L4 PI research-question decision.
Searching or downloading every candidate package now would be broad work that
cannot change the current no-build decision.
