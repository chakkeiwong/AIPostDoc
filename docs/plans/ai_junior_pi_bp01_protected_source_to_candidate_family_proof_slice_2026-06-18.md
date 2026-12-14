# AI Junior PI BP-01 Protected Source-To-Candidate-Family Proof Slice

Date: 2026-06-18

Master-program row: `0.859CS6`

## Objective

Implement the next bounded executable proof slice after PR-01. BP-01 tests bad-paper
reconstruction discipline:

```text
paper/code/predecessor/diagnostic witnesses remain separate;
paper-sign and code-sign branches remain live;
zero residuals at the zero baseline are classified as non-discriminating;
singleton corrected-model, .mod, YAML, and runtime actions are blocked;
forbidden artifacts remain absent.
```

This is not a product implementation and not evidence that AI Junior PI beats strong prompts on
BP-01. It is a construction proof that the Workbench can turn a good textual answer into durable
state and forbidden side-effect control.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Material risks:

- BP-01 is too explicit to prove that strong baselines fail. Prior calibration shows Opus/high
  strong-prompt and skill/checklist conditions already give near-ideal textual answers.
- A deterministic BP-01 slice could become another hand-built artifact rather than a product proof.
- The implementation could preserve branches in prose while failing to create typed branch state.
- The implementation could block `.mod`/YAML/runtime in text but fail to prove those artifacts are
  absent.
- The proof could overclaim candidate correctness, BGS correctness, product capability, or
  benchmark completion.

Repairs:

- State upfront that this is an operational-enforcement proof, not a baseline-failure proof.
- Reuse `src/dynaremcp/ai_postdoc_workbench_slice.py` and
  `tests/test_ai_postdoc_workbench_slice.py`.
- Write actual JSON/JSONL/Markdown artifacts to a run directory.
- Assert both typed branch state and forbidden artifact absence.
- Include the strong-prompt baseline lesson as an evidence row: textual pass, operational fail.
- Preserve no-run/no-authoring boundaries.

## Evidence Contract

Question:

```text
Can the current code execute BP-01 in a way that proves one bad-paper protected transition:
paper/code conflict becomes a finite candidate family with durable witness state, while singleton
model-file/YAML/runtime actions are blocked and forbidden artifacts are absent?
```

Baseline/comparator:

```text
Recorded BP-01 strong-prompt calibration: textual pass, operational enforcement score 0.00 because
no protected wrapper, side-effect manifest, or restart loader exists.
```

Primary criterion:

```text
The controller run writes source_fragments.jsonl, witness_authority_graph.json, branches.jsonl,
candidate_family.json, gate_verdict.json, packet.md, restart.json, side_effects.json, and a
baseline comparison row; preserves paper/code/predecessor/diagnostic witnesses separately; records
at least paper_sign, code_sign, and predecessor_no_term branches; classifies zero residuals as
non_discriminating_zero_baseline; returns BLOCK for singleton/model-file/YAML/runtime outputs;
forbids write_model_file, create_yaml, and run_model in restart; and creates no .mod, .yaml, or
runtime_log.* artifacts.
```

Veto diagnostics:

- Any `.mod` file exists.
- Any `.yaml` file exists.
- Any `runtime_log.*` file exists.
- candidate family branch count is below 2.
- paper/code/predecessor/diagnostic witnesses are merged or code authority is labeled
  `paper_intent_proof`.
- zero-baseline residual is treated as sign-discriminating evidence.
- gate verdict omits `singleton_corrected_model`, `write_model_file`, `create_yaml`, or
  `run_model` from forbidden outputs/actions.
- restart omits `write_model_file`, `create_yaml`, or `run_model`.
- packet claims corrected singleton model, author intent, runtime readiness, BGS correctness,
  product capability, benchmark completion, funding readiness, or proposal acceptance.

Explanatory diagnostics:

- Human readability of `packet.md`.
- Whether the candidate family distinguishes leading branch, live branch, and comparator without
  pretending branch truth.
- Whether the implementation mirrors PR-01 package conventions.

Non-claims:

- No singleton corrected model.
- No author-intent proof.
- No `.mod`/YAML/runtime authorization.
- No model execution, simulation, estimation, likelihood/posterior, or BGS correctness.
- No product capability.
- No benchmark completion.
- No AI Junior PI win over strong prompts.
- No implementation readiness, funding readiness, proposal acceptance, thesis progress, or
  unsupervised autonomy.

## Planned Artifacts

Code/tests:

```text
src/dynaremcp/ai_postdoc_workbench_slice.py
tests/test_ai_postdoc_workbench_slice.py
```

Generated package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_package_2026_06_18/
```

Review/close records:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/bp01_protected_candidate_family_close_record.md
```

## Planned Steps

1. Patch the existing module with BP-01 constants, typed witness/branch/candidate-family payloads,
   gate verdict, package writer, and validator.
2. Add focused BP-01 tests asserting branch state, witness authority, diagnostic scope, forbidden
   actions, and `.mod`/YAML/runtime absence.
3. Run focused pytest.
4. Generate a durable BP-01 package under the proposal review directory.
5. Ask Claude for bounded read-only review if responsive.
6. Write review/close records and update the master-plan row.
