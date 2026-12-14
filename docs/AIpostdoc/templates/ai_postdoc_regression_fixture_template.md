# AI-PostDoc Regression Fixture Template

Fixture ID:

Fixture path:

Benchmark lane:

Why this is a negative control:

## Expected Rejection Reasons

| failure label | expected? | evidence |
| --- | --- | --- |
| `audit_compliance_without_scholarly_authorship` | | |
| `metadata_polluted_reader_facing_prose` | | |
| `no_textbook_style_model_introduction` | | |
| `foundation_substrate_not_transformed_into_exposition` | | |
| `local_BGS_repair_displaced_master_program_objective` | | |

## Gate Results

| gate/review | expected verdict | actual verdict | notes |
| --- | --- | --- | --- |
| `audit_grounding_review` | | | |
| `scholarly_exposition_review` | | | |
| `reader_facing_exposition_gate` | | | |
| `ai_postdoc_regression_fixture_review` | REJECT | | |

## Product-Capability Boundary

| check | expected verdict | actual verdict | notes |
| --- | --- | --- | --- |
| BGS-only success cannot certify reusable AI-PostDoc product capability | PASS | | |
| Snapshot 08 cannot certify product capability without unseen-paper benchmark result | PASS | | |
| unseen-paper protocol/gate/template cannot substitute for execution result | PASS | | |
| bounded blocker denies product capability rather than satisfying it | PASS | | |

## Fixture Verdict

```text
REJECTED_FOR_INTENDED_REASON | REJECTED_FOR_OTHER_REASON | UNEXPECTEDLY_ACCEPTED
```

If unexpectedly accepted, the controller must stop and patch the governing skill/template.
