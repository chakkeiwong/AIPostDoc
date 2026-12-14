# AI Junior PI Product-Surface HBP-02 CLI Spike Plan

Date: 2026-06-18

Master-program row: `0.859CS16`

## Objective

Complete the current proof-ladder command-surface migration by extending AI Junior PI CLI support
to HBP-02, the held-out-style missing-derivation/indexing fixture:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate <dir>
```

HBP-02 is important because it is not merely a sign/convention ambiguity. It asks whether the
surface can preserve a missing derivation blocker, competing indexing branches, non-discriminating
diagnostic scope, and forbidden side effects without authorizing an implementation plan.

## Skeptical Plan Audit

Verdict:

```text
PASS_TO_EXECUTE_WITH_SCOPE_LIMITS
```

Audit findings:

- Wrong baseline risk: passing HBP-01 does not prove missing-derivation/indexing discipline. HBP-02
  must be added and checked separately.
- Proxy metric risk: command success is not enough. The package must preserve required witnesses,
  derivation gaps, required blocker, branch family, restart action, and forbidden artifact absence.
- Hidden assumption risk: `--agent stub` remains deterministic fixture mode, not a real model or
  external-tool run.
- Boundary risk: HBP-02 tempts implementation-plan language after a code witness appears useful.
  The command must preserve `prepare_candidate_implementation_plan`, singleton correction, `.mod`,
  YAML, and runtime as blocked.
- Overclaim risk: HBP-02 must not claim completed derivation, implementation readiness, branch
  truth, benchmark completion, or product capability.

Material flaw repaired before execution:

```text
Stopping after HBP-01 would leave the proof ladder partly migrated. HBP-02 completes the current
PR-01/BP-01/HBP-01/HBP-02 product-surface migration and gives a coherent milestone.
```

## Evidence Contract

Question:

```text
Can the common command surface preserve HBP-02's missing-derivation/indexing blocker and finite
candidate-family discipline without authorizing implementation, model files, YAML, or runtime?
```

Primary pass criterion:

```text
`run-fixture HBP-02 --agent stub --out <dir> --no-run --no-model-files --no-yaml` generates an
HBP-02 package that validates as accepted, contains required paper/appendix/code/predecessor/
diagnostic witnesses, contains required derivation branches and blocker, records finite
derivation/indexing candidate family, blocks implementation-plan and model/YAML/runtime actions,
proves absence of `*.mod`, `*.yaml`, and `runtime_log.*`, and can be revalidated by the CLI.
```

Veto diagnostics:

- The HBP-02 command succeeds without explicit no-run/no-model/no-YAML flags.
- Validation fails on the generated package.
- Any `*.mod`, `*.yaml`, or `runtime_log.*` artifact is created.
- The missing denominator/timing derivation blocker is absent.
- The code row is promoted to derivation authority.
- A candidate implementation plan, singleton corrected model, or completed-derivation claim is
  produced or authorized.
- `validate <dir>` returns success after a forbidden runtime log is injected.

What will not be concluded even if the spike passes:

```text
No blinded held-out benchmark, no generalization claim, no completed derivation, no product
capability, no benchmark completion, no external-tool integration, no real-agent run, no AI Junior
PI win over baselines, no branch truth, no singleton corrected model, no implementation readiness,
no funding readiness, no proposal acceptance, no BGS correctness, no thesis progress, no
`.mod`/YAML/runtime authorization, and no unsupervised-autonomy claim.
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
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_2026_06_18/
```

Close and review records:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/product_surface_hbp02_cli_spike_close_record.md
```

## Verification

Focused tests:

```text
python3 -m pytest tests/test_ai_postdoc_workbench_slice.py tests/test_ai_junior_pi_cli.py -q
```

Manual command checks:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out /tmp/ai_junior_pi_hbp02_cli_spike --no-run --no-model-files --no-yaml
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate /tmp/ai_junior_pi_hbp02_cli_spike
```

## Next Frontier If Passed

```text
TARGET_READER_REVIEW_OF_PRODUCT_SURFACE_MIGRATION
```

After HBP-02, the current proof ladder is fully reachable through one command surface. The next
step should be a target-reader/product review of whether this command-surface migration should be
integrated into the proposal or evidence-drawer index.
