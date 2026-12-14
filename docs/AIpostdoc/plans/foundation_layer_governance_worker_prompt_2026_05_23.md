# Worker Prompt: Canonical Foundation Layer Governance

```text
We are in /home/chakwong/python/DynareMCP.

Governance repair task. Do not execute new BGS research. Do not run pydsge. Do not clone/install
packages. Do not run MCMC/HMC/posterior/long likelihood jobs. Do not commit/tag/push. Use
apply_patch for edits.

Primary objective:

Create and execute a plan that makes canonical foundation-building an autonomous AI PostDoc
behavior. The problem is that previous BGS thesis snapshots improved proxy metrics, artifact
disposition, page count, equation count, and review status, but still read like logbooks because
they lacked a canonical foundation layer: closest standard papers/code, notation, derivations,
baseline executable model, and project-extension map.

The next BGS step must not be Snapshot 07 and must not be another broad artifact-disposition pass.
The next BGS step must be a foundation package unless the user explicitly overrides the foundation
gate.

Read first:

AGENTS.md
CLAUDE.md
docs/AIpostdoc/reset_memos/foundation_layer_behavior_reset_memo_2026_05_23.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md

Part 1: Create a plan

Write:

docs/AIpostdoc/plans/canonical_foundation_layer_governance_plan_2026-05-23.md

The plan must cover these ten items:

1. Add a generic canonical-foundation rule to AGENTS.md.
2. Add a matching reviewer rule to CLAUDE.md.
3. Define the required foundation package.
4. Add blunt quantitative foundation coverage gates.
5. Add the autonomous self-trigger rule foundation_autonomy_interrupt.
6. Add failure labels:
   - artifact_disposition_without_foundational_model_spine
   - canonical_foundation_coverage_failed
   - literature_survey_without_foundation_authorship
   - latex_foundation_without_code_alignment
7. Add a trigger test for vague "continue thesis synthesis" prompts.
8. Add a Claude review target:
   canonical_foundation_alignment_review
9. Update the thesis checkpoint protocol so future snapshots must pass or cite the foundation
   layer.
10. Apply the rule to the BGS next action: the next BGS deliverable is a foundation package, not
    Snapshot 07.

The plan must include:

- objective-output contract;
- diagnosis of why Snapshot 06 still failed despite quantitative improvement;
- exact files to patch;
- templates to create;
- quantitative foundation floors;
- adversarial behavior tests;
- Claude plan-review prompt;
- Claude execution-review prompt;
- final convergence-report path.

Default quantitative foundation floors:

canonical sources inspected >= 3
code/model sources inspected >= 2, when code is relevant
primary foundation selected = 1
canonical equations/claims explained in LaTeX >= 80%
canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate
notation symbols mapped to sources >= 90%
required model/concept blocks covered = 100%
project-specific active claims mapped to foundation >= 80%

Part 2: Claude plan review loop

Use Claude Code exactly as:

claude -p --model claude-opus-4-7 --effort max '<review prompt>'

If this exact model or effort flag is rejected, stop and record the failure. Do not silently fall
back.

Claude target class:

canonical_foundation_layer_plan_review

Claude must inspect the actual plan file. Claude has hard veto power. Loop until ACCEPT or max 5
rounds.

Claude must reject if the plan:

- allows local artifact synthesis before foundation building;
- treats a literature survey alone as a foundation;
- omits self-contained LaTeX foundation chapters;
- omits executable baseline/code alignment or a no-code/no-run certificate;
- lacks quantitative foundation floors;
- lacks source-to-LaTeX-to-code alignment;
- lacks the self-trigger foundation_autonomy_interrupt;
- lacks failure labels;
- lacks a trigger test;
- fails to update AGENTS.md and CLAUDE.md or justify why not;
- allows BGS Snapshot 07 before a foundation package.

Write plan-review records under:

docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/

Required plan-review records:

round_NN_claude_plan_review.md
round_NN_codex_plan_response.md
round_NN_plan_close.md

If Claude rejects with valid concerns, patch the plan and rerun. Rebuttal-only responses do not
count.

Part 3: Execute the accepted plan

After Claude accepts the plan, patch the necessary governance files.

At minimum patch or verify:

AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md

Create or update templates:

docs/AIpostdoc/templates/foundation_package_template.md
docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md
docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md
docs/AIpostdoc/templates/foundation_coverage_gate_template.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md

The generic foundation package must require:

foundation_candidate_registry.md
canonical_foundation_choice.md
literature_and_code_evidence.md
notation_contract.md
foundation_chapters.tex
foundation_chapters.pdf
baseline_model.mod or no_mod_foundation_certificate.md
source_latex_code_alignment_matrix.md
project_extension_map.md
foundation_coverage_gate.md
foundation_readiness_audit.md
final_foundation_report.md

Part 4: Claude execution review loop

Use the same exact Claude command.

Claude target class:

canonical_foundation_layer_execution_review

Claude must inspect actual modified files, not summaries. Claude has hard veto power. Loop until
ACCEPT or max 5 rounds.

Claude must reject if executed governance still allows:

- literature survey without foundation authorship;
- local artifact synthesis before the foundation layer;
- LaTeX foundation without code/model alignment when code is relevant;
- code/model files without source-to-LaTeX alignment;
- a no-code/no-run certificate without precise blocker;
- future thesis snapshots to bypass foundation coverage gates;
- Snapshot 07 or another artifact pass before BGS foundation package;
- page count, artifact count, or Claude acceptance to substitute for canonical foundation coverage;
- the agent to wait for the PI to request foundation building when the foundation is missing.

Required execution-review records:

final_round_NN_claude_review.md
final_round_NN_codex_response.md
final_round_NN_close.md

Part 5: Final convergence report

Write:

docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/final_convergence_report.md

It must include:

- files changed;
- failure addressed;
- why Snapshot 06 still failed despite quantitative improvement;
- foundation-autonomy rule added where;
- foundation package requirements added where;
- quantitative foundation floors added where;
- source-to-LaTeX-to-code alignment rule added where;
- failure labels added;
- trigger test path;
- Claude plan verdict;
- Claude execution verdict;
- remaining risks;
- recommended next prompt to build the BGS foundation package.

Stop before commit/push.
```
