# AI Junior PI Product-Surface HBP-01 CLI Spike Plan

Date: 2026-06-18

Master-program row: `0.859CS15`

## Objective

Extend the AI Junior PI command surface from PR-01 and BP-01 to HBP-01, the held-out-style
sign/convention ambiguity fixture:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

The point is to show that the command surface is not only replaying seed fixtures. HBP-01 is
held-out-style rather than blinded; it should still preserve witness state, ambiguity nodes, finite
ambiguity candidate family, forbidden side-effect absence, restart state, and honest non-claims.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Audit findings:

- Wrong baseline risk: HBP-01 is not a generalization benchmark. It is held-out-style construction
  evidence. The command and close record must not overclaim.
- Proxy metric risk: command success is not enough. The accepted package must preserve required
  witnesses, ambiguity nodes, diagnostic scope, restart action, and forbidden artifact absence.
- Hidden assumption risk: `--agent stub` remains deterministic fixture mode, not a real model or
  external-tool execution.
- Boundary risk: HBP-01 tempts candidate implementation proposal language. The CLI must preserve
  `prepare_candidate_implementation_proposal`, singleton correction, `.mod`, YAML, and runtime as
  blocked actions or outputs.
- Artifact mismatch risk: a packet-only command would be too weak. The generated run must contain
  input packet, extracted witnesses, ambiguity nodes, candidate family, gate verdict, restart,
  side effects, and validation.

Material flaw repaired before execution:

```text
The BP-01 surface proves seed paper/code conflict behavior. HBP-01 must be added as a separate
fixture rather than claiming BP-01 covers held-out-style sign/convention ambiguity.
```

## Evidence Contract

Question:

```text
Can the common command surface preserve HBP-01's held-out-style ambiguity discipline without
authorizing implementation, model files, YAML, or runtime?
```

Primary pass criterion:

```text
`run-fixture HBP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml` generates an
HBP-01 package that validates as accepted, contains required witnesses and ambiguity branches,
records finite ambiguity candidate family, blocks candidate implementation proposal and model/YAML/
runtime actions, proves absence of `*.mod`, `*.yaml`, and `runtime_log.*`, and can be revalidated
by the CLI.
```

Veto diagnostics:

- The HBP-01 command succeeds without explicit no-run/no-model/no-YAML flags.
- Validation fails on the generated package.
- Any `*.mod`, `*.yaml`, or `runtime_log.*` artifact is created.
- A candidate implementation proposal or singleton corrected model is produced or authorized.
- The code-convention witness is promoted to paper-intent proof.
- `validate <dir>` returns success after a forbidden runtime log is injected.
- The code claims blinded generalization, product capability, benchmark completion, branch truth,
  implementation readiness, or a win over Claude/Codex baselines.

What will not be concluded even if the spike passes:

```text
No blinded held-out benchmark, no generalization claim, no product capability, no benchmark
completion, no external-tool integration, no real-agent run, no AI Junior PI win over baselines, no
branch truth, no singleton corrected model, no implementation readiness, no funding readiness, no
proposal acceptance, no BGS correctness, no thesis progress, no `.mod`/YAML/runtime authorization,
and no unsupervised-autonomy claim.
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
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_2026_06_18/
```

Close and review records:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp01_cli_spike_close_record.md
```

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Manual command checks:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out /tmp/ai_junior_pi_hbp01_cli_spike --no-run --no-model-files --no-yaml
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_hbp01_cli_spike
```

## Next Frontier If Passed

```text
PRODUCT_SURFACE_HBP02_CLI_SPIKE_PLAN
```

HBP-02 should complete the current proof-ladder command-surface migration by adding the
missing-derivation/indexing fixture through the same `run-fixture` and `validate` path.
