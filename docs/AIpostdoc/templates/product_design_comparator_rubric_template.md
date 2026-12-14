# Product Design Comparator Rubric Template

This rubric is an acceptance authority. It must be applied to every product package artifact, the
package as a whole, and the final product design document.

Required dimensions:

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
all dimensions PASS for required artifacts and final document
```

Any required dimension failure blocks advancement.
