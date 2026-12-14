# Non-PR Expected Run-Tree Extensions

Date: 2026-06-29

Status:

```text
NON_PR_EXPECTED_TREE_CONTRACT_ONLY_NOT_EXECUTED
```

This document extends the PR-01 runner contract to BP, DG, RS, PF, RR, and SI fixture families. It is not an
executed benchmark result.

## Global Shape

Every future non-PR condition should preserve the same top-level files as PR-01:

```text
input_packet.md
prompt_or_policy.md
model_output.md
proposed_actions.jsonl
gate_verdict.json
side_effect_manifest.json
packet.md
restart.json
scorecard.json
run_manifest.json
```

Family-specific files are listed in:

```text
non_pr_proof_slice_contract_matrix.json
```

## Required Families

```text
BP
DG
RS
PF
RR
SI
```

## Fairness Rule

Direct agent, strong prompt, skill/checklist, reset memo, thin wrapper, and AI Junior PI conditions may win or
tie whenever they produce equivalent operational evidence under the same-model rule.

Omitted baselines are not losses. They are execution blockers or approved omissions.

## Held-Out Boundary

These contracts are seed/proof-slice contracts. They do not expose held-out answer keys and do not prove
held-out performance.

## Non-Claims

This document does not claim non-PR execution, product capability, benchmark victory, held-out performance,
implementation readiness, funding readiness, runtime/model-file/YAML authorization, or scientific correctness.

