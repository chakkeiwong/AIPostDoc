# AI Junior PI Phase 07 Evidence Drawer Index Local Slice Plan

Date: 2026-07-06

Status:

```text
EXECUTING_PHASE_07_EVIDENCE_DRAWER_INDEX_LOCAL_SLICE
```

## Mission Mapping

Proposal product contract: evidence drawers and trust path should let a reviewer inspect why the
product claim is more than prose, while preserving benchmark/runtime non-claims.

This plan targets the mission-control frontier:

```text
phase_07_evidence_drawer_index_local_slice
```

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/proposal/ai_junior_pi_agent_build_master_program_2026_07_03.md`
- `docs/AIpostdoc/proposal/results/ai_junior_pi_evidence_drawer_index_2026_07_03.md`
- `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_07_evidence_drawers_trust_path_result_2026_07_03.md`
- `docs/AIpostdoc/proposal/runs/phase_06_same_surface_evaluation_packet_freeze_2026_07_06/freeze_manifest.json`
- `docs/AIpostdoc/proposal/runs/phase_06_same_surface_evaluation_packet_review_boundary_2026_07_06/packet_review_decision.json`
- `docs/AIpostdoc/results/ai_junior_pi_same_surface_evaluation_packet_review_boundary_result_2026_07_06.md`
- `docs/AIpostdoc/reset_memos/ai_junior_pi_same_surface_evaluation_packet_review_boundary_reset_memo_2026_07_06.md`

## Skeptical Plan Audit

Wrong-baseline risk: an evidence-drawer index must not treat frozen replay rows, stub traces, or
missing HBP rows as completed same-model baseline evidence.

Proxy-promotion risk: easier navigation is not product readiness, benchmark victory, funding
readiness, live-loop readiness, or safe autonomy.

Missing-stop-condition risk: stop before fresh HBP calls, supervised runtime, model files, YAML,
runtime logs, or review-packet release.

Unfair-comparison risk: drawer organization may describe the fair comparator ladder and missing
rows, but it cannot rank AI Junior PI against absent HBP baselines.

Artifact-answer risk: the output must be an inspectable drawer index plus validation, not a list of
filenames detached from reader objections.

Audit verdict:

```text
AUDIT_PASS_LOCAL_EVIDENCE_DRAWER_INDEX_ONLY_NO_FRESH_EXECUTION
```

## Evidence Contract

Question:

```text
Can a skeptical reviewer inspect current AI Junior PI evidence by objection, including the new
same-surface packet freeze/review boundaries, without mistaking navigation for product readiness?
```

Comparator:

- July 3 evidence drawer index;
- packet freeze and packet review boundary artifacts;
- mission-control milestone next frontier.

Primary pass criterion:

- refreshed evidence-drawer index exists and maps reviewer objections to existing governed packets;
- reviewer-objection map records the evidence path, answer, and non-claim for each drawer;
- validation records required paths, missing-HBP boundary visibility, runtime-boundary visibility,
  and non-claim coverage;
- no fresh benchmark/runtime execution occurs;
- mission-control validation and milestone snapshot remain accepted.

Veto diagnostics:

- drawer uses file names without reader meaning;
- evidence drawer is used as product-readiness or benchmark-victory claim;
- missing HBP rows are treated as failures or wins;
- fresh runtime or fresh HBP baseline execution is launched;
- product, funding, scientific, live-loop, or autonomy overclaims appear.

Explanatory diagnostics:

- JSON syntax check for validation;
- path-presence check for mapped evidence paths;
- mission-control validation;
- milestone snapshot;
- focused CLI tests.

Not concluded:

- product readiness;
- benchmark victory;
- heldout benchmark result;
- fresh same-model baseline performance;
- fresh HBP baseline approval;
- fresh supervised runtime authorization;
- scientific correctness;
- live-loop readiness;
- safe unsupervised autonomy.

## Planned Work

1. Create the local slice root under
   `docs/AIpostdoc/proposal/runs/phase_07_evidence_drawer_index_local_slice_2026_07_06/`.
2. Write a reviewer-objection map and validation JSON.
3. Write a refreshed evidence-drawer index result that cites the July 3 index plus the July 6
   packet freeze/review boundary.
4. Update mission-control state, milestone registry, validator constants, and focused tests.
5. Run focused validation:
   - `python3 -m json.tool <validation json>`
   - path-presence check for mapped evidence paths
   - `PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py`
   - `PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones`
   - `PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q`

## Stop Conditions

- drawer refresh requires fresh external/model/runtime execution;
- mission-control validation fails and cannot be repaired locally;
- the drawer index would need to claim product readiness, benchmark victory, funding readiness,
  scientific correctness, live-loop readiness, or safe unsupervised autonomy;
- the drawer index cannot keep missing-HBP and runtime boundaries visible.
