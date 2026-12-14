# Closest Known `.mod` / Code Baseline Ranking

Date: 2026-06-07

Question:

```text
What is the closest executable/source baseline path for reconstructing BGS without starting from
an ungrounded candidate search?
```

## Ranking Criteria

| criterion | meaning |
| --- | --- |
| macro backbone closeness | how close the source/code is to BGS's nonfinancial medium-scale DSGE block |
| bank/QE mechanism closeness | how close the source/code is to the distinctive BGS bank/QE mechanism |
| executable availability | whether a reliable `.mod`/code witness is locally present or easily authoritatively obtainable |
| source derivation quality | whether source equations and derivation notes are available and technically inspected |
| delta distance to BGS | how much controlled extension work remains |
| implementation risk | risk that debugging environment/code replaces model reconstruction |

Scores are qualitative:

```text
high / medium / low / missing
```

## Ranked Baseline Paths

| rank | candidate baseline path | macro closeness | bank/QE closeness | executable availability | source derivation quality | delta distance to BGS | implementation risk | verdict |
| ---: | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `SW2007 Dynare .mod backbone + GK2011/GK2013 bank/QE source-led graft` | high | high after graft | Pfeifer `Smets_Wouters_2007_45.mod` now stored locally, not run | high for inspected SW/GK papers | medium | medium if run remains deferred until study-copy | `selected_closest_executable_path_hypothesis_with_local_mod_witness` |
| 2 | `GK2013 teaching foundation + SW2007 macro extension mapping` | medium | high | direct GK2013 code missing | high | medium-high | low | `selected_primary_teaching_foundation_not_best_executable_path` |
| 3 | `BGS YAML static model as starting point` | high surface match | high surface match | local YAML present; pydsge stack missing | medium, but paper/code mismatches open | low surface distance, high conceptual risk | high | `rejected_as_conceptual_baseline_audit_witness_only` |
| 4 | `Dynare OccBin example / GI2015 method examples` | low | none | local method `.mod` present | medium for OBC method | high | medium | `method_layer_only` |
| 5 | `Stopguard300 old diagnostic branch portfolio` | varied | varied | local diagnostic `.mod` files present | varied and branch-local | unknown | high | `diagnostic_history_not_starting_baseline` |
| 6 | `DynareMCP toy/fixture .mod examples` | low | none | local | low for BGS economics | high | low | `tool_fixtures_not_baseline` |

## Selected Hypothesis

```text
closest_executable_baseline_hypothesis:
  SW2007 Dynare `.mod` macro backbone
  + GK2011/GK2013 bank/QE source-led graft
  + BGS YAML as target audit witness
  + OccBin/Boehl/pydsge as deferred method/runtime layer
```

Why this wins:

- BGS's macro block is explicitly SW/CEE-style and SW2007 has the best known `.mod` ecosystem.
- BGS's distinctive economics require GK bank/QE mechanisms; SW alone is not enough.
- GK2013 is already accepted as the primary teaching foundation, but no direct GK executable code is
  locally present.
- Starting from BGS YAML would confuse target implementation witness with conceptual baseline.
- Starting from old candidates repeats the previous failure mode: candidate search without a
  stable predecessor baseline.

## Local Evidence Limitation

```text
Follow-up source acquisition stored `Smets_Wouters_2007_45.mod` from the Pfeifer `DSGE_mod`
repository under `03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/`. The next step is not to
run Dynare. The next step is to study-copy its equation order against SW2007 and BGS, including the
file header's paper/code discrepancy notes.
```

## Non-Claims

```text
LOCAL_SW2007_MOD_WITNESS_STORED_NOT_RUN
NO_EXECUTABLE_BASELINE_RUN
NO_GK_BANK_GRAFT_IMPLEMENTED
NO_BGS_CANDIDATE_MOD_AUTHORIZED
NO_PYDSGE_RUNTIME_AUTHORIZED
```

## Ranking Verdict

```text
CLOSEST_EXECUTABLE_BASELINE_PATH_SELECTED_AS_HYPOTHESIS
SW2007_MOD_SOURCE_AVAILABLE_FOR_STUDY_COPY
BGS_YAML_DEMOTED_TO_TARGET_AUDIT_WITNESS
OLD_CANDIDATE_PORTFOLIO_DEMOTED_TO_DIAGNOSTIC_HISTORY
```
