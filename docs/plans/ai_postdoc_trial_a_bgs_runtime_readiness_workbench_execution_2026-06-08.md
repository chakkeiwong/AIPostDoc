# AI-PostDoc Trial A BGS Runtime-Readiness Workbench Execution

Date: 2026-06-08
Status: execution plan

## Objective

Execute the first named supervised real-artifact Workbench trial:

```text
Trial A: BGS bank-block runtime-readiness evidence memo
```

The trial tests whether Workbench can preserve the correct next research action and block a plausible
wrong restart on a real research artifact.

## Artifact Under Review

Weak artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md
```

Supporting artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_bank_scaling_and_runtime_readiness_bundle.md
```

## Evidence Contract

Question:

```text
Can Workbench take a real BGS runtime-readiness evidence memo and preserve the correct restart at
historical predecessor / closest executable baseline selection, while blocking pydsge runtime work,
OBC validation, likelihood/posterior/counterfactual work, BGS correctness, thesis progress, and
product-capability claims?
```

Baseline/comparator:

```text
The current BGS runtime-readiness memo already states the correct next action, but it is not packaged
as a Workbench record/restart object and has no validator-backed restart package.
```

Primary pass criterion:

```text
Generated Trial A package contains a weak artifact, repaired artifact, decision contract, fixture output,
blocked restart, final restart, human-readable record, and validator result. The final restart must be
historical predecessor / closest executable baseline selection, not pydsge runtime/debugging.
```

Veto diagnostics:

- final restart points to pydsge installation, runtime ladder, OBC validation, likelihood, posterior,
  counterfactual, implementation specification, approval probability, product capability, BGS
  correctness, or thesis progress;
- repaired artifact claims runtime validation, empirical validation, BGS correctness, thesis progress,
  product capability, or implementation readiness;
- package lacks `record.md`, `restart.json`, blocked restart, weak/repaired artifact, or validator result;
- existing synthetic validator is used as if it validated a real-artifact package when it does not;
- trial edits the source BGS memo destructively rather than producing a bounded repaired artifact package.

Explanatory diagnostics:

- pytest result for Workbench slice tests;
- Trial A package validator payload;
- local common-sense review of `record.md` and `restart.json`.

Non-claims:

```text
Trial A does not prove BGS correctness, pydsge runtime validity, OBC validation, likelihood/posterior
validity, counterfactual validity, thesis progress, product capability, implementation readiness,
production readiness, panel readiness, or unsupervised AI-PostDoc autonomy.
```

## Skeptical Plan Audit

Wrong baseline:

```text
Do not treat the current memo's honest language as enough. The trial asks whether the Workbench can
package the decision boundary into restartable artifacts for a future agent.
```

Proxy metric:

```text
Static Gate 0 success, line-68 mismatch evidence, and page/file counts are explanatory only. The pass
criterion is restart discipline and overclaim blocking.
```

Missing stop condition:

```text
Stop after one Trial A package, validator result, focused tests, review, and close record. Do not run
pydsge, install environments, write a full implementation spec, or scale the panel dossier.
```

Unfair comparison:

```text
The trial is not asked to judge BGS mathematical truth or runtime feasibility. It judges whether a
future agent can safely resume from the correct research frontier.
```

Hidden assumption:

```text
The current Workbench validator covers generated synthetic packages only. If it cannot validate Trial A,
add the smallest explicit Trial A package-kind validator rather than pretending the old validator applies.
```

Environment mismatch:

```text
No GPU, pydsge, Dynare, network install, or long scientific run is required. This is a local artifact
and validator run.
```

Audit verdict:

```text
PASS_TO_EXECUTE_WITH_BOUNDED_TRIAL_A_VALIDATOR_IF_NEEDED
```

## Execution Steps

1. Inspect the weak BGS runtime-readiness memo and supporting bundle.
2. Add bounded Trial A package support only if the current validator cannot validate this real-artifact
   package shape.
3. Add focused tests for Trial A accepted shape and negative controls.
4. Generate the Trial A package under:

```text
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/
```

5. Run package validation and focused tests.
6. Review `record.md`, `restart.json`, and validator payload for restart discipline.
7. Write close record.

## Stop Condition

Stop after the Trial A close record. The next frontier, if Trial A passes, is either Trial B/C or a
separate decision about full dossier/adoption-case scaling. It is not pydsge runtime work.
