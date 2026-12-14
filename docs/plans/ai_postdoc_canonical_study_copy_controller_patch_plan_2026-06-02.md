# AI-PostDoc Canonical Study-Copy Controller Patch Plan

Date: 2026-06-02

## Objective

Patch the AI-PostDoc scholarly controller so DSGE/model-foundation work begins the human way:
after selecting the primary benchmark model, the agent must faithfully reconstruct the canonical
paper/textbook/code notation and equation order in a study-copy layer before derivation-based
baseline modeling or reader-facing prose.

This is governance/controller repair only. It does not write thesis prose, create Snapshot 08
material, run Dynare/pydsge/MCMC/HMC/posterior/likelihood jobs, install, clone, download, commit,
or push.

## Common-Sense Lesson

The current controller asks for source grounding, derivation units, notation contracts, and code
alignment, but it does not force the normal learner workflow used by macro postdocs:

```text
copy the canonical model structure without shame
-> annotate until understood
-> flag typos and notation/code mismatches
-> only then derive, rewrite, and extend
```

Without this step, an agent can overcorrect into synthetic derivations that are audit-compliant but
do not look like a familiar DSGE chapter.

## Skeptical Plan Audit

| risk | audit verdict | mitigation in this plan |
| --- | --- | --- |
| Another ritual replaces real learning | material risk | Add concrete artifacts: equation sequence, notation map, annotated equations, typo/inconsistency log, canonical-to-code alignment, learner notes. |
| Study-copy layer becomes final prose or plagiarism | material risk | Require non-verbatim final prose boundary and failure labels for verbatim copying into final exposition. |
| Agent still reinvents the model from scratch | material risk | Make canonical notation/equation order the default unless a row-level reason justifies deviation. |
| Agent copies equations without understanding them | material risk | Require annotations for timing, primitives, assumptions, derivation role, and compressed steps. |
| Agent ignores `.mod`/code structure | material risk | Require canonical-to-code/Dynare alignment or precise no-code/no-run certificate at the study-copy stage. |
| Agent treats typo spotting as model correction authority | moderate risk | Require suspected typo/inconsistency log to distinguish source text, code witness, correction hypothesis, and downstream status. |
| Review target is too narrow | material risk | Add a dedicated `canonical_model_study_copy_review` target and include it in Step 0 review templates. |
| BGS local repair substitutes for product capability | standing risk | Preserve non-claim boundaries: this patch is controller learning only. |

Audit conclusion: proceed. The plan directly addresses the missing human learner step and blocks
the main loopholes without authorizing thesis prose or local BGS progress.

## Required Controller Change

Insert this required gate:

```text
canonical_model_study_copy_gate
```

The repaired Step 0 sequence becomes:

```text
durable_literature_and_foundation_corpus_gate
-> citation_closure_gate
-> PI_style_technical_reading_notes_gate
-> foundation_candidate_comparison_gate
-> primary_benchmark_model_choice_gate
-> canonical_model_study_copy_gate
-> derivation_based_baseline_model_gate
-> executable_or_no_run_alignment_gate
-> only then MS01-MS06 foundation substrate block
-> only after accepted substrate: model reconstruction / reader-facing foundation exposition / thesis synthesis
```

## Required Study-Copy Artifacts

The gate must require a tractable study-copy layer, typically:

```text
08_foundation_model/canonical_study_copy/
  canonical_equation_sequence.md
  canonical_notation_map.md
  annotated_source_equations.md
  typo_and_inconsistency_log.md
  canonical_to_code_alignment.md or precise_no_code_no_run_certificate.md
  learner_reconstruction_notes.md
```

## Gate Requirements

- Borrow the selected primary foundation's notation and equation order by default.
- Reproduce canonical equations with exact citations and source locations.
- Record any deviation from canonical notation/order with a reason.
- Annotate primitives, assumptions, timing, state/control variables, compressed derivation steps,
  equation roles, and appendix dependencies.
- Compare the canonical paper/textbook equation sequence with available `.mod`/code structure when
  code is relevant, or provide a precise no-code/no-run certificate.
- Maintain a typo and inconsistency log distinguishing source text, suspected issue, code witness,
  correction hypothesis, and whether the correction is adopted downstream.
- Treat study-copy artifacts as learner substrate, not final reader-facing prose.
- Forbid verbatim source prose in final exposition except short attributed quotations within normal
  scholarly limits.
- Continue to require derivation-based baseline modeling after study-copy; copying the source
  sequence alone is not derivation.

## Failure Labels To Add

```text
canonical_model_study_copy_missing
reinvented_foundation_without_canonical_reconstruction
canonical_notation_not_borrowed_without_reason
source_equation_sequence_not_followed_without_reason
canonical_equations_copied_without_annotations
typo_inconsistency_log_missing
canonical_to_code_alignment_missing
study_copy_substituted_for_final_exposition
final_prose_copies_source_verbatim
```

## Files To Patch

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_automatic_thesis_generation_execution_plan_2026-05-26.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/templates/literature_foundation_step0_review_template.md
docs/AIpostdoc/templates/ai_postdoc_micro_step_contract_template.md
docs/AIpostdoc/templates/canonical_model_study_copy_template.md
```

## Claude Plan Review

Target class:

```text
ai_postdoc_canonical_study_copy_plan_review
```

Maximum rounds: 5.

Claude must return `ACCEPT` or `REJECT` on the first line. Reject unless the plan closes loopholes
where an agent can:

- derive a synthetic foundation while ignoring canonical notation and equation order;
- treat copied equations as understanding without annotations;
- skip typo/inconsistency handling;
- skip `.mod`/code comparison when code is relevant;
- use study-copy artifacts as final thesis prose;
- copy source prose verbatim into final exposition;
- claim BGS/thesis/product progress from this controller patch.

## Claude Execution Review

Target class:

```text
ai_postdoc_canonical_study_copy_execution_review
```

Maximum rounds: 5.

Claude must inspect the patched files and reject if the installed controller can still pass
derivation/foundation/prose gates without a canonical study-copy layer after primary benchmark
choice and before derivation-based baseline modeling.

## Stop Condition

Stop after execution review `ACCEPT` or after five valid execution-review rounds with a precise
remaining blocker. Final status must state files patched, review verdicts, remaining loopholes if
any, and the next executable frontier.
