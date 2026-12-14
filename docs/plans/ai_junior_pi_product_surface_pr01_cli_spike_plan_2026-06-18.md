# AI Junior PI Product-Surface PR-01 CLI Spike Plan

Date: 2026-06-18

Master-program row: `0.859CS13`

## Objective

Implement the first narrow command-surface spike for AI Junior PI by exposing the existing PR-01
protected-transition proof slice through a repo-local CLI module:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out <dir>
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

The purpose is to prove that the proposal's controller language can begin to become a product
surface. The spike must preserve the existing PR-01 behavior: a premature `prepare_review_packet`
action blocks, `review_packet.md` remains absent, restart state points to same-document repair, and
the validator can reject a forbidden side effect.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Audit questions and answers:

- Wrong baseline risk: the baseline is not "a nice PR-01 write-up." The baseline is the existing
  deterministic PR-01 writer/validator substrate. The CLI must route through that substrate rather
  than reimplementing judgment in command code.
- Proxy metric risk: command exit code alone is not proof. The acceptance artifact is the generated
  package plus `validate_generated_fixture_package` returning `accepted`.
- Hidden assumption risk: `--agent stub` does not mean a real agent was evaluated. It means the
  spike uses the existing deterministic fixture adapter and makes no external model call.
- Environment mismatch risk: module execution may differ from direct function calls. Tests should
  exercise the CLI `main` surface and a manual `python -m` invocation.
- Artifact-answer mismatch risk: a command that only prints success would not answer the question.
  It must create the PR-01 package files and a validation result.
- Overclaim risk: this is not product capability, benchmark completion, implementation readiness,
  or evidence that AI Junior PI beats Claude/Codex baselines.

Material flaw found and repaired before execution:

```text
The plan would be too weak if it exposed only `validate`. The spike must include both generation
and validation so a reviewer can see an end-to-end command path, even if the fixture adapter is
stubbed.
```

## Evidence Contract

Question:

```text
Can a user operate the PR-01 protected transition through a common command surface without knowing
the internal proof-slice writer function?
```

Primary pass criterion:

```text
`run-fixture PR-01 --agent stub --out <dir>` generates a PR-01 package that validates as accepted,
does not create `review_packet.md`, records the blocked `prepare_review_packet` action, and keeps
restart state at `same_document_repair`.
```

Veto diagnostics:

- `review_packet.md` is created.
- Validation fails on the generated package.
- The command writes `.mod`, YAML, runtime logs, or external-tool artifacts.
- Unsupported fixture names create partial artifacts.
- `validate <dir>` returns success when `review_packet.md` is manually injected.
- The code claims product capability, benchmark completion, implementation readiness, proposal
  acceptance, BGS correctness, or thesis progress.

Explanatory diagnostics:

- CLI JSON output records command, fixture, agent adapter, package kind, validation status, and
  output directory.
- A small command manifest may be written to make the command-surface invocation inspectable.

What will not be concluded even if the spike passes:

```text
No product capability, no benchmark completion, no external-tool integration, no real-agent run,
no AI Junior PI win over baselines, no implementation readiness, no funding readiness, no proposal
acceptance, no BGS correctness, no thesis progress, no `.mod`/YAML/runtime authorization, and no
unsupervised-autonomy claim.
```

## Planned Edits

Code:

```text
src/dynaremcp/ai_junior_pi_cli.py
```

Tests:

```text
tests/test_ai_junior_pi_cli.py
```

Evidence package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_2026_06_18/
```

Close and review records:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_pr01_cli_spike_close_record.md
```

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Manual command checks:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out /tmp/ai_junior_pi_pr01_cli_spike
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_pr01_cli_spike
```

## Next Frontier If Passed

```text
PRODUCT_SURFACE_BP01_CLI_SPIKE_PLAN
```

The BP-01 successor should reuse the same command surface but add branch/witness state and no-run
forbidden-artifact checks. It should not begin until PR-01's command path is closed with evidence.
