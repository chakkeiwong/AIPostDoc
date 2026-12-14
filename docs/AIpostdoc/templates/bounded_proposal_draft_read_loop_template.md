# Bounded Proposal Draft-Read Loop Template

Artifact under review:

```text
<proposal_artifact_id_or_path>
```

Review target:

```text
bounded_proposal_draft_read_loop_review
```

## Antecedent Evidence

| field | value |
| --- | --- |
| antecedent evidence path |  |
| antecedent verdict |  |
| artifact class | proposal-class front door |
| evidence boundary | one fixture / proof exhibit / other bounded evidence |
| forbidden stronger claims | product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, monograph completion |

## Skeptical Draft/Read Audit

| risk | PASS/BLOCK | evidence |
| --- | --- | --- |
| wrong baseline avoided |  |  |
| proxy metrics not promoted |  |  |
| one-draft stop condition stated |  |  |
| common-sense pass not treated as proposal acceptance |  |  |
| first-slice evidence not overclaimed |  |  |
| persona isolation preserved |  |  |
| artifacts answer the stated reader question |  |  |

## Current Round Contract

| row | value |
| --- | --- |
| maximum revised drafts in this round | exactly one |
| rendered PDF path |  |
| PDF-derived text path |  |
| persona prompt paths |  |
| aggregation path |  |
| if blocked | same-draft reader-facing repair |
| if passed and proposal-class | persuasive_proposal_reader_pull_review |

## Persona Set

```text
educated_outsider
technical_colleague
skeptical_panel_reviewer
builder_implementer
hostile_common_sense_reviewer
```

Personas may receive only rendered/PDF-derived artifact text and the persona prompt. They must not
receive repo history, source TeX, prior reviews, acceptance labels, governance claims, approval
probabilities, or instructions that rescue the artifact.

## Aggregation Rows

| row | PASS/BLOCK | evidence |
| --- | --- | --- |
| retell pass |  |  |
| decision pass |  |  |
| first-action pass |  |  |
| no-rescue pass |  |  |
| no repeated confusion in two or more personas |  |  |
| hostile common-sense veto clear |  |  |
| strongest objection recorded |  |  |

Final verdict:

```text
PASS | BLOCK
```

Exact next frontier:

```text
same_draft_reader_facing_repair | persuasive_proposal_reader_pull_review
```

## Failure Labels

```text
bounded_proposal_draft_read_loop_missing
proposal_draft_loop_unbounded
draft_count_substituted_for_reader_progress
common_sense_pass_substituted_for_proposal_acceptance
first_slice_evidence_overclaimed_as_product_capability
persona_review_given_repo_history_rescue
same_draft_repair_bypassed
second_draft_without_new_decision_kernel
```

## Non-Claims

This loop does not certify product acceptance, proposal acceptance, product capability,
implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot
authorization, or monograph completion.
