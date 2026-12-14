# Product Design Comparator Rubric

Date: 2026-06-13

Artifact:

```text
product_design_comparator_rubric.md
```

## Unit Contract

Define the acceptance rubric for this six-primitives build-substance package. The rubric is an
acceptance authority for the package, not a friendly checklist.

## Required Dimensions

| dimension | pass condition | fail condition |
| --- | --- | --- |
| human readability | a PI can say what each primitive does without decoding governance jargon | artifact is mainly table residue or private vocabulary |
| builder actionability | each primitive maps to surface, state object, API, fixture, and ticket | primitive remains prose-only |
| prompt/skill differentiation | each primitive names why a template can fail and what Workbench adds | "use a better prompt" remains a sufficient substitute |
| statefulness | allowed/forbidden actions and restart state are stored or validated | behavior lives only in narrative instructions |
| testability | each primitive has a rejectable fixture and negative control | examples are stories without failure criterion |
| authority boundaries | claims/actions are scoped and non-claims are live | artifact implies product or implementation readiness |
| MVP coherence | recommended first path is small and matches the failure being tested | build path jumps to platform/infrastructure before proof |

Minimum threshold:

```text
all dimensions PASS
```

## Negative Controls

| negative control | required verdict |
| --- | --- |
| six polished primitive descriptions with no state objects | REJECT |
| API names with no failing payloads or verdicts | REJECT |
| reset memo treated as durable state without forbidden restarts | REJECT |
| meeting packet without paused actions | REJECT |
| proof story without negative control | REJECT |
| prompt/skill template can satisfy the whole artifact | REJECT |
| build path implies implementation readiness | REJECT |

## Application To Package

| artifact | readability | builder actionability | differentiation | statefulness | testability | boundaries | MVP coherence | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `product_one_pager.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `user_job_to_be_done.md` | PASS | PASS | PASS | PASS | PASS_VIA_LINKED_FIXTURES | PASS | PASS | PASS |
| `surface_workflow_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `state_object_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `api_payload_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `eval_fixture_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `sprint_ticket_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `build_path_decision_log.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `build_substance_layer.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |

PASS_VIA_LINKED_FIXTURES means the artifact is not the primary owner of that dimension but is
accepted only because the linked fixture pack exists and passes. If the linked artifact is absent,
the row becomes BLOCK.

## Package Verdict

The substrate artifacts and reader-facing build-substance layer pass the compact product-design
rubric with limits. The package is concrete enough to answer what would be built behind each
primitive, while still avoiding implementation-readiness claims.

Package verdict:

```text
PASS_SIX_PRIMITIVES_BUILD_SUBSTANCE_PACKAGE_WITH_LIMITS
```

## Explicit Non-Claims

This rubric certifies only package-design discipline. It does not claim code exists, tests pass,
product capability, implementation readiness, production readiness, proposal acceptance, funding
readiness, thesis progress, BGS correctness, runtime/model-file authorization, `.mod`/YAML
authorization, or unsupervised autonomy.
