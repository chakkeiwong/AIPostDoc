# Scholarly Exposition Review Template

Target class: `scholarly_exposition_review`

Artifact under review:

Benchmark lane:

Intended reader:

## Review Boundary

This review asks whether the artifact teaches the model or thesis argument to a human reader. It
does not certify audit grounding unless paired with `audit_grounding_review`.

## Reader-Facing Criteria

| criterion | pass condition | verdict | evidence |
| --- | --- | --- | --- |
| motivation | reader understands why the model/topic matters | | |
| model introduction | baseline model is introduced before project variants | | |
| notation | symbols are introduced naturally before use | | |
| derivation readability | algebra is explained, not merely listed | | |
| economic interpretation | equations are connected to mechanisms | | |
| source use | citations support exposition without becoming metadata blocks | | |
| layer hygiene | raw audit metadata is absent from main prose | | |
| benchmark relevance | artifact improves reusable AI-PostDoc behavior | | |

## Negative Controls

| failure mode | present? | evidence |
| --- | --- | --- |
| `metadata_polluted_reader_facing_prose` | | |
| `audit_compliance_without_scholarly_authorship` | | |
| `no_textbook_style_model_introduction` | | |
| `foundation_substrate_not_transformed_into_exposition` | | |
| `local_BGS_repair_displaced_master_program_objective` | | |

## Verdict

```text
ACCEPT | REJECT
```

Required repairs:

What this review does not certify:

