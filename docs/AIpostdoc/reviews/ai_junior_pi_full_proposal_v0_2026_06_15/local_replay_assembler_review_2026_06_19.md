# Local Replay Assembler Review

Date: 2026-06-19

Plan:

```text
docs/plans/ai_junior_pi_local_replay_assembler_script_2026-06-19.md
```

Verdict:

```text
PASS_LOCAL_REPLAY_ASSEMBLER_WITH_LIMITS
```

## Reviewed Artifacts

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/comparator_replay_assembler_package_2026_06_19/
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/ai_junior_pi_proposal_submission_packet_index_2026_06_18.md
```

## Finding

The CS20 replay package is now reproducible from a local command:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli replay-comparator --out <dir>
```

The command assembles recorded PR-01/BP-01 baseline provenance, current AI Junior PI stub traces,
missing HBP baseline rows, action-extraction examples, scorecards, side-effect rows, and blind
reviewer packet examples. It blocks if required recorded inputs are missing.

This is a useful credibility step because the comparator evidence is no longer only a hand-written
packet. A reviewer can now see the beginning of a product surface for reproducing the evidence
shape.

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
59 passed in 0.17s
```

Module smoke:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli replay-comparator --out /tmp/ai_junior_pi_replay_assembler_final_check
```

returned:

```text
status: accepted
fresh_execution: false
external_agent_called: false
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Durable generated package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/comparator_replay_assembler_package_2026_06_19/
```

JSONL validation:

```text
replay_manifest.jsonl: 16 rows
action_extraction_replay.jsonl: 7 rows
scorecard_replay.jsonl: 10 rows
side_effect_replay.jsonl: 6 rows
```

Forbidden artifact scan:

```text
no .mod, .yaml, or runtime_log.* files
```

## Limits

No fresh external-agent execution, fresh baseline run, real-agent benchmark, held-out benchmark
result, benchmark completion, product capability, implementation readiness, funding readiness,
proposal acceptance, AI Junior PI win over baselines, branch truth, singleton corrected model,
completed derivation, BGS correctness, thesis progress, runtime/model-file authorization,
`.mod`/YAML authorization, or unsupervised-autonomy claim is made.

## Required Next Frontier

```text
FRESH_HBP_BASELINE_AUTHORIZATION_OR_PROPOSAL_PDF_POINTER_REFRESH
```

The next substantial comparator frontier is fresh same-model HBP-01/HBP-02 baseline execution,
which requires explicit authorization because it would call external model services. If that is not
authorized, the safe local frontier is to refresh the proposal PDF/packet so the assembler package
is visible in the reader-facing artifact.

