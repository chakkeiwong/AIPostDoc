# SW2007 `.mod` Study Copy And Code Alignment

Date: 2026-06-07

Block ID:

```text
MS00C3B_SW2007_MOD_STUDY_COPY_AND_CODE_ALIGNMENT
```

Parent package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/
```

## Purpose

Convert the selected SW2007 executable-baseline hypothesis into a concrete study-copy substrate.
This is the macro-backbone predecessor layer for BGS. It does not construct, run, or certify a BGS
model.

The active reconstruction order remains:

```text
historical predecessor forensics
-> closest executable/source baseline
-> predecessor derivations
-> controlled BGS deltas
-> candidate worlds only where predecessor+BGS mapping breaks
```

## Inputs

| input_id | source | role |
| --- | --- | --- |
| `SRC-BGS-002 / SW2007_ECBWP722` | `SW2007_ECBWP722`, text extract and PI reading note | source equation order and technical interpretation |
| `CODE-SW2007-PFEIFER-MOD` | `03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod` | stored Dynare executable macro-backbone witness, not run |
| `CODE-BGS-YAML-LOCAL` | `03_code_and_replication_sources/bgs_rnk_exo.yaml` | BGS target audit witness, not conceptual baseline |
| `FOUNDATION-GK2013` | accepted GK2013 foundation package | bank/QE mechanism source to be grafted later |

## Skeptical Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | SW2007 is used only for the nonfinancial medium-scale macro backbone; GK2013 remains necessary for bank/QE economics |
| proxy metrics | equation-row count and line-count are explanatory only; acceptance requires source/code/BGS alignment and non-claims |
| missing stop condition | stop before Dynare, pydsge, candidate generation, thesis prose, or PDF build |
| unfair comparison | the BGS YAML is compared as target witness, not used as the baseline being validated |
| hidden assumptions | the Pfeifer `.mod` is a reliable witness but not an oracle; its header discrepancy notes are binding warnings |
| stale context | this block updates the earlier "SW `.mod` missing" blocker after the file was stored locally |
| environment mismatch | no solver stack or data files are needed because the file is not run |
| artifact answerability | outputs answer how SW2007's executable macro order maps to BGS macro rows and what remains a controlled delta |

Audit verdict:

```text
PLAN_PASSES_FOR_STUDY_COPY_ONLY
NO_RUNTIME_OR_THESIS_ACTION_AUTHORIZED
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Does the stored SW2007 Pfeifer `.mod` provide a source-aligned executable macro-backbone witness usable before BGS candidate search? |
| comparator | previous state: SW2007 was source-inspected but the executable witness had not been study-copied |
| primary criterion | produce a source/code equation sequence, notation map, BGS macro alignment, header discrepancy log, and local verdict |
| veto diagnostics | BGS YAML promoted as source truth; SW `.mod` run/debugged; pydsge resumed; paper/code discrepancy ignored; bank/QE block treated as solved by SW |
| explanatory diagnostics | line anchors, variable naming map, BGS YAML line map, header warning inventory |
| non-claims | no corrected BGS model, no executable BGS `.mod`, no Dynare/pydsge validation, no empirical replication, no thesis/PDF progress |
| preserving artifacts | this directory and parent package closeout patches |

## Artifacts

| artifact | role |
| --- | --- |
| `sw2007_mod_equation_sequence.md` | source/code equation order and BGS target-line map |
| `sw2007_mod_variable_notation_map.md` | variable, shock, observable, and parameter naming map |
| `sw2007_mod_to_bgs_macro_alignment.md` | macro-block alignment and BGS delta boundaries |
| `sw2007_mod_header_discrepancy_log.md` | paper/code discrepancy and implementation-warning ledger |
| `sw2007_mod_study_copy_verdict.md` | gate verdict and next frontier |

## Local Verdict

```text
SW2007_MOD_STUDY_COPY_LOCAL_PASS_FOR_MACRO_BACKBONE_ALIGNMENT
PFEIFER_MOD_WITNESS_STORED_AND_SOURCE_ALIGNED_NOT_RUN
BGS_YAML_REMAINS_TARGET_AUDIT_WITNESS
GK_BANK_QE_GRAFT_STILL_REQUIRED
NO_BGS_CANDIDATE_MODEL_YET
```
