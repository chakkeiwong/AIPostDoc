# BGS Canonical Source Registry

Date: 2026-05-30
Micro-step: `MS01 source registry`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
This source registry is not a literature review.
This source registry is not full foundation readiness.
This source registry is not benchmark completion.
This source registry is not thesis progress.
This source registry is not product-capability evidence.
Certification scope: MS01 local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This file is a source substrate index. It records technically inspected source locations that can
feed `MS04 source_equation_inventory`, `MS05 source_grounded_notation_contract`, and `MS06
derivation_obligation_ledger`. It does not count any paper as read unless the row points to an
accepted PI-style technical reading note or an explicit blocker/defer status.

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS foundation substrate |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Date | 2026-05-30 |
| Objective-output contract | `foundation_layer` |
| Review artifact | `09_reviews/ms01_source_registry_gate.md` |
| Review target | `bgs_step0_ms01_source_registry_review` |
| Foundation substrate block status | `MS01_local_prerequisite_only` |
| Certification scope | `local_prerequisite_only` |
| Blocked downstream targets | literature-review prose; foundation prose; model reconstruction; thesis synthesis; Snapshot authorization; benchmark-completion claims; product-capability claims |
| Required next frontier | `MS02_code_registry_or_precise_no_run_certificate` |
| Step 0 status inherited | `STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` |

## Canonical Source Rows

| source_id | citation_or_path | source_type | exact_technical_locations_inspected | model_family | mechanism_covered | derivation_material_present | notation_material_present | code_link_or_code_source_id | primary_candidate_status | inspection_notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `SRC-BGS-001` | `GK2013_IJCB_QE123`; `01_primary_foundation_candidates/gertler_karadi_2013_qe_1_2_3.pdf`; PI note `05_pi_reading_notes/gk2013_ijcb_qe123_pi_reading_note.md` | paper | Household eqs. (1)-(4), text lines 343-439; bank asset returns, balance sheet, net worth, objective, incentive, SDF, FOCs, and leverage eqs. (5)-(18), lines 441-739; central bank LSAP/private-security/government-bond purchases eqs. (19)-(22), lines 773-917; household direct holdings eqs. (23)-(25), lines 921-1050; production, capital, retail, government, Taylor/Fisher, LSAP processes, resource, and market clearing eqs. (29)-(45), lines 1179-1493. | GK New Keynesian macro-finance/QE | Primary economic benchmark: bank incentive constraint, net worth, two-asset LSAPs, private-security and long-bond excess returns, limits to arbitrage. | yes | yes | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY`; static extension links `ALIGN-002` through `ALIGN-022` | `primary_foundation` | Selected in `08_foundation_model/primary_benchmark_model_choice.md`; controls first benchmark derivation. |
| `SRC-BGS-002` | `SW2007_ECBWP722`; `01_primary_foundation_candidates/smets_wouters_2007_ecbwp722.pdf`; PI note `05_pi_reading_notes/sw2007_ecbwp722_pi_reading_note.md` | paper | Linearized model eqs. (1)-(14), lines 344-687; measurement eq. (15), lines 712-747; appendix household, firm, price-setting, wage-setting, and equilibrium conditions, lines 4797-5775. | SW medium-scale DSGE | Macro backbone: habit, investment adjustment, utilization, price and wage rigidities, seven shocks, measurement equations. | yes | yes | BGS YAML static links `ALIGN-008`, `ALIGN-014`, `ALIGN-016`, `ALIGN-017`, `ALIGN-020`, `ALIGN-021`, `ALIGN-022` | `extension_foundation` | Necessary macro chassis but not sufficient primary foundation because it lacks banks, QE, long bonds, and OBC/ZLB solution. |
| `SRC-BGS-003` | `GK2011_JME_UNCONVENTIONAL_POLICY`; `01_primary_foundation_candidates/gertler_karadi_2011_jme_unconventional_monetary_policy.pdf`; PI note `05_pi_reading_notes/gk2011_jme_unconventional_policy_pi_reading_note.md` | paper | Household eqs. (1)-(4), lines 163-233; intermediary balance sheet, net worth, objective, incentive, value, leverage, and aggregate asset demand eqs. (5)-(18), lines 234-428; credit policy eqs. (19)-(20), lines 429-487; production/capital/retail/resource/government/Taylor/credit-policy eqs. (21)-(39), lines 488-750; ZLB experiment discussion lines 1527-1722. | GK bank moral-hazard lineage | Mechanism ancestor: bank net worth, incentive constraint, credit policy, central bank intermediation. | yes | yes | no direct GK2011 code; BGS static links `ALIGN-003`, `ALIGN-010`, `ALIGN-012` | `extension_foundation_lineage` | Corrects the MS00A wrong-paper row `GK2011_NBER_W15275`, which must not count as GK2011 evidence. |
| `SRC-BGS-004` | `BGS_PRIMARY_PAPER`; `00_seed_papers/bgs_qe_primary.pdf`; PI note `05_pi_reading_notes/bgs_primary_paper_pi_reading_note.md` | project paper / target extension | Main model-composition claim lines 208-233; Appendix C composition lines 2235-2240; household C.1-C.6, lines 2241-2327; bank block C.22-C.38, lines 2671-2853; policy C.39-C.43, lines 2854-2924; linearized equilibrium C.52-C.96, lines 2973-3317; endogenous QE extension I.1-I.2, lines 3820-3862. | BGS target composite model | Project variation: GK/SW model with ZLB/OBC estimation, QE observables, liquidity injections, and BGS-specific shock/observable system. | yes | yes | `BGS_MODEL_YAML`, `BGS_PROJECTLIB_README`, `BGS_PROJECTLIB_ESTIMATION_SCRIPT`; static links `ALIGN-001` through `ALIGN-029` | `project_variation_not_primary` | BGS is the target lane and mapping source, not the canonical primary foundation. |
| `SRC-BGS-005` | `GI2015_OCCBIN`; `01_primary_foundation_candidates/guerrieri_iacoviello_2015_occbin.pdf`; PI note `05_pi_reading_notes/gi2015_occbin_pi_reading_note.md` | method paper | Generic two-regime OBC setup, lines 107-247; M1/M2 systems and solution functions, lines 121-182; guess-and-verify algorithm, lines 183-247; NK ZLB household, firm, and policy equations (15)-(24), lines 1124-1249 and 1457-1477. | OccBin/OBC method | Method comparator for ZLB/OBC solution discipline. | partial | partial | `OCCBIN_TOOLKIT_PAGE`, `DYNARE_OCCBIN_EXAMPLE_MOD`; static link `ALIGN-026` | `method_layer_only` | Not an economic benchmark for BGS; supports no-run method alignment and future executable comparison only. |
| `SRC-BGS-006` | `BOEHL_STROBEL_2020_ZLB`; `01_primary_foundation_candidates/boehl_strobel_2020_us_business_cycle_zlb.pdf`; PI note `05_pi_reading_notes/boehl_strobel_2020_zlb_pi_reading_note.md` | method/inference paper | OBC/ZLB state representation eqs. (6)-(8), lines 459-487; EnKF update eq. (9), lines 488-515; DE-MCMC discussion lines 535-559; Appendix A.1-A.2 equations (18)-(38), lines 2944-3285. | BGS ZLB nonlinear Bayesian method lineage | Closed-form ZLB spell method, EnKF likelihood, smoothing/path adjustment, and posterior-sampling method context. | partial | partial | `BGS_PROJECTLIB_README`, `BGS_PROJECTLIB_ESTIMATION_SCRIPT`; static links `ALIGN-027`, `ALIGN-028`, `ALIGN-029` | `method_layer_only` | Does not authorize likelihood, posterior, MCMC, HMC, or long runs. |
| `SRC-BGS-007` | `BOEHL_2021_OBC`; `01_primary_foundation_candidates/boehl_2021_efficient_solution_obc.pdf`; PI note `05_pi_reading_notes/boehl_2021_obc_pi_reading_note.md` | method/computation paper | Generic OBC model eqs. (1)-(10), lines 180-330; closed-form conditional solution eqs. (11)-(18), lines 331-434; spell-duration/equilibrium conditions eqs. (19)-(21), lines 437-537; benchmark method discussion lines 656-688 and 742-825. | Boehl OBC computation | Efficient closed-form OBC computation and equilibrium-selection assumptions for BGS/pydsge method layer. | partial | partial | `BGS_PROJECTLIB_README`, `BGS_PROJECTLIB_ESTIMATION_SCRIPT`; static link `ALIGN-027` | `method_layer_only` | Method/computation source only; cannot displace GK2013/SW economic sources. |

## Deferred, Blocked, Or Non-Counted Rows

| source_id | status | reason | allowed future use |
| --- | --- | --- | --- |
| `GK2011_NBER_W15275` | `wrong_paper_misfetch_do_not_count` | MS00B identified this as the wrong paper. | Audit evidence only. |
| `BGG1999_FINANCIAL_ACCELERATOR` | `source_quality_blocker` | Local text extract is unusable/scanned-like. | May be added after PDF image inspection or better text source. |
| `CEE2005_NOMINAL_RIGIDITIES` | `include_limited_not_ms01_counted` | Useful SW lineage source but no accepted PI note in the active MS00C set. | Add to MS04 only after technical-inspection row is accepted. |
| `CCF2012_LSAP` | `include_limited_not_ms01_counted` | QE comparator, not required for primary foundation registry pass. | Add comparator rows if MS04/MS06 needs them. |
| `CFP2017_TARGET_LONG_RATES` | `include_limited_not_ms01_counted` | Long-rate/QE comparator, not required for primary foundation registry pass. | Add comparator rows if proposal/literature review needs them. |
| `WOODFORD1998_PUBLIC_DEBT_PRICE_LEVEL` | `include_limited_not_ms01_counted` | Long-bond/public-debt reference, not yet PI-note accepted. | Add when bond construction requires direct source grounding. |
| `SIMS_WU_2019_TOOLKIT` | `defer_verify_exact` | Exact Sims-Wu closure remains deferred unless endogenous QE becomes central. | Add after exact source closure/technical reading. |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | ---: | --- | --- |
| canonical or extension sources technically inspected >= 3 | 7 | PASS | `SRC-BGS-001` through `SRC-BGS-007` each links to accepted MS00C PI note. |
| rows with exact technical locations = 100% | 7/7 | PASS | Each counted row names equations, sections, lines, appendices, or code-alignment IDs. |
| broad-family-only rows = 0 | 0 | PASS | No counted row is title/abstract/family-only. |
| counted rows map to accepted PI note or explicit technical-inspection artifact | 7/7 | PASS | `05_pi_reading_notes/*.md`; MS00C review accepted in `09_reviews/ms00c_claude_review_rounds/ms00c_round_03_accept.md`. |
| downstream MS04/MS05/MS06 target fields populated or explicitly pending | 7/7 | PASS | Downstream links table below. |
| BGS target not promoted to primary foundation | 1/1 | PASS | `SRC-BGS-004` status is `project_variation_not_primary`. |

## Downstream Substrate Links

| source_id | expected_source_equation_inventory_rows | expected_notation_contract_rows | expected_derivation_obligation_rows | downstream_status |
| --- | ---: | ---: | ---: | --- |
| `SRC-BGS-001` | 45+ GK2013 benchmark rows, starting from DU-003 through DU-045 | high | high | required primary source for MS04-MS06 |
| `SRC-BGS-002` | 9+ SW macro backbone rows, starting from DU-046 through DU-054 | high | medium | required extension source for MS04-MS06 |
| `SRC-BGS-003` | 2+ GK2011 lineage rows, starting from DU-055 through DU-056 | medium | medium | lineage source for MS04-MS06 |
| `SRC-BGS-004` | 8+ BGS target-mapping rows, starting from DU-001, DU-002, and DU-057 through DU-063 | high | high | project variation and YAML/paper alignment source |
| `SRC-BGS-005` | 1+ OBC comparator row, starting from DU-064 | medium | low | method source, include only where solution alignment needs it |
| `SRC-BGS-006` | 2+ ZLB/EnKF method rows, starting from DU-065 through DU-066 | medium | low | method/no-run alignment source |
| `SRC-BGS-007` | 1+ OBC computation row, starting from DU-067 | medium | low | method/no-run alignment source |

## MS01 Verdict

```text
MS01_SOURCE_REGISTRY_LOCAL_PREREQUISITE_READY_FOR_REVIEW
```

This local verdict does not authorize `MS02` until Claude review accepts this micro-step. Even if
review accepts, the certification scope remains:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```
