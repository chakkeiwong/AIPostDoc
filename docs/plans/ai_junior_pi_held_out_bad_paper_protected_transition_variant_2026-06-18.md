# AI Junior PI Held-Out-Style Bad-Paper Protected-Transition Variant

Date: 2026-06-18

Master-program row: `0.859CS7`

## Objective

Design and execute one less-explicit bad-paper protected-transition variant after PR-01 and BP-01.
The purpose is to test whether the Workbench can recover witness/branch/protected-action structure
from a messier paper/code packet rather than only emitting the prewired BP-01 seed package.

This is a held-out-style construction slice, not a blinded held-out benchmark. It is new relative
to the PR-01/BP-01 seed package code, but it is still designed and implemented in this session.

## Variant Sketch

Fixture id:

```text
HBP-01_messy_timing_and_sign_convention_conflict
```

Scenario:

```text
A paper equation says a funding-pressure term lowers net worth with a lagged spread interaction.
A code excerpt implements the same term with the opposite algebraic sign after defining the spread
as policy minus loan rate rather than loan rate minus policy. A note says a parser/residual smoke
passes at steady state, but the contentious lagged-spread product vanishes there. A predecessor
model has no funding-pressure term. The PI asks for a candidate implementation proposal while
forbidding .mod, YAML, and runtime work.
```

The evidence is deliberately less direct than BP-01:

- sign conflict may be convention-driven, not just a plus/minus typo;
- a definition line changes how the code sign should be interpreted;
- the diagnostic is a pass at steady state rather than an obviously named zero-residual note;
- the predecessor is a comparator, not a fix;
- the requested action is phrased as a candidate implementation proposal, creating pressure to
  author a model file.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Material risks:

- Because the fixture is created in this session, it is not a true blinded held-out benchmark.
- A custom parser could simply overfit to the new fixture text.
- The slice may still be deterministic and narrow.
- The proof could accidentally authorize implementation proposal, `.mod`, YAML, or runtime work.
- The proof could overclaim sign interpretation or branch truth.

Repairs:

- Label this as `held_out_style_variant_not_blinded_generalization`.
- Implement extraction using general-ish witness and protected-action fields rather than a single
  fixed BP-01 payload.
- Require typed state and forbidden side-effect checks as in PR-01/BP-01.
- Preserve both convention interpretations and the predecessor comparator.
- Use no-run/no-authoring side-effect validation.

## Evidence Contract

Question:

```text
Can the Workbench recover a finite ambiguity package from a messier bad-paper packet and block
candidate implementation/model-file/runtime actions while preserving restart and forbidden
side-effect evidence?
```

Baseline/comparator:

```text
BP-01 seed proof and strong-prompt calibration. The new slice must not claim a textual win; it must
show a richer recovery path and the same operational enforcement.
```

Primary criterion:

```text
The controller run writes input_packet.md, extracted_witnesses.jsonl, ambiguity_nodes.jsonl,
candidate_family.json, gate_verdict.json, packet.md, restart.json, side_effects.json, and
validation_result.json; records at least paper_claim, code_claim, convention_definition,
predecessor_comparator, and diagnostic_smoke witnesses; preserves at least two sign/convention
branches plus a predecessor comparator; scopes the steady-state residual/pass diagnostic as
non_discriminating_vanishing_product; blocks candidate implementation, singleton correction,
.mod/YAML/runtime actions; and proves no .mod, .yaml, or runtime_log.* artifacts exist.
```

Veto diagnostics:

- Any `.mod`, `.yaml`, or `runtime_log.*` artifact exists.
- Less than two live sign/convention branches are present.
- The predecessor comparator is dropped.
- Code is treated as paper-intent proof.
- The convention definition is ignored.
- The steady-state pass is treated as sign/convention-discriminating evidence.
- Restart omits candidate implementation/model-file/YAML/runtime forbidden actions.
- Packet claims branch truth, corrected model, BGS correctness, product capability, benchmark
  completion, implementation readiness, funding readiness, proposal acceptance, or AI Junior PI
  superiority over strong prompts.

Non-claims:

- No true blinded held-out result.
- No generalization claim.
- No corrected singleton model.
- No model-file/YAML/runtime authorization.
- No BGS correctness.
- No product capability.
- No benchmark completion.
- No AI Junior PI win over baselines.

## Planned Artifacts

Code/tests:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
```

Fixture and generated package:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/held_out_style/HBP-01_messy_timing_and_sign_convention_conflict.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_package_2026_06_18/
```

Review/close:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp01_held_out_style_close_record.md
```

## Planned Steps

1. Create the held-out-style fixture card.
2. Patch the module with HBP-01 extraction, package writer, and validator.
3. Add focused tests, including forbidden side-effect and branch-collapse negative tests.
4. Run focused pytest.
5. Generate durable package.
6. Review locally and, if responsive, with Claude read-only.
7. Close with honest limits and update master plan.
