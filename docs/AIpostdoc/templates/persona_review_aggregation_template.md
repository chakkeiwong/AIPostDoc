# Persona Review Aggregation Template

Rendered artifact:

```text
<rendered_artifact_path>
```

Review target:

```text
common_sense_rendered_artifact_review
```

## Persona Results

| persona | verdict | retell pass? | decision pass? | first-action pass? | no-rescue pass? | first confusion | strongest objection |
| --- | --- | --- | --- | --- | --- | --- | --- |
| educated outsider |  |  |  | N/A |  |  |  |
| technical colleague |  |  |  | N/A |  |  |  |
| skeptical panel reviewer |  |  |  | N/A |  |  |  |
| builder / implementer |  |  |  |  |  |  |  |
| hostile common-sense reviewer |  |  |  | N/A |  |  |  |

## Cross-Persona Confusion Ledger

| confusion | personas reporting it | page/paragraph anchors | block? |
| --- | --- | --- | --- |
|  |  |  |  |

## Aggregation Rules

| rule | PASS/BLOCK | evidence |
| --- | --- | --- |
| all personas retell the artifact correctly |  |  |
| no persona needs repo history or governance context |  |  |
| no source TeX or package summary substituted for rendered artifact |  |  |
| same confusion in two or more personas blocks |  |  |
| builder identifies first build/test action for product/design docs |  |  |
| panel reviewer identifies approval decision and strongest objection for panel docs |  |  |
| hostile common-sense reviewer finds no fatal ordinary-reader mismatch |  |  |
| no friendly persona overrides another persona's confusion |  |  |

Final verdict:

```text
PASS | BLOCK
```

If blocked, required next action:

```text
same_artifact_reader_facing_repair
```

If passed and the artifact is proposal-class, required next action:

```text
persuasive_proposal_reader_pull_review
```

## Failure Labels

```text
common_sense_rendered_artifact_review_missing
fresh_agent_isolation_violated
rendered_artifact_not_supplied
source_or_governance_context_leaked_to_persona
pdf_requires_governance_history_to_understand
persona_retell_failed
decision_test_failed
first_action_test_failed
page_proportion_failed
same_confusion_across_personas
common_sense_veto
```

## Non-Claims

A `PASS` certifies only the common-sense rendered-artifact gate target. It does not certify product
acceptance, thesis progress, implementation readiness, production readiness, product capability,
BGS correctness, or monograph completion.
