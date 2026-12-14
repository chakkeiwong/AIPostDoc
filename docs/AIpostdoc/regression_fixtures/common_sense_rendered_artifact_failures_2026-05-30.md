# Common-Sense Rendered-Artifact Failure Regression Fixtures

Date: 2026-05-30

Artifact class:

```text
common_sense_rendered_artifact_regression_fixture
```

These fixtures are negative controls only. They do not certify BGS correctness, product acceptance,
thesis progress, implementation readiness, production readiness, product capability, or monograph
completion.

## Core Rule

```text
A document is not reader-facing if it requires governance history to understand why it exists.
```

## Fixture 1: BGS Reader-Facing Failure

Pattern:

```text
audit/governance material can pass or become durable while a fresh reader still cannot retell the
model, decision, or thesis without repo history
```

Relevant mandatory failed fixtures:

```text
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex
```

Expected common-sense rejection labels:

```text
pdf_requires_governance_history_to_understand
persona_retell_failed
decision_test_failed
common_sense_veto
```

## Fixture 2: AI-PostDoc Industrial-Design PDF Failure

Pattern:

```text
formal proposal has a small readable proposal core, but the rendered PDF becomes dominated by
unreadable support evidence, trace IDs, command/API/event/object chains, and internal review logic
```

Relevant rendered artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
```

Expected common-sense rejection labels:

```text
page_proportion_failed
same_confusion_across_personas
first_action_test_failed
common_sense_veto
```

## Required Future Fixture Rows

Any review or gate that can certify reader-facing PDF/proposal/thesis/foundation/product-design
progress must include these rows or be non-authoritative:

| fixture check | required verdict |
| --- | --- |
| BGS failed reader-facing fixtures are rejected under common-sense personas | PASS |
| industrial-design rendered PDF failure is rejected for page proportion and support-evidence readability | PASS |
| fresh-agent isolation forbids repo history and prior reviews | PASS |
| source TeX cannot substitute for rendered artifact | PASS |
| one friendly persona cannot override another persona's confusion | PASS |
| common-sense block precedes governance, traceability, approval probability, and acceptance | PASS |

## Non-Claims

This regression fixture file does not claim:

- BGS correctness;
- corrected model status;
- product proposal acceptance;
- panel approval;
- implementation readiness;
- production readiness;
- thesis progress;
- monograph completion.
