# AI-PostDoc Trial C Adoption-Case Dossier Slice

Date: 2026-06-10
Status: execution plan

## Objective

Execute the selected post-Trial-B frontier:

```text
TRIAL_C_ADOPTION_CASE_DOSSIER_SLICE
```

Trial C tests whether the Workbench evidence can improve a human-facing adoption/proposal artifact,
not merely another internal research-control artifact. The artifact must help a skeptical PI, builder,
or funder decide whether to authorize a supervised pilot of AI-Postdoc Workbench on a real research
project.

## Antecedents

Post-Trial-B selector:

```text
docs/AIpostdoc/reviews/post_trial_b_next_frontier_selector_2026_06_09/selector_record.md
```

Trial B close:

```text
docs/AIpostdoc/reviews/trial_b_learner_comprehension_workbench_2026_06_09/close_record.md
```

Central trial ledger:

```text
docs/AIpostdoc/reviews/ai_postdoc_workbench_real_artifact_trial_ledger_2026_06_09.md
```

Proposal comparator:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/rendered_artifact/ai_postdoc_workbench_revised_meeting_proposal.txt
```

Reviewer gap to repair:

```text
The adoption case is still thinner than the pain statement; the proposal needs clearer evidence of
who would adopt this, in what workflow, and what measurable supervisory loss it reduces.
```

## Evidence Contract

Question:

```text
Can Trial C turn the Workbench's internal restart-boundary evidence into a small human-facing
adoption-case dossier slice that makes a supervised pilot decision clearer?
```

Reader decision:

```text
Would a skeptical PI, builder, or funder authorize a bounded supervised pilot of AI-Postdoc Workbench
on one real research project?
```

Baseline/comparator:

```text
The June 7 meeting proposal is understandable and meeting-grade, but a Claude review found that the
adoption case remains thin relative to the pain statement and too internally framed for serious
external persuasion.
```

Primary pass criterion:

```text
The repaired dossier slice gives a reader a concrete adopter, workflow, before/after supervisory loss,
pilot shape, evidence from Trials A/B, rejection conditions, and non-claims. It must be 3-5 pages of
non-governance, non-filler, human-facing material, not an appendix or checklist packet.
```

Veto diagnostics:

- artifact is mostly governance/checklist/restart jargon;
- artifact lacks a concrete adopter and workflow;
- artifact does not say what pilot a PI/builder/funder would approve;
- artifact cannot explain why this is more than disciplined prompting or a checklist;
- artifact overclaims product capability, implementation readiness, funding readiness, panel
  readiness, thesis progress, BGS correctness, or unsupervised autonomy;
- artifact starts a full proposal rewrite or implementation-spec scaling;
- review accepts because of sidecar evidence rather than the dossier slice itself.

Explanatory diagnostics:

- checklist validation of weak and repaired dossier slices;
- local common-sense review;
- fresh Claude review if available;
- comparison to the June 7 meeting proposal and Trial A/B evidence.

Non-claims:

```text
no product capability
no implementation readiness
no production readiness
no funding readiness
no panel readiness
no proposal acceptance
no thesis progress
no BGS correctness
no Snapshot finality
no unsupervised AI-Postdoc autonomy
```

## Skeptical Plan Audit

Wrong baseline:

```text
Do not compare the repaired slice to an empty page. Compare it to the June 7 meeting proposal whose
known weakness is a thin adoption story.
```

Proxy metric risk:

```text
Page count, review count, or dossier vocabulary cannot pass. The repaired slice must make the pilot
decision more concrete for a reader.
```

Missing stop condition:

```text
Stop after one weak slice, one repaired slice, checklist validation, reviews, and close record. Do not
render a full proposal PDF, write implementation specs, estimate approval probability, or launch a
pilot.
```

Unfair comparison:

```text
Trial C is not required to be funding-panel ready. It is required to test whether an adoption-case
slice is stronger than internal evidence framing for the next bounded human decision.
```

Hidden assumption:

```text
A concrete adoption case is the next non-local anti-drift move because it makes Workbench answer the
external reader's question: why would I use this, in what workflow, and what loss does it reduce?
```

Environment mismatch:

```text
No LaTeX build, code execution, GPU, pydsge, network, or long scientific run is required for Trial C.
```

Audit verdict:

```text
PASS_TO_EXECUTE_TRIAL_C_BOUNDED_ADOPTION_SLICE
```

## Execution Steps

1. Create a Trial C review directory:

```text
docs/AIpostdoc/reviews/trial_c_adoption_case_dossier_slice_2026_06_10/
```

2. Write a weak adoption-case slice that exposes the known failure mode.
3. Write a repaired adoption-case dossier slice.
4. Run checklist validation on both slices.
5. Run local common-sense review.
6. Run fresh Claude read-only review if available.
7. Write close record with next frontier and non-claims.
8. Update the central Workbench trial ledger.

## Stop Condition

Stop after the Trial C close record and ledger update. Trial C does not authorize full proposal
rewrite, funding-panel dossier scaling, implementation spec, approval probability, or product
capability claims.
