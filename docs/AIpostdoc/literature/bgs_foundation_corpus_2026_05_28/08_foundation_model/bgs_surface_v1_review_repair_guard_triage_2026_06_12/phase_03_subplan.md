# Phase 03 Subplan: Source/Guard Disposition Triage

Date: 2026-06-12

## Phase Objective

Triage the unresolved source and guard issues carried by the repaired surface V1, using existing
local evidence only, and recommend the next scientific gate. This phase does not adjudicate BGS
truth and does not authorize model-file or runtime work.

## Entry Conditions

| condition | status |
| --- | --- |
| phase 02 same-surface repair completed | `PASS_SURFACE_V1_REPAIRED_IN_PLACE` |
| surface V1 now has PI-readable front door | `PASS` |
| all branch and guard metadata retained | `PASS` |
| no runtime/model/YAML boundary crossed | `PASS` |

## Required Artifacts

```text
source_guard_disposition_triage.md
phase_03_result.md
```

## Required Checks

| check | pass condition |
| --- | --- |
| L64 C.75 disposition | cites prior external retrieval and preserves L64A/B/C |
| CBL disposition | separates source-static planning pass from executable convention flag |
| OBC/ZLB disposition | remains method/runtime guard only |
| QE observable disposition | remains measurement guard only |
| YAML disposition | remains target witness, not oracle |
| runtime disposition | remains no-run boundary |
| next gate | recommends a concrete gate without authorizing `.mod`, YAML, pydsge, Dynare, executable pseudo-code, or branch truth |

## Evidence Contract

| field | value |
| --- | --- |
| question | Which unresolved source or guard issue should be reduced next before any candidate model-file entry gate? |
| baseline/comparator | repaired `SURFACE-BGS-COMMENTS-ONLY-AUTHORING-V1-BRANCH-GUARDED`; comparator is jumping to `.mod`/runtime or treating guards as solved. |
| primary criterion | a disposition table with evidence, current status, next action, and forbidden claims for all required guard/source families |
| veto diagnostics | any branch deletion, guard hiding, truth claim, `.mod`, YAML edit, pydsge/Dynare run, executable pseudo-code, runtime readiness claim, thesis/product/funding/autonomy claim |
| explanatory diagnostics | which unresolved issue most blocks a useful next PI decision |
| artifact preserving result | `source_guard_disposition_triage.md` |

## Forbidden Claims/Actions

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

## Handoff Conditions

Phase 04 may start only if:

```text
PASS_GUARD_SOURCE_TRIAGE_WITH_NEXT_GATE_RECOMMENDATION
```

If a material contradiction appears in existing evidence, stop with:

```text
BLOCK_SOURCE_GUARD_TRIAGE_CONTRADICTORY_LOCAL_EVIDENCE
```
