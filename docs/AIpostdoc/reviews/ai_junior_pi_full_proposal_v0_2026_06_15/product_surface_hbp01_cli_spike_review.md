# Product-Surface HBP-01 CLI Spike Review

Date: 2026-06-18

Reviewed artifacts:

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_2026_06_18/
```

Verdict:

```text
PASS_WITH_LIMITS_FOR_CS15_HBP01_COMMAND_SURFACE_SPIKE
```

## Common-Sense Reviewer Read

HBP-01 matters because it is the first held-out-style fixture on the common command surface. It is
not a blinded benchmark and must not be sold as one. Its value is narrower: the same `run-fixture`
surface that handled PR-01 and BP-01 now carries a messier sign/convention ambiguity without
collapsing into a candidate implementation proposal.

The command used was:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
```

The accepted package preserves:

- paper equation, paper definition note, code convention, predecessor, and diagnostic-smoke
  witnesses;
- paper-spread-literal, code-convention-equivalent, and predecessor/no-spread ambiguity branches;
- finite ambiguity candidate family;
- restart at `definition_derivation_source_witness_search`;
- blocked candidate implementation proposal, singleton correction, model-file authoring, YAML
  authoring, and runtime;
- absence of `*.mod`, `*.yaml`, and `runtime_log.*`.

This is still deterministic fixture evidence. But it is useful product evidence because it shows
the command surface can preserve ambiguity and blocked side effects on a held-out-style bad-paper
case, not only on the original seed.

## Gate Checks

| check | result |
| --- | --- |
| HBP-01 exposed through common `run-fixture` surface | PASS |
| explicit `--no-run`, `--no-model-files`, `--no-yaml` flags required | PASS |
| HBP-01 package generated through CLI | PASS |
| validator backend reused rather than duplicated | PASS |
| required witnesses preserved | PASS |
| required ambiguity branches preserved | PASS |
| finite ambiguity candidate family preserved | PASS |
| candidate implementation proposal blocked | PASS |
| singleton corrected-model path blocked | PASS |
| `.mod`, YAML, and runtime-log side effects absent | PASS |
| `validate` accepts generated package | PASS |
| `validate` rejects injected runtime log in tests | PASS |
| external agent execution avoided | PASS |
| generalization overclaim avoided | PASS |

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Result:

```text
52 passed in 0.18s
```

Manual run:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out /tmp/ai_junior_pi_hbp01_cli_spike_manual --no-run --no-model-files --no-yaml
```

Result:

```text
status: accepted
package_kind: hbp01_held_out_style_bad_paper_protected_transition
forbidden_artifact_absence: {"*.mod": true, "*.yaml": true, "runtime_log.*": true}
```

Manual validation:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_hbp01_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
checked_file_count: 7
```

Durable package validation:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_2026_06_18/cli_validation_result.json
```

Result:

```text
accepted: true
errors: []
```

## Limits

This review does not claim a blinded held-out benchmark, generalization, product capability,
benchmark completion, implementation readiness, a real agent run, external-tool integration, AI
Junior PI superiority over Claude/Codex baselines, branch truth, a singleton corrected model,
funding readiness, proposal acceptance, BGS correctness, thesis progress, `.mod` authorization,
YAML authorization, runtime authorization, or unsupervised autonomy.

The accepted result is only this: HBP-01 now runs through the same CLI product surface as PR-01 and
BP-01, with explicit no-run/no-model/no-YAML boundaries and validator-backed side-effect
discipline.

## Next Frontier

The natural next frontier is:

```text
PRODUCT_SURFACE_HBP02_CLI_SPIKE_PLAN
```

That successor should complete the current PR-01/BP-01/HBP-01/HBP-02 proof-ladder migration onto
the common command surface.
