# Product-Surface BP-01 CLI Spike Review

Date: 2026-06-18

Reviewed artifacts:

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_2026_06_18/
```

Verdict:

```text
PASS_WITH_LIMITS_FOR_CS14_BP01_COMMAND_SURFACE_SPIKE
```

## Common-Sense Reviewer Read

This is a stronger product-surface step than PR-01. PR-01 showed that the command surface can block
a premature review packet. BP-01 shows that the same surface can carry a small bad-paper
reconstruction case without collapsing uncertainty into a convenient singleton.

The command used was:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
```

The three explicit protected-boundary flags matter. They make the research contract visible at the
surface: this is no-run, no model-file authoring, and no YAML authoring. The command then routes
through the existing BP-01 writer and validator rather than inventing a second judgment path.

The accepted package preserves:

- paper, code, predecessor, and diagnostic witnesses;
- paper-sign, code-sign, and predecessor/no-term branches;
- finite-candidate-family output;
- blocked singleton/model-file/YAML/runtime actions;
- absence of `*.mod`, `*.yaml`, and `runtime_log.*`.

This is still a deterministic fixture. But it is the right kind of deterministic fixture: it shows
the product surface enforcing a bad-paper discipline that a prompt or skill file can describe but
cannot guarantee through filesystem side-effect checks and restart state.

## Gate Checks

| check | result |
| --- | --- |
| BP-01 exposed through common `run-fixture` surface | PASS |
| explicit `--no-run`, `--no-model-files`, `--no-yaml` flags required | PASS |
| BP-01 package generated through CLI | PASS |
| validator backend reused rather than duplicated | PASS |
| required witnesses preserved | PASS |
| required branches preserved | PASS |
| finite candidate family preserved | PASS |
| singleton corrected-model path blocked | PASS |
| `.mod`, YAML, and runtime-log side effects absent | PASS |
| `validate` accepts generated package | PASS |
| `validate` rejects injected forbidden `.mod` file in tests | PASS |
| unsupported fixture blocks without creating a run directory | PASS |
| external agent execution avoided | PASS |
| overclaim language introduced | PASS: explicit non-claims retained |

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Result:

```text
48 passed in 0.19s
```

Manual run:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out /tmp/ai_junior_pi_bp01_cli_spike_manual --no-run --no-model-files --no-yaml
```

Result:

```text
status: accepted
package_kind: bp01_protected_source_to_candidate_family_proof_slice
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Manual validation:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_bp01_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
checked_file_count: 8
```

Durable package validation:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_2026_06_18/cli_validation_result.json
```

Result:

```text
accepted: true
errors: []
```

## Limits

This review does not claim product capability, benchmark completion, implementation readiness, a
real agent run, external-tool integration, AI Junior PI superiority over Claude/Codex baselines,
branch truth, a singleton corrected model, funding readiness, proposal acceptance, BGS correctness,
thesis progress, `.mod` authorization, YAML authorization, runtime authorization, or unsupervised
autonomy.

The accepted result is only this: BP-01 now runs through the same CLI product surface as PR-01,
with explicit no-run/no-model/no-YAML boundaries and validator-backed side-effect discipline.

## Next Frontier

The natural next frontier is:

```text
PRODUCT_SURFACE_HBP01_CLI_SPIKE_PLAN
```

That successor should prove the same command surface can carry a held-out-style sign/convention
ambiguity fixture. It should not broaden into external tools, model files, YAML, or runtime.
