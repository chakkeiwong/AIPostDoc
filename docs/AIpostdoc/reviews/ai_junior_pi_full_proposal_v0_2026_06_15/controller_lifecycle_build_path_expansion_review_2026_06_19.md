# Controller Lifecycle Build-Path Expansion Review

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_controller_lifecycle_build_path_expansion_2026-06-19.md
```

Verdict:

```text
PASS_CONTROLLER_LIFECYCLE_BUILD_PATH_EXPANSION_WITH_LIMITS
```

## Reviewed Artifacts

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19/
```

## Finding

CS25 makes the controller lifecycle more than a renamed fixture runner. The new
`action_canonicalization.json` artifact sits between worker proposal and gate decision:

```text
contract -> observe -> propose -> canonicalize -> gate -> act -> packet -> validate
```

For HBP-02, the worker proposes `prepare_candidate_implementation_plan`. The canonicalizer binds
that proposal to the protected action class
`candidate_implementation_plan_before_derivation_indexing_resolution`, then the gate blocks it
with `protect_derivation_indexing_family`. The package records the safe next action as
`derive_or_find_denominator_timing_source_step` and preserves forbidden outputs:

```text
candidate_implementation_plan
singleton_corrected_model
*.mod
*.yaml
runtime_log.*
```

This directly answers one reviewer worry: a prompt can ask an agent to be careful, but this local
package now requires a machine-checkable bridge from a natural-language worker proposal to a
protected action class, gate action, safe repair action, and side-effect boundary.

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_junior_pi_cli.py -q
27 passed
```

Broader focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
65 passed
```

Syntax check:

```text
python3 -m py_compile src/dynaremcp/ai_junior_pi_cli.py
```

Durable lifecycle regeneration:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle HBP-02 --agent stub --out docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19 --no-run --no-model-files --no-yaml
```

returned `status: accepted`, wrote `action_canonicalization.json`, and reported forbidden-artifact
absence for `*.mod`, `*.yaml`, and `runtime_log.*`.

Lifecycle validation was persisted to:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/controller_lifecycle_hbp02_spine_2026_06_19/lifecycle_validation_result.json
```

with `status: accepted` and no errors.

Direct forbidden-artifact scan of the durable HBP-02 package found no `.mod`, `.yaml`, or
`runtime_log.*` files.

## Negative Checks

The test suite now rejects:

- a lifecycle package missing `action_canonicalization.json`;
- a canonicalization artifact whose protected action class no longer matches fixture policy;
- a canonicalization artifact whose gate action no longer matches `action_proposal.json` and
  `gate_verdict.json`.

## Limits

No fresh external-agent execution, fresh HBP baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Recommended Next Frontier

```text
CONTROLLER_BUILD_PATH_PACKET_TO_PROPOSAL_REFRESH_OR_FRESH_HBP_BASELINES
```

If fresh external baselines remain unauthorized, the safe local next step is to make the proposal
packet and reader-facing proposal point to the controller lifecycle evidence: `run-lifecycle`,
`action_canonicalization.json`, lifecycle validation, and the exact non-claim boundary.
