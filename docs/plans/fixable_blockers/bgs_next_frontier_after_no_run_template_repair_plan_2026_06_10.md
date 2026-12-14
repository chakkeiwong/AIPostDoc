# BGS Next-Frontier After No-Run Template Repair Plan

Artifact class:

```text
fixable_plan_blocker_repair_plan
```

Date: 2026-06-10

## Blocker Identity

Blocker ID:

```text
BGS-FPBR-2026-06-10-NEXT-FRONTIER-AFTER-NO-RUN-TEMPLATE
```

Triggering observation:

```text
The live BGS navigation surfaces still leave a choice among no-run authoring template,
line-64 source/code witness package, future authoring surface, or PI stop, even though the
no-run authoring template package has already been created and Claude-accepted.
```

Stale/wrong surface:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md row 0.859H and row 0.859J
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md next frontier block
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/close_record.md next-frontier selector
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_authoring_template_2026_06_10/close_record.md next-frontier selector
```

Contradicting live evidence:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_authoring_template_2026_06_10/close_record.md
docs/plans/reviews/bgs_no_run_authoring_template_2026_06_10/review_round_01_accept.md
```

Tempting action if unrepaired:

```text
Ask the PI again to choose a frontier that the local artifact history has already narrowed, or
continue producing model-shaped templates without reducing the live line-64 scientific blocker.
```

## Severity

```text
material_fixable
```

Rationale:

The blocker affects the next action and repeated agent behavior. It is locally fixable because the
upstream no-run dossier and no-run authoring template are already completed and reviewed with
limited scope, and the repair does not cross a human decision boundary or authorize runtime/model
work.

Human decision boundary crossed?

```text
no
```

## Evidence Contract

| field | value |
| --- | --- |
| question | Given the completed no-run authoring template, should live BGS navigation select `LINE64_SOURCE_CODE_WITNESS_PACKAGE` as the next no-run evidence frontier? |
| baseline/comparator | completed no-run candidate variant dossier; completed no-run authoring template; accepted branch-preserving protocol; BGS package README |
| primary criterion | master program, BGS README, dossier close record, and template close record visibly select `LINE64_SOURCE_CODE_WITNESS_PACKAGE` as the next frontier while preserving blocks on `.mod`, YAML, runtime, empirical, thesis/PDF, singleton, corrected-model, product, and implementation claims |
| veto diagnostics | repair deletes the no-run template record; repair authorizes model-file/YAML/runtime; repair claims BGS correctness; repair hides that line-64 remains unresolved; repair removes future human decision boundaries for executable work |
| explanatory diagnostics | grep for selected frontier, completed template evidence, forbidden-action blocks, and non-claims |
| artifact preserving result | this repair plan, Claude review records, patched navigation surfaces, blocker result |
| not concluded | no BGS correctness, no line-64 correctness, no singleton model, no corrected model, no executable `.mod`, no YAML edit, no pydsge/Dynare validation, no empirical replication, no thesis/final PDF progress |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | `PASS`: uses the completed no-run authoring template, not the earlier pre-template state |
| proxy metrics | `PASS`: artifact completion does not certify science; it only removes template as the next frontier |
| missing stop condition | `PASS`: executable/model/runtime/empirical/thesis/product claims remain blocked |
| unfair comparison | `PASS`: line-64 witness package is selected because it targets the active scientific blocker, not because templates are bad |
| hidden assumptions | `PASS`: line 64 remains unresolved; witness package may fail or preserve all branches |
| stale context | `PASS`: repair explicitly consumes 0.859J and the template close record |
| environment mismatch | `PASS`: document patch and review only; no external runtime |
| artifact mismatch | `PASS`: navigation repair only, not model/prose/PDF authoring |

Audit verdict:

```text
PASS_TO_REPAIR
```

## Repair Plan

Files to patch:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/README.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_candidate_variant_dossier_2026_06_10/close_record.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_historical_predecessor_baseline_2026_06_07/bgs_no_run_authoring_template_2026_06_10/close_record.md
```

Planned visible repair:

```text
Record that the no-run authoring template path has already been completed and reviewed.
Select LINE64_SOURCE_CODE_WITNESS_PACKAGE as the next no-run evidence-producing frontier.
Keep future authoring surface/model-file/runtime/YAML work blocked pending a separate plan and PI authorization.
```

Review requirement:

```text
required_material
```

Maximum review rounds for this blocker:

```text
5
```

Focused checks to rerun:

| check | command or inspection | pass condition |
| --- | --- | --- |
| selected frontier visible | `rg "LINE64_SOURCE_CODE_WITNESS_PACKAGE" <patched files>` | selected frontier appears in master program, README, dossier close, and template close |
| stale default removed | `rg "default recommendation is `NO_RUN_AUTHORING_TEMPLATE`|Default recommendation:.*NO_RUN_AUTHORING_TEMPLATE|PI_SELECT_NO_RUN_AUTHORING_TEMPLATE"` | no live navigation surface still selects the template as next |
| executable blocks preserved | `rg "no `.mod`|YAML|pydsge/Dynare|runtime|NO_EXECUTABLE_BGS_MOD|NO_YAML_EDIT_AUTHORIZED" <patched files>` | blocks and non-claims remain visible |
| review result present | inspect review record path | Claude/colleague review recorded within five rounds |

Meeting escalation required?

```text
no
```

If no, reason:

```text
This is a material but locally fixable stale-navigation repair. It does not change project
direction, target class, correctness claims, cost, privacy, irreversible state, or publication
decision.
```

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
LINE64_SOURCE_CODE_WITNESS_PACKAGE
```
