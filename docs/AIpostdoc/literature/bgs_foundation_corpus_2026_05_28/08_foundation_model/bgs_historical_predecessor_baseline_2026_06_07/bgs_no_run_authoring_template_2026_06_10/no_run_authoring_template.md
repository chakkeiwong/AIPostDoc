# No-Run Authoring Template

Date: 2026-06-10

Artifact class:

```text
comments_only_no_run_authoring_template
```

This file is intentionally non-executable. Blocks are formatted as comments for a future authoring
surface, but the file itself is markdown and must not be renamed or interpreted as a model file.

## Template Block: VAR-BASE-C

```text
COMMENT_BLOCK_START BGS_NO_RUN_TEMPLATE
variant_id: VAR-BASE-C
candidate_id: BGS-NR-CAND-20260610-L64C-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG
template_status: COMMENTS_ONLY_NO_RUN
selected_L64_branch: L64-C_C75_IDENTITY_TIMING_HAZARD
selected_L68_branch: L68-A_BANK_HELD_KB_BB
selected_EQ8_branch: EQ8-A_BGS_SOURCE_YAML_FACTOR
retained_L64_alternatives: L64-A_CODE_EULER_NEGATIVE_RD_LAG; L64-B_PRINTED_C75_POSITIVE_RD_LAG
retained_L68_alternatives: L68-B_YAML_TOTAL_K_B
retained_EQ8_alternatives: EQ8-B_SW_PFEIFER_NO_FACTOR
guard_flags: CBL_EXECUTABLE_CONVENTION_FLAG; OBC_ZLB_NO_RUN_GUARD; QE_OBSERVABLE_MEASUREMENT_FLAG
quarantine_rows: NRP-012; NRP-013; NRP-014; NRP-015A; NRP-015B; NRP-015C
selected_line64_row: NRP-015C
retained_line64_rows: NRP-015A; NRP-015B
source_anchors: ROW-PLAN-V1; PROTOCOL-R2; VAR-MATRIX; QUARANTINE; SPINE-V1; BGS-NODE-L64-C75-SIGN; BGS-NODE-L68-C77-ASSET-BASE; BGS-NODE-EQ8-CAPITAL-LAW
blocked_actions: NO_MOD_FILE; NO_YAML_EDIT; NO_DYNARE_RUN; NO_PYDSGE_RUN; NO_SINGLETON_BGS_MODEL; NO_CORRECTED_MODEL
non_claims: NO_BGS_CORRECTNESS; NO_EXECUTABLE_BGS_MOD; NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM; NO_PRODUCT_CAPABILITY_CLAIM
variant_note: conservative baseline placeholder; refuses to choose a line-64 sign
COMMENT_BLOCK_END BGS_NO_RUN_TEMPLATE
```

## Template Block: VAR-L64A

```text
COMMENT_BLOCK_START BGS_NO_RUN_TEMPLATE
variant_id: VAR-L64A
candidate_id: BGS-NR-CAND-20260610-L64A-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG
template_status: COMMENTS_ONLY_NO_RUN
selected_L64_branch: L64-A_CODE_EULER_NEGATIVE_RD_LAG
selected_L68_branch: L68-A_BANK_HELD_KB_BB
selected_EQ8_branch: EQ8-A_BGS_SOURCE_YAML_FACTOR
retained_L64_alternatives: L64-B_PRINTED_C75_POSITIVE_RD_LAG; L64-C_C75_IDENTITY_TIMING_HAZARD
retained_L68_alternatives: L68-B_YAML_TOTAL_K_B
retained_EQ8_alternatives: EQ8-B_SW_PFEIFER_NO_FACTOR
guard_flags: CBL_EXECUTABLE_CONVENTION_FLAG; OBC_ZLB_NO_RUN_GUARD; QE_OBSERVABLE_MEASUREMENT_FLAG
quarantine_rows: NRP-012; NRP-013; NRP-014; NRP-015A; NRP-015B; NRP-015C
selected_line64_row: NRP-015A
retained_line64_rows: NRP-015B; NRP-015C
source_anchors: ROW-PLAN-V1; PROTOCOL-R2; VAR-MATRIX; QUARANTINE; SPINE-V1; BGS-NODE-L64-C75-SIGN; BGS-NODE-L68-C77-ASSET-BASE; BGS-NODE-EQ8-CAPITAL-LAW
blocked_actions: NO_MOD_FILE; NO_YAML_EDIT; NO_DYNARE_RUN; NO_PYDSGE_RUN; NO_SINGLETON_BGS_MODEL; NO_CORRECTED_MODEL
non_claims: NO_BGS_CORRECTNESS; NO_EXECUTABLE_BGS_MOD; NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM; NO_PRODUCT_CAPABILITY_CLAIM
variant_note: leading no-run line-64 hypothesis; uncertified stress world
COMMENT_BLOCK_END BGS_NO_RUN_TEMPLATE
```

## Template Block: VAR-L64B

```text
COMMENT_BLOCK_START BGS_NO_RUN_TEMPLATE
variant_id: VAR-L64B
candidate_id: BGS-NR-CAND-20260610-L64B-L68A-EQ8A-CBLFLAG-OBCGUARD-QEFLAG
template_status: COMMENTS_ONLY_NO_RUN
selected_L64_branch: L64-B_PRINTED_C75_POSITIVE_RD_LAG
selected_L68_branch: L68-A_BANK_HELD_KB_BB
selected_EQ8_branch: EQ8-A_BGS_SOURCE_YAML_FACTOR
retained_L64_alternatives: L64-A_CODE_EULER_NEGATIVE_RD_LAG; L64-C_C75_IDENTITY_TIMING_HAZARD
retained_L68_alternatives: L68-B_YAML_TOTAL_K_B
retained_EQ8_alternatives: EQ8-B_SW_PFEIFER_NO_FACTOR
guard_flags: CBL_EXECUTABLE_CONVENTION_FLAG; OBC_ZLB_NO_RUN_GUARD; QE_OBSERVABLE_MEASUREMENT_FLAG
quarantine_rows: NRP-012; NRP-013; NRP-014; NRP-015A; NRP-015B; NRP-015C
selected_line64_row: NRP-015B
retained_line64_rows: NRP-015A; NRP-015C
source_anchors: ROW-PLAN-V1; PROTOCOL-R2; VAR-MATRIX; QUARANTINE; SPINE-V1; BGS-NODE-L64-C75-SIGN; BGS-NODE-L68-C77-ASSET-BASE; BGS-NODE-EQ8-CAPITAL-LAW
blocked_actions: NO_MOD_FILE; NO_YAML_EDIT; NO_DYNARE_RUN; NO_PYDSGE_RUN; NO_SINGLETON_BGS_MODEL; NO_CORRECTED_MODEL
non_claims: NO_BGS_CORRECTNESS; NO_EXECUTABLE_BGS_MOD; NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM; NO_PRODUCT_CAPABILITY_CLAIM
variant_note: printed-source line-64 stress world; not certification
COMMENT_BLOCK_END BGS_NO_RUN_TEMPLATE
```

## Shared Template Notes

Rows `NRP-001` to `NRP-011` and `NRP-016` to `NRP-029` remain comment-only row anchors. The
line-64 quarantine zone is `NRP-012` to `NRP-015C`. Retained comparators `L68-B_YAML_TOTAL_K_B`
and `EQ8-B_SW_PFEIFER_NO_FACTOR` must remain visible in every future authoring surface.

This file must fail review if it is treated as:

```text
the BGS model
a corrected BGS model
an executable model file
runtime validation
YAML edit authorization
thesis progress
product capability
```
