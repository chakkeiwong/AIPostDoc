# AI-PostDoc Trial A Source Memo Restart Block Patch

Date: 2026-06-09
Status: execution plan

## Objective

Patch the original BGS runtime-readiness memo with a visible Workbench restart block so the Trial A
restart boundary is present where a future agent is likely to read first.

This is an operational source-artifact repair after Trial A. It is not a new BGS runtime run, pydsge
install, scientific validation, implementation spec, or product-capability claim.

## Artifact To Patch

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/bgs_extension_derivation_package/bgs_pydsge_bank_block_runtime_validation_result_2026_06_07.md
```

## Antecedent Evidence

Trial A package:

```text
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/generated_package/
```

Trial A close record:

```text
docs/AIpostdoc/reviews/trial_a_bgs_runtime_readiness_workbench_2026_06_08/close_record.md
```

Proposal integration close:

```text
docs/AIpostdoc/reviews/revised_meeting_proposal_from_validator_base_2026_06_07/trial_a_result_to_product_proposal_evidence_exhibit_close_record.md
```

## Evidence Contract

Question:

```text
Can we remove Trial A's main operational weakness by embedding the Workbench restart boundary in the
original BGS memo, while preserving all Trial A non-claims?
```

Baseline:

```text
The original BGS memo already says the next action is historical predecessor / closest executable
baseline work, but the validator-backed Workbench restart boundary lives only in the Trial A sidecar
package.
```

Primary pass criterion:

```text
The original BGS memo contains a visible Workbench restart block near the top that points to the Trial
A sidecar package, names the final restart, names forbidden restarts, and repeats the non-claims.
```

Veto diagnostics:

- the memo implies pydsge installation, runtime debugging, OBC validation, likelihood/posterior work,
  counterfactual work, BGS correctness, thesis progress, product capability, implementation spec, or
  approval probability;
- the block is hidden only in a sidecar and not visible in the source memo;
- the block omits the final restart frontier;
- the block omits the Trial A package path;
- the block does not say this is restart-boundary evidence only;
- the patch changes scientific/static diagnostic content unrelated to the restart boundary.

Explanatory diagnostics:

- targeted text search for `Workbench Restart Block`, Trial A package path, final restart, forbidden
  restarts, and non-claims;
- local close record.

Non-claims:

```text
This patch does not certify BGS correctness, pydsge runtime validation, OBC validation,
likelihood/posterior/counterfactual validation, thesis progress, product capability, implementation
readiness, panel readiness, funding readiness, or unsupervised AI-PostDoc autonomy.
```

## Skeptical Plan Audit

Wrong baseline:

```text
Do not treat the source memo's existing honest "current next action" language as enough. The purpose
is to attach the validator-backed Trial A restart boundary where future agents will see it.
```

Proxy metric:

```text
The patch does not pass because a block was added. It passes only if the block names the final
restart, forbidden restarts, Trial A sidecar path, and non-claims.
```

Missing stop condition:

```text
Stop after patching the source memo, targeted checks, and close record. Do not run pydsge, install
packages, start Trial B/C, or scale a dossier in this plan.
```

Unfair comparison:

```text
This action is not asked to prove BGS scientific validity. It only makes the Trial A restart boundary
operationally visible in the source memo.
```

Hidden assumption:

```text
Future agents are more likely to read the original BGS memo than the Trial A review directory. The
source memo therefore needs a pointer to the sidecar package and its restart boundary.
```

Environment mismatch:

```text
No GPU, pydsge, Dynare, network, or long run is required.
```

Audit verdict:

```text
PASS_TO_PATCH_SOURCE_MEMO_WITH_WORKBENCH_RESTART_BLOCK
```

## Execution Steps

1. Patch the original BGS runtime-readiness memo near the top, after the status update, with a visible
   `Workbench Restart Block`.
2. Include the Trial A generated package path, validation status, final restart, forbidden restarts,
   and non-claims.
3. Do not alter the static diagnostic results or scientific interpretation except to add the restart
   boundary.
4. Run targeted text checks.
5. Write a close record.

## Stop Condition

Stop after close record. The recommended next frontier is Trial B or Trial C on a different artifact
type, not pydsge runtime work.
