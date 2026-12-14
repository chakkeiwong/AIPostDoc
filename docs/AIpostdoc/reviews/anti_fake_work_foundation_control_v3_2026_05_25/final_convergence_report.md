# Final Convergence Report

Date: 2026-05-25

Task: anti-fake-work foundation governance repair, v3 universal-authority closure.

Final status:

```text
Claude plan verdict = ACCEPT, round 01
Claude execution verdict = REJECT, round 05
post-round-05 Codex patches = applied but not Claude-reviewed
commit/push = not performed
```

## Files Changed

Governance files:

- `AGENTS.md`
- `CLAUDE.md`
- `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md`
- `docs/AIpostdoc/plans/anti_fake_work_foundation_control_plan_2026-05-24.md`

Templates created:

- `docs/AIpostdoc/templates/canonical_source_registry_template.md`
- `docs/AIpostdoc/templates/executable_code_registry_template.md`
- `docs/AIpostdoc/templates/selected_primary_foundation_template.md`
- `docs/AIpostdoc/templates/source_equation_inventory_template.md`
- `docs/AIpostdoc/templates/source_grounded_notation_contract_template.md`
- `docs/AIpostdoc/templates/derivation_obligation_ledger_template.md`
- `docs/AIpostdoc/templates/fake_work_detection_review_template.md`
- `docs/AIpostdoc/templates/scholarly_foundation_chapter_review_template.md`
- `docs/AIpostdoc/templates/hostile_fresh_scholarly_review_template.md`
- `docs/AIpostdoc/templates/gold_standard_foundation_chapter_comparator_template.md`

Templates updated:

- `docs/AIpostdoc/templates/foundation_package_template.md`
- `docs/AIpostdoc/templates/foundation_coverage_gate_template.md`
- `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md`
- `docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md`
- `docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md`
- `docs/AIpostdoc/templates/final_dominance_verdict_template.md`
- `docs/AIpostdoc/templates/quantitative_substance_delta_gate_template.md`
- `docs/AIpostdoc/templates/objective_realization_gate_checklist.md`
- `docs/AIpostdoc/templates/thesis_delta_report_template.md`
- `docs/AIpostdoc/templates/research_artifact_disposition_ledger_template.md`
- `docs/AIpostdoc/templates/disposition_fulfillment_audit_template.md`
- `docs/AIpostdoc/templates/human_disagreement_docket_template.md`
- `docs/AIpostdoc/templates/agent_self_interruption_checklist.md`

Review records:

- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/round_01_*`
- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/final_round_01_*`
- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/final_round_02_*`
- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/final_round_03_*`
- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/final_round_04_*`
- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/final_round_05_*`
- `docs/AIpostdoc/reviews/anti_fake_work_foundation_control_v3_2026_05_25/execution_closure_audit.md`

## Failure Addressed

Known failure:

```text
fake_work_with_governance_compliance
```

Known v3 blocker:

```text
approval_surface_live_artifact_missing_filled_NC01_NC10_and_fixture_mapping
```

The repair shifts governance from filename enumeration to function-based authority:
any artifact that can certify, imply, unlock, or indirectly support foundation/thesis/package/
coverage/readiness progress is an approval surface unless explicitly non-authoritative by function.

## Round 05 Blockers Closed By Codex

After Claude round 05 rejected, Codex applied these narrow patches:

- added governance-level comparator non-authority language to `AGENTS.md`, `CLAUDE.md`, and the
  thesis checkpoint protocol;
- changed `foundation_package_template.md` so package authority cannot be delegated to another
  file;
- changed `foundation_autonomy_trigger_test.md` so trigger-test results cannot be cited downstream
  as readiness evidence unless the trigger artifact itself has the live v3 payload;
- narrowed `execution_closure_audit.md` to artifact-level evidence and added explicit successor
  approval-surface language.

These patches are not Claude-accepted because the five-round execution review budget was exhausted.

## Controls Installed

New controls:

- no foundation/thesis prose before accepted source, code, primary-foundation, equation, notation,
  derivation, and comparator substrate;
- one primary foundation required before composite extensions;
- displayed-equation metadata required in TeX and live review artifacts;
- 100 percent displayed-equation source-and-derivation linkage required;
- review targets must check scholarly quality, hostile fresh review, and fake-work detection;
- approval authority determined by function, not filename;
- substrate templates marked non-authoritative by function unless converted into live approval
  artifacts with the full v3 payload.

## Review Targets Installed

- `scholarly_foundation_chapter_review`
- `hostile_fresh_scholarly_review`
- `fake_work_detection_review`
- `anti_fake_work_foundation_execution_review_v3_universal_authority`
- `anti_fake_work_foundation_plan_review_v3_universal_authority`

## Regression Fixture Rejection Evidence

Mandatory fixtures:

- `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex`
- `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex`

Mechanical evidence:

- `foundation_chapters.tex` has 13 displayed `\[` blocks and zero matches for `\label`, `\cite`,
  `foundation_equation_id`, `source_id`, `source_equation_id`, `notation_id`,
  `derivation_obligation_id`, or `code_alignment_id`;
- `thesis_snapshot_07.tex` has 26 displayed `\[` blocks and zero matches for the same required
  labels/citations/metadata IDs.

Both fixtures therefore fail NC01-NC09 mechanically and fail NC10 because the prose cannot be
source-grounded at equation level under the patched schema.

## Remaining Risks

- Claude execution review did not accept within five rounds.
- The post-round-05 delegated-authority patches need a fresh execution review before claiming
  closure.
- The controls are governance/templates, not an automated linter; agents can still ignore them if
  they do not read or follow the docs.
- Future untemplated approval surfaces must carry the live v3 payload in the artifact itself.

## Recommended Next Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Redo the BGS foundation correctly, but do not write foundation prose yet. Do not rewrite BGS thesis
chapters. Do not produce Snapshot 07. Do not run pydsge. Do not clone/install packages. Do not run
MCMC/HMC/posterior/long likelihood jobs. Do not commit/tag/push.

Start only with the pre-prose evidence substrate:

1. canonical_source_registry.md
2. executable_code_registry.md, or a precise no-code/no-run certificate
3. selected_primary_foundation.md
4. review artifacts for those three files

Use the new templates under docs/AIpostdoc/templates/. Stop before foundation_chapters.tex unless
the source registry, code registry/certificate, and primary foundation choice pass review.
```

