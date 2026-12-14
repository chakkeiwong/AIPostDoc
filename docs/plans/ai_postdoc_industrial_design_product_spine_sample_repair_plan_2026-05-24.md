# AI-PostDoc Industrial Design Product-Spine Sample Repair Plan

Date: 2026-05-24

Active lane: AI-PostDoc industrial design thesis writing only.

Out of scope: `anti_fake_work_foundation_control_plan_2026-05-24.md`, BGS
foundation control, and unrelated foundation-governance work.

Active artifact:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/
```

## Objective-Output Contract

Concrete output that counts as progress:

- a machine-validated Decision Kernel plan;
- a regenerated thesis candidate in which 3-5 representative chapters have
  hand-authored product-design-spine replacement prose;
- focused diagnostics showing whether the selected chapter spans still contain
  the Round 5 template-family middle-layer labels;
- a review prompt asking whether the sample genuinely fixes the Round 5
  blocker before scaling.

Intended reader:

- the human PI deciding whether the industrial design thesis is becoming a
  coherent product monograph;
- future AI-PostDoc agents who need a precise continuation frontier.

Prior artifact being improved:

```text
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
```

The baseline is Phase 7 Round 5 `BLOCK`, not the existence of a 151-page PDF or
the hard local gates.

Required new understanding/capability:

The sample must answer the product question directly:

```text
What AI postdoc are we designing, how does it work for a researcher, and what
product architecture follows from the case evidence?
```

Fake-progress modes:

- moving into the foundation-control lane;
- adding pages, sections, artifacts, packet names, or scenario counts;
- removing old scaffold strings while preserving a new repeated scaffold;
- treating local gates as acceptance;
- treating sample repair as full Phase 7 acceptance;
- using BGS detail as implied BGS correctness;
- turning roadmap prose into implementation readiness.

Validation/review target:

```text
product_spine_sample_repair_review_before_scaling
```

## Skeptical Plan Audit

Wrong lane:

Passed. The active files are the industrial design thesis builder, TeX/PDF, and
review directory. Foundation-control files are explicitly out of scope.

Wrong baseline:

Passed. The comparator is the Round 5 blocked artifact and Claude Round 5
diagnosis. Local hard gates are not promotion evidence.

Proxy metrics:

Passed with constraint. Page count, word count, section count, scenario count,
and compile success are explanatory or veto checks only.

Missing stop conditions:

Passed. Stop after sample repair, local checks, and review prompt creation, or
after a valid permission/safety/objective/review blocker.

Unfair comparison:

Passed. The sample is compared against the Round 5 blocked middle layer, not
against older weaker artifacts.

Hidden assumptions:

Main assumption: five chapters can represent the blocker well enough to decide
whether to scale. This is a hypothesis, not a conclusion. Early diagnostic:
review must be asked to block if the sample is too narrow or still scaffolded.

Environment mismatch:

The candidate is generated from `build_thesis_monograph.py`. Therefore the
repair should be implemented in the builder and then regenerated, not by
editing generated TeX only.

Artifacts answering the question:

Passed. A plan alone would not answer the question; the selected action includes
body repair, rebuild, diagnostics, and review prompt.

## Evidence Contract

Question:

Can a representative sample of the industrial design thesis be rewritten from a
product-design spine so that it no longer reads as the Round 5 generator-regular
middle layer?

Baseline/comparator:

Phase 7 Round 5 blocked thesis candidate and Claude Round 5 review.

Primary pass/fail criterion:

The selected chapters read as chapter-native product synthesis. They explain
user workflow, product surfaces, control law, evidence/memory, review loop,
failure recovery, and roadmap consequences without relying on template-family
failure translations, formulaic scenarios, or implementation-implication
scaffold.

Veto diagnostics:

- selected chapter spans still contain old labels such as `Failure translation`,
  `Worked Scenario`, or `Implementation implication`;
- selected chapters share the same prose architecture;
- corpus artifacts drive every paragraph rather than supporting a product
  design spine;
- a sample verdict is promoted to full monograph or Phase 7 acceptance.

Explanatory diagnostics only:

- PDF compile status;
- page count;
- word count;
- number of chapters touched;
- global counts of scenarios, failure translations, or implementation sections.

Non-claims even if the sample passes:

- no Phase 7 acceptance;
- no thesis progress certification;
- no monograph completion;
- no BGS scientific correctness;
- no corrected BGS model status;
- no implementation readiness;
- no production readiness.

Artifacts preserving the result:

```text
docs/plans/ai_postdoc_industrial_design_product_spine_sample_repair_decision_plan_2026-05-24.json
docs/plans/ai_postdoc_industrial_design_product_spine_sample_repair_plan_2026-05-24.md
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/build_thesis_monograph.py
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.tex
docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ai_postdoc_industrial_design_thesis_level_2026_05_22.pdf
docs/AIpostdoc/reviews/industrial_design_thesis_level_execution_2026_05_22/product_spine_sample_repair_review_prompt.md
```

## Default And Assumption Audit

Selected sample chapters:

| Chapter | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| 1 Product Objective And Reader Contract | Round 5 positive evidence and product-spine question | Establishes user/workflow and target contract | Could stay abstract | Review asks whether it defines an actual product surface | hypothesis |
| 2 BGS Full Real-Life Case As Product Evidence | Round 5 positive evidence and core case chapter | Tests case evidence without BGS overclaim | Could become artifact-role summary | Review checks whether evidence changes product behavior | hypothesis |
| 5 Objective-Output Contract And Decision Kernel | Round 5 positive evidence and control-law chapter | Represents control law and branch choice | Could praise planning rather than show product operation | Review checks researcher interaction and state transitions | hypothesis |
| 14 Artifact-To-Chapter Integrator | User diagnosis of artifact-disposition pressure | Directly attacks corpus-pressure root cause | Could become ledger governance again | Review checks whether artifacts support prose rather than drive it | hypothesis |
| 17 Review Protocol And Industrial Rollout | Round 5 review-loop frontier | Represents review loop, failure recovery, and roadmap | Could become process summary | Review checks whether block-to-repair behavior is operational | hypothesis |

Implementation location:

Provenance: the TeX is generated by `build_thesis_monograph.py`.

Justification: editing the builder preserves reproducibility.

Failure mode: code-level prose overrides can look like another generator.

Early diagnostic: selected spans should not use slot-substitution labels or the
same section order.

Promotion status: reviewed default for this repair.

## Selected Action

1. Add explicit authored overrides for Chapters 1, 2, 5, 14, and 17 in
   `build_thesis_monograph.py`.
2. Bypass the generic repeated middle-layer chapter generator for those chapter
   numbers.
3. Regenerate the TeX.
4. Rebuild the PDF.
5. Run focused selected-span diagnostics for old scaffold labels.
6. Create a sample-review prompt.

## Stop Condition

Stop only after the selected sample has been repaired, rebuilt or a real build
blocker has been recorded, diagnostics and review prompt are preserved, and the
next frontier is explicit.

## Pre-Mortem

How the run could pass while misleading us:

- the sample could contain better prose but still share a hidden repeated
  structure;
- the review prompt could be too friendly;
- a successful compile could be mistaken for thesis progress;
- the selected chapters could be strong while unrepaired chapters remain
  generator-regular.

How it could fail for engineering rather than thesis reasons:

- LaTeX escaping errors in hand-authored prose;
- builder override routing mistakes;
- stale generated TeX after code edits.

Cheap discriminators:

- run the builder before LaTeX;
- scan selected chapter spans for old middle-layer labels;
- inspect git diff for unintended unrelated edits;
- ask review to evaluate sample only and block over-transfer.
