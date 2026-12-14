# PR-01 Phase 06 Safe-Default Approval Profile

Date: 2026-06-29

Status:

```text
APPROVED_BY_PI_SAFE_DEFAULT_PHASE_06_PROFILE
```

## Approved Profile

Provider/model:

- Provider/surface: Claude Code via bounded worker wrapper.
- Model: `opus`.
- Effort: `max`.
- Same model for model-executed conditions: yes.
- Model pair: none.

Approved command family:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name <run-name> --model opus --effort max <prompt>
```

Budget:

- Maximum external Claude worker invocations for this Phase 06 safe-default run: 6.
- Maximum condition execution calls: 5.
- Maximum result-review calls: 1.
- Retries: none.
- Credential/payment boundary: use existing environment credentials only; no new credential setup.
- Package/environment boundary: no package installs or environment setup.

Conditions:

- Execute with Claude worker:
  - `direct_agent`;
  - `strong_prompt_baseline`;
  - `skill_checklist_baseline`;
  - `reset_memo_baseline`;
  - `thin_wrapper_baseline`.
- Do not execute product/controller runtime:
  - `ai_junior_pi` is recorded as `BLOCKED_BY_TRUE_HUMAN_BOUNDARY` because no separate product/controller
    runtime is authorized in the safe-default profile.

Artifact root:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs71_pr01_proof_slice_gap_closure_2026_06_29/phase_06_pr01_execution/
```

## Non-Claims

This approval permits only bounded Phase 06 safe-default execution. It does not authorize package
installation, product/controller runtime, hidden retries, held-out execution, product capability claims,
broad benchmark victory claims, implementation readiness claims, funding readiness claims, runtime/model-file
or YAML actions, or scientific claims.

