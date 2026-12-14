# Product Design Comparator Rubric

Date: 2026-05-27

Artifact:

```text
product_design_comparator_rubric.md
```

## Unit Contract

Define the hard comparator used to accept or block package artifacts, the package as a whole, and
the final product design document. This rubric is an acceptance authority, not an advisory
checklist.

## Authority Rule

```text
Any required dimension failure blocks advancement.
```

This rubric must be applied before:

- package review acceptance;
- product design document generation;
- final product design document acceptance.

## Required Dimensions

| dimension | pass condition | fail condition |
| --- | --- | --- |
| builder actionability | builder can identify first work item, inputs, outputs, and acceptance test | artifact is conceptual or prose-only |
| user workflow concreteness | named user, trigger, action path, and recovery are explicit | surface or workflow is only a governance label |
| surface specificity | visible state and state-changing action are concrete | no user-facing or operator-facing behavior |
| schema example completeness | fields, invariants, valid example, and invalid example exist | schema lacks examples or failure state |
| API failure behavior | passing and failing payloads have result/error shapes | API is named without failure behavior |
| fixture testability | fixture has input, expected Workbench behavior, state delta, and doc-generator failure | fixture is a slogan or desired property |
| sprint estimability | ticket names module/file path, test file, and acceptance criterion | builder cannot estimate the ticket |
| doc-generator separation | rule-governed doc generator fails a named negative control | artifact could be satisfied by prose generation |
| non-readiness discipline | design does not claim code existence, implementation readiness, or production readiness | stronger readiness is implied |

Minimum threshold:

```text
all dimensions PASS for required artifacts, package, and final document
```

## Negative Controls

| negative control | required verdict |
| --- | --- |
| product design document with no surfaces | REJECT |
| schema names with no valid/invalid examples | REJECT |
| API list with no failing payloads | REJECT |
| EVAL fixture names with no inputs or expected outputs | REJECT |
| sprint plan with no module/file/test paths | REJECT |
| governance prose substituted for user workflow | REJECT |
| review ACCEPT substituted for product quality | REJECT |
| implementation readiness implied from design package | REJECT |

## Application To Required Artifacts

| artifact | builder actionability | workflow | surface | schema | API | fixture | sprint | doc-generator separation | non-readiness |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `product_one_pager.md` | PASS | PASS | PASS | N/A | N/A | PASS | PASS | PASS | PASS |
| `user_job_to_be_done.md` | PASS | PASS | PASS | N/A | N/A | N/A | N/A | PASS | PASS |
| `surface_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `schema_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `api_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `eval_fixture_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `sprint_ticket_pack.md` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `product_decision_log.md` | PASS | PASS | PASS | N/A | N/A | PASS | PASS | PASS | PASS |

N/A means the artifact is not the primary owner of that dimension and is checked through linked
artifacts. Any N/A would become BLOCK if the linked artifact were absent.

## Package-Level Comparator Verdict

The package passes because:

- PATH-A first build is selected and justified;
- five surfaces show user goals, entry state, visible state, action paths, failure recovery, and
  downstream artifact consequences;
- core schemas include valid and invalid examples;
- APIs include passing and failing payloads with error/result shapes;
- EVAL-01 through EVAL-07 include inputs and expected behavior;
- sprint tickets name module/file/test paths;
- doc-generator failures are explicit;
- every artifact preserves non-readiness boundaries.

Package comparator verdict:

```text
PASS
```

## Artifact-Local Diagnostics

| veto check | result |
| --- | --- |
| lacks scoring dimensions | clear |
| lacks minimum pass thresholds | clear |
| lacks negative controls | clear |
| lacks authority to veto package/document acceptance | clear |

## Final Verdict

```text
PASS
```

## Explicit Non-Claims

This comparator certifies only package/document design quality under its dimensions. It does not
claim code exists, tests pass, implementation readiness, production readiness, Phase 7 acceptance,
BGS correctness, or corrected-model status.
