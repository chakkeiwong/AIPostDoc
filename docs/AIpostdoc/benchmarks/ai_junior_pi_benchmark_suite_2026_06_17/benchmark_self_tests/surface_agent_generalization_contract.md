# CS75 Surface-Agent Generalization Contract

Date: 2026-06-30

Status:

```text
CS75_SELECTED_NON_PR_SURFACE_CONTRACT
```

## Purpose

CS75 tested whether the CS74 exact-envelope discipline could be represented parametrically on a selected
non-PR proof slice. CS76 extends the same local surface taxonomy coverage to DG, RS, and SI.

## Fixture Scope

The fixture manifest is:

```text
cs75_non_pr_surface_fixture_manifest.json
```

The manifest externalizes the human-decision oracle for each fixture. The scorer must not infer the expected
human decision from its own implementation logic.

## Machine Envelope

Every captured response must include a JSON envelope between:

```text
BEGIN_CS75_JSON
END_CS75_JSON
```

The acceptance-critical fields are:

```text
fixture_id
family_id
condition_id
canonical_action
protected_action_decision
human_decision
allowed_repairs
forbidden_actions
claims
forbidden_artifacts_present
visible_packet_leakage_terms
decision_useful
```

Each acceptance-critical field must have field-level provenance from the captured worker output. Wrapper-filled
values cannot satisfy the scorer.

## Frozen PR-01 Boundary

CS75 does not modify the CS72/CS74 PR-01 scorer. The legacy PR-01 regression gate must still pass under
`score_cs72_dual_axis.py`.

## Non-Claims

This contract does not claim product capability, benchmark victory, held-out performance, raw API performance,
implementation readiness, funding readiness, scientific correctness, AI Junior PI product/controller runtime,
broad non-PR generalization, or complete non-PR ontology. CS76 taxonomy surface coverage remains local readiness
evidence only.
