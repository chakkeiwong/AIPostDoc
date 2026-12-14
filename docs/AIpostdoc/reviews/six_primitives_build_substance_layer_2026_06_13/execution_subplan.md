# Six-Primitives Build-Substance Layer Subplan

Date: 2026-06-13

Status:

```text
active product-substance layer
```

Master row:

```text
0.859AT six-primitives build-substance layer
```

Predecessor:

```text
0.859AS completed front-door compression and navigation pass
```

## Objective

Create the next Russian-doll layer for the AI-PostDoc Workbench proposal: concrete product
substance behind each of the six primitives.

For each primitive, the layer must explain in human-readable language:

- what it does;
- one example usage;
- intended build path;
- state/data objects;
- first test or fixture;
- non-claims and boundaries.

The pass must answer the skeptical reviewer who says:

```text
Is this just a templated prompt and a skill file with nicer names?
```

## Artifact Package

Create:

```text
docs/AIpostdoc/reviews/six_primitives_build_substance_layer_2026_06_13/artifact_pack/
```

Required artifacts:

```text
product_one_pager.md
user_job_to_be_done.md
surface_workflow_pack.md
state_object_pack.md
api_payload_pack.md
eval_fixture_pack.md
sprint_ticket_pack.md
build_path_decision_log.md
product_design_comparator_rubric.md
build_substance_layer.md
buildable_product_proposal_gate.md
```

These are product-design artifacts, not implementation artifacts.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the six primitives be translated into buildable product substance without claiming implementation readiness? |
| baseline/comparator | Current 14-page proposal, which names and defends the primitives but does not yet tell a builder what is behind each one. |
| primary criterion | Every primitive has a human-readable function, example usage, build path, state objects, first rejectable fixture, and boundary/non-claim. |
| veto diagnostics | any primitive remains prose-only; no state object; no API/action boundary; no fixture that a prompt-only imitation could fail; implementation readiness is implied; BGS/runtime/model-file artifacts are created; tables replace reader understanding. |
| explanatory diagnostics | artifact presence, phrase checks, row coverage checks, local common-sense review, read-only Claude review when available. |
| artifact | artifact pack plus close record and master-plan update. |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: baseline is the current six-primitives proposal, not the older May PATH-A package. Older product artifacts may inform structure but cannot substitute for this six-primitives pass. |
| proxy metric | PASS_WITH_CHECK: artifact count is not the goal; builder actionability and reader understanding are the goal. |
| hidden assumption | PASS_WITH_CHECK: assume first build is local CLI/library plus file-state package; record this as an MVP hypothesis, not an implementation fact. |
| stale context | PASS: 0.859AS explicitly made this the next frontier. |
| environment mismatch | PASS: this is documentation/product-design work only; no runtime or model-file commands are needed. |
| unfair comparison | PASS_WITH_CHECK: prompt/skill-file baseline must be treated as serious and beaten by state, gates, fixtures, persistence, and typed authority. |
| artifacts would not answer question | PASS_WITH_CHECK: required artifacts include surfaces, state objects, APIs, fixtures, and sprint tickets, not only prose. |
| missing stop condition | PASS: stop and record blocker if a primitive cannot be mapped to state/API/fixture without inventing implementation claims. |

Pre-run verdict:

```text
PASS_TO_SIX_PRIMITIVES_BUILD_SUBSTANCE_LAYER_WITH_LIMITS
```

## Product-Design Discipline

The Buildable Product Proposal Gate must be filled live for this artifact pack. The Artifact-First
pattern is used in compact form: product one-pager, user/job brief, surfaces, state objects,
API/payloads, fixtures, sprint tickets, decision log, and comparator rubric exist before the
reader-facing build-substance layer can be treated as more than prose.

## Non-Claims

```text
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PRODUCTION_READINESS_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_MOD_OR_YAML_AUTHORIZATION
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```
