# BGS D143 Committee-Submission Empirical Gate Plan

Date: 2026-06-29

## Objective

Advance the BGS committee-submission version toward publication-grade readiness
without overclaiming. The endpoint is either:

1. a committee-ready empirical/code evidence package, if all final gates pass; or
2. a precise blocked gap report that says exactly which empirical/code gaps still
   prevent submission.

D143 is not a prose-polish run. It is an evidence-gate run for the code,
posterior, pydsge-Dynare matching, active-liquidity, synthetic-correctness, and
counterfactual claims that a committee report would need.

## Starting Evidence

- D142 monograph PDF exists and is reader-facing, but it is explicitly not
  committee-ready because publication-grade results are missing.
- D139A passes a B16 pydsge-Dynare same-surface likelihood bridge at the
  raw/mode point, with likelihood residual about `0.0535` and a known
  prior-normalization/accounting residual about `1.77`.
- D136 passes a strong-tau diagnostic for B16 with limits on two append-only
  chains, but explicitly does not claim publication-grade posterior
  convergence, posterior moments, shock extraction, counterfactual readiness, or
  active `lamb_cbl` repair.
- D140 reproduces the public author-output headline counterfactual path from
  stored public outputs, but it is not an independent posterior/counterfactual
  generation from our reconstructed model.
- D120 says the active `lamb_cbl` interior-estimation node is source-blocked;
  only boundary-aware or revised observation/state-contract nodes remain
  plausible, and those require source/code delta evidence before runtime.

## Evidence Contract

Question: Can the current BGS reconstruction support a committee-submission
claim, or can D143 reduce the remaining blockers to an exact, evidence-backed
gap table?

Baseline/comparator:

- current best restricted/B16 package-local pydsge surface from D136/D138;
- D139A package-local Dynare same-surface replay;
- D140 public author-output counterfactual path;
- D120 active-CBL source/model node table.

Primary pass/fail criteria for committee readiness:

- runnable package-local pydsge and/or Dynare code with documented parameter,
  observable, data, and transformation mapping;
- pydsge-Dynare agreement on the selected surface beyond a single accidental
  point, or a defensible reason why a single-point bridge is the correct final
  evidence class;
- posterior diagnostics that support reported posterior moments/economic
  interpretation, including multiple chains or a documented alternative
  convergence contract;
- known-truth or synthetic-data correctness evidence for the selected candidate,
  or a precise explanation why such a test is impossible and what replaces it;
- independent or source-faithful counterfactual generation sufficient for the
  claim being made;
- explicit decision on active `lamb_cbl`: restored, excluded as a documented
  restricted target, or blocked with source/math evidence.

Veto diagnostics:

- nonfinite likelihoods, non-positive definite covariance where the planned
  gate requires PD, dimension mismatch, observable/data mismatch, or source/code
  mapping mismatch;
- posterior chains that are finite but fail the predeclared convergence or
  mixing criterion for any posterior moment claim;
- counterfactual outputs that only replay public stored outputs while the claim
  requires independent model-generated results;
- active-liquidity runtime branches created without a source/code repair
  rationale.

Explanatory diagnostics only:

- artifact counts, page counts, run-label counts, and governance checklists;
- short smoke tests that only prove scripts import or start;
- same-surface likelihood checks away from the final posterior region when they
  are not tied to a claim.

Nonclaims even if D143 finds useful evidence:

- no claim that the published BGS paper is wrong unless all paper-challenge
  alternatives have been ruled out;
- no unique BGS truth claim;
- no active `lamb_cbl` repair unless its own source/model/runtime gates pass;
- no publication-grade posterior claim from two chains alone unless the
  convergence contract and moment reporting gates are explicitly met;
- no source YAML/data/model edits.

Artifact preserving result:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d143_committee_submission_empirical_gate_2026_06_29/
```

## Skeptical Plan Audit

Wrong-baseline risk: Treating the D138 strong-tau endpoint as a committee-ready
endpoint would be wrong. D138 is accepted only for a limited restricted
candidate and preserves stronger-claim blockers. D143 therefore starts from
D138 as evidence, not as a final answer.

Proxy-metric risk: Tau, acceptance, same-surface residuals, and author-output
replay are useful diagnostics but are not, by themselves, committee-readiness
criteria. D143 must map each diagnostic to a specific claim.

Missing-stop-condition risk: The run is bounded by the active Codex goal budget.
Stop early only if every plausible safe diagnostic is exhausted or a genuine
senior-PI decision boundary is reached. Otherwise continue through the blocker
list.

Unfair-comparison risk: pydsge-Dynare checks must compare the same data window,
observables, parameter vector, transformations, and prior accounting. D139A
already reports a transformed/backend-best point that did not produce usable
Dynare objective; D143 must not hide that stronger-surface gap.

Hidden-assumption risk: Fixed-low `lamb_cbl` is a restricted sensitivity, not a
restored active-liquidity model. Any final report must keep that boundary.

Stale-context risk: This plan uses D119, D120, D126, D136, D138, D139A, D140,
D141, and D142 as current starting evidence. If a later artifact contradicts
them, D143 must update the ledger rather than merge conflicting claims.

Environment risk: `jq` is unavailable in the current shell; JSON inspection will
use `python3 -m json.tool` or small package-local scripts. Long pydsge runtime
requires the `bgs-pydsge-py38` environment.

Audit verdict:

```text
D143_PLAN_AUDIT_PASS_FOR_BOUNDED_EMPIRICAL_GATE_RUN
```

The plan may proceed because it is explicitly final-gate driven, preserves
nonclaims, forbids blind branch creation, and produces a blocked gap report if
publication-grade gates do not pass.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| B16 restricted surface as current best | D136/D138 | strongest posterior-diagnostic endpoint currently accepted | may be only a restricted sensitivity, not BGS truth | inventory D138 blockers and D139A mapping | baseline |
| fixed-low `lamb_cbl` | BGS reported low value and D120-H3 | coherent restricted lane | could conceal active-liquidity model failure | preserve active-CBL blocker table | restricted hypothesis |
| D139A same-surface Dynare bridge | D139A | best existing pydsge-Dynare agreement evidence | only one raw/mode point; backend-best blocked | inspect D139A objective rows | baseline evidence |
| D140 author-output replay | D140 | source-faithful public headline target | not independent model generation | separate replay claim from independent counterfactual claim | baseline evidence |
| bounded diagnostics before long MCMC | project policy | avoids burning budget on unjustified runs | may under-explore posterior if only smoke tests run | choose diagnostics that target final gates | reviewed default |

## Work Order

1. Inventory current best code, posterior, same-surface, active-CBL, and
   counterfactual artifacts.
2. Produce a D143 machine-readable gate matrix listing each committee gate,
   current evidence, pass/block status, and next legitimate diagnostic.
3. If a low-cost diagnostic can materially move a gate, run it under bounded
   command limits and record a manifest.
4. If no low-cost diagnostic can move a gate without a new scientific decision,
   write the exact blocker and next source-backed node instead of running blind.
5. Write D143 phase result and senior-PI readout.

## Allowed

- package-local scripts, copies, summaries, and diagnostics;
- bounded pydsge/Dynare diagnostics under the evidence contract;
- source/code inspection;
- source-backed hypothesis node cards;
- Claude read-only review if needed and available under approved policy.

## Forbidden

- edits to original/source YAML, data, or model files;
- branch deletion or destructive cleanup;
- unbounded posterior/MCMC;
- final BGS truth claims unless final gates pass;
- publication-grade posterior, counterfactual, or paper-error claims from proxy
  diagnostics;
- governance-only progress claims.

## Run Manifest Template

| field | value |
| --- | --- |
| git commit | fill at result time |
| command | fill per diagnostic |
| environment | fill per diagnostic |
| CPU/GPU | CPU unless diagnostic says otherwise |
| data version | BGS package-local data path and hash/status |
| seeds | fill or N/A |
| wall time | fill |
| output artifacts | fill |
| plan file | `docs/plans/bgs_d143_committee_submission_empirical_gate_plan_2026_06_29.md` |
| result file | D143 phase result |

## Close Criteria

Close as committee-ready only if all final-code and final-doc empirical gates
pass and the human report can state the claim without nonclaim contradictions.

Otherwise close as:

```text
D143_COMMITTEE_SUBMISSION_BLOCKED_WITH_EXACT_EMPIRICAL_GAP_LEDGER
```

and list the exact remaining blockers, the evidence behind each blocker, and
the next source-backed diagnostic for each one.
