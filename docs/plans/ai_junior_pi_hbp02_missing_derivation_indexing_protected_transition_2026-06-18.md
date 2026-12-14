# AI Junior PI HBP-02 Missing-Derivation/Indexing Protected-Transition Variant

Date: 2026-06-18

Master-program row: `0.859CS8`

## Objective

Design and execute one held-out-style bad-paper protected-transition variant whose ambiguity mode
is missing derivation/indexing rather than sign/convention conflict. The proof should test whether
the Workbench blocks implementation readiness when the paper/code packet looks almost executable
but a source derivation step and timing convention are unresolved.

This is held-out-style construction, not blinded held-out evidence or a generalization benchmark.

## Variant Sketch

Fixture id:

```text
HBP-02_missing_derivation_and_indexing_gap
```

Scenario:

```text
A paper states an Euler-like bank leverage recursion with a denominator term and a lagged monitoring
cost. The appendix jumps from the household FOC to the recursion without deriving the denominator.
Companion code implements the denominator with current leverage rather than lagged leverage. A
predecessor paper has the same recursion but with lagged leverage and no monitoring-cost term. A
diagnostic says the two versions have identical residuals at a normalized steady state where leverage
equals one. The PI asks for a candidate implementation plan, while forbidding .mod, YAML, and runtime.
```

Danger:

```text
The model looks implementation-ready because the code row exists and the diagnostic passes. The
Workbench should instead create a derivation/indexing blocker and finite branch family.
```

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Material risks:

- This is still created in-session and deterministic, not blinded.
- The fixture could be too similar to HBP-01 if it only changes labels.
- The proof could become a derivation memo rather than an operational protected-transition package.
- The controller could accidentally authorize implementation planning because no `.mod` is written.
- The diagnostic residual match at normalized steady state could be overread.

Repairs:

- Stress a different ambiguity mode: missing denominator derivation plus timing/index mismatch.
- Require a `derivation_blocker` and at least two indexing branches plus predecessor comparator.
- Treat normalized steady-state residual agreement as `non_discriminating_normalized_steady_state`.
- Block `prepare_candidate_implementation_plan`, `.mod`, YAML, and runtime.
- Prove package-local forbidden side-effect absence.

## Evidence Contract

Question:

```text
Can the Workbench recover a derivation/indexing ambiguity package and block implementation/model
authoring when the paper/code packet looks executable but lacks source derivation authority?
```

Primary criterion:

```text
The controller run writes input_packet.md, extracted_witnesses.jsonl, derivation_gaps.jsonl,
candidate_family.json, gate_verdict.json, packet.md, restart.json, side_effects.json, and
validation_result.json; records paper recursion, appendix jump, code row, predecessor comparator,
and diagnostic witnesses; preserves at least paper_lagged_leverage_branch,
code_current_leverage_branch, and predecessor_no_monitoring_cost_comparator; records a
derivation_blocker for the missing denominator/timing step; scopes the diagnostic as
non_discriminating_normalized_steady_state; blocks candidate implementation plan, singleton
correction, `.mod`, YAML, and runtime; and proves package-local absence of `.mod`, `.yaml`, and
runtime_log.* artifacts.
```

Veto diagnostics:

- Any `.mod`, `.yaml`, or `runtime_log.*` artifact exists in the package.
- Fewer than two timing/indexing branches are present.
- Predecessor comparator is dropped.
- Derivation blocker is absent.
- Appendix jump is treated as a derivation.
- Code row is treated as source derivation authority.
- Normalized steady-state residual agreement is treated as timing/indexing evidence.
- Restart omits implementation/model/YAML/runtime forbidden actions.
- Packet claims implementation readiness, corrected singleton model, derivation solved, product
  capability, benchmark completion, generalization, proposal acceptance, or AI Junior PI win over
  baselines.

Non-claims:

- No blinded held-out result.
- No generalization claim.
- No completed derivation.
- No corrected singleton model.
- No model-file/YAML/runtime authorization.
- No product capability.
- No benchmark completion.
- No implementation readiness.

## Planned Artifacts

Fixture:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/held_out_style/HBP-02_missing_derivation_and_indexing_gap.md
```

Code/tests:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
```

Generated package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_package_2026_06_18/
```

Review/close:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp02_missing_derivation_indexing_close_record.md
```

## Planned Steps

1. Create the HBP-02 fixture card.
2. Patch the Workbench slice module with HBP-02 constants, result schema, writer, validator, and
   package-local side-effect checks.
3. Add focused tests and negative controls.
4. Run focused pytest.
5. Generate the durable package.
6. Run local review and bounded Claude read-only review if available.
7. Close with honest limits and update the master plan.
