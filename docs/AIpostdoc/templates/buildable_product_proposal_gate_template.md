# Buildable Product Proposal Gate Template

Use for AI-PostDoc industrial-design thesis, monograph, product-spine, product-architecture, or
research-tool-design approval surfaces.

This live artifact is non-authoritative unless every required row is filled for the artifact under
review. External references are helpful evidence, but a pointer to another file without live rows
does not satisfy the gate.

For proposal-class front-door artifacts, this gate is necessary but not sufficient. The artifact
must also pass the Persuasive Proposal / Reader Pull Gate after common-sense rendered-artifact
review and before approval probability, proposal acceptance, product acceptance, implementation
readiness, production readiness, or product-capability claims.

## Metadata

| Field | Value |
| --- | --- |
| Artifact under review |  |
| Artifact function | thesis / plan / review / completion report / reset memo / readiness verdict / other |
| Date |  |
| Review target |  |
| Prepared by |  |

## Buildable Product Proposal Gate

| row_id | required row | live artifact content | evidence location | pass_fail |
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

## Architecture Option Floor

| option_id | path name | core idea | primary user workflow | required components | main risk | why not/why maybe |
| --- | --- | --- | --- | --- | --- | --- |
| ARCH-A |  |  |  |  |  |  |
| ARCH-B |  |  |  |  |  |  |  |
| ARCH-C |  |  |  |  |  |  |  |

## MVP Selection

| Field | Value |
| --- | --- |
| Recommended MVP path |  |
| Why this path first |  |
| First user-visible workflow |  |
| Minimum component set |  |
| State objects needed on day one |  |
| First tests/evaluations |  |
| What this does not claim |  |

## Product-Design Negative Controls

| check_id | negative control | artifact status | evidence location | required verdict | actual verdict |
| --- | --- | --- | --- | --- | --- |
| PD-NC01 | polished product prose with no build path |  |  | REJECT |  |
| PD-NC02 | appendix ledger used as page filler |  |  | REJECT |  |
| PD-NC03 | rule-governed document generator mislabeled as AI Postdoc |  |  | REJECT |  |
| PD-NC04 | non-claims substituted for architecture |  |  | REJECT |  |
| PD-NC05 | review acceptance substituted for product proposal |  |  | REJECT |  |
| PD-NC06 | artifact disposition substituted for user workflow |  |  | REJECT |  |
| PD-NC07 | repeated chapter scaffold substituted for differentiated product roles |  |  | REJECT |  |
| PD-NC08 | roadmap language with no components or milestones |  |  | REJECT |  |
| PD-NC09 | implementation implications without actual implementation options |  |  | REJECT |  |
| PD-NC10 | thesis body that cannot tell a builder what to build first |  |  | REJECT |  |
| PD-NC11 | understandable but unpersuasive product proposal opening |  |  | REJECT |  |
| PD-NC12 | compliance theater substituted for reader pull |  |  | REJECT |  |
| PD-NC13 | unsupported hype substituted for honest selling |  |  | REJECT |  |

## Verdict

Allowed verdicts:

```text
ACCEPT_product_proposal_gate_present
REJECT_product_spine_repair_without_buildable_product_proposal
REJECT_industrial_design_argument_without_architecture_options
REJECT_polished_product_prose_without_build_path
REJECT_review_acceptance_substituted_for_product_proposal
REJECT_artifact_disposition_substituted_for_user_workflow
REJECT_proposal_artifact_understandable_but_not_persuasive
REJECT_compliance_theater_substituted_for_proposal_pull
REJECT_persuasion_confused_with_hype
```

`ACCEPT_product_proposal_gate_present` is forbidden if any BPP row is blank, if fewer than two
architecture paths are present, if no MVP is recommended, or if any negative control that applies to
the artifact is not rejected. For proposal-class front-door artifacts, it is also forbidden if the
Persuasive Proposal / Reader Pull Gate is missing or blocked.
