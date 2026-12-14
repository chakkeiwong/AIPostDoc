# BGS D232 Synthetic Validation Protocol Repair Or Infeasibility Packet Plan

Date: 2026-06-30

## Objective

Add the independent synthetic-data / known-truth validation requirement as an
explicit committee-submission blocker beside the five earlier blockers, then
diagnose the D227-D231 generated-data evidence without launching another blind
MCMC extension.

D232 asks why the longer limited-B16 generated-data validation did not improve:
chain length, chain quality, target geometry, prior/truth stress, or validation
protocol mismatch. It may repair the next protocol or certify that the blocker
remains open. It must not call limited B16 the final BGS model, committee-ready
validation, or a paper-error verdict.

## Evidence Contract

Question:

Do the D227, D228, D230, and D231 generated-data diagnostics support another
length-extension rung, a repaired recovery/convergence protocol, or an
infeasibility/substitute-evidence lane for the independent synthetic-data /
known-truth committee blocker?

Baseline/comparator:

- D227 medium generated-data posterior diagnostic;
- D228 longer generated-data posterior diagnostic;
- D230 saved-chain synthetic validation audit;
- D231 extended generated-data validation continuation;
- D198 scale-consistent synthetic truth repair;
- D213 clean Dynare selected-point harness.

Primary pass/fail criterion:

- Build a sample-level target-gap ladder from D227, D228, and D231.
- Build a watched-parameter progression table with truth coverage, median
  distance, split-chain warnings, and drift warnings.
- Identify whether D231 misses are mainly unresolved chain-quality warnings or
  stable off-truth posterior-location warnings.
- Check whether watched truth values sit in prior-tail or unit-interval
  boundary-stress regions under the local prior metadata.
- Write a committee-readable decision: validation closed, protocol repair
  required, infeasibility/substitute-evidence lane required, or input evidence
  inconsistent.

Veto diagnostics:

- Missing D227/D228/D230/D231 input artifacts;
- any source YAML/data/model edits;
- another unreviewed MCMC length extension;
- treating finite chains or higher target values as validation;
- treating a limited-B16 result as final BGS truth;
- artifact-count-only progress.

Explanatory diagnostics:

- monotonicity of best-minus-truth target gaps across D227/D228/D231;
- watched truth coverage progression;
- rows that are truth-outside but chain-quality-clean;
- rows that are truth-inside but chain-quality-warning;
- recurring financial-root and policy-rule directions;
- prior-scale and unit-interval boundary stress flags.

Nonclaims:

- no final BGS truth;
- no committee readiness;
- no final candidate selection;
- no exact OBC validation;
- no official effect-size validation;
- no posterior convergence claim;
- no source YAML/data/model edits.

## Skeptical Plan Audit

Wrong-baseline risk: D232 must use the existing D227-D231 generated-data
chain diagnostics, not empirical posterior chains or author-output
counterfactual paths.

Proxy-metric risk: target improvement away from truth is explanatory, not
automatically a failure or success. A finite-sample posterior need not have the
truth as its mode. D232 therefore classifies the validation protocol problem
instead of declaring the model false.

Missing-stop-condition risk: D232 is an audit over saved artifacts. It must not
launch another sampler extension unless a separate reviewed protocol is
written.

Artifact-answer risk: a table of rows is not enough. D232 must state what the
committee blocker now is and which next node is legitimate.

Audit verdict:

`PASS_FOR_SAVED_EVIDENCE_PROTOCOL_DIAGNOSIS`.

## Command

```bash
MPLCONFIGDIR=/tmp/d232_mpl /home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d232_synthetic_validation_protocol_repair_or_infeasibility_packet_2026_06_30/run/d232_synthetic_validation_protocol_repair_or_infeasibility_packet.py
```

## Closure Rule

Close as one of:

- `D232_SYNTHETIC_VALIDATION_PROTOCOL_DIAGNOSIS_COMPLETE_BLOCKER_OPEN`;
- `D232_SYNTHETIC_VALIDATION_LIMITED_PROTOCOL_CANDIDATE`;
- `D232_INPUT_EVIDENCE_MISSING_OR_INCONSISTENT`;
- `D232_RUNTIME_BLOCKED`.
