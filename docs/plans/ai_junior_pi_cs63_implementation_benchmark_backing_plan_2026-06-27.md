# CS63 Implementation And Benchmark Backing Plan

Date: 2026-06-27

Status: active continuation after CS62

## Objective

Continue from the CS62 two-case chapter depth rewrite into implementation and benchmark backing. The
goal is to make the two chapters build-visible: a reviewer or first-year builder should be able to see the
objects, interfaces, action flow, payload examples, and benchmark fixtures implied by the case-study
methods.

This plan exists because stopping after CS62 was a controller failure. CS62 was a valid phase result, not
the end of the work block.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can we add a reader-facing implementation/benchmark backing layer that makes the CS62 methods concrete enough to visualize building and testing? |
| baseline | CS62 chapters contain mechanisms and tests, but not diagrams/classes/payload schemas/fixture details. |
| primary criterion | The canonical proposal renders a new CS63 section with action-flow diagram in prose, object/class sketches, payload examples, command/API examples, and benchmark fixtures for the two case-study chapters. |
| veto diagnostics | New section is just more slogans; names components without fields/inputs/outputs/tests; omits baseline win/tie conditions; uses private artifact names as proof; does not rebuild PDF/text; treats CS63 as final proposal readiness. |
| explanatory diagnostics | rendered anchors, payload examples, fixture names, log check, local review, optional Claude review. |
| not concluded | final proposal readiness, implemented product capability, benchmark win, funding readiness, implementation readiness, unsupervised autonomy. |
| preserving artifacts | CS63 plan, TeX include or patched section, canonical PDF/text, local review, close record. |

## Skeptical Audit

Risk: CS63 could become another architecture-noun layer. Response: every object must include fields,
created-by/read-by, action changed, and first failure caught.

Risk: CS63 could overclaim implementation. Response: label as build-visible proposal design and benchmark
specification, not implemented product.

Risk: CS63 could drift into broader proposal rearrangement. Response: do not move the lesson earlier;
add implementation backing after the two chapters/synthesis.

Risk: CS63 could stop after plan creation. Response: invalid stop. Execute the TeX patch and rebuild.

Audit verdict:

```text
PASS_TO_EXECUTE_CS63_IMPLEMENTATION_AND_BENCHMARK_BACKING
```

## Required Content

1. Action-flow diagram in prose:
   `PI instruction -> contract -> evidence/reader state -> worker proposal -> canonical action ->
   gate verdict -> allowed/blocked side effect -> decision packet -> restart state`.
2. Object/class sketches:
   `ResearchContract`, `EvidenceWitness`, `CandidateFamily`, `DiagnosticScopeRecord`,
   `ActionProposal`, `GateVerdict`, `SideEffectManifest`, `WorkBlock`, `ReaderContract`,
   `ReaderObjection`, `BuildSlice`, `ComparatorCondition`.
3. Payload examples:
   - bad-paper action proposal;
   - proposal-review release action proposal;
   - gate verdict block;
   - side-effect manifest absence check.
4. Command/API examples:
   - initialize contract;
   - propose action;
   - gate action;
   - validate side effects;
   - close phase;
   - choose next frontier.
5. Benchmark fixtures:
   - damaged-paper witness conflict;
   - diagnostic overpromotion;
   - no-run helpfulness boundary;
   - phase close with safe next frontier;
   - post-CS62 invalid stop regression;
   - polished but unready proposal release;
   - build names without build content;
   - scaffold promoted to serious study.
6. Baseline comparator rule:
   direct model, strong prompt, skill/checklist, templated audit, thin wrapper can win or tie.

## Stop Conditions

Stop only for:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
human_product_direction
external_disclosure_boundary
runtime_or_model_file_authorization
```

Invalid stops:

```text
plan_written
implementation_section_written_but_not_compiled
PDF_compiled_but_not_read_checked
review_record_written_but_no_same_artifact_delta
phase_close_with_safe_next_frontier_available
```
