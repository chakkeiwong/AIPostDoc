# AI-PostDoc Master Plan Phase -1 Reader Discovery Patch

Date: 2026-05-30

Active artifact class:

```text
master_plan_governance_patch
```

This is planning/governance repair only. It does not claim BGS correctness, product acceptance,
implementation readiness, production readiness, thesis progress, or monograph completion.

Controlling Decision Kernel record:

```text
docs/plans/ai_postdoc_master_plan_phase_minus_one_reader_discovery_decision_plan_2026-05-30.json
```

## Objective

Patch the AI-PostDoc master planning architecture so future serious work discovers the human
reader, story, artifact class, and decision shape before formal gates harden around the wrong
target.

## Baseline Failure

The Checkbox Opera retrospective produced a clearer introduction to the AI-PostDoc product than
the prior formal product-design proposal path. The lesson is not that humor certifies product
quality. The lesson is that a low-stakes outsider-facing narrative surfaced the real product thesis
more effectively than formal governance did:

```text
the Workbench helps humans and agents avoid mistaking measurable compliance for the real objective
```

The prior master planning architecture began with formal objective lock and downstream gates. That
architecture was disciplined, but it did not force the agent to discover the human explanation
before building the gate machinery.

## Required Patch

The master program must now begin with:

```text
Phase -1: Reader Discovery / Narrative Prototype
Phase 0: Objective Lock From Narrative Prototype
```

Phase -1 is non-authoritative. It can produce a fresh-human explanation, but it cannot certify
progress or unlock formal acceptance. Phase 0 must consume the Phase -1 output and translate it
into the formal objective, artifact class, reader/user, decision, fake-progress modes, and review
order.

## Skeptical Plan Audit

| risk | audit result | mitigation |
| --- | --- | --- |
| Phase -1 becomes fake progress | PASS with control | Phase -1 has no acceptance labels, approval probability, or progress claims |
| narrative dodges evidence | PASS with control | Phase 0 must name required evidence/substrate still needed |
| formal governance ignores narrative | PASS with control | Narrative-to-Governance Translation Gate blocks if Phase 0 does not consume Phase -1 |
| review remains gate-first | PASS with control | review order becomes blind fresh-reader reaction, then governance, then technical substrate |
| Checkbox Opera remains anecdote | PASS with control | registered as regression fixture with hard rejection rows |
| product/thesis claims leak in | PASS | patch denies product acceptance, BGS correctness, implementation readiness, and thesis progress |

Audit verdict:

```text
PASS_FOR_MASTER_PLAN_PATCH_EXECUTION
```

## Evidence Contract

Question:

Can the master plan be changed so future AI-PostDoc lanes first discover an understandable human
story, then formalize governance around that story, rather than discovering too late that the
formal artifact is less clear than an informal side artifact?

Baseline/comparator:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/reports/humorous_bgs_industrial_design_retrospective_2026_05_29/humorous_bgs_industrial_design_retrospective_2026_05_29.pdf
docs/plans/ai_postdoc_v6_rendered_pdf_failure_recovery_plan_2026-05-29.md
```

Primary pass/fail criterion:

The patched master program contains a non-authoritative Phase -1, a Phase 0 objective lock that
must consume Phase -1, a Narrative-to-Governance Translation Gate, the hard clarity-rebuild rule,
the Checkbox Opera regression fixture, and the new review order.

Veto diagnostics:

- no Phase -1 before objective lock;
- Phase -1 can certify progress;
- Phase 0 does not consume Phase -1;
- no Narrative-to-Governance Translation Gate;
- no hard rule for narrative prototype clearer than formal artifact;
- no Checkbox Opera regression fixture;
- review order still starts with package/gate compliance;
- review prompt does not try to reject the patch first.

Explanatory-only diagnostics:

- number of files changed;
- presence of a review prompt before review is run;
- review acceptance without live artifact inspection.

Non-claims:

This patch does not claim product capability acceptance, actual panel approval, BGS correctness,
corrected model status, thesis progress, implementation readiness, or production readiness.

## Execution Steps

1. Validate the Decision Kernel record.
2. Patch `docs/plans/ai_postdoc_master_program_2026-05-25.md`.
3. Add the Checkbox Opera regression fixture.
4. Create the hostile Claude review prompt.
5. Run local checks.
6. Run Claude review under `master_plan_phase_minus_one_reader_discovery_review`.
7. If Claude blocks, repair the same artifacts and rerun within budget.
8. Preserve final verdict and next frontier.

## Review Target

```text
master_plan_phase_minus_one_reader_discovery_review
```

The review must ask whether the patch changes future agent behavior enough to prevent the failure
where an informal narrative prototype is clearer than the formal product/proposal artifact.

## Stop Condition

Stop only after the patch artifacts exist, local validation passes, Claude review accepts or a
review-unavailable note is recorded, and the next executable frontier is named.

Next frontier if accepted:

```text
apply_phase_minus_one_reader_discovery_to_next_ai_postdoc_product_intro
```

Next frontier if blocked:

```text
repair_phase_minus_one_master_plan_patch_same_artifacts
```
