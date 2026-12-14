# BGS D378 Submission-Focused Five-Gap Closure Plan

Date: 2026-07-03 HKT

## Objective

Execute a submission-focused closure run after D377. The endpoint is not
"full BGS solved" by default. The endpoint is either:

```text
D378_RESTRICTED_ACTIVE_LAMBDA_SUBMISSION_PACKAGE_READY
D378_RESOLVED_OR_BLOCKED_SUBMISSION_PACKAGE_WITH_EXACT_GAPS
D378_BLOCKED_PENDING_SENIOR_PI_DECISION
```

D378 targets the five remaining doable committee-submission gaps:

1. Final submission scope/surface decision.
2. Reproducible active-lambda pydsge-Dynare code package.
3. OBC/effect-size blocker certificate or accepted comparator/approximation
   evidence if feasible.
4. Posterior evidence boundary for the selected restricted surface.
5. Synthetic validation certificate or accepted-equivalent/infeasibility
   standard.

The expected submission surface is the restricted active-lambda paper-shadow
reconstruction unless a stronger surface unexpectedly passes all code,
posterior, validation, and regime gates. Full-BGS, same-object Appendix I--L,
and paper-error claims remain forbidden unless their declared gates pass.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the current package support a defensible restricted active-lambda committee submission package, and what exact blockers prevent final full-BGS replication? |
| exact baseline/comparator | Current D176 monograph after D377, D283 active-lambda surface-of-record, D285 multipoint pydsge-Dynare bridge, D289 author-sampler posterior dossier, D290/D294 OBC boundary evidence, D295-D302 active-lambda validation/ridge evidence, and D377 Appendix K source-supported-geometry certificate. |
| primary criterion | Each of the five gaps must be marked `closed`, `restricted_closed`, `certified_blocked`, or `needs_runtime`, with source artifact paths, allowed claims, nonclaims, and next actions. |
| veto diagnostics | Calling restricted active-lambda "final full BGS"; treating D285 bridge parity as posterior convergence; treating D289 author-sampler diagnostics as publication-grade posterior; treating OBC failures as small implementation details; treating D296-D302 ridge evidence as full synthetic recovery; making paper-error claims without fair source reconstruction. |
| explanatory diagnostics | Code-package index, artifact hashes, bridge residuals, sampler diagnostics, ridge classifications, OBC zero-exact or approximation metrics, PDF text checks. |
| not concluded even if D378 passes | No final full-BGS truth claim, no same-object Appendix I--L posterior replication, no publication-grade posterior, no structural QE/CBL effect-size validation beyond the restricted accepted surface, no proof that the published paper is wrong. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d378_submission_five_gap_closure_2026_07_03/` plus this plan and the refreshed monograph/PDF if report integration is reached. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| restricted active-lambda as expected submission surface | D283 and D285 | strongest current pydsge-Dynare matched runnable surface | hides full-BGS blockers if overclaimed | submission-scope row must state full-BGS nonclaim | reviewed baseline |
| D285 bridge as code-package core | D285 phase result and local inputs | multipoint pydsge-Dynare parity exists for restricted surface | bridge could be unreproducible or path-fragile | create D378 code-package index with commands, inputs, and hashes | reviewed default pending index |
| D289 as posterior-boundary source | D289 dossier | best available author-sampler evidence for active-lambda claim class | could be mistaken for convergence proof | posterior row must state diagnostic boundary and publication-grade nonclaim | hypothesis with limits |
| D290/D294 as OBC/effect-size boundary | D290 and D294 | exact replay/comparator evidence remains adverse | could shut down a feasible approximation route too early | check whether a newer accepted comparator exists before final certificate | reviewed baseline |
| D296-D302 as synthetic-validation/ridge boundary | D296-D302 | same-surface synthetic/ridge work directly addresses active-lambda validation | low-amplitude or ridge evidence could be overpromoted | validation row must separate restricted evidence, ridge nonidentification, and full-recovery nonclaim | hypothesis with limits |
| report integration after matrix close | D377 workflow | committee package must be reader-facing, not governance-only | artifact-only progress without monograph delta | compare/verify TeX/PDF text after edits | required check |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D378 starts after D377 and explicitly uses D283/D285/D289/D290/D294/D295-D302/D377, not an obsolete D246-only or full-54 assumption. |
| proxy metrics treated as promotion criteria | PASS: bridge parity, sampler diagnostics, OBC zero-exact counts, ridge profiles, and PDF compilation are evidence by claim class only; none alone certifies final full-BGS replication. |
| missing stop conditions | PASS: stop only if all five rows are closed/restricted-closed/certified-blocked with a report/code package, or if a senior-PI decision boundary is reached. |
| unfair comparison | PASS: restricted active-lambda is compared to its own declared code/data/observable contract; full-BGS claims remain blocked unless full-BGS gates pass. |
| hidden assumptions | PASS: the restricted-surface assumption is recorded as a reviewed baseline, not as a truth claim. |
| stale context | PASS: D377 Appendix K findings are included; the D378 script must inspect artifact existence and hashes before using prior results. |
| irrelevant artifacts | PASS: a D378 gate matrix and code-package index are not enough by themselves; the monograph/PDF must be refreshed if the rows change the committee-facing conclusion. |

Audit verdict:

```text
D378_PLAN_AUDIT_PASS_SUBMISSION_FIVE_GAP_CLOSURE
```

## Work Order

1. Build the D378 submission gate matrix from D283, D285, D289, D290/D294,
   D295-D302, and D377.
2. Build a reproducible code-package index for the restricted active-lambda
   pydsge-Dynare path, including package-local inputs, scripts, commands,
   hashes, and claim boundaries.
3. Decide each of the five gaps as `closed`, `restricted_closed`,
   `certified_blocked`, or `needs_runtime`.
4. If a gap is `needs_runtime`, run only a bounded package-local diagnostic with
   a pre-run contract and record the result.
5. Patch the committee monograph and package audit with the D378 outcome in
   human-readable prose.
6. Compile the PDF, extract text, and verify key phrases and nonclaims.
7. Write the D378 phase result, senior-PI readout, artifact manifest, and any
   node cards.

## Required Artifacts

- `run/d378_submission_gate_matrix.tsv`
- `run/d378_code_package_index.tsv`
- `run/d378_claim_verdict_table.tsv`
- `run/d378_artifact_manifest.tsv`
- `d378_phase_result.md`
- `senior_pi_readout_d378.md`
- refreshed committee report TeX/PDF/text if report integration is reached

## Allowed

- Package-local scripts, manifests, copies, and bounded diagnostics.
- Bounded pydsge/Dynare checks only after a gap is classified as needing
  runtime.
- Source/code inspection and hash capture.
- Claude read-only review if a material interpretation blocker remains and the
  review can be run under approved cross-agent policy.
- TeX/report edits and PDF build checks.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion or destructive repository operations.
- Unbounded posterior, MCMC, optimizer, or broad sampler runs.
- Paper-error claims.
- Final full-BGS truth claims.
- Treating D378 restricted closure as overall BGS project completion.
- Artifact-count or governance-only progress claims.

## Closure Rule

At close, D378 must state one of:

```text
D378_RESTRICTED_ACTIVE_LAMBDA_SUBMISSION_PACKAGE_READY
D378_RESOLVED_OR_BLOCKED_SUBMISSION_PACKAGE_WITH_EXACT_GAPS
D378_BLOCKED_PENDING_SENIOR_PI_DECISION
```

If the result is only restricted readiness, the report must say so plainly and
list final full-BGS nonclaims. If any gap remains unresolved, the phase result
must name the exact remaining blocker and the next source-backed node.
