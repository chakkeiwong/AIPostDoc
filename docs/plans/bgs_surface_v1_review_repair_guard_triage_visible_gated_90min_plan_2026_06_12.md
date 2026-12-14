# BGS Surface V1 Review, Repair, And Guard Triage Visible-Gated 90-Minute Plan

Date: 2026-06-12

Execution mode:

```text
VISIBLE_GATED_EXECUTION_MODE
VISIBLE_GATED_EXECUTION_ANTI_MICRO_OBJECTIVE
SENIOR_PI_MEETING_CADENCE_EXECUTION
```

## Objective

Run a meeting-scale no-runtime BGS objective block:

```text
BGS_SURFACE_V1_REVIEW_REPAIR_AND_GUARD_TRIAGE_90MIN_BLOCK
```

This block starts from the existing comments-only authoring surface V1, then reviews, repairs,
triages unresolved source/guard issues, and produces a senior-PI readout. It is not another
single-artifact surface-creation task.

## Evidence Contract

| field | value |
| --- | --- |
| question | Is `SURFACE-BGS-COMMENTS-ONLY-AUTHORING-V1-BRANCH-GUARDED` actually useful as a senior-PI-inspectable no-runtime control surface, or does it need repair before any next scientific gate? |
| baseline/comparator | Baseline is completed row `0.859AF` and its VGE surface package; comparator is rejecting the surface as decorative/too thin and returning to contract repair. |
| primary criterion | Complete a VGE block with adversarial review, same-surface repair if needed, source/guard triage, final surface/readout verdict, and stop handoff. |
| veto diagnostics | Any `.mod`, YAML, executable pseudo-code, solver syntax, calibration assignment, runtime command, branch deletion, guard hiding, YAML-oracle drift, or forbidden progress claim. |
| explanatory diagnostics | Which branch/guard obligations remain unresolved, whether the surface teaches the uncertainty to a PI, and which next gate is scientifically justified. |
| artifact preserving result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_surface_v1_review_repair_guard_triage_2026_06_12/` |
| not concluded | No BGS correctness, candidate model readiness, executable readiness, runtime readiness, thesis progress, product capability, funding readiness, or unsupervised-autonomy certification. |

## Minimum Work Floor

This block may not stop after precheck or surface inspection. It must complete at least the
following substantive phases unless a true boundary appears:

| phase | objective | output |
| --- | --- | --- |
| `phase_00` | precheck and import surface V1 state | runbook, ledger, precheck result |
| `phase_01` | adversarial contract review of surface V1 | review matrix with pass/block rows |
| `phase_02` | same-surface repair if review finds fixable gaps | repaired surface or no-repair certificate |
| `phase_03` | source/guard disposition triage | L64 C.75, CBL, OBC, QE/YAML/runtime next-gate map |
| `phase_04` | senior-PI readout and next objective recommendation | stop handoff and master-row-ready close record |

## Safe Deepening Chain

If a phase closes early and no true boundary appears, continue to the next safe phase:

```text
surface_precheck
-> adversarial_review
-> same_surface_repair
-> guard_source_triage
-> senior_PI_readout
```

Do not stop merely because:

```text
surface_exists
review_table_exists
veto_checklist_passes
one local review passes
```

## Phase Details

### Phase 00: Precheck

Entry conditions:

```text
0.859AF exists
surface V1 package exists
surface close record says document-mode pass with limits
no runtime/model/YAML authorization is present
```

Exit condition:

```text
PASS_PHASE_00_SURFACE_STATE_IMPORTED
```

### Phase 01: Adversarial Contract Review

Review the surface against:

```text
branch_vector_contract
guard_vector_contract
row_family_payload_obligations
same_artifact_veto_checklist
VGE anti-micro-objective rule
```

The review must ask whether a senior PI can understand what is selected, what remains live, what is
guarded, and what is still forbidden.

Exit condition:

```text
PASS_SURFACE_V1_REVIEW_WITH_REPAIR_LIST
```

or:

```text
BLOCK_REPAIRABLE_SURFACE_V1_CONTRACT_GAP
```

### Phase 02: Same-Surface Repair

If phase 01 finds fixable gaps, patch the existing surface or add a same-package repair note. Do
not create a parallel live surface unless the repair note explains why a new version is necessary.

Exit condition:

```text
PASS_SURFACE_V1_REPAIRED_OR_NO_REPAIR_NEEDED
```

### Phase 03: Source/Guard Disposition Triage

Create a triage map for:

```text
L64 C.75 source truth / erratum
CBL executable convention
OBC/ZLB method semantics
QE observable measurement
YAML witness-not-oracle boundary
runtime no-run boundary
```

Exit condition:

```text
PASS_GUARD_SOURCE_TRIAGE_WITH_NEXT_GATE_RECOMMENDATION
```

### Phase 04: Senior-PI Readout

Produce a readout that tells the PI:

```text
what the surface now does well
what it still cannot do
whether the next gate should be source/erratum, guard disposition, Claude review, or pause
what remains forbidden
```

Exit condition:

```text
PASS_90MIN_VGE_BLOCK_WITH_SENIOR_PI_READOUT
```

## Hard Stops

```text
NO_MOD_AUTHORING
NO_EXECUTABLE_PSEUDOCODE
NO_YAML_EDIT
NO_PYDSGE_OR_DYNARE_RUNTIME
NO_CANDIDATE_MODEL_FILE
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_BRANCH_TRUTH_CERTIFIED
NO_GUARD_SOLVED_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
```

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: starts from completed surface V1 row `0.859AF`, not from raw BGS paper or old V2 surfaces. |
| proxy metrics | `PASS`: success requires review/repair/triage/readout, not file count. |
| missing stop condition | `PASS`: phase 04 stop handoff required; early stop only for true boundary. |
| unfair comparison | `PASS`: rejecting the surface as decorative remains allowed if review finds it unhelpful. |
| hidden assumptions | `PASS`: no branch truth or guard resolution is assumed. |
| stale context | `PASS`: directly repairs the observed 7-minute micro-objective failure. |
| environment mismatch | `PASS`: no runtime environment involved. |
| artifact mismatch | `PASS`: artifact package answers whether surface V1 is useful and what next gate is justified. |

Audit verdict:

```text
PASS_TO_EXECUTE_90MIN_VISIBLE_GATED_SURFACE_REVIEW_REPAIR_BLOCK
```

## Non-Claims

This plan does not certify BGS correctness, branch truth, candidate model-file readiness,
runtime readiness, thesis progress, product capability, funding readiness, or unsupervised
autonomy.
