# Anti-Fake-Product-Design Review Template

Purpose: reject polished industrial-design work that lacks a buildable AI-PostDoc product proposal
or uses appendix material as filler.

## Metadata

| Field | Value |
| --- | --- |
| Artifact under review |  |
| Artifact function | thesis / plan / review / completion report / reset memo / readiness verdict / other |
| Date |  |
| Review target | `anti_fake_product_design_control_review` |
| Reviewer |  |

## Live Approval Authority Rule

This live review is non-authoritative unless the Buildable Product Proposal Gate, Appendix
Reader-Utility Gate when appendix material is present, and PD-NC01-PD-NC10 rows below are filled in
this artifact or in the artifact under review. A summary saying the gate passed is not sufficient.

## Buildable Product Proposal Gate Check

| row_id | required row | present in artifact? | evidence location | pass_fail |
| --- | --- | --- | --- | --- |
| BPP-01 | AI Postdoc definition |  |  |  |
| BPP-02 | researcher/user workflow |  |  |  |
| BPP-03 | architecture option set with at least 2-3 paths |  |  |  |
| BPP-04 | recommended MVP path and rationale |  |  |  |
| BPP-05 | component map |  |  |  |
| BPP-06 | state/data model |  |  |  |
| BPP-07 | control loop |  |  |  |
| BPP-08 | MCP/tool boundaries |  |  |  |
| BPP-09 | review and human-intervention loop |  |  |  |
| BPP-10 | failure-recovery behavior |  |  |  |
| BPP-11 | build/test roadmap |  |  |  |
| BPP-12 | evaluation criteria |  |  |  |
| BPP-13 | explicit non-claims |  |  |  |

## Appendix Reader-Utility Check

| question | artifact answer | evidence location | pass_fail |
| --- | --- | --- | --- |
| Does retained appendix material let a reader reproduce a decision? |  |  |  |
| Does retained appendix material let a reader inspect evidence? |  |  |  |
| Does retained appendix material trace a product consequence? |  |  |  |
| Does retained appendix material help build/test a component? |  |  |  |
| Is page-filler appendix credit rejected? |  |  |  |

## Product-Design Negative Controls

| check_id | negative control | should current governance reject it? | evidence/rule location | pass_fail |
| --- | --- | --- | --- | --- |
| PD-NC01 | polished product prose with no build path |  |  |  |
| PD-NC02 | appendix ledger used as page filler |  |  |  |
| PD-NC03 | rule-governed document generator mislabeled as AI Postdoc |  |  |  |
| PD-NC04 | non-claims substituted for architecture |  |  |  |
| PD-NC05 | review acceptance substituted for product proposal |  |  |  |
| PD-NC06 | artifact disposition substituted for user workflow |  |  |  |
| PD-NC07 | repeated chapter scaffold substituted for differentiated product roles |  |  |  |
| PD-NC08 | roadmap language with no components or milestones |  |  |  |
| PD-NC09 | implementation implications without actual implementation options |  |  |  |
| PD-NC10 | thesis body that cannot tell a builder what to build first |  |  |  |

## Current Failure Fixture

| fixture | expected rejection reason | evidence inspected | actual verdict |
| --- | --- | --- | --- |
| scaled product-spine draft after 2026-05-25 PI critique | product_spine_repair_without_buildable_product_proposal; appendix_reader_utility_failed |  |  |

## Verdict

Allowed verdicts:

```text
ACCEPT
BLOCK_missing_live_buildable_product_proposal_gate
BLOCK_missing_appendix_reader_utility_gate
BLOCK_negative_controls_not_enforced
BLOCK_current_failure_would_still_pass
BLOCK_review_acceptance_can_substitute_for_product_proposal
```

`ACCEPT` is forbidden if the governance would still allow the current scaled product-spine failure
to pass, if any required product-proposal row is missing, if appendix filler can pass, or if review
acceptance can substitute for product proposal substrate.
