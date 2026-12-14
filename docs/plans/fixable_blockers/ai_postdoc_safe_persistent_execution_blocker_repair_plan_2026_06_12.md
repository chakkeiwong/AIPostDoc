# Fixable Plan Blocker Repair Plan

Artifact class:

```text
fixable_plan_blocker_repair_plan
```

## Blocker Identity

Blocker ID:

```text
AI-POSTDOC-FPBR-2026-06-12-SAFE-PERSISTENT-EXECUTION
```

Date: 2026-06-12

Triggering observation:

The BGS/AI-PostDoc workflow repeatedly returned to the PI after approximately one small artifact,
one local review, or one named "next frontier", even when the next safe source-led substep was
already identified and did not require runtime/model-authoring permission.

Stale/wrong surface:

The master program already says bundled junior-PI execution is the default, but it does not contain
a hard continuation contract that prevents an artifact checkpoint, review acceptance, or named next
frontier from becoming a stop condition.

Contradicting live evidence:

- `0.859AA` closes after the BGS v2 surface reader audit and first derivation packet.
- The close record names `L64A_SDF_DEPENDENCY_PROPAGATION_DERIVATION_PACKET` as the next safe
  no-runtime frontier.
- The user repeatedly reports that the work still behaves like 10-minute supervised micro-steps.

Tempting action if unrepaired:

Create another small BGS file or another review packet, close it, and ask the PI "what next?"

## Severity

```text
major_or_repeated
```

Rationale:

The same blocker class has recurred across scholarly reconstruction, controller repair, and
proposal/documentation work. It affects reusable controller behavior and could falsely present
short artifact completion as junior-PI autonomy.

Human decision boundary crossed?

```text
no
```

The repair only changes local process rules and no-runtime BGS planning. It does not authorize
runtime execution, `.mod` authoring, YAML edits, installs, private access, publication, or a
singleton BGS model choice.

## Evidence Contract

| field | value |
| --- | --- |
| question | How can the AI-PostDoc controller execute persistently without becoming unsafe or overclaiming? |
| baseline/comparator | Current master program: bundled execution is stated, but artifact/review checkpoints still function as stop points. |
| primary criterion | Master program contains a hard Safe Persistent Execution Protocol and the next BGS frontier is represented as one bundled no-runtime objective block. |
| veto diagnostics | Patch authorizes runtime/model authoring/YAML edits; patch removes stop conditions; patch treats Claude/web/review as an oracle; patch allows thesis/product/BGS correctness claims; patch overwrites unrelated work. |
| explanatory diagnostics | Focused `rg` checks for the new rule, the blocker ID, and the BGS persistent plan row. |
| artifact preserving result | This repair plan, the master program patch, the concrete BGS persistent execution plan, Claude/local review records, and a repair result. |
| not concluded | No BGS correctness, branch truth, executable readiness, thesis progress, product capability, proposal acceptance, funding readiness, or unsupervised autonomy. |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: the baseline is the live master program plus `0.859AA` close record, not a memory of the plan. |
| proxy metrics | `PASS`: duration and artifact count are not promotion criteria; substantive bundle completion is. |
| missing stop condition | `PASS`: the repair explicitly keeps runtime, model-authoring, privacy, cost, economic-choice, and invalidated-contract stops. |
| unfair comparison | `PASS`: compares current controller behavior to the user's junior-PI objective, not to human speed. |
| hidden assumptions | `PASS`: assumes source-led no-runtime derivation/documentation is safe; records blocked actions. |
| stale context | `PASS`: uses current `0.859AA` and current master-program rows. |
| environment mismatch | `PASS`: no solver/runtime/install/GPU path is involved. |
| artifact mismatch | `PASS`: target artifacts are controller/process and no-runtime BGS planning surfaces, which answer the stated question. |

Audit verdict:

```text
PASS_TO_REPAIR
```

## Repair Plan

Files to patch:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/bgs_l64a_sdf_dependency_persistent_execution_plan_2026_06_12.md
docs/plans/fixable_blockers/ai_postdoc_safe_persistent_execution_blocker_repair_result_2026_06_12.md
```

Planned visible repair:

- Add a generic `Safe Persistent Execution Protocol` to the master program.
- Add a current-row entry for `0.859AB` linking the controller repair to the next bundled BGS
  no-runtime derivation block.
- Create the concrete BGS plan for
  `L64A_SDF_DEPENDENCY_PROPAGATION_DERIVATION_PACKET`.

## Web + Claude Problem-Solving Escalation

Local evidence inspected:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_v2_surface_reader_audit_branch_decision_2026_06_11/close_record.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_v2_surface_reader_audit_branch_decision_2026_06_11/next_research_frontier.md
```

Public web/source search material?

```text
no
```

If yes, bounded search/retrieval plan:

```text
N/A
```

Durable capture/access rows to create or update:

```text
N/A
```

Claude/colleague review material?

```text
yes
```

If yes, trusted/approved review route:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

If review is unavailable or external-disclosure blocked, review-pending record:

```text
review_pending_with_independent_work_available
```

Review requirement:

```text
required_major_or_repeated
```

Maximum review rounds for this blocker:

```text
5
```

Focused checks to rerun:

| check | command or inspection | pass condition |
| --- | --- | --- |
| master protocol present | `rg -n "Safe Persistent Execution Protocol|ten_minute_step_collapse|0.859AB" docs/plans/ai_postdoc_master_program_2026-05-25.md` | new rule, failure label, and row are visible |
| BGS plan present | `test -f docs/plans/bgs_l64a_sdf_dependency_persistent_execution_plan_2026_06_12.md` | file exists |
| blocked actions preserved | `rg -n "NO_MOD_AUTHORING|NO_YAML_EDIT|NO_PYDSGE_OR_DYNARE_RUNTIME|NO_SINGLETON_BGS_MODEL" docs/plans/bgs_l64a_sdf_dependency_persistent_execution_plan_2026_06_12.md` | all hard boundaries are present |

Meeting escalation required?

```text
no
```

If no, reason:

The issue is major/repeated but locally fixable by controller patch plus a live BGS execution plan.
It does not require the PI to choose an economic branch, authorize runtime, or decide a publication
direction.

## Non-Claims

This plan does not certify:

- BGS correctness;
- product capability;
- implementation readiness;
- thesis progress;
- proposal acceptance;
- Snapshot authorization;
- executable/runtime/model readiness.

## Next Frontier

Exact next frontier after repair result:

```text
L64A_SDF_DEPENDENCY_PROPAGATION_DERIVATION_PACKET
```
