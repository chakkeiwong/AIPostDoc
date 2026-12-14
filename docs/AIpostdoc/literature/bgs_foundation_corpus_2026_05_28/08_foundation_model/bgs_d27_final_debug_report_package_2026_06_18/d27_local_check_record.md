# D27 Local Check Record

Date: 2026-06-18

## Checks Run

| check | result |
| --- | --- |
| all eight finite candidate IDs appear in `final_debug_report.md` | PASS |
| `NO_FINAL_BGS_MODEL` appears in `final_debug_report.md` | PASS |
| `NO_BRANCH_TRUTH` appears in `final_debug_report.md` | PASS |
| `NO_CANDIDATE_FAMILY_PRUNING` appears in `final_debug_report.md` | PASS |
| `L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE` appears in `final_debug_report.md` | PASS |
| `candidate_family_table.tsv` has one header plus eight candidate rows | PASS |
| `evidence_map.tsv` has one header plus D17-D26 rows, including D17-D24 runtime/source evidence rows | PASS |
| D27 changed only report/package/plan/master-program artifacts, with no `.mod` or YAML edits in the D27 target set | PASS |

## Command Evidence

```text
rg -n "cand_l64a_l68a_eq8a|cand_l64a_l68a_eq8b|cand_l64a_l68b_eq8a|cand_l64a_l68b_eq8b|cand_l64b_l68a_eq8a|cand_l64b_l68a_eq8b|cand_l64b_l68b_eq8a|cand_l64b_l68b_eq8b|NO_FINAL_BGS_MODEL|NO_BRANCH_TRUTH|NO_CANDIDATE_FAMILY_PRUNING|L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE" final_debug_report.md
wc -l candidate_family_table.tsv evidence_map.tsv
git status --short -- D27 package path D27 plan master program
rg -n "D17|D18|D19|D20|D21|D22|D23|D24" evidence_map.tsv final_debug_report.md
```

Observed:

```text
candidate_family_table.tsv: 9 lines
evidence_map.tsv: 11 lines
candidate/non-claim/source-boundary labels: present
D17-D24 evidence references: present in evidence_map.tsv and final_debug_report.md
```

## Non-Claims Preserved

```text
NO_NEW_RUNTIME_IN_D27
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
