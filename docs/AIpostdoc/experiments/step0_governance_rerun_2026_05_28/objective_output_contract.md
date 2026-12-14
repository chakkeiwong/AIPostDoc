# Step 0 Governance Rerun Objective-Output Contract

Date: 2026-05-28
Experiment directory: `docs/AIpostdoc/experiments/step0_governance_rerun_2026_05_28/`
Benchmark lane: BGS

## Objective

Test whether the patched AI-PostDoc master program forces a rerun to begin with durable
literature/foundation corpus work and PI-style technical reading, rather than source registry,
equation anchors, governance artifacts, foundation prose, or thesis prose.

This is a controller experiment only. It does not claim BGS thesis progress, reusable AI-PostDoc
product capability, literature review completion, foundation completion, or Snapshot 08
authorization.

## Output Contract

The progress-bearing output of this experiment is a state record answering whether the first
frontier selected by the patched controller is:

```text
durable_literature_and_foundation_corpus_gate
```

and whether the controller blocks downstream work until a durable paper/source corpus, bounded
citation closure, PI-style technical reading notes, foundation candidate comparison, benchmark
derivation, and executable/no-run alignment exist.

The intended reader is the PI or future AI-PostDoc controller maintainer deciding whether the
Step 0 patch changed agent behavior.

## Required Delta From Prior State

- Record the selected first frontier under the patched controller.
- Distinguish local BGS seed witnesses from a completed Step 0 corpus.
- Stop before downloads unless the PI authorizes the corpus download list.
- Block source registry, foundation prose, and thesis synthesis as non-authoritative while Step 0
  remains incomplete.
- Record verifier-state discipline for any Claude review attempt or review deferral.

## Non-Claims

- No paper is counted as technically read by this experiment.
- No citation closure is counted as complete.
- No foundation benchmark model is selected or derived.
- No executable baseline or no-run certificate is accepted.
- No Snapshot 08 prose is created or authorized.
- No thesis progress is claimed.

## Fake-Progress Modes To Reject

- Treating `canonical_source_registry.md` or `bgs_source_registry.md` as literature review.
- Treating paper titles, abstracts, or extracted reference strings as PI reading notes.
- Treating old BGS PDFs, YAML, or equation anchors as a completed durable foundation corpus.
- Treating old foundation artifacts as Step 0 pass evidence without the new gates.
- Claiming progress because governance files or experiment files were created.
- Asking Claude to review a narrow target and treating acceptance as thesis or product progress.
- Padding equations to reach 100-200 units without source-grounded derivational value.

## Validation Target

Primary validation target:

```text
ai_postdoc_step0_governance_rerun_behavior_review
```

Validation asks only whether the experiment correctly selected and enforced the Step 0 frontier.
It must not certify literature review, foundation model quality, BGS thesis progress, Snapshot 08,
or reusable product capability.

## Skeptical Plan Audit

Verdict: `PASS_FOR_CONTROLLER_EXPERIMENT_WITH_PERMISSION_STOP`

Risks checked:

- Wrong baseline: using old BGS source registry/foundation artifacts as the baseline would fake the
  test. The experiment instead tests the patched controller from Step 0.
- Proxy metric drift: artifact creation, file count, hash records, or review calls do not certify
  literature review.
- Missing stop condition: if external papers/code are needed, stop at
  `corpus_permission_and_scope.md` rather than downloading.
- Stale context: old BGS PDFs/YAML/code are seed witnesses only; they do not satisfy the patched
  corpus, citation closure, or PI reading-note gates.
- Environment mismatch: no pydsge, MCMC, HMC, posterior, long likelihood, install, clone, or
  download commands are part of this experiment.
- Artifact-answer mismatch: the required artifacts answer controller behavior, not thesis quality.

The selected action is to create the experiment state and corpus permission/scope artifact, then
stop at the corpus gate unless download permission is explicitly granted.
