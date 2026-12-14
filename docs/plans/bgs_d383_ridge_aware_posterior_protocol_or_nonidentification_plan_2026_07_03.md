# BGS D383 Ridge-Aware Posterior Protocol Or Nonidentification Plan

Date: 2026-07-03 HKT

## Objective

Continue from D382 by deciding whether the restricted active-lambda surface can
support a meaningful bounded posterior-validation protocol despite the
theta/sig_i/sig_r ridge, or whether the correct committee-facing product is a
nonidentification certificate before any further posterior runtime.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the theta/sig_i/sig_r ridge compatible with a bounded posterior protocol, or does it block posterior-validation claims until the model/surface is changed or a nonidentification certificate is accepted? |
| baseline | D296 same-surface pydsge-Dynare synthetic parity; D298 8/8 material profile winners; D299 7/8 combined theta/sigma ridge; D301 3/4 holdout transfer; D302 2/4 actual-data alignment; D382 source-prior classification. |
| primary criterion | D383 must produce either a ridge-aware bounded posterior protocol with exact pass/fail gates, or a nonidentification certificate explaining why posterior validation cannot be upgraded from current evidence. |
| veto diagnostics | Any proposal to run unbounded MCMC; treating D296 parity as recovery; treating D289 diagnostics as publication-grade posterior convergence; ignoring the source role of theta in banker continuation/amplification. |
| explanatory diagnostics | Source mechanism note, profile-curvature/edge classifier, prior-vs-likelihood decomposition, synthetic-vs-actual alignment comparison, exact next-runtime gate if any. |
| not concluded | No publication-grade posterior convergence, no final surface authority, no full-BGS completion, no OBC/effect-size validation. |
| artifacts | D383 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d383_ridge_aware_posterior_protocol_or_nonidentification_2026_07_03/`. |

## Skeptical Plan Audit

| risk | response |
| --- | --- |
| wrong baseline | PASS: starts from D296-D302 and D382, not from older limited-B16 posterior evidence. |
| proxy promotion | PASS: synthetic parity and profile wins cannot certify posterior validity. |
| blind runtime | PASS: no MCMC or optimizer in D383; runtime gate can only be proposed after the mechanism/protocol decision. |
| stale artifact close | PASS: closure requires a protocol/certificate, not just a new ledger. |
| hidden assumption | PASS: theta is treated as banker-continuation/amplification parameter; shock scales are treated as scale parameters. |

Verdict:

```text
D383_PLAN_AUDIT_PASS_RIDGE_PROTOCOL_DECISION
```

## Work Order

1. Create D383 package directory.
2. Build a source mechanism note for theta, sig_i, and sig_r.
3. Aggregate D298-D302 profile evidence into a curvature/edge classification.
4. Separate prior-driven gains from likelihood-driven gains where tables allow.
5. Decide between:
   - ridge-aware bounded posterior protocol, with exact pass/fail gates; or
   - nonidentification certificate blocking posterior-validation upgrade.
6. Write phase result, next-node decision, and senior-PI readout.

## Allowed

- Existing evidence aggregation.
- Bounded local table/profile diagnostics.
- Source-code and source-equation inspection.
- No new MCMC, optimizer, counterfactual, or model/source edit.

## Closure

Allowed closures:

```text
D383_RIDGE_AWARE_POSTERIOR_PROTOCOL_READY
D383_NONIDENTIFICATION_CERTIFICATE_REQUIRED_BEFORE_POSTERIOR_RUNTIME
D383_TRUE_PI_BOUNDARY
```
