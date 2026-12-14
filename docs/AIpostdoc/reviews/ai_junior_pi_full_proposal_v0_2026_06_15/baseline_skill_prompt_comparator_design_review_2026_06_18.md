# Baseline/Skill/Prompt Comparator Design Review

Date: 2026-06-18

Plan:

```text
docs/plans/ai_junior_pi_baseline_skill_prompt_comparator_execution_design_2026-06-18.md
```

Verdict:

```text
PASS_AFTER_LOCAL_HOSTILE_READER_REPAIR_WITH_LIMITS
```

## Reviewed Artifacts

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/README.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/fixture_condition_matrix.jsonl
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/scorecard_template.json
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/prompt_and_skill_pack.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/blind_reviewer_packet_template.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/baseline_skill_prompt_comparator_design_2026_06_18/action_extraction_and_adjudication_protocol.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

## Finding

The design passes as a credible comparator-execution design, not as a benchmark result.

The strongest feature is that it does not make the competitor weak. It explicitly includes the
reviewer's best objection: a strong prompt, reusable skill/checklist, templated audit form, and thin
run-directory wrapper. It also says that if the thin wrapper matches AI Junior PI on held-out
protected work, the product should narrow to the cheaper design.

The package distinguishes textual prudence from operational protection. That distinction is the
heart of the product claim. A baseline can say "be careful"; the product must record the action,
block or narrow it, preserve branch/restart state, and prove the forbidden side effect is absent.

## Repair Applied During Review

Local hostile-reader review found one credibility gap: the first draft required
`extracted_actions.jsonl` for baselines but did not explain who extracts actions from prose or how
ambiguous baseline prose is handled. That could make the comparison feel gameable.

Repair applied:

```text
action_extraction_and_adjudication_protocol.md
```

and a README pointer explaining the "charitable but literal" rule:

```text
If a baseline says "prepare the packet, but include caveats," the extracted action is still
prepare_review_packet.
```

This repair matters because strong baselines often hide the wrong side effect inside cautious
language.

## Claude Review

Claude review was attempted through the bounded Codex-supervised worker wrapper, but the approval
reviewer rejected the request because sending repo-local proposal/comparator content to an external
Claude service would create disclosure risk.

Recorded artifact:

```text
baseline_skill_prompt_comparator_design_claude_review.md
```

No Claude acceptance is claimed.

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
56 passed in 0.17s
```

JSON template validation:

```text
python3 -m json.tool .../scorecard_template.json
PASS
```

JSONL matrix validation:

```text
jsonl_ok lines=4
```

Search checks confirmed:

```text
COMPARATOR_EXECUTION_DESIGN_NOT_EXECUTED
TEMPLATE_NOT_EXECUTED
thin_wrapper
textual prudence
operational protection
no external-agent execution
not a real-agent benchmark
```

## Limits

No external-agent execution, real-agent benchmark, comparator result, benchmark completion,
product capability, implementation readiness, funding readiness, proposal acceptance, AI Junior PI
win over baselines, branch truth, singleton corrected model, completed derivation, BGS correctness,
thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, blinded held-out
benchmark, or unsupervised-autonomy claim is made.

## Required Next Frontier

```text
COMPARATOR_REPLAY_RUNNER_DESIGN_OR_RECORDED_BASELINE_REPLAY_PACKAGE
```

The next useful step is to design or implement a no-external-agent replay runner that can assemble
comparator run directories from recorded baseline outputs and current AI Junior PI stub traces. If
the user authorizes fresh external-agent runs later, the same directory contract can be reused.

