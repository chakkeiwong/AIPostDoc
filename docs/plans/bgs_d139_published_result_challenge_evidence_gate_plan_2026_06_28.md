# BGS D139B Published-Result Challenge Evidence Gate Plan

Date: 2026-06-28

## Objective

D139B decides whether the current BGS evidence can support any claim stronger
than:

```text
published_claim_unverified_under_current_reconstruction
```

In particular, D139B prevents the project from sliding from "we have a restricted
candidate and unresolved blockers" into "the published BGS result is wrong."
Accusing a published result of being wrong requires a source-faithful
contradiction package, not merely local non-replication.

This plan is Goal 2 in a two-goal sequence. Goal 1 is the Dynare-pydsge
same-surface replication bridge. Goal 2 may not be used to compensate for a
missing or ambiguous Goal 1 result.

As of 2026-06-28, the D139A prerequisite is
satisfied for the B16 raw/mode surface:

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
```

D139A does not by itself challenge any published BGS result. It only removes
one local implementation-consistency objection before this higher-bar
published-result challenge gate.

If a candidate challenged published claim requires a surface not certified by
D139A, such as active `lamb_cbl`, full-54/full Section 5 truth,
shock/counterfactual machinery, posterior economic moments, or the B16 HDF
backend-best transformed point, D139B must not promote the claim. The correct
next action is to open a new same-surface replication bridge for that stronger
surface.

## Current Baseline

The current accepted endpoint is D138:

```text
D138_FINAL_CODE_DOC_GATE_PASS_FOR_STRONG_TAU_WITH_LIMITS_ENDPOINT
```

D138 certifies only the B16 strong-tau-with-limits endpoint. It does not certify
active `lamb_cbl` repair, full Section 5/full-54 truth, posterior moments,
shock extraction, counterfactual readiness, QE/CBL headline replication, exact
final pydsge-Dynare identity, or unique BGS truth.

D139A was completed first:

```text
D139A_PYDSGE_DYNARE_SAME_SURFACE_REPLICATION_GATE_PASS_FOR_B16_RAW_MODE_SURFACE
```

Key D139A evidence:

| component | value |
| --- | ---: |
| pydsge raw `lprob` | -992.0206707582074 |
| Dynare objective | -993.8438 |
| likelihood residual | 0.05348621221992289 |
| prior-normalization residual | 1.7696430295727268 |

Remaining D139A limit: the B16 HDF backend-best transformed point was not
Dynare-replayed successfully and remains a stronger-surface gap, not a paper
challenge.

## Evidence Contract

| field | contract |
| --- | --- |
| question | After Goal 1/D139A, do same-surface pydsge/Dynare consistency evidence and the D138 B16 endpoint justify challenging any specific published BGS result as wrong? |
| baseline/comparator | D139A same-surface pydsge/Dynare package or blocker; D138 strong-tau-with-limits B16 endpoint; D127 restricted fallback; D74/D76 pydsge-Dynare restricted bridge; published BGS paper and author/source code witnesses. |
| primary criterion | A challenged published claim is named exactly and a source-faithful contradiction package rules out local implementation, data, prior, sampler, normalization, measurement, and environment explanations. |
| promotion/pass | Promote only if the dossier contains a minimal contradiction under the paper's own stated or author-code assumptions, plus independent implementation/code-path support where feasible. |
| veto diagnostics | Goal 1 missing or certified only for a weaker surface than the challenged claim requires; active CBL/full-54 still absent for a headline CBL claim; no shock/counterfactual reproduction for a figure/counterfactual claim; no final B16 pydsge-Dynare match for an implementation-equivalence claim; data/observable/prior/sampler mismatch unresolved; source ambiguity not isolated to a minimal contradiction. |
| explanatory diagnostics | restricted bridge objective residuals; posterior-diagnostic status; active `lamb_cbl` blocker history; source/code ambiguity table; missing target-claim mapping. |
| not concluded | No accusation that the published BGS result is wrong; no author-error claim; no published-headline replication or refutation; no unique BGS truth. |
| artifact | D139 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139_published_result_challenge_evidence_gate_2026_06_28/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: the baseline is D138's limited endpoint, not a full BGS replication. |
| collapsed goals | PASS: D139B is explicitly second-order; D139A/Goal 1 must be cited as implementation-consistency evidence and cannot be replaced by D139B rhetoric. |
| proxy metric drift | PASS: tau diagnostics and bridge residuals are support evidence only; they cannot become a published-error claim. |
| missing stop condition | PASS: if no exact challenged claim plus contradiction package exists, D139 must close as `published_claim_unverified_under_current_reconstruction`. |
| unfair comparison | PASS: a restricted/fixed-`lamb_cbl` candidate cannot be compared to a full active-CBL headline as if it were the same model. |
| hidden assumption | PASS: all data, observable, prior, sampler, transform, and measurement assumptions must be listed before any challenge claim. |
| stale context | PASS: D139B must cite live D139A/D74/D76/D127/D138 artifacts and the published/source-code witnesses. |
| artifact irrelevance | PASS: file existence and report polish do not count; only source-faithful contradiction evidence matters. |

Audit verdict:

```text
D139B_PLAN_AUDIT_PASS_HIGH_BAR_AFTER_D139A_CONSISTENCY_GATE
```

## Work Order

1. Cite the completed Goal 1/D139A raw/mode same-surface consistency package and keep
   its limits separate from any published-claim target.
2. Create the D139B package directory.
3. Build a claim-target table: exact published BGS claims, required evidence to
   replicate or challenge each claim, current evidence, and current status.
4. Build an alternative-explanation audit table covering local bugs,
   data-window mismatch, prior/transform mismatch, sampler mismatch,
   measurement mismatch, normalization mismatch, pydsge-Dynare mismatch,
   active-CBL/full-54 absence, shock/counterfactual absence, and source
   ambiguity.
5. Decide the current claim class:
   - `paper_result_replicated`;
   - `local_reconstruction_blocked`;
   - `published_claim_unverified`;
   - `published_claim_likely_wrong_with_evidence`;
   - `published_claim_wrong_high_confidence`.
6. If and only if a minimal contradiction exists, write the contradiction
   packet and route it to review.
7. Otherwise write the D139B challenge-boundary report with exact next evidence
   needed before any accusation.
8. Patch the master program row for the D139B result.

## Forbidden

- Claiming the published BGS result is wrong from non-replication alone.
- Treating D138 as full BGS truth.
- Treating restricted/fixed-`lamb_cbl` evidence as active-CBL evidence.
- Treating posterior diagnostics as posterior economic interpretation.
- Shock extraction, counterfactual runtime, unbounded MCMC, or source
  YAML/data/model edits without a separate plan and authorization.

## Close Conditions

```text
D139_PUBLISHED_CLAIM_CHALLENGE_DOSSIER_READY_FOR_REVIEW
D139_PUBLISHED_CLAIM_UNVERIFIED_CURRENT_EVIDENCE_INSUFFICIENT_FOR_ACCUSATION
D139_LOCAL_RECONSTRUCTION_BLOCKED_BEFORE_PUBLISHED_CLAIM_TEST
```
