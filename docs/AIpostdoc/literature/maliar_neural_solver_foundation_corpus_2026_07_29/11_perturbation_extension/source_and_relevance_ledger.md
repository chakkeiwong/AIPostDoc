# Perturbation Source And Relevance Ledger

Date: 2026-07-31

Technical claims in the revised survey use the full-text rows below.  Identity-
only rows may establish that a method or paper exists, but not its equations,
accuracy, convergence, or implementation.  Search-provider rank and citation
count are nomination signals only.

## Full-Text Technical Sources

| Source | Stable identity | Local file | Role | Technical sections inspected | Boundary |
| --- | --- | --- | --- | --- | --- |
| Schmitt-Grohe and Uribe (2004) | DOI `10.1016/S0165-1889(03)00043-5` | `01_primary_sources/schmitt_grohe_uribe_2004_second_order.pdf` | first/second-order foundation | model, derivation, theorem, higher-order recursion, applications | local Taylor result, not global accuracy |
| Kim, Kim, Schaumburg, and Sims (2008) | DOI `10.1016/j.jedc.2008.02.003`; Fed paper `10.17016/FEDS.2003.61` | `01_primary_sources/kim_kim_schaumburg_sims_2008_second_order_pruning_wp.pdf` | second-order simulation and pruning | derivation, simulation rule, examples, welfare/moment use | pruning controls recursive order mixing; it does not repair Taylor truncation |
| Andreasen, Fernandez-Villaverde, and Rubio-Ramirez (2018) | DOI `10.1093/restud/rdx037`; NBER `w18983` | `01_primary_sources/andreasen_fernandez_villaverde_rubio_ramirez_pruned_state_space_wp.pdf` | general pruned state-space theory | arbitrary-order construction, stability and moments, empirical application, appendices | stable moments under conditions are not global policy accuracy |
| Den Haan and De Wind (2012) | DOI `10.1016/j.jedc.2012.05.001` | `01_primary_sources/den_haan_de_wind_2012_stable_perturbation_wp.pdf` | nonlinear stable modifications | pathology examples, alternative approximations, quantitative comparisons, appendices | qualitative nonlinear shape and stability can coexist with quantitative error |
| Blasques and Nientker (2019 working paper) | DOI `10.2139/ssrn.3329200` | `01_primary_sources/blasques_nientker_transformed_perturbation_wp.pdf` | transformed polynomial basis | construction, stability/ergodicity theory, convergence propositions, two applications, proofs | tuning the decay parameter and strong assumptions remain material |
| Coeurdacier, Rey, and Winant (2011) | DOI `10.1257/aer.101.3.398`; NBER `w15676` | `01_primary_sources/coeurdacier_rey_winant_risky_steady_state_wp.pdf` | risk-adjusted expansion center | definition, portfolio example, approximation sequence, comparison | a risky steady state is a local center, not an ergodic-distribution solution |
| Ajevskis (2017; arXiv version 2015) | DOI `10.1515/snde-2016-0065`; arXiv `1506.02522` | `01_primary_sources/ajevskis_2017_semiglobal_deterministic_path.pdf` | deterministic-path/semi-global perturbation | time-varying expansion, first/second order, terminal conditions, applications, appendices | global in states only conditional on a global deterministic path; local in shock scale |
| Levintal (2018) | DOI `10.1111/iere.12306` | `01_primary_sources/levintal_2018_taylor_projection.pdf` | Taylor projection/local residual jet | residual-derivative system, theorem, algorithms, multi-country application, appendices | a solution at any chosen center remains local at each center |
| Levintal companion material | author-hosted archive and user guide | `01_primary_sources/levintal_taylor_projection_code_archive.zip`; `01_primary_sources/levintal_2018_taylor_projection_user_guide.pdf` | official implementation witness | toolbox structure, examples, required software | code is not a mathematical oracle and was not executed |
| Andreasen and Kronborg (2022) | DOI `10.3982/QE1102` | `01_primary_sources/andreasen_kronborg_2022_extended_perturbation.pdf` | nonlinear certainty-equivalent extended path plus local stochastic correction | decomposition, stability analysis and damping, NK/Calvo and smooth modified-ZLB applications, appendices | not a generic bounded-output transform; the ZLB example changes to a stated smooth rule; valid 531 KB journal PDF, while a separate 5.5 KB HTML file was rejected |
| Guerrieri and Iacoviello (2015) | DOI `10.1016/j.jmoneco.2014.08.005` | `01_primary_sources/guerrieri_iacoviello_2015_occbin.pdf` | occasionally binding regimes | piecewise-linear algorithm, simple example, RBC and ZLB comparisons | concatenated local regimes omit within-regime precautionary nonlinearities |
| Bhandari, Bourany, Evans, and Golosov (2023) | NBER `w31744`, DOI `10.3386/w31744` | `01_primary_sources/bhandari_bourany_evans_golosov_2023_ha_perturbation.pdf` | distributional/directional perturbation | directional derivatives, HA propositions, implementation, applications, proofs | explicitly local near the invariant distribution and small aggregate shocks |

## Access-Limited Or Supporting Identities

| Source | Identity | Relevance | Status and permitted use |
| --- | --- | --- | --- |
| Fernandez-Villaverde and Rubio-Ramirez (2006) | DOI `10.1016/j.jedc.2005.07.009` | variable transformations and accuracy | identity and scope only; no uninspected technical detail |
| Lombardo (2010 working paper) | DOI `10.2139/ssrn.1699759` | series-expansion formulation | identity and scope only |
| Levintal (2017) | DOI `10.1016/j.jedc.2017.04.007` | fifth-order implementation | identity, order, and stated purpose only |
| Reiter (2009) | DOI `10.1016/j.jedc.2008.08.010` | projection for the stationary distribution plus perturbation in aggregate risk | licensed UPF route repeatedly terminated during transfer; identity and abstract-supported scope only |
| Bayer and Luetticke (2020) | DOI `10.3982/QE1243` | sparse representation plus SGU perturbation for many idiosyncratic states | open-access server certificate expired and Wiley route returned 403; abstract-supported scope only |
| Foerster et al. (2016) | DOI `10.3982/QE596` | Markov-switching perturbation | open-access Wiley route returned 403 and a central-bank legacy URL returned HTML; identity and abstract-supported scope only |
| Chen and Fowler (2016) | DOI `10.1007/s10614-015-9529-0` | hybrid perturbation-projection | publisher route access-limited; identity and title-level placement only |

The valid full-text papers above provide at least one technically inspected
representative for every argument-bearing family.  An access-limited paper is
not used for a theorem, derivation, performance ranking, or local implementation
claim.

## Explicitly Irrelevant Or Supporting-Only Search Families

| Search family | Disposition | Reason |
| --- | --- | --- |
| molecular, quantum, chemical, and density-functional perturbation | `IRRELEVANT_TO_SURVEY` | different mathematical objects and no recursive economic-equilibrium bridge |
| fluid, rogue-wave, orbital, structural, geophysical, and electrical perturbation | `IRRELEVANT_TO_SURVEY` | engineering/physical applications do not solve an economic policy-function fixed point |
| genetics, epidemiology, and biological perturbation | `IRRELEVANT_TO_SURVEY` | intervention terminology, not the DSGE Taylor construction |
| generic Markov switching, mixture models, and nonlinear filtering | `IRRELEVANT_TO_SOLUTION_METHOD` | relevant only when the paper derives an equilibrium perturbation method; filtering alone is downstream inference |
| generic neural-network perturbation, adversarial perturbation, and sensitivity training | `IRRELEVANT_TO_SURVEY` | “perturbation” denotes input attacks or robustness, not local economic solution theory |
| mixture-of-experts and neural distillation | `SUPPORTING_ONLY` | may motivate gating or teacher use but supplies no direct dynamic-economic solver evidence |
| PINN adaptive sampling | `SUPPORTING_ONLY` | may motivate residual-selected points but does not validate perturbation-to-neural training in economics |
| polynomial chaos and Volterra series | `SUPPORTING_ONLY_NOT_USED` | possible mathematical analogies were not needed for the current economic derivation |
| econometric perturbation analysis without a model-solution algorithm | `IRRELEVANT_TO_SOLUTION_METHOD` | changes statistical sensitivity, not the equilibrium policy approximation |
| papers only estimating an already perturbed state-space model | `DOWNSTREAM_ONLY` | relevant to consequences of stability but not to widening the solution domain |

These dispositions apply to the broad false-positive families preserved in the
three ResearchAssistant provider bundles.  They are not claims that every future
paper in a field is irrelevant; a new paper with a concrete inspected bridge must
be reclassified on its own evidence.
