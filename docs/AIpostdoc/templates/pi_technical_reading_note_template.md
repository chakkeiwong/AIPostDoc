# PI-Style Technical Reading Note Template

Target class: `PI_style_technical_reading_notes_review`

Verdict:

```text
PASS | BLOCK
```

## Source Identity

```text
source_id:
title:
authors:
year:
local_path_or_stable_access_record:
reading_status: unread | partial | technically_read | blocked
```

## Required Technical Reading Fields

```text
research_question:
model_primitives:
household_block:
firm_or_intermediary_block:
policy_block:
constraints_and_timing:
state_variables_and_controls:
shock_processes:
solution_or_inference_method:
main_equations_read:
appendix_equations_read_or_not_applicable:
what_the_paper_claims_or_proves:
what_follows_by_derivation_for_this_project:
what_remains_empirical_or_unchecked:
mapping_to_project_or_foundation:
code_or_replication_evidence:
open_questions_or_blockers:
```

## Hard Rejections

Reject as `paper_reading_not_technical` if the note relies on:

- title, abstract, introduction, conclusion, or bibliography only;
- paper-family summary;
- selected equation anchors without the surrounding model argument;
- no appendix status for appendix-dependent equations;
- no solution/inference-method inspection when method claims matter;
- no separation between paper claims, derivable consequences, and unchecked empirical claims.

This note does not certify thesis progress by itself.
