# BGS D379--D381 Integrated Proper-Submission Plan

Date: 2026-07-03 HKT

## Objective

Pursue D379, D380, and D381 as one integrated proper-submission goal after
D378. The purpose is not to relabel restricted evidence as full BGS
replication. The purpose is to push the remaining submission blockers as far
as the current public/package-local evidence allows, then produce either:

```text
D379_D381_PROPER_RESTRICTED_SUBMISSION_PACKAGE_READY
D379_D381_SUBMISSION_BLOCKED_WITH_EXACT_REMAINING_GAPS
D379_D381_BLOCKED_PENDING_SENIOR_PI_DECISION
```

The three lanes are:

1. **D379 OBC/effect-size decisive gate.** Decide whether there is any
   source-backed exact-OBC, timing-aware comparator, or accepted approximation
   route left for the selected restricted active-lambda surface. If not, write
   a final no-go certificate fit for committee submission.
2. **D380 posterior/synthetic validation hardening.** Harden the posterior and
   synthetic-validation boundary for the restricted active-lambda surface
   without running unbounded MCMC or overpromoting ridge diagnostics.
3. **D381 restricted-submission package hardening.** Make the report/code
   package submit-ready in the restricted sense: manifest, git-tracking review,
   reading guide, final no-overclaim audit, PDF/text verification, and exact
   nonclaim table.

## Proper-Submission Gate

For this run, "proper submission" means a committee-facing restricted
active-lambda forensic reconstruction package that is internally consistent,
reproducible on declared objects, readable, and explicit about unsupported full
BGS claims. It does not mean publication-grade final full-BGS replication.

The package may pass as a proper restricted submission only if:

1. The report states the selected restricted surface and the full-BGS nonclaim.
2. The code package has paths, hashes, rerun commands, and claim boundaries.
3. OBC/effect-size evidence is either accepted under a declared gate or
   certified blocked with exact reopening conditions.
4. Posterior and synthetic evidence are classified by claim class, with no
   hidden promotion of diagnostic metrics.
5. The report PDF compiles, extracted text verifies key claims/nonclaims, and a
   final no-overclaim audit passes.
6. The package has a reader-facing submission guide and artifact manifest.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can D378's restricted active-lambda package be hardened into a proper committee submission, and can any remaining OBC/effect-size, posterior, or synthetic blockers be closed or certified exactly? |
| baseline/comparator | D378 gate matrix and code package index; D283/D285 active-lambda surface and bridge; D289 posterior dossier; D290/D294 OBC no-go evidence; D296-D302 synthetic/ridge evidence; D377 Appendix K certificate; current D176 monograph/PDF after D378. |
| primary criterion | Proper restricted submission passes only if every lane has a `pass`, `restricted_pass`, or `certified_blocked_with_nonclaim` row and the final report/code package contains the corresponding reader-facing evidence. |
| veto diagnostics | Any final full-BGS truth claim; paper-error claim; exact OBC/effect-size validation without accepted comparator/bound; posterior convergence claim from D289 alone; clean known-truth recovery claim despite D297-D302 ridge evidence; missing hashes/rerun commands for code artifacts; PDF text missing final nonclaims. |
| explanatory diagnostics | OBC route matrix, approximation-bound availability, sampler-structure diagnostics, synthetic/ridge classifiers, git-tracking review, artifact hashes, PDF/text checks. |
| not concluded even if restricted submission passes | No final full-BGS model recovery, no paper-error proof, no publication-grade posterior convergence, no exact structural OBC validation unless D379 unexpectedly passes, no structural QE/CBL headline effect-size validation unless the OBC/effect gate passes, no Appendix I--L same-object replication. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d379_d381_proper_submission_2026_07_03/` plus refreshed report/PDF/text if integration is reached. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| restricted active-lambda remains selected submission surface | D378 | strongest current reproducible pydsge-Dynare surface | hides full-BGS blockers | D381 no-overclaim audit must search final PDF for full-BGS completion language | reviewed baseline |
| OBC/effect-size lane starts from no-go certificate | D290/D294/D378 | exact replay and accepted approximation remain blocked | stale no-go if newer artifacts exist | D379 first scans post-D294/D378 artifacts for newer exact/comparator evidence | reviewed baseline |
| posterior hardening uses bounded diagnostics, not new long MCMC | D289/D378 and user forbids unbounded posterior | avoids token/runtime burn and overclaim | cannot upgrade to publication-grade convergence | D380 claim table must preserve publication-grade blocker | reviewed default |
| synthetic hardening uses D296-D302 ridge evidence | D296-D302/D378 | directly targets selected surface | overpromotes parity as recovery | D380 requires separate parity, ridge, recovery, and actual-data alignment rows | reviewed default |
| package hardening includes git-tracking review | user explicitly wants retained evidence | prevents untracked evidence loss | could accidentally stage unrelated dirty files | D381 review is index-only/recommendation unless explicit commit requested | reviewed default |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D378, not from earlier D246/limited-B16 surfaces. |
| proxy promotion | PASS: D285 bridge, D289 sampler diagnostics, D296 parity, and D301 holdout evidence are claim-class evidence only. |
| missing stop condition | PASS: stop only after final restricted-submission gates pass or every lane has exact remaining blockers and next source-backed actions. |
| unfair comparison | PASS: active-lambda restricted claims are judged against active-lambda code/data/observable contracts; full-BGS claims require separate full-BGS gates. |
| hidden assumption | PASS: "proper submission" is explicitly restricted unless stronger gates pass. |
| stale context | PASS: D379 begins with a freshness scan for post-D294/D378 OBC/effect-size artifacts. |
| artifact irrelevance | PASS: generated matrices are insufficient without report integration, PDF build, extracted-text verification, and no-overclaim audit. |

Audit verdict:

```text
D379_D381_PLAN_AUDIT_PASS_PROPER_RESTRICTED_SUBMISSION
```

## Work Order

1. Create a D379-D381 integrated package and lane matrix.
2. D379: scan current evidence for any post-D294 exact-OBC, timing-aware
   comparator, or accepted approximation-bound route; if none exists, write a
   decisive OBC/effect-size no-go certificate with reopening conditions.
3. D380: build posterior/synthetic hardening tables that separate diagnostic
   posterior evidence, publication-grade blockers, synthetic parity, ridge
   behavior, and known-truth recovery nonclaims.
4. D381: build package hardening artifacts: submission guide, artifact
   manifest, git-tracking review, final no-overclaim audit, and exact nonclaim
   table.
5. Patch the monograph and package audit only after lane evidence exists.
6. Compile PDF, refresh text extract, verify required phrases and nonclaims.
7. Write phase result, senior-PI readout, and next-action ledger.

## Required Artifacts

- `run/d379_d381_lane_matrix.tsv`
- `run/d379_obc_effect_size_decisive_gate.tsv`
- `d379_obc_effect_size_no_go_or_pass_certificate.md`
- `run/d380_posterior_synthetic_hardening.tsv`
- `run/d381_submission_artifact_manifest.tsv`
- `run/d381_git_tracking_review.tsv`
- `d381_committee_submission_reading_guide.md`
- `d381_final_no_overclaim_audit.md`
- `d379_d381_phase_result.md`
- `senior_pi_readout_d379_d381.md`
- refreshed committee report PDF/text if report integration is reached

## Allowed

- Package-local evidence aggregation scripts and manifests.
- Bounded source/code inspection.
- Bounded pydsge/Dynare diagnostics only if a lane matrix row is
  `needs_runtime` and the command has a local pre-run evidence contract.
- Git status/diff/listing review. Do not commit unless the user explicitly
  asks.
- Claude read-only review if a material interpretation blocker remains and the
  command can be run under approved cross-agent policy.
- TeX/report edits and PDF build checks.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion, destructive git operations, or broad cleanup.
- Unbounded MCMC, posterior, optimizer, or counterfactual runs.
- Paper-error claims.
- Final full-BGS truth claims.
- Treating restricted submission readiness as final publication-grade
  replication.

## Closure Rule

At close, state one of:

```text
D379_D381_PROPER_RESTRICTED_SUBMISSION_PACKAGE_READY
D379_D381_SUBMISSION_BLOCKED_WITH_EXACT_REMAINING_GAPS
D379_D381_BLOCKED_PENDING_SENIOR_PI_DECISION
```

If the package is proper only in the restricted sense, the final report and
senior-PI readout must say so plainly.
