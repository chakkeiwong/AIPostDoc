# Audit-Replicate Controller Mission Control

Status:

```text
AUDIT_REPLICATE_CONTROLLER_MISSION_CONTROL_ACTIVE
```

This file is the lane-level mission control for turning the long BGS
replication and audit exercise into a reusable one-command forensic
replication controller.

It supplements, but does not replace,
`docs/AIpostdoc/mission_control.md`. The repository-level AI Junior PI mission
control remains authoritative for the broader product/proposal lane. This file
is authoritative for the audit-replicate controller lane.

## Mission

Build a domain-specific research controller that can run:

```bash
aipostdoc audit-replicate run --paper <paper.json> --corpus <corpus_dir> --out <output_dir>
```

and produce the strongest defensible replication package for a scholarly paper:

- durable source corpus;
- foundation and predecessor derivations;
- equation, notation, assumption, and code inventories;
- candidate model tree;
- executable model variants and diagnostics;
- pydsge/Dynare or closest relevant code alignment when applicable;
- synthetic and same-object validation attempts;
- figure/table/appendix replication or best-available reconstruction;
- final human-readable report PDF;
- final code package;
- true-blocker certificates and explicit nonclaims when exact replication is
  impossible.

The controller must not promise exact replication of arbitrary papers. Its
scientific contract is:

```text
exact replication where evidence and artifacts allow;
otherwise best defensible reconstruction plus true-blocker certificate.
```

## Operating Rule

Every task in this lane must answer:

```text
Which audit-replicate milestone does this implement, validate, or protect?
```

If the answer is unclear, stop and patch the plan before execution.

## Canonical BGS Seed Evidence

The first worked example and benchmark trace is the BGS lane:

- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex`
- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf`
- `docs/AIpostdoc/finalBGS/bgs_final_mathdevmcp_audit_close_record_d447.md`
- `docs/AIpostdoc/finalBGS/bgs_final_senior_pi_readout_d447.md`
- `docs/AIpostdoc/finalBGS/d447_mathdevmcp_developer_feedback_2026_07_07.md`
- `docs/plans/bgs_d447_mathdevmcp_final_document_audit_master_program_2026_07_07.md`

The BGS trace is a training trace, regression target, and benchmark exemplar.
It is not proof that the controller can replicate any paper automatically.

## Default Workflow Spine

The controller must implement the following gated sequence:

```text
intake_and_scope_gate
-> durable_corpus_gate
-> foundation_derivation_gate
-> equation_notation_assumption_inventory_gate
-> code_data_inventory_gate
-> candidate_tree_gate
-> executable_model_gate
-> cross_implementation_alignment_gate
-> synthetic_validation_gate
-> figure_table_appendix_replication_gate
-> best_available_reconstruction_gate
-> final_report_and_code_package_gate
-> reviewer_readback_gate
```

Each gate must either:

- close with evidence;
- repair and rerun;
- expand a source-backed hypothesis node; or
- write a true-blocker certificate.

Stopping after a local success, a single failure, or an artifact count increase
is invalid unless the gate's explicit stop condition is met.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Can the controller turn a paper plus public/package-local evidence into the strongest defensible replication report and code package? |
| Baseline | The manual BGS forensic replication trace and D447 final report package. |
| Primary product criterion | A command-line controller can create, resume, validate, and close a governed replication run directory for a target paper. |
| Primary scientific criterion | For each paper lane, the final output distinguishes exact replication, partial replication, best reconstruction, and true blockers with evidence. |
| Veto diagnostics | Source corpus missing, foundation skipped, code/data unchecked when relevant, candidate tree collapsed too early, diagnostics promoted to proof, final PDF missing, generated governance artifacts substituted for reader-facing report/code, private/nonpublic evidence overclaimed. |
| Explanatory diagnostics | Artifact counts, row counts, runtime logs, local search hits, MathDevMCP output, Claude/Codex reviews, sampler diagnostics, figure similarity metrics. |
| Not concluded | Universal replication ability, exact replication of arbitrary papers, scientific truth, publication acceptance, product readiness, or unsupervised autonomy beyond validated runs. |

## Required Run Directory Contract

Every audit-replicate run must create a durable run directory:

```text
docs/AIpostdoc/audit_replicate_runs/<paper_id>_<date>/
  run_manifest.json
  controller_state.json
  phase_ledger.md
  evidence_contract.md
  source_corpus/
  foundation/
  inventories/
  candidate_tree/
  code/
  diagnostics/
  figures_tables/
  appendix_lanes/
  report/
  reviews/
  close_record.md
```

## Milestone Control

Milestones live in:

```text
docs/AIpostdoc/audit_replicate_controller/milestones.json
```

The live state lives in:

```text
docs/AIpostdoc/audit_replicate_controller/state.json
```

Validate this lane with:

```bash
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

## Nonclaims

The audit-replicate controller lane does not currently claim:

- product readiness;
- universal paper replication;
- exact replication without same-object evidence;
- final scientific truth;
- publication acceptance;
- autonomous execution without bounded gates;
- replacement of senior-PI judgment.

## Academic Research Operating Profile

The active threat model is:

```text
docs/AIpostdoc/audit_replicate_controller/academic_research_threat_model_2026_07_13.md
```

This is a trusted academic workspace. Scientific integrity, reproducibility,
source/code alignment, numerical validity, and accidental cross-lane mutation
are active risks. Product-grade defenses against malicious local users are
deferred until an observed failure or deployment change justifies them.

Tier A routine local work and Tier B bounded public scholarly retrieval plus
short CPU-only diagnostics have standing authority under the threat model.
Tier C actions still require an explicit human decision. V39 Phase 3B remains
unexecuted and is retained as a deferred hardening design, not a prerequisite
for the fresh scientific pilot.

For this lane, the threat model's minimum sufficient scientific workflow takes
precedence over older Audit-Replicate runbook ceremony. A live scientific plan,
focused checks, one consolidated result record, and material review when
needed are sufficient. Separate subplans, close records, reset memos, plan-hash
locks, and fixed review-loop counts are not prerequisites unless they preserve
otherwise missing evidence or a real decision boundary. This precedence does
not weaken source provenance, skeptical preflight, evidence contracts,
numerical vetoes, uncertainty reporting, reproducibility, shared-worktree
safety, scientific nonclaims, or Tier C approval boundaries.

## Active Repair Frontier

The active milestone is:

```text
arc_milestone_18_evidence_authority_and_capability_closure
```

The 2026-07-16 final-product program recorded a provisional close at the
single-user academic recipe boundary. A subsequent mission-level code audit
reproduced ten defects in outcome authority, failure/no-run closure, contract
enforcement, gate coverage, package integrity, and Git reproducibility. The
active defect ledger and repair plan are:

```text
docs/AIpostdoc/audit_replicate_controller/mission_gap_backlog.json
docs/AIpostdoc/audit_replicate_controller/mission_defect_backlog_2026_07_16.json
docs/plans/audit_replicate_milestone17_scientific_contract_repair_2026_07_16.md
```

Milestone 15 and its HP run remain historical evidence for a typed recipe
executor and restart substrate. They no longer establish mission completion.
Milestone 17 P1-P6 closed nine reproduced defects and passed the fresh re-audit;
the result is
`docs/plans/audit_replicate_milestone17_scientific_contract_repair_2026_07_16_result.md`.
The authorized commit and clean-checkout audit then disproved that narrow
pending-only assessment: the detached tree failed two retained-source
provenance tests, exact replication remained self-certifiable, failure and
gate states remained overpromoted, and scientific production remained L1
typed-recipe execution. Milestone 17 remains historical repair evidence.
Milestone 18 completed the finite L1/L2 correction program with L3 unproven:

```text
docs/AIpostdoc/audit_replicate_controller/mission_defect_backlog_milestone18_2026_07_16.json
docs/plans/audit_replicate_milestone18_evidence_authority_and_capability_closure_2026_07_16.md
docs/plans/audit_replicate_milestone18_evidence_authority_and_capability_closure_2026_07_16_result.md
```

The controller now separates engineering and scientific failure classes,
requires independently bound targets for exact replication, computes gate
status from evidence, produces substantive evidence reports, and exposes a
restartable `draft_unreviewed` L2 producer. Hansen and Aguiar-Gopinath local
portability checks establish target-neutral L2 draft production only. They do
not establish L3 generated-recipe execution. The broader mission backlog keeps
generic scientific production, replacement of expert orchestration, and full
production-adapter coverage partially open.

Milestone 16 terminalized the six Aguiar-Gopinath scientific questions: two
close from source evidence and four remain true blocked with best
reconstructions and exact overturning evidence. No automatic successor is
active. Completion does not authorize runtime, data work, publication,
commit/push, claim promotion, or a universal-replication claim.

## Historical Milestone 14 Close

Milestone 10 closed the selected-surface method and code-lineage obligations.
The target is published Mexico Table 5 panel A, specification 1, with two
fitted calibration checks and eight diagnostics. SGU (2003) was technically
read for the debt closure. Dynare 5.3 `agtrend.mod` was recovered and excluded
as a working-paper/GHH object; the separate `agmodel.mod` filename remains an
honest lineage ambiguity. The paper's theoretical moments remain distinct from
Pfeifer's finite simulated comparator.

Milestone 10 closed as:

```text
AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETE_RUNTIME_CONTRACT_FROZEN_AUTHORITY_REQUIRED
```

The result is
`docs/AIpostdoc/results/audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md`.
The exact Tier C authority was granted on 2026-07-14 against plan SHA-256
`2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92`
and runtime-contract SHA-256
`f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf`.
Two initial authorized launches stopped on their first preflight process and
remain immutable engineering evidence. The third exact authorization used the
preprocessor-valid repair in fresh `full_v3`: both preflight processes passed,
the conditional expansion activated, and all 20 serial CPU-only cases passed
every runtime veto. The authority is consumed. The result is a numerically
valid finite-simulation comparator with mixed compatible/inconclusive Table 5
classifications, not exact theoretical-moment or empirical replication.

Milestone 11 then closed the reader package and generic reviewed-evidence
replay. The four-page report and 29-file package passed no-model verification,
render/readback inspection, and independent material review. A fresh generic
replay accepted with one adapter receipt and five controller-owned transitions,
without model execution. The scientific verdict remains:

```text
NUMERICALLY_VALID_FINITE_SIMULATION_RECONSTRUCTION_WITH_MIXED_COMPATIBILITY
```

Milestone 12 closed the exact-same-object scoping question. At that time, a first-order
spectral population-moment bridge is the preferred route to the ten Table 5
point moments: reconstruct nonstationary log levels with `G_(t-1)`, apply the
two-sided HP transfer with lambda 1600, integrate filtered spectra for level
moments, and use unfiltered output growth. Claude Opus agreed with the bounded
mathematical review. At that milestone, historical author runtime was
unrecovered, `mu_g` for specification 1 was a labeled transfer hypothesis, and the printed
delta-method standard errors remain blocked by the missing parameter
covariance and convention evidence. The verdict is:

```text
POINT_MOMENT_BRIDGE_READY_FOR_SEPARATE_AUTHORIZATION_WITH_EXACT_TABLE_UNCERTAINTY_BLOCKED
```

Milestone 13 implemented and validated the deterministic spectral operator
against analytical and synthetic state-space fixtures. The focused suite
passed 19/19; the full Audit-Replicate suite passed 497/497; the synthetic grid
converged with confirmation at 2048 points; and independent Lyapunov and
lag-one covariance errors were below `5e-15`. No model or target comparison
ran. The verdict is:

```text
IMPLEMENTATION_VALIDATED_MODEL_EXTRACTION_PLAN_REQUIRED
```

Milestone 14 closed the registered program with limits. The accepted `full_v3`
paper-beta MAT result already retained the complete Dynare 5.0 first-order
decision rule, so no new model process or Tier C runtime was required. The
no-execution extractor reproduced 99,999 observable stored transitions to
maximum error below `9e-16`, verified exact decision-rule identity across ten
paper-beta seeds, and mapped contemporaneous shocks through an augmented state.
The spectral/Lyapunov covariance errors were below `2.2e-15`, and grid
convergence passed with confirmation at 4096 points.

All ten Table 5 panel A specification-1 point moments were produced. Eight
agree with the published cells at two decimals. `sigma(c)/sigma(y)` gives
`1.265234787279201` versus `1.26`; `sigma(I)/sigma(y)` gives
`2.590435056425837` versus `2.60`. These are reported scientific outcomes, not
validity failures or evidence that the paper is wrong. The primary Opus result
review returned `AGREE`. The verdict is:

```text
POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS
```

Milestone 14 has no automatic Aguiar runtime successor. New empirical/GMM
reconstruction, historical author-runtime recovery, alternative `mu_g`
decision rules, publication, or product work requires a new explicit human
scope. At Milestone 14 close, this scientific boundary did not close the
separate reusable-controller mission gaps; the later final-product program did.

Milestone 19 remains historical evidence for bounded reviewed-recipe execution.
The 2026-07-22 mission audit showed that this does not close raw-corpus
scientific discovery: the controller still needs structured paper/code graphs,
source-derived evidence obligations, orthogonal specialist analysis, a valid
reference scorer, and a bridge from adjudicated findings into reviewed
recipes. Milestone 20 is the active repair frontier for that missing scientific
middle. Its governing program is:

```text
docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md
```

The following block is the single machine-readable active-frontier contract.
Surrounding prose and historical milestone mentions are not authoritative.

<!-- BEGIN AUDIT_REPLICATE_ACTIVE_FRONTIER_CONTRACT -->
```json
{
  "schema_version": "audit_replicate_active_frontier.v1",
  "milestone_id": "arc_milestone_20_generic_scientific_audit_engine",
  "phase_id": "milestone20_p10e_generic_consequence_relation_synthesis",
  "status": "complete_with_limits",
  "plan_file": "docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md",
  "next_action_class": "no_automatic_successor_new_architecture_scope_required"
}
```
<!-- END AUDIT_REPLICATE_ACTIVE_FRONTIER_CONTRACT -->

The prior grouped v5 Phase 10d close is scientifically invalid under the
physical LF-delimited source-coordinate contract. Two specialist packets bound
obligation `eo-obligation-8c31b2016616023f47cc` to supplement line 743 even
though the physical file ends at line 737. Python form-feed handling created
the stale logical-line coordinate. The old v5 artifacts remain historical
diagnostics only: they do not establish a valid improvement, close Phase 10d,
or unlock Phase 10e. The live frontier is a fresh versioned Phase 10d rerun
with byte-identical independent preparations and a pre-review physical
source-span bounds gate.

The fresh grouped v6 Phase 10d rerun passed the physical-anchor, packet,
adjudication, and deterministic-score validity gates, but scored only
`1 exact / 2 partial / 14 missed` with 8 critical families not exact. It is
valid development evidence and fails the unchanged promotion gate. The next
frontier is paper-neutral consequence-bearing relation synthesis; validation
and held-out work remain blocked.

All prior Born-Pfeifer and Aguiar-Gopinath runtime authorities are consumed and
disabled. `full_v1` and `full_v2` are immutable partial evidence; `full_v3` is
immutable complete evidence. None may be restarted in place.

### Phase 10e Terminal Development Decision

Phase 10e is closed as a terminal development measurement. Four fresh
packet-bound specialist reviews were valid, physical reviewer and grouped-
member anchors were in bounds, adjudication used no vote, and the candidate
and repeated scores were byte-identical. The v8e candidate scored `1 exact / 1
partial / 15 missed`, with 8 critical families not exact, versus valid grouped
v6 at `1 exact / 2 partial / 14 missed`. The consequence-relation repair did
not improve the development benchmark.

Decision: `terminal_development_rejection_no_automatic_repair`. This is
evidence against this repair route, not evidence that the broader
audit-replicate mission is false. Validation and held-out work remain blocked.
Do not run another Corenflos repair, packet/reviewer round, scorer retuning,
alias change, or reference change under this frontier. A future attempt
requires a newly scoped architecture and explicit human direction.
Milestone 13 local implementation authority is consumed. Milestone 14 is
complete with limits; model authoring, model execution, and new decision-rule
branches remain unauthorized. Milestone 16 remains complete with limits.
Milestones 15 and 17 are historical provisional-close and repair evidence
superseded by Milestone 18's bounded L1/L2 close. Milestone 19 completed the
reviewed-recipe frontier at bounded L3 on two fresh source-specific pilots:
Baxter-King command execution closed as `partial_replication`, and the
Grossman-Saffer no-run path closed as `true_blocked_with_reconstruction` with
zero processes. Its nine literal recipe/execution contract rows are closed,
but the later mission audit rejects interpreting that bookkeeping as closure of
generic raw-corpus scientific discovery or replacement of expert recipe
authoring. Review evidence is fresh-context same-provider because the Claude
gate was denied by external-disclosure policy; provider-external portability,
universal replication, autonomous recipe invention, and product readiness
remain unclaimed.
The implementation/evidence commit `fa9ff36152060372cd4ebfbc68fe583166838417`
failed its first detached proof because four retained Matlab witnesses were
still stored as normalized LF blobs. Repair commit
`cf3daa280e114cc233945bfebb41330084a0eb3c` preserves the archived CRLF bytes;
its detached clean worktree passes all 587 lane tests and both mission
validators. This closes the committed-tree reproducibility limit for the
tested lane surface without broadening the scientific or product claim.
No milestone carries implicit runtime, publication,
commit/push, destructive-action, or claim-promotion authority.
Private/paywalled access, broad
download, install, GPU, mutation of retrieved originals, extra branches/seeds/
retries, publication, commit/push, destructive action, and claim/default/
product promotion remain forbidden. V39 Phase 3B remains deferred because no
malicious-local or deployment integrity trigger has appeared.
