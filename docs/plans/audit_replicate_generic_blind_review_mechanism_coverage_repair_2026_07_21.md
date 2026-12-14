# Generic Blind Review Mechanism-Coverage Repair

Date: 2026-07-21  
Lane: `audit_replicate_controller` only  
Status: `reviewed_execution_in_progress`

## Objective

Repair the generic blind-review contract after the v11 development regression
showed that a worker can mark a broad coverage family as checked while
omitting distinct, source-observable mechanisms. The repair must improve
omission recall without encoding Corenflos, BayesFilter, a repository, an
algorithm, a parameter, a known finding, or an expected answer in production
code, tests, or requests.

## Research Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Does a mechanism-level, source-bound coverage contract reduce generic omission of distinct defect mechanisms while preserving honest nonclaims? |
| Mechanism under test | Frozen paper-neutral mechanism IDs nested under each existing coverage family; every mechanism receives an independent status, reason, and source evidence when checked; findings declare the mechanism IDs they address. |
| Expected failure mode | A worker satisfies a family checklist with one broad sentence and misses a distinct target/code, state/timing, gradient, termination, artifact, protocol, or claim-scope issue. |
| Promotion criterion | The request exposes the complete matrix; validators reject missing, duplicate, undeclared, unsupported, or anchor-free mechanism rows; merged findings use declared mechanism IDs; synthetic omission and overclaim fixtures pass. |
| Promotion veto | Any mechanism ID names a paper, repository, algorithm, parameter, known finding, or answer-key expectation; checked rows lack source evidence; findings use undeclared mechanisms; coverage is treated as completeness. |
| Continuation veto | The generic matrix cannot be validated against the frozen manifest without allowing undeclared paths or unsupported runtime/mathematical claims. |
| Repair trigger | Focused schema, prompt, merge, report, or synthetic negative-control failure while the paper-neutral evidence contract remains unchanged. |
| Nonclaims | Mechanism rows are evidence accounting, not proof of completeness, runtime correctness, mathematical correctness, exact replication, or universal capability. |

## Evidence Contract

| Item | Required evidence |
| --- | --- |
| Question | Can a fresh worker account separately for the generic mechanisms that compose each review family? |
| Comparator | Existing family-only v1 request/result contract. |
| Primary engineering criterion | Every declared family has every declared mechanism row; checked rows carry manifest-contained source anchors; bounded or unavailable rows carry explicit reasons; every finding references one or more declared mechanisms in its family. |
| Veto diagnostics | Missing or duplicate mechanism, unexpected mechanism field, checked row without evidence, out-of-manifest anchor, mechanism/family mismatch, unsupported evidence-class verdict, or report loss. |
| Explanatory diagnostics | Mechanism-row counts, status counts, finding mechanism tags, and duplicate candidates. |
| Artifact | This plan, updated generic implementation/tests, and a focused result note. |

## Frozen Generic Mechanism Matrix

The IDs below are paper-neutral review prompts, not expected findings. A worker
may mark a mechanism `not_applicable` or `blocked` only with a source-grounded
reason. A `checked` mechanism requires at least one manifest-contained evidence
anchor. The same matrix is used for discovery and red-team omission search.

| Family | Mechanism IDs |
| --- | --- |
| `claims_and_target_objects` | `target_definition`, `computed_object`, `claim_scope` |
| `equations_objectives_and_derivatives` | `objective_terms`, `derivative_or_gradient`, `normalization_or_aggregation` |
| `assumptions_and_theorem_scope` | `assumption_inventory`, `implementation_domain`, `variant_scope` |
| `algorithm_control_flow_and_convergence` | `control_flow`, `termination_or_convergence`, `batch_or_vectorized_path`, `failure_path` |
| `state_timing_and_initialization` | `initialization`, `indexing_and_timing`, `state_transport`, `update_order` |
| `parameters_defaults_and_experiment_protocol` | `defaults`, `invocation_protocol`, `seed_split_and_batch_policy`, `result_binding` |
| `dependencies_and_environment` | `dependency_versions`, `environment_and_device`, `import_api_compatibility` |
| `data_artifacts_and_provenance` | `input_data_and_streams`, `generated_artifacts`, `provenance_and_manifests` |
| `statistics_and_output_assembly` | `estimand_and_statistic`, `output_assembly`, `uncertainty_and_aggregation` |
| `tests_exceptions_and_failure_paths` | `positive_tests`, `negative_tests`, `exception_and_failure_reporting` |
| `documentation_and_entrypoints` | `entrypoint`, `documentation_alignment`, `reproduction_instructions` |
| `empirical_claims_and_uncertainty` | `empirical_target`, `comparison_and_baseline`, `uncertainty_and_claim_scope` |

## Dependency Order

```text
skeptical contract audit
-> matrix constants and request schema
-> mechanism-row and finding-tag validators
-> deterministic merge/report preservation
-> synthetic negative controls
-> focused tests and paper-neutral scan
-> fresh-review contract note
```

The Corenflos v11 result is evidence for the generic failure class only. It is
not reopened as an implementation fixture and no new evaluation worker is
launched in this repair phase.

## Skeptical Plan Audit

This plan passes pre-execution audit because the baseline is the actual v1
family-only contract, the repair criterion is engineering contract validity,
and no family score, finding ID, paper name, or target-specific expected value
is used as a promotion criterion. Mechanism rows can improve audit discipline
but cannot prove completeness; that nonclaim is explicit. Runtime and
mathematical questions remain bounded by the existing evidence-class matrix.
The smallest discriminating test is a synthetic worker result with one missing
mechanism, one checked mechanism without an anchor, and one finding tagged to a
mechanism from another family; all must fail before any fresh paper run.

## Repair Loop And Stop Conditions

1. Patch only the generic owner identified by a failing focused check.
2. Rerun the smallest affected test, then the full blind-review test module.
3. Rerun the paper-neutral token scan and `git diff --check`.
4. Continue after repairable schema/report failures.
5. Stop if the matrix requires source access outside the frozen manifest,
   permits unsupported runtime/mathematical claims, or forces target-specific
   behavior. No such blocker is currently expected.

## Handoff

The next fresh blind evaluation may use the v2 contract only after the focused
suite, both mission validators, and an independent generic review accept the
implementation. The v11 result remains immutable historical evidence.

