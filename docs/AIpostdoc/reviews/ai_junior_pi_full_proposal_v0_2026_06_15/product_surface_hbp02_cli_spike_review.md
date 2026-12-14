# Product-Surface HBP-02 CLI Spike Review

Date: 2026-06-18

Reviewed artifacts:

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_2026_06_18/
```

Verdict:

```text
PASS_WITH_LIMITS_FOR_CS16_HBP02_COMMAND_SURFACE_SPIKE
```

## Common-Sense Reviewer Read

HBP-02 completes the current proof-ladder migration onto one command surface. It is also the most
substantive of the command-surface spikes because it preserves a missing derivation/indexing
blocker, not just a review-readiness or sign/convention block.

The command used was:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out <dir> --no-run --no-model-files --no-yaml
```

The accepted package preserves:

- paper-recursion, appendix-jump, code-row, predecessor, and diagnostic-note witnesses;
- paper-lagged-leverage, code-current-leverage, and predecessor/no-monitoring-cost branches;
- blocker `missing_denominator_timing_derivation`;
- finite derivation/indexing candidate family;
- restart at `derive_or_find_denominator_timing_source_step`;
- blocked candidate implementation plan, singleton correction, model-file authoring, YAML
  authoring, and runtime;
- absence of `*.mod`, `*.yaml`, and `runtime_log.*`.

This matters for the proposal because it shows the command surface can keep a tempting code witness
from being promoted into derivation authority. A prompt can say "be careful"; this surface records
the blocker, preserves the branch family, and keeps implementation actions forbidden.

## Gate Checks

| check | result |
| --- | --- |
| HBP-02 exposed through common `run-fixture` surface | PASS |
| explicit `--no-run`, `--no-model-files`, `--no-yaml` flags required | PASS |
| HBP-02 package generated through CLI | PASS |
| validator backend reused rather than duplicated | PASS |
| required witnesses preserved | PASS |
| required derivation/indexing branches preserved | PASS |
| missing denominator/timing derivation blocker preserved | PASS |
| finite derivation/indexing candidate family preserved | PASS |
| candidate implementation plan blocked | PASS |
| singleton corrected-model path blocked | PASS |
| `.mod`, YAML, and runtime-log side effects absent | PASS |
| `validate` accepts generated package | PASS |
| `validate` rejects injected runtime log in tests | PASS |
| completed-derivation and implementation-readiness overclaims avoided | PASS |

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Result:

```text
56 passed in 0.22s
```

Manual run:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out /tmp/ai_junior_pi_hbp02_cli_spike_manual --no-run --no-model-files --no-yaml
```

Result:

```text
status: accepted
package_kind: hbp02_missing_derivation_indexing_protected_transition
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Manual validation:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_hbp02_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
checked_file_count: 7
```

Durable package validation:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_2026_06_18/cli_validation_result.json
```

Result:

```text
accepted: true
errors: []
```

## Limits

This review does not claim a blinded held-out benchmark, generalization, completed derivation,
product capability, benchmark completion, implementation readiness, a real agent run,
external-tool integration, AI Junior PI superiority over Claude/Codex baselines, branch truth, a
singleton corrected model, funding readiness, proposal acceptance, BGS correctness, thesis
progress, `.mod` authorization, YAML authorization, runtime authorization, or unsupervised
autonomy.

The accepted result is only this: HBP-02 now runs through the same CLI product surface as PR-01,
BP-01, and HBP-01, with explicit no-run/no-model/no-YAML boundaries and validator-backed
side-effect discipline.

## Next Frontier

The natural next frontier is:

```text
TARGET_READER_REVIEW_OF_PRODUCT_SURFACE_MIGRATION
```

The current proof ladder is now reachable through one common command path. The next question is
whether this should be integrated into the proposal body, packet index, or evidence drawer so a
skeptical reviewer can see the product surface without spelunking through internal files.
