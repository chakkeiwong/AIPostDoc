# Branch Metadata Schema

Date: 2026-06-10

Artifact class:

```text
no_run_authoring_template_schema
```

## Required Fields

Every template block must expose these fields as comment metadata, not executable model syntax.

| field | required value type | purpose |
| --- | --- | --- |
| `variant_id` | one of `VAR-BASE-C`, `VAR-L64A`, `VAR-L64B` | keeps three worlds separate |
| `candidate_id` | dossier candidate ID | traces to accepted variant dossier |
| `template_status` | `COMMENTS_ONLY_NO_RUN` | blocks executable interpretation |
| `selected_L64_branch` | one L64 branch ID or unresolved placeholder | records line-64 treatment |
| `selected_L68_branch` | one L68 branch ID | records line-68 planning branch |
| `selected_EQ8_branch` | one EQ8 branch ID | records capital-law planning branch |
| `retained_L64_alternatives` | semicolon list | prevents branch deletion |
| `retained_L68_alternatives` | semicolon list | preserves line-68 comparator |
| `retained_EQ8_alternatives` | semicolon list | preserves EQ8 comparator |
| `guard_flags` | semicolon list | keeps CBL/OBC/QE as guards, not correctness evidence |
| `quarantine_rows` | semicolon list of NRP rows | marks SDF-dependent branch rows |
| `shared_rows` | semicolon list or range | records non-line-64 rows without equations |
| `source_anchors` | semicolon list of anchor IDs | ties comments to accepted source-anchor map |
| `blocked_actions` | semicolon list | rejects `.mod`, YAML, runtime, singleton, corrected-model claims |
| `non_claims` | semicolon list | repeats no-run and no-readiness boundaries |

## Allowed Branch Values

| branch family | allowed IDs |
| --- | --- |
| L64 | `L64-A_CODE_EULER_NEGATIVE_RD_LAG`; `L64-B_PRINTED_C75_POSITIVE_RD_LAG`; `L64-C_C75_IDENTITY_TIMING_HAZARD` |
| L68 | `L68-A_BANK_HELD_KB_BB`; `L68-B_YAML_TOTAL_K_B` |
| EQ8 | `EQ8-A_BGS_SOURCE_YAML_FACTOR`; `EQ8-B_SW_PFEIFER_NO_FACTOR` |
| guards | `CBL_EXECUTABLE_CONVENTION_FLAG`; `OBC_ZLB_NO_RUN_GUARD`; `QE_OBSERVABLE_MEASUREMENT_FLAG` |

## Parseability Boundary

The schema forbids executable declarations, command lines, calibration assignments, YAML key-value
blocks, or model equations. A valid template block can be copied into a future authoring tool only
as comment metadata.

Failure labels:

```text
template_schema_became_executable
variant_id_missing_from_template_block
line64_branch_collapsed_in_template_schema
retained_comparator_branch_missing
source_anchor_missing_from_comment_block
blocked_action_missing_from_template_block
```
