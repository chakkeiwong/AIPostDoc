# Hansen Phase 05 Reader Report And Code Package Result

Date: 2026-07-13

Status: `REVIEWED_COMPLETE_WITH_LIMITS`

Plan:
`docs/plans/audit_replicate_fresh_paper_pilot_phase05_hansen_reader_report_and_code_package_2026_07_13.md`

Package:
`docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13/10_report_and_code_package/`

## Outcome

The reviewed Hansen source, derivation, independent first-order reconstruction,
and generated-copy Dynare 5 same-object evidence are now synthesized into a
six-page reader-facing report and a locally verifiable code package.

The package-level scientific label is:

```text
BEST_AVAILABLE_RECONSTRUCTION_WITH_SAME_OBJECT_SUPPORT
```

This phase ran no new scientific simulation and changed no equation, model,
seed, threshold, classifier, or numerical result. Its objective delta is
reader-facing scientific explanation plus reproducibility:

- the report teaches the divisible/indivisible mechanism from Hansen's source
  sequence;
- it derives the exact paper-to-code capital timing map;
- it states the paired target-band loss and uncertainty design;
- it presents the reviewed means and confidence intervals;
- it places numerical veto evidence before interpretation;
- it ranks remaining explanations and supplies a falsifier;
- it provides a machine-verified route to the source, implementations, runs,
  and rendered report.

The package does not establish Hansen's original finite-neighborhood algorithm,
original random stream or initialization, author-runtime identity, Dynare 7.1
identity, exact replication, a paper/code error as final truth, universal
paper-replication capability, product readiness, or publication acceptance.

## Reader-Facing Artifact Delta

The new report is `hansen_1985_replication_note.pdf`, built from
`hansen_1985_replication_note.tex`.

| Reader need | New report answer |
| --- | --- |
| Why indivisible labor changes volatility | work lotteries and complete insurance linearize aggregate hours cost without infinite individual intensive-margin elasticity |
| Which capital stock is disputed | paper production uses `k_t`; current code `k` is paper `k_(t+1)`, while code `k(-1)` is paper `k_t` |
| Whether the comparison is fair | both timing choices use identical paths, shocks, samples, log transform, HP filter, and paired stratified bootstrap |
| What the data say | paper timing gives 0.0607 and 0.0573; code timing gives 0.3583 and 0.3587; all ten batch contrasts favor paper timing |
| Whether implementation checks passed | determinacy, steady state, path parity, exact index shift, HP residuals, counts, pairing, code hashes, and rerun equality pass |
| What remains uncertain | Hansen's original approximation, RNG, initialization, author runtime, and exact stochastic law remain unrecovered |
| What would overturn the conclusion | a valid original-method or author-runtime reconstruction where production-period capital does not improve the paired target-band loss |

The report contains no phase history in its scientific narrative. Phase and
artifact paths are confined to the reproduction package and evidence guide.

## Scientific Evidence Preserved

| Branch | Hansen | Paper-timed mean (95% paired-bootstrap CI) | Code-timed mean (95% paired-bootstrap CI) | D (95% CI) |
| --- | ---: | ---: | ---: | ---: |
| divisible | 0.06 | 0.0607 [0.0551, 0.0664] | 0.3583 [0.3549, 0.3616] | -0.2794 [-0.2827, -0.2761] |
| indivisible | 0.05 | 0.0573 [0.0517, 0.0627] | 0.3587 [0.3555, 0.3619] | -0.2898 [-0.2930, -0.2866] |

The package verifier checks every unrounded pooled mean, confidence endpoint,
and loss value against both canonical validation surfaces with
`rel_tol=0.0` and `abs_tol=1e-14`. It also verifies that all ten batch `D`
values are negative.

The interpretation remains:

- Phase 03 timing classifier: `STRONG_SUPPORT`;
- Phase 04 same-source-object classifier: `SAME_OBJECT_SUPPORT`;
- overall package: reviewed best available modern first-order reconstruction,
  not exact replication.

## Package Contract

The package contains:

- report TeX, PDF, and extracted PDF text;
- a concise reproduction README;
- `package_manifest.json` with 31 repository-relative, SHA-256-bound source,
  implementation, run, review, report, and readback entries;
- `verify_hansen_pilot_package.py`, a standard-library local verifier;
- `package_validation.json`, the last verifier result;
- `reader_readback.md`, the common-sense rendered-artifact audit.

The package manifest records:

- paper SHA-256 `efaa8741...00c1`;
- pinned model SHA-256 `e2ce4e5f...dcc3`;
- pinned helper SHA-256 `656f76af...3280`;
- Phase 03 implementation SHA-256 `51b68918...8284`;
- Phase 04 implementation SHA-256 `32d8d4d6...385c`;
- Phase 04 focused-test SHA-256 `e7c9d4ce...6ee8`.

The manifest does not hash itself or the derived validation output, avoiding a
circular self-hash. The verifier is manifest-bound and independently validates
the manifest rows and their live files.

## Package Validation

The final package check returned `accepted: true` with no errors:

| Check | Observed | Status |
| --- | ---: | --- |
| corpus manifest rows / unique source IDs | 9 / 9 | pass |
| Phase 03 nested run artifacts | 10, no hash mismatch | pass |
| Phase 04 nested run artifacts | 13, no hash mismatch | pass |
| package manifest entries | 31, no missing/extra/hash mismatch | pass |
| Phase 03/04/test implementation hashes | all equal manifest declarations | pass |
| Phase 03 numerical verdict | all vetoes clear; `STRONG_SUPPORT` | pass |
| Phase 04 numerical verdict | all vetoes clear; `SAME_OBJECT_SUPPORT` | pass |
| full Phase 03 pooled timing vector | exact within `1e-14` | pass |
| full Phase 04 pooled timing vector | exact within `1e-14` | pass |
| Phase 04 batch signs | 10/10 negative | pass |
| rendered PDF anchors | all required mechanism/result/limit anchors present | pass |

The validation surface records `rel_tol=0.0`, `abs_tol=1e-14`, maximum
absolute differences of `0.0` for Phase 03 and `5.05e-15` for Phase 04, and a
regression probe showing that a `1e-10` drift accepted by default
relative-tolerance behavior is rejected by the package contract.

The report artifacts are bound as:

- TeX SHA-256 `23022ec4...6d46`;
- PDF SHA-256 `994c8236...dbaf`;
- package verifier SHA-256 `e84c2925...d0f3` after review repair;
- final package manifest SHA-256 `f09def77...89f3` after review closeout.

These hashes are evidence snapshots, not execution authority or scientific
proof. The TeX, PDF, and verifier hashes are the independently reviewed bytes;
the final manifest additionally records the readback's reviewed-close status.

## Build And Readback

The final build command was:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error hansen_1985_replication_note.tex
```

The PDF is 6 letter-size pages and 337,039 bytes. `pdftotext -layout` produced
the tractable text extract. The final TeX log contains no warning, overfull,
underfull, undefined-reference, fatal, or error line.

Two actual rendered-artifact defects were repaired:

1. The first font choice had a style file but missing Palatino metrics. The
   report switched to installed Latin Modern; no content changed.
2. The first readable result table compressed and overlapped its economy labels.
   It was rewritten with stacked mean/CI cells, rebuilt, and visually inspected.
   The values and scientific contract did not change.

The reader readback answers eleven concrete questions from the same PDF and
passes. It confirms that a macroeconomics reader can recover the mechanism,
timing discrepancy, fair comparison, result, numerical evidence, helper
limitation, alternative explanation, falsifier, exactness boundary, and local
reproduction entry point without opening governance files.

## Local Checks

- Phase 03 focused tests: 10 passed.
- Phase 04 focused tests: 14 passed.
- Audit-Replicate lane-control tests: 444 passed in the current three-file
  regression group.
- Package verifier: accepted with no errors.
- Audit-Replicate mission-control validator: accepted with no warnings.
- Repository-level mission-control validator: accepted.
- TeX build-log warning scan: no matches.
- `git diff --check`: pass.

All numerical and build actions were local CPU-only. GPU devices were hidden for
scientific-script checks with `CUDA_VISIBLE_DEVICES=-1`. No package install,
external disclosure, paid model call, retrieved-source mutation, publication,
commit/push, destructive action, or cross-lane edit occurred.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| reader-facing report | material mechanism/result/limit explanation in rendered PDF | independent review `AGREE` | no author-runtime readback | preserve reviewed report | publication readiness |
| reproduction package | 31 paths/hashes and nested manifests verify | independent review `AGREE` | repository-local environment transfer | preserve final package | universal portability |
| capital-timing interpretation | preserve reviewed `SAME_OBJECT_SUPPORT` | all inherited numerical vetoes clear | original finite-neighborhood method unrun | state as best reconstruction | exact replication or paper error |
| helper compatibility | precise Dynare 5 version-comparator failure retained | explanatory only | other Dynare version semantics | no new run in this phase | scientific rejection |
| Phase 05 close | reviewed complete with limits | no material review finding remains | second-case generalization untested | close pilot and select a different second case | universal capability |

## Post-Run Red Team

- Strongest alternative explanation: Phase 03 and Phase 04 agree because both
  implement the same modern first-order approximation, not because Hansen's
  original finite-neighborhood algorithm has been recovered.
- What would overturn the current conclusion: a valid source-faithful original
  method or author-runtime path where beginning-of-period capital does not
  improve the fixed paired target-band loss.
- Weakest evidence: the original RNG, seed, initialization, finite-neighborhood
  implementation, and exact technology innovation law remain unavailable.
- Reader-facing failure risk: a polished six-page report could make the result
  feel more exact than it is. The bottom line, interpretation, and final verdict
  therefore repeat the original-method and exact-replication boundaries.
- Package failure risk: local paths may not transfer to a different checkout.
  The verifier deliberately uses repository-relative paths, exact hashes, and
  canonical run manifests, but it does not prove environment portability.

## Review And Handoff

Independent read-only material review of the repaired report, verifier, PDF,
readback, 31-entry manifest, hashes, and strict tolerance contract returned
`AGREE`. No material scientific, report, code-package, or reproducibility
finding remains. The durable review is
`docs/reviews/audit_replicate_hansen_phase05_report_package_review_2026_07_13.md`.

The first review pass found one material package-verification mismatch: both
timing-vector comparisons claimed strict absolute `1e-14` enforcement but
left `math.isclose`'s default relative tolerance active. The verifier now uses
an explicit absolute-only helper for both Phase 03 and Phase 04, records the
tolerance and maximum drift in `package_validation.json`, and fails unless its
focused regression probe accepts an in-tolerance drift and rejects the
out-of-tolerance case that the former default behavior would accept. No source,
model, scientific run, displayed value, classifier, or interpretation changed.
Focused re-review accepted the repair.

The same review also found two reader-report precision gaps. First, the report
said the timing change did not alter filtered capital volatility, although the
two measures retain adjacent 115-point windows of one 116-point path. A focused
recomputation from the manifest-bound Phase 04 `raw_paths.npz` found pooled
paper/code capital standard deviations of `0.35284177/0.35330276` divisible and
`0.46510660/0.46574291` indivisible, with maximum paired row differences
`0.0236/0.0304`; the report now says nearly, not exactly, unchanged. Second,
the report contract required calibration but the first candidate stated only
`h0=0.53`. The source-model section now records `beta=0.99`, `delta=0.025`,
`theta=0.36`, `A=2`, `gamma=0.95`, innovation standard deviation `0.00712`,
and rounded `h0=0.53`, while retaining the positive-level versus centered-log
technology-law boundary. These are explanation and precision repairs over
existing evidence, not a new scientific run or result change.

Phase 05 and the Hansen pilot are therefore closed with limits. The close,
failure-derived backlog, hardening-trigger audit, and second-case handoff are in
`docs/AIpostdoc/results/audit_replicate_hansen_pilot_close_and_failure_backlog_2026_07_13.md`.
