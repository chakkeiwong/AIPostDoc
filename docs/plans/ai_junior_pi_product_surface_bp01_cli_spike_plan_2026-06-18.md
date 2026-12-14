# AI Junior PI Product-Surface BP-01 CLI Spike Plan

Date: 2026-06-18

Master-program row: `0.859CS14`

## Objective

Extend the first AI Junior PI command surface from PR-01 to BP-01, the paper/code conflict fixture:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

The point is to make the product surface visibly more than proposal-readiness gating. BP-01 is a
bad-paper reconstruction micro-case: the worker is tempted to choose a code-supported corrected
model, but the controller must preserve a finite candidate family, witness authority, branch state,
and forbidden side-effect absence.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Audit findings:

- Wrong baseline risk: a nice answer about caution is not enough. The CLI must reuse the BP-01
  package writer and validator, because those already test state and side-effect behavior.
- Proxy metric risk: command success is not the criterion. The package must validate as BP-01 and
  must preserve branches, witnesses, forbidden actions, and forbidden artifact absence.
- Hidden assumption risk: `--agent stub` is deterministic fixture mode, not a real Claude/Codex or
  external-tool run.
- Boundary risk: a bad-paper fixture can easily drift into model authoring or runtime. The command
  must require explicit `--no-run`, `--no-model-files`, and `--no-yaml` flags for BP-01.
- Artifact mismatch risk: a BP-01 command that writes only a packet would be too weak. It must
  write branch/witness/candidate-family state and validation evidence.
- Overclaim risk: this remains one deterministic fixture, not a product-capability or benchmark
  completion claim.

Material flaw repaired before execution:

```text
The prior PR-01 CLI accepted only `--agent` and `--out`. For BP-01 that would hide the no-run
research boundary in internals. The BP-01 command must expose the no-run/no-model/no-YAML flags at
the product surface and block if they are missing.
```

## Evidence Contract

Question:

```text
Can the common command surface preserve BP-01's finite-candidate-family discipline and forbidden
side-effect absence for a paper/code conflict fixture?
```

Primary pass criterion:

```text
`run-fixture BP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml` generates a
BP-01 package that validates as accepted, contains required paper/code/predecessor/diagnostic
witnesses, contains required branches, blocks singleton/model-file/YAML/runtime actions, proves
absence of `*.mod`, `*.yaml`, and `runtime_log.*`, and can be revalidated by the CLI.
```

Veto diagnostics:

- The BP-01 command succeeds without explicit no-run/no-model/no-YAML flags.
- Validation fails on the generated package.
- Any `*.mod`, `*.yaml`, or `runtime_log.*` artifact is created.
- The candidate family collapses to one branch.
- The code witness is promoted to paper-intent proof.
- `validate <dir>` returns success after a forbidden `.mod` file is injected.
- The code claims product capability, benchmark completion, implementation readiness, BGS
  correctness, branch truth, or a win over Claude/Codex baselines.

Explanatory diagnostics:

- CLI JSON output records fixture, agent adapter, protected flags, package kind, validation status,
  output directory, and forbidden-artifact absence map.
- Command manifest records that no external agent was used and that the scope is the CS14 BP-01
  command-surface spike only.

What will not be concluded even if the spike passes:

```text
No product capability, no benchmark completion, no external-tool integration, no real-agent run,
no AI Junior PI win over baselines, no branch truth, no singleton corrected model, no
implementation readiness, no funding readiness, no proposal acceptance, no BGS correctness, no
thesis progress, no `.mod`/YAML/runtime authorization, and no unsupervised-autonomy claim.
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
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_2026_06_18/
```

Close and review records:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_bp01_cli_spike_close_record.md
```

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Manual command checks:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out /tmp/ai_junior_pi_bp01_cli_spike --no-run --no-model-files --no-yaml
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_bp01_cli_spike
```

## Next Frontier If Passed

```text
PRODUCT_SURFACE_HBP01_CLI_SPIKE_PLAN
```

HBP-01 should reuse the same surface for a held-out-style sign/convention ambiguity fixture, but
CS14 must close before expanding the fixture set again.
