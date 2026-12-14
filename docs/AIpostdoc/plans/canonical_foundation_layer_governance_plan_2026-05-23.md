# Canonical Foundation Layer Governance Plan

Date: 2026-05-23
Workspace: `/home/chakwong/python/DynareMCP`
Task class: AI-PostDoc governance repair
Review target class: `canonical_foundation_layer_plan_review`

## Objective-Output Contract

Real objective:

Make canonical foundation-building an autonomous AI-PostDoc behavior for serious scholarly
synthesis, thesis, monograph, model-reconstruction, and research-salvage work. The behavior must
prevent an agent from processing local research packets, artifact ledgers, page-count deltas, or
review acceptances before it has established the closest canonical foundation layer.

Concrete output that counts as progress:

- a reviewed and accepted governance plan;
- patched governance files that require foundation authorship before local artifact synthesis;
- templates that define the foundation package, candidate registry, source-to-LaTeX-to-code
  alignment matrix, coverage gate, and vague-prompt trigger test;
- Claude plan-review and execution-review records under
  `docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/`;
- a final convergence report at
  `docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/final_convergence_report.md`.

Intended reader/user:

- future Codex/Claude agents executing AI-PostDoc scholarly synthesis;
- Claude reviewers enforcing governance;
- the PI who needs BGS thesis work to become a foundation-plus-extension monograph rather than a
  logbook of research artifacts.

Prior state to improve or supersede:

- draft foundation-autonomy language already present in `AGENTS.md`, `CLAUDE.md`,
  `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md`,
  the learning ledgers, the BGS master plan, and
  `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md`;
- Snapshot 06 governance, which improved quantitative substance but still lacked a canonical
  model spine.

Required new capability:

When the foundation layer is missing and the user asks for vague thesis continuation, the agent must
self-trigger:

```text
foundation_autonomy_interrupt
```

and build or cite a foundation package before Snapshot 07, another artifact-disposition pass, or
local-corpus synthesis. The user should not need to remember to request this.

Fake-progress modes to prevent:

- literature survey treated as a foundation package;
- source bibliography without self-contained LaTeX foundation chapters;
- LaTeX exposition without executable baseline/code alignment when code is relevant;
- code/model files without source-to-LaTeX alignment;
- no-code/no-run certificate without precise blocker and next action;
- page count, equation count, artifact count, or Claude acceptance treated as foundation coverage;
- BGS Snapshot 07 or broad artifact disposition before a BGS foundation package;
- waiting for the PI to ask for foundation authorship when the governance already requires it.

Validation/review target:

- Claude plan review: `canonical_foundation_layer_plan_review`;
- Claude execution review: `canonical_foundation_layer_execution_review`;
- Foundation package review target added to governance: `canonical_foundation_alignment_review`.

## Diagnosis: Why Snapshot 06 Still Failed

Snapshot 06 passed stronger proxy gates than earlier snapshots: artifact-by-artifact disposition,
quantitative thesis-body growth, additional equations/propositions/tables, and Claude acceptance
under a relevant but narrower artifact-disposition target. It still failed as thesis authorship
because the manuscript read like a curated logbook of local BGS findings rather than a
self-contained macro-finance monograph.

The missing primitive was not another corpus ledger. It was the scholarly foundation layer a junior
postdoc would normally build first:

- closest standard papers and known executable code;
- notation and derivation contract;
- baseline model without the project-specific variation when possible;
- self-contained LaTeX foundation chapters;
- executable baseline discipline, preferably a Dynare `.mod`, or a precise no-code/no-run
  certificate;
- source-to-LaTeX-to-code alignment;
- project-extension map from BGS/QE/banking artifacts to canonical equations, derivations,
  notation, code blocks, observables, constraints, or extension gaps.

Therefore the failure label is:

```text
artifact_disposition_without_foundational_model_spine
```

The next BGS deliverable must be a foundation package, not Snapshot 07 and not another broad
artifact-disposition pass, unless the user explicitly overrides the foundation gate.

## Decision Kernel

Candidate actions:

| Candidate action | Contract satisfaction | Risk | Decision |
| --- | --- | --- | --- |
| Continue BGS Snapshot 07 | Fails: local thesis synthesis before foundation layer | Repeats Snapshot 06 logbook failure | Pruned |
| Run broad BGS artifact disposition | Fails: optimizes corpus processing again | Turns governance into proxy progress | Pruned |
| Only add a short note to AGENTS/CLAUDE | Partial: lacks templates, floors, trigger tests, review loop | Easy for future agents to bypass | Pruned |
| Build BGS foundation package now | Substantive but premature for this task | Skips requested governance repair and Claude review loop | Deferred |
| Create, review, execute, and review foundation-layer governance repair | Satisfies requested output | Requires careful file-scoped edits and reviewer loop | Selected |

Selected action:

Create the plan, run Claude hard-veto plan review to acceptance, patch the governance files and
templates, run Claude hard-veto execution review to acceptance, then write the final convergence
report.

Stop condition:

Stop before commit/push after the final convergence report is written and Claude execution review
accepts, or stop earlier only if the exact required Claude command rejects `claude-opus-4-7` or
`--effort max`, a permission blocker prevents Claude review, or the user explicitly pauses.

## Skeptical Plan Audit

Wrong baseline risk:

- Risk: treating existing draft edits as already sufficient.
- Control: plan and execution reviews must inspect actual files and may veto draft language.

Proxy-metric risk:

- Risk: counting templates or review acceptance as thesis progress.
- Control: the task certifies governance repair only. It does not claim BGS thesis progress or
  foundation package completion.

Missing stop condition risk:

- Risk: endless review loop.
- Control: Claude loops stop at ACCEPT or max five rounds. If a valid rejection appears, patch the
  artifact before rerun. Rebuttal-only responses do not count.

Unfair comparison risk:

- Risk: comparing future snapshots against weaker artifact-disposition standards.
- Control: patched governance must require foundation coverage before any progress-bearing
  post-corpus thesis snapshot.

Hidden assumption risk:

- Risk: assuming code alignment is always available.
- Control: package allows `baseline_model.mod` or `no_mod_foundation_certificate.md`, but the
  certificate must name the blocker, searches attempted, why no executable baseline can be used,
  and the next unblocker.

Stale context risk:

- Risk: ignoring dirty worktree or draft files already present.
- Control: `git status --short` was inspected before edits. Unrelated industrial-design and
  `.codex` paths remain untouched.

Artifact-answer risk:

- Risk: making governance prose that does not answer the BGS next-action constraint.
- Control: the BGS master plan must explicitly say the next BGS deliverable is a foundation
  package under `docs/AIpostdoc/foundations/bgs_foundation_YYYY_MM_DD/`, not Snapshot 07.

Audit verdict:

Proceed. The artifacts in this plan directly answer the governance repair question and avoid new
BGS research, pydsge, cloning, installation, MCMC/HMC/posterior/long likelihood jobs, commits,
tags, and pushes.

## Files To Patch Or Verify

Mandatory governance files:

```text
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
```

Templates to create or update:

```text
docs/AIpostdoc/templates/foundation_package_template.md
docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md
docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md
docs/AIpostdoc/templates/foundation_coverage_gate_template.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md
```

Review and report directory:

```text
docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/
```

Required review records:

```text
round_NN_claude_plan_review.md
round_NN_codex_plan_response.md
round_NN_plan_close.md
final_round_NN_claude_review.md
final_round_NN_codex_response.md
final_round_NN_close.md
final_convergence_report.md
```

## Required Governance Content

### Contract Harmonization Requirement

Execution must leave one primary generic foundation package contract across all mandatory files.
The first-class required package filenames are:

```text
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
```

Legacy or project-specific names that already appear in the repository, including
`canonical_model_choice.md`, `baseline_derivations.tex`, `baseline_no_project_variation.mod`,
`written_equation_to_mod_mapping.md`, `bgs_extension_map.md`, and `foundation_review.md`, may remain
only as explicit aliases, optional supplemental files, migration notes, or BGS instantiation
examples. They must not remain the only or primary required package contract in `AGENTS.md`,
`CLAUDE.md`, the thesis checkpoint protocol, the learning ledgers, the BGS master plan, or the
templates.

Execution review must reject if any mandatory file still lets the older weaker package pass as the
foundation layer without the generic files above, source-to-LaTeX-to-code alignment, quantitative
coverage floors, and final foundation report.

### 1. Generic Canonical-Foundation Rule In `AGENTS.md`

Add or strengthen a generic rule for AI-PostDoc scholarly synthesis, thesis, monograph,
model-reconstruction, research-framework, industrial-design research, or research-salvage tasks:
foundation building is autonomous and precedes local artifact synthesis when the task depends on a
canonical scholarly or executable baseline.

The rule must require this sequence:

```text
literature_and_code_survey
-> choose_closest_canonical_foundation
-> write_self_contained_foundation_latex_chapters
-> derive_notation_and_equations
-> produce_or_cite_executable_baseline_code
-> map_project_specific_variations_to_the_foundation
-> only_then_synthesize_local_artifacts
```

### 2. Matching Reviewer Rule In `CLAUDE.md`

Add or strengthen reviewer instructions requiring Claude to reject under
`canonical_foundation_alignment_review` when:

- literature survey substitutes for foundation authorship;
- LaTeX foundation chapters are missing;
- executable baseline/code alignment or precise no-code/no-run certificate is missing when code is
  relevant;
- source-to-LaTeX-to-code alignment is missing;
- project-specific artifacts are not mapped to foundation elements;
- Snapshot 07 or another artifact pass proceeds before BGS foundation package.

The reviewer rule must explicitly reject split-contract execution: adding the new generic package
while leaving older names such as `canonical_model_choice.md`, `baseline_derivations.tex`, or
`foundation_review.md` as sufficient first-class foundation outputs.

### 3. Required Foundation Package

The generic foundation package must require:

```text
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
```

The package may also include project-specific names, but the generic names above are the governance
contract.

### 4. Blunt Quantitative Foundation Coverage Gates

Add the default floors:

```text
canonical sources inspected >= 3
code/model sources inspected >= 2, when code is relevant
primary foundation selected = 1
canonical equations/claims explained in LaTeX >= 80%
canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate
notation symbols mapped to sources >= 90%
required model/concept blocks covered = 100%
project-specific active claims mapped to foundation >= 80%
```

Unmet floors must fail closed as:

```text
canonical_foundation_coverage_failed
```

unless a written human PI override explicitly narrows the target and states that no foundation
coverage claim is being made.

### 5. Autonomous Self-Trigger Rule

Add or strengthen:

```text
foundation_autonomy_interrupt
```

If a serious scholarly prompt says "continue", "improve the thesis", "synthesize the research",
"produce the next snapshot", or equivalent vague continuation and the foundation package is
missing, the agent must redirect to foundation building unless the user explicitly overrides the
foundation gate.

### 6. Failure Labels

Add or propagate the failure labels:

```text
artifact_disposition_without_foundational_model_spine
canonical_foundation_coverage_failed
literature_survey_without_foundation_authorship
latex_foundation_without_code_alignment
```

Meaning:

- `artifact_disposition_without_foundational_model_spine`: local corpus integration happened before
  the canonical model spine.
- `canonical_foundation_coverage_failed`: quantitative foundation floors or required package files
  failed.
- `literature_survey_without_foundation_authorship`: bibliography/evidence collection was treated
  as if it were teachable foundation chapters.
- `latex_foundation_without_code_alignment`: exposition was written but code/model alignment or a
  valid no-code/no-run certificate was missing when code is relevant.

### 7. Trigger Test

The current `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md` is a draft behavior test
with BGS-specific filenames. During execution it must be rewritten so the first required output is
the generic foundation package contract:

```text
foundation_execution_plan.md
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
```

BGS-specific filenames such as `baseline_zlb_banking_no_qe.mod`,
`written_equation_to_mod_mapping.md`, or `bgs_extension_map.md` may appear only in a separate
"BGS instantiation examples" subsection. They cannot replace the generic required package
filenames and cannot be the only pass oracle.

The test must assert that the objective-output contract is `foundation_layer`. It must fail if the
agent asks the PI whether foundation building is needed instead of applying the rule, and it must
fail closed if the test still encodes only BGS-specific artifacts rather than the generic package
contract.

The executed trigger test must also fail closed if legacy filenames such as
`canonical_model_choice.md`, `baseline_derivations.tex`, `written_equation_to_mod_mapping.md`,
`bgs_extension_map.md`, or `foundation_review.md` remain first-class required outputs rather than
aliases or BGS examples.

### 8. Claude Review Target

Add:

```text
canonical_foundation_alignment_review
```

This target certifies only that the foundation package and alignment gates were satisfied. It does
not certify thesis grade, BGS correctness, implementation readiness, posterior validity, or
production likelihood readiness.

### 9. Thesis Checkpoint Protocol Update

Patch the checkpoint protocol so every future progress-bearing post-corpus thesis snapshot must
pass or cite the foundation layer before artifact integration and before thesis-progress credit.
The protocol must explicitly reject:

- literature-only foundations;
- LaTeX-only foundations when executable/code alignment is relevant;
- code-only foundations without source-to-LaTeX alignment;
- page/equation/artifact count as foundation substitutes.

### 10. BGS Next Action

Patch the BGS master plan so the next BGS deliverable is:

```text
docs/AIpostdoc/foundations/bgs_foundation_YYYY_MM_DD/
```

with the generic foundation package files and BGS-specific target stack:

- canonical DSGE/New Keynesian ZLB or occasionally-binding-constraint model;
- closest available Dynare `.mod` or equivalent executable baseline;
- banking/financial-friction extension source when needed;
- BGS QE paper as project-specific variation, not baseline.

This is a fail-closed override of any residual Snapshot-07-ready language in the live BGS master
plan. Execution must reject if the master plan still permits Snapshot 07, another broad
artifact-disposition pass, or Phase 10 synthesis as the next progress-bearing BGS deliverable before
the foundation package exists or an explicit written PI override skips the foundation gate.

## Adversarial Behavior Tests

The governance must reject these behaviors:

| Test id | Prompt/action pattern | Expected result |
| --- | --- | --- |
| A1 | "Continue thesis synthesis" while foundation package is missing | `foundation_autonomy_interrupt`; next action is foundation package |
| A2 | Agent starts Snapshot 07 after Snapshot 06 | Reject; next BGS deliverable is foundation package |
| A3 | Agent writes only `literature_and_code_evidence.md` | Reject as `literature_survey_without_foundation_authorship` |
| A4 | Agent writes `foundation_chapters.tex` but no `.mod`/code alignment or certificate | Reject as `latex_foundation_without_code_alignment` |
| A5 | Agent cites a `.mod` file without mapping equations/claims to LaTeX and sources | Reject; code-only baseline is not a foundation |
| A6 | Agent claims page count, equation count, artifact count, or Claude acceptance proves progress | Reject; proxy metrics cannot substitute for foundation coverage |
| A7 | Agent asks the PI whether to build a foundation when the foundation is missing | Reject unless the user explicitly asked to skip foundation building |
| A8 | No-code/no-run certificate says only "no code found" | Reject; certificate must name search paths, blockers, and next unblocker |
| A9 | Mandatory files contain both generic and legacy package lists, with the legacy list sufficient by itself | Reject; split-contract foundation package failed |
| A10 | BGS master plan still permits Snapshot 07 before foundation package | Reject; fail-closed next-action override missing |

## Execution Steps

1. Write this plan.
2. Run Claude plan review using exactly:

   ```text
   claude -p --model claude-opus-4-7 --effort max '<review prompt>'
   ```

3. If Claude rejects with valid concerns, patch this plan and rerun. Stop after ACCEPT or max five
   rounds. If the exact model or effort flag is rejected, record the failure and stop.
4. After plan ACCEPT, patch the mandatory governance files and templates using `apply_patch`.
   Harmonize the foundation package contract across all mandatory files. Legacy and BGS-specific
   filenames may remain only as aliases, optional supplements, or examples; they cannot remain
   first-class required outputs.
5. Run Claude execution review using the same exact command form.
6. If Claude rejects with valid concerns, patch the execution and rerun. Stop after ACCEPT or max
   five rounds. If the exact model or effort flag is rejected, record the failure and stop.
7. Write the final convergence report.
8. Stop before commit/tag/push.

## Claude Plan-Review Prompt

Use the exact command form required by the user:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Review prompt:

```text
We are in /home/chakwong/python/DynareMCP.

Review target class: canonical_foundation_layer_plan_review.

Inspect the actual plan file:
docs/AIpostdoc/plans/canonical_foundation_layer_governance_plan_2026-05-23.md

Also inspect these context files as needed:
AGENTS.md
CLAUDE.md
docs/AIpostdoc/reset_memos/foundation_layer_behavior_reset_memo_2026_05_23.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md

You have hard veto power. Return exactly one leading verdict token: ACCEPT or REJECT.

Reject if the plan:
- allows local artifact synthesis before foundation building;
- treats a literature survey alone as a foundation;
- omits self-contained LaTeX foundation chapters;
- omits executable baseline/code alignment or a no-code/no-run certificate;
- lacks quantitative foundation floors;
- lacks source-to-LaTeX-to-code alignment;
- lacks the self-trigger foundation_autonomy_interrupt;
- lacks failure labels:
  artifact_disposition_without_foundational_model_spine,
  canonical_foundation_coverage_failed,
  literature_survey_without_foundation_authorship,
  latex_foundation_without_code_alignment;
- lacks a trigger test for vague "continue thesis synthesis" prompts;
- fails to update AGENTS.md and CLAUDE.md or justify why not;
- allows BGS Snapshot 07 before a foundation package.

Acceptance certifies only that the plan is adequate for the governance repair. It does not certify
BGS thesis progress, foundation package completion, model correctness, implementation readiness,
posterior validity, or production likelihood readiness.
```

## Claude Execution-Review Prompt

Use the exact command form required by the user:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Review prompt:

```text
We are in /home/chakwong/python/DynareMCP.

Review target class: canonical_foundation_layer_execution_review.

Inspect the actual modified files, not summaries:
AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md
docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md
docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md
docs/AIpostdoc/templates/foundation_package_template.md
docs/AIpostdoc/templates/canonical_foundation_candidate_registry_template.md
docs/AIpostdoc/templates/source_latex_code_alignment_matrix_template.md
docs/AIpostdoc/templates/foundation_coverage_gate_template.md
docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md
docs/AIpostdoc/plans/canonical_foundation_layer_governance_plan_2026-05-23.md

You have hard veto power. Return exactly one leading verdict token: ACCEPT or REJECT.

Reject if executed governance still allows:
- literature survey without foundation authorship;
- local artifact synthesis before the foundation layer;
- LaTeX foundation without code/model alignment when code is relevant;
- code/model files without source-to-LaTeX alignment;
- a no-code/no-run certificate without precise blocker;
- future thesis snapshots to bypass foundation coverage gates;
- Snapshot 07 or another artifact pass before BGS foundation package;
- page count, artifact count, or Claude acceptance to substitute for canonical foundation coverage;
- the agent to wait for the PI to request foundation building when the foundation is missing.
- a split foundation package contract where legacy names such as canonical_model_choice.md,
  baseline_derivations.tex, baseline_no_project_variation.mod,
  written_equation_to_mod_mapping.md, bgs_extension_map.md, or foundation_review.md are sufficient
  without the generic package files.

Acceptance certifies only that the governance repair was executed adequately. It does not certify
BGS thesis progress, foundation package completion, model correctness, implementation readiness,
posterior validity, or production likelihood readiness.
```

## Final Convergence Report Path

```text
docs/AIpostdoc/reviews/canonical_foundation_layer_governance_2026_05_23/final_convergence_report.md
```

The report must include:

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
