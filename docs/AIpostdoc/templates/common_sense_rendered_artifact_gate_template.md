# Common-Sense Rendered-Artifact Review Gate Template

Gate status:

```text
PENDING | PASS | BLOCK
```

Rendered artifact:

```text
<rendered_artifact_path>
```

Artifact class:

```text
<proposal | thesis_chapter | foundation_exposition | benchmark_report | product_design | other>
```

Core rule:

```text
A document is not reader-facing if it requires governance history to understand why it exists.
```

## Gate Position

This gate runs after Phase 0.5 and after the rendered artifact exists, but before:

- governance compliance review;
- technical traceability review;
- approval probability;
- proposal/thesis/product acceptance;
- implementation readiness;
- production readiness;
- product-capability claims.

For proposal-class front-door artifacts, a `PASS` here is only the comprehension floor. The next
required gate is:

```text
persuasive_proposal_reader_pull_review
```

## Required Inputs

| input | path/status |
| --- | --- |
| rendered artifact |  |
| fresh-agent isolation protocol |  |
| persona prompts |  |
| persona review outputs |  |
| aggregation artifact |  |

## Required Persona Outputs

| persona | prompt path | output path | verdict |
| --- | --- | --- | --- |
| educated outsider |  |  |  |
| technical colleague |  |  |  |
| skeptical panel reviewer |  |  |  |
| builder / implementer |  |  |  |
| hostile common-sense reviewer |  |  |  |

## Required Tests

| test | PASS/BLOCK | evidence |
| --- | --- | --- |
| Retell Test |  |  |
| Purpose Test |  |  |
| Page-Proportion Test |  |  |
| Decision Test |  |  |
| First-Action Test, when applicable |  |  |
| Product-Substance Test, when applicable |  |  |
| Two-Minute Memory Test |  |  |
| Confusion Ledger |  |  |
| Filename/Internal-Artifact Confusion |  |  |
| Negative-Emotion Scan |  |  |
| No-Rescue Rule |  |  |
| Persona Disagreement Rule |  |  |
| Common-Sense Veto |  |  |

## Hard Blocks

The gate blocks if any target-reader or persona review reports:

```text
purpose_not_understood
achievement_target_unclear
filenames_confuse_reader
internal_artifacts_substitute_for_explanation
handwavy_product_substance
governance_theater_without_product
negative_emotion_drives_rejection
```

## Final Verdict

```text
PASS | BLOCK
```

If `BLOCK`, the required next action is:

```text
same_artifact_reader_facing_repair
```

If the artifact is proposal-class and the block includes actual target-reader rejection for unclear
purpose, confusing filenames/internal artifacts, unclear achievement target, handwavy substance, or
governance-without-product feeling, generic repair is forbidden. The required next action is:

```text
SAME_PROPOSAL_PRODUCT_FIRST_REWRITE_AFTER_ACTUAL_READER_FAILURE
```

If `PASS` and the artifact class is proposal-like, the required next action is:

```text
persuasive_proposal_reader_pull_review
```

Governance compliance, technical traceability, approval probability, or prior review acceptance
cannot override a block.

## Non-Claims

This gate does not certify product acceptance, thesis progress, implementation readiness,
production readiness, product capability, BGS correctness, or monograph completion.
