# EQ8 Witness Comparison Table

Date: 2026-06-10

Artifact class:

```text
eq8_witness_comparison_table
```

## Comparison

| comparison row | BGS source/YAML witness | SW/Pfeifer code witness | diagnostic/history witness | consequence |
| --- | --- | --- | --- | --- |
| investment-shock coefficient | BGS C.59 plus YAML lines 45/104 include the `(1+betabar*gamma)` factor | SW/Pfeifer header/code records no-factor implementation | static diagnostic shows no-factor branch has a source-static residual against BGS C.59/YAML | BGS source-static branch favored; SW comparator retained |
| flexible/sticky consistency | BGS YAML sticky and flex rows both include the factor | SW/Pfeifer sticky and flex code both omit the factor | SW-BGS macro alignment flags this as active branch | branch is systematic in both blocks |
| executable comparator | BGS source/YAML witness is target-side, not executable proof | SW/Pfeifer code is a real executable macro-backbone witness | historical badge boundary blocks implementation-ready `.mod` promotion | keep comparator without runtime promotion |
| real-side coefficient traceability | BGS/YAML target coefficient appears in SG300 source map and algebra note | SW comparator remains a warning | primitive proof remains blocked in SG300 badge boundary | documentation improves; primitive/model proof does not |
| readiness implication | source-static planning evidence | SW executable comparator evidence | no-runtime static/historical evidence only | no `.mod`, YAML edit, runtime, empirical, or corrected-model authorization |

## Branch Evidence Matrix

| branch_id | supporting witnesses | contradicting or limiting witnesses | current status |
| --- | --- | --- | --- |
| `EQ8-A_BGS_SOURCE_YAML_FACTOR` | `EQ8W-BGS-C59`; `EQ8W-BGS-YAML-L45`; `EQ8W-BGS-YAML-L104`; `EQ8W-STATIC-DIAG-001`; `EQ8W-SG300-SOURCE-MAP`; `EQ8W-SG300-ALGEBRA` | SW/Pfeifer executable witness omits the factor; primitive/full model proof remains blocked | source-favored no-run BGS target branch |
| `EQ8-B_SW_PFEIFER_NO_FACTOR` | `EQ8W-SW-HDR`; `EQ8W-SW-CODE-STICKY`; `EQ8W-SW-CODE-FLEX`; `EQ8W-AMB-LEDGER` | BGS C.59/YAML include the factor; static diagnostic marks source-static residual against BGS target | retained SW executable comparator |

## Witness Table Verdict

```text
EQ8_WITNESS_COMPARISON_COMPLETE_FOR_LOCAL_NO_RUN_SCOPE
EQ8_A_SOURCE_FAVORED_FOR_BGS_TARGET_PLANNING_ONLY
EQ8_B_RETAINED_AS_SW_EXECUTABLE_COMPARATOR
NO_SW_CODE_BUG_CLAIM
NO_EQ8_EXECUTABLE_CERTIFICATION
```
