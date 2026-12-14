# Foundation Candidate Registry

Date: 2026-05-23
Objective-output contract: `foundation_layer`

## Registry

| candidate_id | source_type | paper_or_book_path_or_url | code_path_or_url | access_date | canonical_source_status | code_model_status | derivation_status | notation_status | mechanism_match | baseline_variation_separability | teaching_spine_score | selected_status | reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | NK/SW baseline | Smets and Wouters-style medium-scale NK model; BGS Appendix C.5 explicitly says most non-financial equations are identical to Smets-Wouters except named equations | Local BGS YAML has SW-style blocks in `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | 2026-05-23 | inspected through BGS paper/YAML witness | local YAML witness, not baseline code | partial via BGS Appendix C.5 | strong | high for real/nominal core | high | 3 | selected_primary_foundation_component | Best teaching spine for real/nominal equations already visible in BGS |
| C02 | ZLB/OBC method | Guerrieri and Iacoviello OccBin-style occasionally binding constraint method; BGS cites Boehl (2021) for OBC solution and uses max rule C.80 | No local canonical OccBin `.mod` copied into repo; didactic baseline `.mod` written here | 2026-05-23 | inspected at concept level | no verified local external code | sufficient for semantics | medium | high for ZLB layer | high | 3 | selected_primary_foundation_component | Teaches the constraint layer without running pydsge |
| C03 | Banking/QE extension | Gertler-Karadi-style intermediary incentive constraint; BGS Appendix C.3 says "As in Gertler and Karadi (2013)" for banker diversion | BGS YAML banking block is local implementation witness | 2026-05-23 | inspected through BGS paper/YAML witness | local YAML witness, not canonical code | partial through Appendix C.3/C.5 | medium | high for banking/QE channel | medium | 2 | selected_extension_foundation | Necessary extension foundation, not the no-QE baseline |
| C04 | BGS paper/YAML | `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf`; `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` | YAML and diagnostic `.mod` branches under `docs/FullRealLifeCaseStudy/05_candidate_mods/` | 2026-05-23 | primary project witness | diagnostic/project code only | partial and disputed | medium | exact project mechanism | low as baseline | 1 | selected_project_variation | BGS is the extension target, not the foundation baseline |

## Minimum Coverage Verdict

| Floor | Status | Evidence |
| --- | --- | --- |
| canonical sources inspected >= 3 | PASS | C01, C02, C03 |
| code/model sources inspected >= 2, when code is relevant | PASS_WITH_LIMITATIONS | BGS YAML and local diagnostic `.mod` portfolio inspected; canonical external `.mod` not verified |
| primary foundation selected = 1 | PASS | composite NK-ZLB foundation selected |

## Selection

The selected foundation is a composite canonical stack rather than one paper:

```text
New Keynesian real/nominal core
-> ZLB/OBC policy constraint
-> financial-intermediary/QE extension
-> BGS project variation
```

This is a foundation package, not a claim that the didactic baseline `.mod` is implementation-ready.

