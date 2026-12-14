# Repo Reboot Handoff Reset Memo: Two AI Postdoc Lanes

Date: 2026-07-10
Branch target: `main`

## Purpose

This memo prepares the repository for reboot after the July 10 hygiene
checkpoint. The repository currently has two active but separate lanes:

1. AI Junior PI / HBP baseline and proposal-product lane.
2. Audit-Replicate / BGS-D447 forensic replication controller lane.

Do not merge their claims. The HBP lane is a proposal/evaluation frontier. The
Audit-Replicate lane is a reusable forensic replication controller frontier
using BGS/D447 as seed evidence.

## Start Here After Reboot

Read:

```text
AGENTS.md
docs/AIpostdoc/mission_control.md
docs/AIpostdoc/mission_control_state.json
docs/AIpostdoc/mission_control_milestones.json
docs/AIpostdoc/audit_replicate_controller/mission_control.md
docs/AIpostdoc/audit_replicate_controller/state.json
docs/AIpostdoc/audit_replicate_controller/milestones.json
```

Then run:

```text
PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones
PYTHONPATH=src python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py tests/test_audit_replicate_cli.py -q
```

## Lane 1: AI Junior PI / HBP

Current state:

```text
blocked at hbp_opus_4_8_retry_or_alternate_model_authorization_decision
```

The July 7 HBP package has one invalid provider/model availability row and five
missing rows. `validate-hbp-baseline-results` is expected to block until a
fresh authorized retry, model-availability probe, alternate-model surface, or
deferral decision is explicitly made.

Authoritative current files:

```text
docs/AIpostdoc/mission_control_state.json
docs/plans/ai_junior_pi_hbp_opus_4_8_provider_availability_authorization_decision_plan_2026_07_10.md
docs/AIpostdoc/results/ai_junior_pi_hbp_opus_4_8_provider_availability_authorization_decision_result_2026_07_10.md
docs/AIpostdoc/reset_memos/ai_junior_pi_hbp_opus_4_8_provider_availability_authorization_decision_reset_memo_2026_07_10.md
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp/
```

Nonclaims:

```text
no HBP benchmark victory
no Month 5 completion
no product readiness
no funding readiness
no Opus 4.8 availability proof
no safe unsupervised autonomy
```

Do not run Claude/model/API calls for HBP unless the next authorization
explicitly names the allowed surface.

## Lane 2: Audit-Replicate / BGS-D447

Current state:

```text
V38 Phase 0-1 local deterministic scheduler-loop slice complete with limits
next safe frontier: V38 Phase 2 worker-output ingestion
```

The BGS/D447 final report and process-history artifacts are claim-boundary
evidence and seed material for the controller. They are not proof of universal
paper replication.

Authoritative current files:

```text
docs/AIpostdoc/audit_replicate_controller/state.json
docs/plans/audit_replicate_v38_live_supervised_scheduler_goal_plan_2026_07_10.md
docs/AIpostdoc/results/audit_replicate_v38_goal_gap_ledger_2026_07_10.md
docs/AIpostdoc/results/audit_replicate_v38_phase0_1_scheduler_loop_result_2026_07_10.md
docs/AIpostdoc/reset_memos/audit_replicate_v38_reboot_handoff_reset_memo_2026_07_10.md
```

Next legitimate local action:

```text
Implement `audit-replicate ingest-worker-output RUN_DIR --worker-output FILE`
as local deterministic gate-engine hardening, after a skeptical plan audit and
evidence contract.
```

The Phase 2 behavior must convert bounded worker-output fixtures into typed,
validated frontier-node proposals without trusting free prose as truth. Tests
should cover at least: a "done" claim with open work, a runtime request, a
missing-source report, and vague output.

Nonclaims:

```text
no product readiness
no universal paper replication
no exact replication without same-object evidence
no final scientific truth
no public retrieval or runtime authorization
no real worker autonomy
```

## Git Hygiene State

The hygiene rule for this checkpoint is:

```text
claim-supporting plans, ledgers, manifests, validators, reset memos, source,
tests, final reports, final PDFs, and evidence tables are tracked;
superseded generated render churn is ignored.
```

The `.gitignore` now ignores versioned Audit-Replicate process-history render
churn:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v*.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v*.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v*_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/build_log*.txt
```

The live unversioned process-history monograph/report artifacts and D447 final
committee PDF are tracked because they support claim boundaries.

## Forbidden Without Fresh Authorization

Do not launch or imply authorization for:

```text
Claude/model/API HBP retry
real Audit-Replicate worker execution
public web retrieval
Dynare runtime
pydsge runtime
MCMC/posterior sampling
source YAML/data/model edits
external disclosure
product-readiness, benchmark-victory, funding, scientific-correctness, or
unsupervised-autonomy claims
```

## Reboot Instruction

After reboot, verify both control planes before action. If asked to continue
without more detail, default to the Audit-Replicate V38 Phase 2 local
worker-output ingestion frontier unless the user explicitly redirects to the
HBP authorization decision.
