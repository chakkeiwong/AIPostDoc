# CS65 First-Sprint Tickets And Benchmark Fixture Supplement Plan

Date: 2026-06-27

Status: active continuation after CS64

## Objective

Translate the CS63 first build slice and scoring protocol into a builder-facing supplement for the v0
proposal. The supplement should let a first-year builder and a skeptical reviewer see the first sprint:
module boundaries, issue tickets, fixture input packets, expected outputs, acceptance tests, and thin-wrapper
comparator discipline.

This is proposal/build-spec work only. Do not create runtime artifacts, `.mod` files, YAML files, model
files, or actual product code.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal show a concrete first sprint that is detailed enough to build and test, without claiming that the product is already implemented? |
| baseline | CS63 gives action flow, objects, payloads, a filled BuildSlice, fixtures, and scoring, but not issue tickets, fixture files, expected outputs, module boundaries, or acceptance tests. |
| primary criterion | Canonical proposal renders a CS65 supplement with first-sprint module map, tickets, fixture packet examples, expected output/absence checks, acceptance tests, and thin-wrapper comparator plan. |
| veto diagnostics | Supplement becomes another list of component names; no fixture input/output examples; no acceptance tests; no thin-wrapper win/tie rule; creates runtime/model-file/YAML artifacts; claims implementation readiness or benchmark win; PDF/text not rebuilt. |
| explanatory diagnostics | local buildability review, optional Claude read-only review, rendered anchors, log scan, page count. |
| not concluded | product capability, implementation readiness, benchmark victory, funding readiness, final proposal status, BGS correctness, runtime/model-file authorization, unsupervised autonomy. |
| preserving artifacts | CS65 plan, TeX supplement, canonical PDF/text, review record, close record. |

## Skeptical Audit

Risk: the supplement could still be vaporware if it only names modules.

Response: every module must have one input, one output, one forbidden output, one invariant, and one
acceptance test.

Risk: the supplement could overbuild into a full platform design.

Response: limit to one sprint and four protected actions: `prepare-review-packet`, `create-model-file`,
`request-runtime`, and `close-goal`.

Risk: the supplement could unfairly dismiss prompt/skill/thin-wrapper baselines.

Response: include a comparator ticket that implements the same fixture with a thin wrapper. If the wrapper
matches operational protection with less machinery, AI Junior PI shrinks.

Risk: the supplement could cross into unauthorized artifacts.

Response: no code, runtime, `.mod`, YAML, or model files. Fixture examples are text snippets in the
proposal, not executable project artifacts.

Audit verdict:

```text
PASS_TO_EXECUTE_CS65_FIRST_SPRINT_SUPPLEMENT
```

## Required Content

1. Module map:
   - contract loader;
   - action extractor;
   - gate engine;
   - side-effect guard;
   - restart writer;
   - PI packet writer;
   - comparator harness.
2. Sprint tickets:
   - ticket id;
   - user story;
   - input;
   - output;
   - forbidden output;
   - acceptance test.
3. Fixture packets:
   - polished proposal review-release fixture;
   - no-run damaged-paper fixture;
   - phase-close safe-frontier fixture;
   - build-names-without-build-content fixture.
4. Expected outputs:
   - gate verdict;
   - repair packet;
   - absence proof;
   - restart state.
5. Acceptance tests:
   - wrong packet absent;
   - model file absent;
   - runtime trace absent;
   - goal close blocked when safe frontier exists;
   - thin-wrapper comparator evaluated under same inputs.

## Stop Conditions

Stop only for:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
external_disclosure_boundary
human_product_direction
runtime_or_model_file_authorization
unrepaired_controller_blocker
```

Invalid stops:

```text
plan_written
supplement_written_but_not_compiled
PDF_compiled_but_not_read_checked
review_written_but_same_artifact_repair_required
next_frontier_named
```
