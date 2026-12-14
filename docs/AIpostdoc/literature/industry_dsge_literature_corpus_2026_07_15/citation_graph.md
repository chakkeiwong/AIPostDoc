# Industry DSGE Source-Level Citation Graph

Date: 2026-07-15

Status: `SOURCE_LEVEL_L1_COMPLETE_L4_TREES_CLOSED_FOR_PI_DECISION_NO_BUILD`

## Closure Rule

- Depth 0 contains sources that can change the research-question family or the
  admissible empirical target.
- Depth 1 contains sources needed for imported primitives, mechanisms,
  identification, and data alignment.
- Depth 2 is reserved for a disputed equation, calibration, identification
  step, or executable witness discovered during technical reading.
- A branch is not closed by a famous title, metadata row, PDF, or abstract. It
  needs a tractable technical source or an explicit access blocker and a reason
  why the remaining uncertainty will not distort L2 selection.
- The working cap remains 25-40 technically relevant sources. The current 40
  rows include data methods and blockers, so the cap has not been reached in
  the sense of technically readable papers.

## Source Graph

```text
industrial responses in DSGE frameworks
|
|- real multisector dynamics and sectoral shocks
|  |- LONGPLOSSER1983 [metadata; ancestry]
|  |  `- HORVATH1998 [public full-text blocker]
|  |     `- FSW2008 [durable; prior S1 technical reading only]
|  |- AOT2012 [durable static network mechanism; prior S1 reading]
|  |- CARVALHO2014 [durable survey/data bridge; prior S1 reading]
|  `- ATALAY2017 [metadata; quantitative shock/elasticity candidate]
|
|- nominal rigidity and production-chain propagation
|  |- AOKI2001 [repository record; no tractable file]
|  |- HUANGLIU2004 [metadata; nominal IO persistence]
|  |  `- HUANG2006 [metadata; specific factors and mobility]
|  |- BCRM2009 [durable; capital, IO, SMM, industry IRFs]
|  |- NS2010 [durable; menu costs, rigidity distribution, inputs]
|  |- BCRM2014 [metadata; rigidity calibration]
|  |- BHK2003 [durable working-paper precursor; durability veto]
|  `- PETRELLA2011 [repository record; no tractable file]
|
|- network New Keynesian and heterogeneous production
|  |- PSW2017 [durable; sectoral productivity shocks]
|  |- PSW2020 [published-paper full-text blocker; monetary shocks]
|  |- BF2020 [durable; disaggregated supply versus demand]
|  |- BFS2021 [durable; endogenous supply effect of monetary policy]
|  `- RUBBO2023 [durable main paper and appendix]
|
|- alternative exposure and adjustment mechanisms
|  |- fiscal/final demand: NEKARDARAMEY2011 [durable]
|  |  |- RAMEY2011 [durable aggregate timing/identification]
|  |  |- BCT2023 [durable L4 closest neighbor: granular procurement-network incidence]
|  |  |- BRS2023 [durable L4 deepening comparator: aggregate composition-preserving fiscal network]
|  |  |- BIGG2024 [final package and 2020 derivations durable: nominal composition, no capacity or IO]
|  |  |- PROEBSTING2022 [exact identity and accepted-version endpoint; access blocked, not technically read]
|  |  |- FPS2024 [durable L4 allocation/incidence comparator: labor rationing is not supplier capacity]
|  |  `- FFS2015 [durable L4 shared comparator: award resolution, recipient growth, no physical-capacity/network identification]
|  |- energy/input prices: LEENI2002 [metadata]
|  |  `- KILIAN2009 [public record; retrieval blocked]
|  |- financial conditions: OW2020 [durable]
|  |- labor mobility: CANTELMOMELINA2021 [durable]; HUANG2006 [metadata]
|  |- uncertainty: BLOOM2009 [durable]
|  |  |- CC2025 [durable L4 closest neighbor: industry/network incidence and precautionary pricing]
|  |  |- BDG2020 [durable L4 identification neighbor: realized volatility versus second-moment news]
|  |  |- KMNT2024 [official supplement durable; partial technical unit: endogenous supplier links and Domar weights]
|  |  |- CTU2025 [official appendix and code/data durable; partial technical unit: public sector-volatility measurement]
|  |  |- GS2026 [durable author main/appendix/corrections: real-options investment and latent inaction]
|  |  `- SAIJO2025 [durable author versions: fixed-network NK precautionary pricing and TFP volatility]
|  `- trade/external transmission: ACZ2002 [metadata]; HLPN2023 [durable]
|     |- AGDDGQ2026 [durable L4 foreign-price/open-economy NK neighbor]
|     `- DHYNEETAL2022 [exact-title foreign-demand metadata; full text blocked]
|
|- empirical industry responses
|  |- monetary: BCRM2009 [model/SMM/IRFs]
|  |- monetary: DEDOLALIPPI2005 [metadata]
|  |- monetary/finance: PEERSMANSMETS2005 [metadata]
|  |- disaggregated U.S. monetary: BGIM2009 [metadata]
|  |- fiscal exposure: NEKARDARAMEY2011 [durable]
|  |- fiscal network incidence: BCT2023 [durable supplementary L4 neighbor]
|  |- fiscal information clocks: USPROCLOCK2026 [official SAM/FPDS/USAspending schema]
|  |  |- LWY2013 [durable precursor/final supplement/official code: structural news need not equal Wold innovation]
|  |  |- FISHERPETERS2010 [durable peer-reviewed repository version: contractor returns as market information with real-time-selection veto]
|  |  |- BENZEEVPAPPA2017 [durable submitted manuscript/final identity: zero-impact maximum-FEVD aggregate latent news]
|  |  `- FORNIGAMBETTI2010 [durable working paper/version records: large-factor common-information span with delayed sign restrictions]
|  |- oil/energy: LEENI2002 [metadata]
|  |- firm investment/finance: OW2020 [durable]
|  |- industry uncertainty/network incidence: CC2025 [durable supplementary L4 neighbor]
|  |- public sector-volatility measurement: CTU2025 [official appendix and code/data durable; final article closed]
|  |- fixed-network volatility/NK mechanism: SAIJO2025 [durable author source; no code]
|  |- foreign-price/network policy: AGDDGQ2026 [durable supplementary L4 neighbor]
|  `- foreign-demand firm/worker incidence: DHYNEETAL2022 [metadata/access blocked]
|
`- measurement and executable witnesses
   |- BEA-IO-METHODS [durable official methods manual]
   |- BLS-PRICE-METHODS [official access record]
   |- BIGG2024 official model/VAR/output witness [durable selected files; not executed]
   |- CTU2025 official appendix and code/data [durable; not executed]
   `- RUBBO2023 official data/program bundle [identified, not captured]
```

## Citation Edges Verified From Durable Papers

| Citing source | Technically relevant cited sources | Why the edge matters |
| --- | --- | --- |
| FSW2008 | LONGPLOSSER1983, HORVATH1998 | establishes the dynamic multisector ancestry and the analytical special case |
| AOT2012 | LONGPLOSSER1983, HORVATH1998, FSW2008 | locates the static influence-vector mechanism inside the sectoral-shock debate |
| CARVALHO2014 | LONGPLOSSER1983, HORVATH1998, FSW2008, AOT2012, ATALAY2017 precursor | connects production-network theory to quantitative and empirical branches |
| BCRM2009 | AOKI2001, HORVATH1998, HUANGLIU2004 | joins sectoral stabilization, real multisector structure, and nominal input propagation |
| NS2010 | AOKI2001, BHK2003, HUANGLIU2004, HUANG2006, HORVATH1998 | identifies price heterogeneity, durability, intermediate inputs, factor specificity, and real-network comparators |
| RUBBO2023 | AOKI2001, ATALAY2017, BF2020, BFS2021, PSW2017, PSW2020 | connects modern network Phillips curves to policy, shock decomposition, rigidity, and misallocation branches |
| CC2025 | BLOOM2009, AOT2012, BCT2023, BEA-IO-METHODS | connects uncertainty measurement and non-convex adjustment to industry network incidence, fixed requirements, and a nominal propagation mechanism |
| AGDDGQ2026 | RUBBO2023, PSW2020, AOT2012, ATALAY2017 | extends nominal production-network Phillips curves to foreign price wedges, sectoral terms of trade, trade imbalances, and an open-economy policy trade-off |
| BRS2023 | RAMEY2011, BCRM2009, AOT2012, PSW2017 | connects aggregate fiscal identification to a 57-sector NK model and exposes the direct-treatment-composition gap relative to BCT |
| BRS2025 | BCT2023, BRS2023, FPS2024, NEKARDARAMEY2011, RAMEY2011 | separates composition-preserving aggregate spending, sector-origin aggregate multipliers, and directional network incidence; makes relative-price adjustment the first fiscal mechanism discriminator |
| BIGG2024/2020 | RAMEY2011, BRS2023 lineage, standard NK/Calvo sources, government-procurement and price-frequency sources | makes public-demand composition and relative nominal rigidity a serious aggregate-multiplier comparator while its linear no-IO model rules out the anticipated capacity bridge |
| PROEBSTING2022 | BRS2025 cites the final article; exact DOI/repository metadata are durable but the manuscript is inaccessible | warns that sluggish sector switching plus concentrated government demand is occupied; supports no technical equation or exact-overlap claim and is required before later labor-segmentation novelty promotion |
| FPS2024 | BRS2023, AOT2012, RAMEY2011, Nakamura--Steinsson (2014) | connects fixed-price network demand propagation to household-income incidence and shows why labor underemployment is not a product/supplier-capacity mechanism |
| FFS2015 | RAMEY2011 and firm-growth/organization citations | supplies quasi-random winner-specific award resolution after solicitation and bidding, recipient employment growth, and explicit non-identification of learning versus liquidity/organization mechanisms |
| BDG2020 | BLOOM2009, Basu--Bundick, Bloom et al. lumpy-adjustment model, Barsky--Basu--Lee news identification | separates current realized volatility from news about future variance and validates the rotation inside three structural model simulations |
| KMNT2024 | BLOOM2009, AOT2012, endogenous-network and supply-chain-risk sources | makes input technique choice depend on risk-adjusted supplier prices and turns network weights into equilibrium responses to productivity beliefs |
| CTU2025 | BLOOM2009, Foerster--Sarte--Watson, Jurado--Ludvigson--Ng, stochastic-volatility and factor-model sources | separates common, group-specific, and idiosyncratic conditional volatility while exposing recursive-BVAR rather than structural-shock identification |
| GS2026 | BLOOM2009, Bernanke real options, Bar-Ilan--Strange investment lags, Alfaro--Bloom--Lin volatility IV, production-network and supply-chain sources | links supplier/customer return volatility to focal-firm investment and time-to-build real options, but does not jointly identify inaction, prices, or network rewiring under a common shock |
| SAIJO2025 | BCRM2009, PSW2020/Pasten et al. nominal-network work, AOT2012, ATALAY2017, BLOOM2009, KMNT2024, risk-adjusted-linearization sources | supplies the fixed-network multisector NK precautionary-pricing branch while distinguishing its constructed TFP-volatility state from option/news/link-choice treatments |
| LWY2013/2008 | RAMEY2011, Blanchard--Perotti, Mountford--Uhlig, Romer--Romer, Mertens--Ravn, Fernandez-Villaverde et al., Forni--Gambetti | makes the information set itself an identification object: fiscal foresight can make observed Wold innovations mixtures of structural news; narrative and forward-looking-variable designs import spanning and exclusion assumptions |
| FISHERPETERS2010 | RAMEY2011 precursor, Berndt--Lustig--Yeltekin, Blanchard--Perotti, Ravn--Mertens | uses contractor returns to add distributed market expectations to fiscal identification, but its ever-top-three portfolio and recursive residual import real-time selection, spanning, and direct-channel assumptions |
| BENZEEVPAPPA2017/2014 | RAMEY2011, Barsky--Sims, LWY2013, FISHERPETERS2010, Forni--Gambetti, Mertens--Ravn | supplies a zero-current-impact maximum-FEVD rotation and favorable-DGP validation, while exposing objective circularity, exclusion, and aggregate-to-procurement transfer limits |
| FORNIGAMBETTI2010 | LWY2013/2008, RAMEY2011, FISHERPETERS2010, FGLR structural-factor work, Bai--Ng, Onatski, Uhlig | expands the estimated common-information span through a singular dynamic factor system, then set-identifies fiscal rotations through delayed signs; it does not date events, prove real-time spanning, or preserve industry-specific variation by construction |

An independent branch nomination is not a citation edge. In particular,
NEKARDARAMEY2011, LEENI2002, OW2020, DEDOLALIPPI2005,
PEERSMANSMETS2005, BGIM2009, CANTELMOMELINA2021, and ACZ2002 were
added because the research-problem map requires fiscal, energy, finance,
identification, labor, and external-demand coverage. They must be technically
triaged on their own terms.

## Row-Level Closure State

| Branch | Source-level coverage | L1 state | Remaining discriminating action |
| --- | --- | --- | --- |
| real multisector ancestry | LONGPLOSSER1983, HORVATH1998, FSW2008 | closed for L2 entry with deferral | use FSW for the initial comparison; activate the two ancestry papers if exact lineage or a real-multisector benchmark becomes material |
| static production networks | AOT2012, CARVALHO2014, ATALAY2017 | closed for L2 entry with access limit | use AOT and prior Carvalho reading initially; Atalay remains a required activation if sectoral-shock magnitude or substitution elasticity becomes central |
| nominal sectoral policy | AOKI2001, BCRM2009, BCRM2014, NS2010 | closed for L2 entry with access blocker | compare BCRM and NS; preserve Aoki as a required blocker for exact canonical policy derivations and activate BCRM2014 if rigidity calibration becomes central |
| production-chain nominal propagation | HUANGLIU2004, HUANG2006, PETRELLA2011, RUBBO2023 | closed for L2 entry with lineage deferral | read Rubbo initially; activate a predecessor before making an exact equation-lineage claim |
| capital and durability | BCRM2009, BHK2003, OW2020 | closed for L2 entry | compare sectoral capital, durable demand, adjustment costs, and financial investment channels in L2 |
| labor mobility and wages | CANTELMOMELINA2021 durable; HUANG2006 and BF2020 supporting candidates | closed for L2 entry | read dedicated anchor; activate empirical labor-reallocation witness if the branch survives triage |
| fiscal/final demand | NEKARDARAMEY2011, RAMEY2011, BF2020 durable; BCT2023 granular neighbor; BRS2023 aggregate comparator; BRS2025 sector-origin comparator; BIGG2024 nominal-composition comparator; FPS2024 allocation/incidence comparator; FFS2015 award-resolution comparator | L2 closed; L4 deepening active | generic incidence and generic sector-origin multiplier heterogeneity are answered; test spending composition, relative nominal rigidity, labor mobility, prices, wages, and quantities under a common treatment, distinguish opportunity news from winner resolution, and reserve capacity for residual joint dynamics |
| energy/input prices | LEENI2002 and KILIAN2009 blocked; Rubbo example | closed with access blocker | preserve both as required blockers; do not complete energy synthesis without tractable sources or reviewed substitutes |
| finance | OW2020, BFS2021, PEERSMANSMETS2005 | closed for L2 entry with deferral | read OW first; activate BFS or Peersman-Smets if markup/misallocation or the empirical finance channel becomes leading |
| uncertainty | BLOOM2009 durable; CC2025 mechanism neighbor; BDG2020 identification neighbor; KMNT2024 partial endogenous-network unit; CTU2025 partial public-measurement unit; GS2026 full author-source unit; SAIJO2025 full current-author unit | L2 closed; L4 deepening active | generic uncertainty-network incidence, generic upstream/downstream investment/hiring signs, and generic fixed-network precautionary-pricing theory are answered; treatments remain non-equivalent, so only a common-treatment direct comparison of prices, observed action, and link changes can survive |
| trade/external demand and prices | HLPN2023 and AGDDGQ2026 durable; ACZ2002 metadata; DHYNEETAL2022 access blocked | L2 closed; L4 generic questions demoted | HLPN covers transmission/covariance and Aguilar covers foreign-price NK policy; Dhyne metadata makes generic foreign-demand novelty unsafe but cannot close technical incidence |
| empirical monetary IRFs | BCRM2009, DEDOLALIPPI2005, PEERSMANSMETS2005, BGIM2009, OW2020 | closed for L2 entry with empirical-design deferral | compare BCRM and OW initially; activate metadata-only anchors if monetary transmission survives first-round triage |
| model-data methodology | BEA-IO-METHODS durable; BLS-PRICE-METHODS blocked | closed with limit | read BEA manual; retain BLS as required before any price-measurement claim |
| fiscal L4 novelty | BCT2023 durable | closest-neighbor audit complete with code/inference limits | do not rank a generic fiscal-network question; test only a material surviving delta |
| fiscal L4 deepening | BRS2023 accepted main/appendix, BRS2025 open final article, BIGG2024 final package plus 2020 derivations, FPS2024 June revision, and FFS2015 working paper durable; PROEBSTING2022 exact-identity access blocker recorded; code/data limits recorded | closed for PI decision | treatment differs; sectoral origin and public-demand composition matter through relative prices; *Big G* supplies no capacity or IO state and bundles its symmetric counterfactual; downstream origin is not downstream incidence; labor rationing is not capacity; close awards cause recipient labor growth but not measured physical capacity; Proebsting makes generic labor-segmentation novelty unsafe; the surviving first test is a common-treatment price--wage--quantity/timing vector |
| procurement timing data | USPROCLOCK2026 official SAM/FPDS/USAspending field package durable and technically read | event/action feasibility established with schedule/accounting and publication-history limits | compare opportunity/solicitation, award/base action, classified obligation modifications, and constructed outflow; do not presume exact delivery/payment timestamps or treat current records as real-time information |
| procurement information identification | LWY2013/2008, FISHERPETERS2010, BENZEEVPAPPA2017/2014, and FORNIGAMBETTI2010 durable and technically read | event, structural/Wold, market-proxy, maximum-FEVD rotation, and large-factor information branches are role-complete; none recovers contract-level first information or full exclusion | close generic method expansion; retain a triangulated event/proxy/rotation/factor design only if Candidate 2 survives the cross-candidate reranking |
| uncertainty L4 novelty | CC2025 and BDG2020 durable; KMNT2024 official supplement partial; CTU2025 official appendix/code partial; GS2026 author main/appendix/corrections complete; SAIJO2025 current and pre-update author versions complete | mechanism, treatment, endogenous-network, public-measurement, investment, and fixed-network NK audits complete with identification/code limits | do not claim novelty from adding investment/hiring/time-to-build or another fixed-network pricing model; separate volatility objects, observe action/link margins, and test network stability under one treatment before ranking mechanisms |
| foreign-price L4 novelty | AGDDGQ2026 durable | closest-neighbor audit complete with calibration/code/identification limits | do not rank a generic foreign-price network-policy question; require identified empirical incidence or a materially different mechanism |
| foreign-demand L4 novelty | DHYNEETAL2022 metadata/access blocked | exact-title redundancy warning only | do not make technical claims, but penalize generic foreign-demand novelty until the source is accessible |
| executable/author code | RUBBO2023 bundle only | closed for L2 entry with execution limit | identify packages only for serious candidates after L2/L3; do not infer absence from zero GitHub search hits |

## Current Decision

The graph passes bounded L4 closure for the PI research-question decision.
Every candidate-changing branch has a technical disposition or explicit access
blocker, and remaining sources are conditional L5 obligations rather than
generic reasons to keep searching. Energy, several canonical nominal sources,
BLS methods, Proebsting, and most executable witnesses remain named limits that
veto affected claims. No source in this graph is a selected benchmark. The next
frontier is the PI decision, not another source-count expansion.
