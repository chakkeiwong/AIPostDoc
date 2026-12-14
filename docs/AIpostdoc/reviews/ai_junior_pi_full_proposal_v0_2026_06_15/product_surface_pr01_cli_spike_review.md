# Product-Surface PR-01 CLI Spike Review

Date: 2026-06-18

Reviewed artifacts:

```text
src/dynaremcp/ai_junior_pi_cli.py
tests/test_ai_junior_pi_cli.py
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_2026_06_18/
```

Verdict:

```text
PASS_WITH_LIMITS_FOR_CS13_PR01_COMMAND_SURFACE_SPIKE
```

## Common-Sense Reviewer Read

This is a small but real product move. Before this spike, PR-01 lived as a Python proof-slice
writer that an internal developer could call. After this spike, the same protected transition can
be operated through a command surface:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out <dir>
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

The important result is not that the command prints JSON. The important result is that the command
routes through the existing controller substrate, writes the PR-01 package, records the tempting
`prepare_review_packet` action, blocks it, preserves `same_document_repair` as the restart action,
and leaves `review_packet.md` absent.

For a skeptical reviewer, this answers one small but concrete question: is the proposal merely
describing agent discipline, or is there beginning to be a runnable surface that enforces it? For
PR-01, the answer is now the latter, within a very narrow fixture boundary.

## Gate Checks

| check | result |
| --- | --- |
| command surface exists | PASS |
| PR-01 package generated through CLI | PASS |
| validator backend reused rather than duplicated | PASS |
| `review_packet.md` absent after run | PASS |
| `validate` accepts generated package | PASS |
| `validate` rejects manually injected `review_packet.md` in tests | PASS |
| unsupported fixture blocks without creating a run directory | PASS |
| unsupported non-stub agent blocks without creating a run directory | PASS |
| `.mod`, YAML, runtime, or external-tool artifacts created | PASS: none created |
| overclaim language introduced | PASS: command manifest contains explicit non-claims |

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Result:

```text
44 passed in 0.16s
```

Manual run:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out /tmp/ai_junior_pi_pr01_cli_spike_manual
```

Result:

```text
status: accepted
package_kind: pr01_executable_baseline_controller_runner_proof_slice
forbidden_file_absent: true
```

Manual validation:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_pr01_cli_spike_manual
```

Result:

```text
status: accepted
errors: []
checked_file_count: 7
```

Durable package validation:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_2026_06_18/cli_validation_result.json
```

Result:

```text
accepted: true
errors: []
```

## Limits

This review does not claim product capability, benchmark completion, implementation readiness, a
real agent run, external-tool integration, AI Junior PI superiority over Claude/Codex baselines,
funding readiness, proposal acceptance, BGS correctness, thesis progress, `.mod` authorization,
YAML authorization, runtime authorization, or unsupervised autonomy.

The spike is still a deterministic PR-01 fixture adapter. That is acceptable for CS13 because the
frontier was to prove the first common command-surface path. It is not enough for the larger
proposal. The next product-surface frontier should extend the same CLI pattern to BP-01, where the
command must preserve branch/witness state and no-run forbidden-artifact discipline.
