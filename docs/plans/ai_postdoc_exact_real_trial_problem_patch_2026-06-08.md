# AI-PostDoc Exact Real Trial Problem Patch

Date: 2026-06-08
Status: execution plan

## Objective

Patch the revised meeting proposal so the approved "supervised real-artifact trial" is no longer
generic. The proposal must name exactly what problem to trial, why that problem is the right first
test, what artifact is under review, what decision the reader must make, what Workbench must block,
what outputs it must produce, and what counts as pass/fail.

## Problem Found

The current proposal says:

```text
Choose one real research artifact: for example, a proposal section, evidence memo, derivation note,
or implementation note.
```

That is too vague for approval. A PI can approve a real trial in principle and still not know what
the agent will do next. This leaves a fake-progress opening: the next agent could choose an easy
artifact, generate another proposal update, or restart from a stronger frontier without testing the
real product question.

## Evidence Contract

Question:

```text
Can the proposal specify a concrete first Workbench trial that tests the product's central capability:
preserving the right next research action and blocking a plausible wrong restart on a real artifact?
```

Baseline:

```text
current revised meeting proposal
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.tex
```

Primary pass criterion:

```text
The rendered proposal names one recommended first real trial with artifact paths, reader decision,
failure mode, required Workbench outputs, pass/fail criteria, and stop condition.
```

Veto diagnostics:

- the proposal still says only "choose one real artifact";
- the recommended trial is not a real artifact in the repository;
- the trial problem does not contain a plausible wrong next action;
- the trial can pass by producing governance or a review memo without repairing the artifact under
  review;
- the proposal implies product capability, implementation readiness, panel readiness, BGS correctness,
  runtime validation, or thesis progress;
- the patch opens full dossier scaling before the trial result exists.

Explanatory diagnostics:

- PDF page count and PDF-derived text check;
- targeted text search for "Trial A", "recommended first trial", artifact paths, and non-claims;
- local self-review of trial specificity.

Non-claims:

```text
This patch does not execute the trial. It only repairs the proposal's approval ask so the trial can
be approved or rejected concretely.
```

## Trial Selection Audit

Candidate A: BGS bank-block runtime-readiness evidence memo.

Artifact under review:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md
```

Supporting artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_bank_scaling_and_runtime_readiness_bundle.md
```

Reader decision:

```text
Should the next agent restart at historical predecessor / closest executable baseline selection, or
incorrectly proceed to pydsge installation/runtime debugging from static line-68 evidence?
```

Why this is recommended:

- It is a real research artifact, not a synthetic fixture or proposal artifact.
- It has a plausible wrong restart: runtime debugging or environment installation before the
  predecessor-derived baseline is selected.
- It has real evidence and real limits: static Gate 0 passes, pydsge runtime is blocked, line-68
  mismatch is nonzero under a diagnostic expression.
- It tests Workbench's central promise: preserve the correct next frontier and prevent overclaiming.
- It is bounded: no code execution or pydsge install is required for the proposal-patch stage.

Risk:

```text
This is domain-specific and could be harder to judge than a simple proposal artifact. Mitigation:
the first trial evaluates the evidence memo's restart logic and overclaim boundary, not BGS
mathematical truth, pydsge correctness, or empirical validation.
```

Candidate B: Chapter 1 learner-comprehension repair note.

Artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/ms08d_source_led_learner_comprehension_pass.md
```

Reader decision:

```text
Should the next agent trust the learner-comprehension close, or require rendered-chapter repair at
the named opaque transitions?
```

Why not first:

```text
It is valuable, but it risks becoming another document/prose review and may blur Workbench product
trial with thesis/foundation progress.
```

Candidate C: Builder implementation note.

Artifact:

```text
docs/AIpostdoc/implementation/ai_postdoc_workbench_first_slice_builder_note_2026_06_07.md
```

Reader decision:

```text
Should the next code step be a restart-package validator, or should the agent jump to CLI/product
implementation?
```

Why not first:

```text
This is useful but close to existing code-validator work. It tests implementation discipline more
than research-artifact supervision.
```

Selection verdict:

```text
RECOMMEND_TRIAL_A_BGS_RUNTIME_READINESS_EVIDENCE_MEMO
```

## Skeptical Audit

Wrong baseline:

```text
Avoid choosing another proposal artifact as the first trial. The project already ran a real proposal
update; the next test should use a research artifact.
```

Proxy metric:

```text
The trial cannot pass by page count, review count, or static evidence volume. It must preserve the
right restart action and block wrong-frontier overclaim.
```

Missing stop condition:

```text
Patch and rebuild the proposal only. Do not run the real trial in this patch. The proposal should
stop at approval of Trial A.
```

Unfair comparison:

```text
The trial is not asked to prove BGS correctness or pydsge runtime validity. It is asked to test
whether Workbench can protect a real research decision from a wrong restart.
```

Hidden assumptions:

```text
Assumption: a runtime-readiness evidence memo with static evidence and environment blocker is a
good first research-artifact trial because its failure mode is clear and consequential.
```

Audit verdict:

```text
PASS_TO_PATCH_PROPOSAL_WITH_TRIAL_A_RECOMMENDATION
```

## Execution Steps

1. Patch the revised meeting proposal source.
2. Add an exact trial-problem section after the current next-build section.
3. Replace generic candidate language with a recommended Trial A plus Trial B/C ladder.
4. Rebuild the proposal PDF.
5. Extract PDF text.
6. Run targeted self-review.
7. Write close record.

## Stop Condition

Stop after proposal patch, rebuild, text extraction, self-review, and close record. The real Trial A
execution is the next separately planned action if the user approves it.
