# Executable Baseline Source Registry

Date: 2026-06-07

Scope:

```text
local inventory for closest executable/source baseline selection
```

This registry is not a code-readiness certificate. It records what was locally visible during the
two-hour block and what remains missing before executable baseline work can begin.

## Local Model/Code Witnesses

| witness_id | path | type | inspected status | baseline role | verdict |
| --- | --- | --- | --- | --- | --- |
| `CODE-SW2007-PFEIFER-MOD` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod` | Dynare `.mod` witness for Smets and Wouters (2007) | downloaded and header inspected after follow-up; SHA-256 recorded in sibling README | closest executable macro-backbone witness | `stored_not_run_baseline_witness` |
| `CODE-BGS-YAML-LOCAL` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml` | pydsge YAML target model | variables, macro block, bank block, QE rules, observables inspected through current and prior static alignment | target audit witness | `audit_witness_not_conceptual_baseline` |
| `CODE-BGS-PROJECTLIB-README` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_qe_bgs_readme.md` | BGS replication docs | previously registered in MS02 | runtime blocker and package requirement witness | `no_run_blocker` |
| `CODE-BGS-EST-SCRIPT` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/projectlib_bgs_estimation_script_raw.py` | Python estimation script | previously registered in MS02 | forbidden posterior/MCMC path witness | `no_run_blocker` |
| `CODE-OCCBIN-EXAMPLE` | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` | Dynare OccBin example | bind/relax equations and `occbin_constraints` inspected | method comparator only | `method_layer_not_baseline` |
| `CODE-OLD-BGS-DIAGNOSTIC-MODS` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/*/diagnostic_candidate_mod.mod` | old branch-local diagnostic Dynare candidates | file inventory found multiple branches | diagnostic history only | `not_starting_baseline` |
| `CODE-FAILED-FOUNDATION-BASELINE` | `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/baseline_model.mod` | legacy baseline model | known mandatory failed fixture context | regression fixture, not baseline | `do_not_promote` |
| `CODE-DYNAREMCP-EXAMPLES` | `examples/*/main.mod`, `examples/model_variants/*.mod` | local DynareMCP examples | file inventory only | tool fixtures, not BGS/SW/GK baselines | `not_economic_baseline` |

## Missing Or Not Locally Found

| missing_id | expected source | why it matters | local status | next action |
| --- | --- | --- | --- | --- |
| `RESOLVED-SW2007-PFEIFER-MOD` | reliable SW2007 Dynare `.mod`, Pfeifer `DSGE_mod` Smets-Wouters 2007 file | best candidate executable macro backbone | stored after user follow-up; not run | proceed to study-copy/code alignment |
| `MISSING-GK2011-GK2013-DIRECT-CODE` | direct GK2011/GK2013 author or reliable replication code | bank/QE executable graft evidence | absent in accepted MS02 registry | continue source-led derivation; code witness optional until found |
| `MISSING-BGS-PYDSGE-STACK` | `pydsge`, `grgrlib`, `econsieve`, `emcwrap` runtime stack | needed only for later target YAML runtime test | absent and now deferred | do not install until predecessor baseline and delta contract pass |

## Local Source/Paper Witnesses

| source_id | role | local evidence | status for this block |
| --- | --- | --- | --- |
| `SRC-BGS-001 / GK2013_IJCB_QE123` | primary teaching/economic foundation | accepted MS01/MS03 source rows and PI note | `primary_teaching_foundation_preserved` |
| `SRC-BGS-002 / SW2007_ECBWP722` | medium-scale macro backbone | accepted PI note and text extract; Pfeifer SW `.mod` now stored as code witness | `macro_backbone_source_ready_code_witness_stored` |
| `SRC-BGS-003 / GK2011_JME_UNCONVENTIONAL_POLICY` | bank moral-hazard lineage | accepted PI note | `lineage_source_ready` |
| `SRC-BGS-004 / BGS_PRIMARY_PAPER` | target extension | accepted PI note, Appendix C, YAML witness | `target_variation_not_baseline` |
| `SRC-BGS-005 / GI2015_OCCBIN` | OccBin method comparator | accepted PI note and local Dynare OccBin example | `method_layer_only` |
| `SRC-BGS-006 / BOEHL_STROBEL_2020_ZLB` | BGS ZLB/EnKF method lineage | accepted PI note | `method_layer_only` |
| `SRC-BGS-007 / BOEHL_2021_OBC` | pydsge/OBC computation lineage | accepted PI note | `method_layer_only` |

## Textbook And Tool Inventory

| inventory_id | local path | relevance | status |
| --- | --- | --- | --- |
| `TEXTBOOKS-LOCAL` | `.localsources/textbooks/` | Gali, Romer, Ljungqvist-Sargent, Wickens, Torres, Herbst, Villaverde, optimization notes, and related macro/DSGE support | `available_for_bridge_support_not_primary_baseline` |
| `RESEARCHASSISTANT-LOCAL` | `/home/chakwong/python/ResearchAssistant` | local-first paper ingest/parse/export tool; README inspected | `available_optional_source_inspection_aid` |

## Registry Verdict

```text
LOCAL_BASELINE_SOURCE_INVENTORY_COMPLETE_FOR_TWO_HOUR_BLOCK
SW2007_PFEIFER_MOD_WITNESS_STORED_NOT_RUN
BGS_YAML_CONFIRMED_AUDIT_WITNESS_NOT_BASELINE
OCCBIN_EXAMPLE_CONFIRMED_METHOD_LAYER_ONLY
OLD_CANDIDATE_MODS_CONFIRMED_DIAGNOSTIC_HISTORY_ONLY
```
