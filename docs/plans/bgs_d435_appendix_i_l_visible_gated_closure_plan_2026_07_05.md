# D435 Appendix I-L Visible Gated Closure Plan

Date: 2026-07-05 HKT

Status: `ACTIVE_VISIBLE_GATED_APPENDIX_I_L_CLOSURE`

## Goal

Produce a final committee-submission report upgrade for Appendix I, J, K, and
L by pursuing same-object replication where public/package-local evidence can
justify it, or by writing rigorous true-blocker certificates where same-object
replication cannot be defended.

This is an Appendix I-L lane only. It does not certify the overall BGS project
or the whole committee submission unless the whole-report gates are separately
checked.

## Time And Stop Frontier

The user authorized a long supervised run and also specified an 8-hour budget
frontier in the stop rule. D435 uses the stricter operational frontier:
continue Appendix I-L work until all four lanes are closed or true-blocked, a
senior-PI decision is genuinely required, or the current 8-hour execution
frontier is reached. Do not stop after one local success, one failed
diagnostic, one report patch, or one lane close.

## Entry Conditions

- D430 establishes that public same-object Appendix I-L artifacts are absent:
  local diagnostics are useful but are not the same as published appendix
  posterior/output objects.
- D431 establishes Appendix J finite endpoint candidates with `45/45` finite
  diagonal curvature directions, but one positive `rho_g` curvature direction
  at each endpoint.
- D432 establishes that official Appendix I shock-scale anchors improve the
  local Appendix I objective by about 450 log units, but do not produce a
  covariance-ready mode.
- D433 establishes a near-frontier Appendix I package-local candidate with
  `lprob=-634.7046758707371` and fully finite final cloud, but remaining
  `sig_qe_k` pressure.
- D434 establishes that the Appendix I `sig_qe_k` profile keeps improving
  beyond the official Table I.3 95 percent endpoint: best inside value
  `0.162` has `lprob=-633.3647524939273`, while outside probe `0.190` has
  `lprob=-623.4901384923756`.
- D377 remains the live Appendix K geometry/nonidentification certificate
  unless new source/code evidence changes it.
- D419 remains the live Appendix L public-source contract-omissions
  certificate unless new source/code evidence changes it.

## Required Artifacts

- This D435 plan with skeptical audit and evidence contract.
- D435 progress ledger or senior-PI readout under the active foundation corpus.
- Committee report patch integrating D434 and any subsequent D435 lane results.
- Rebuilt committee PDF and refreshed text extract.
- For any new runtime subnode: package-local script, manifest, route matrix,
  node card, and phase result.
- For any closed/blocked lane: committee-readable certificate that restates the
  published appendix claim, identifies the same-object target, states the
  inspected evidence, and explains the verdict in prose.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Can Appendix I, J, K, and L be same-object replicated from public/package-local evidence, or must each lane be reported as a precise replication-route blocker? |
| Baseline/comparator | Published BGS Appendix I-L claims and tables/figures; D430 route audit; D431 Appendix J endpoint candidates; D432-D434 Appendix I route evidence; D377 Appendix K certificate; D419 Appendix L certificate. |
| Primary criterion | A lane is closed only if it has a same-object output route or a true-blocker certificate with source/code/data/sampler evidence sufficient for a committee reader. |
| Veto diagnostics | Missing same-object target definition; stale manifest; runtime result not tied to source/code rationale; unbounded posterior/MCMC; treating local finite candidates as published appendix replication; paper-error accusation without source/derivation evidence; report patch that uses artifact IDs without reader-facing explanation. |
| Explanatory diagnostics | Local likelihood/prior/posterior kernels, curvature signs, local clouds, source-profile tables, endpoint comparisons, public-source search/access rows, code/YAML/data alignment records. |
| Not concluded | No overall BGS project completion, no same-object Appendix I-L replication unless gates pass, no paper-error accusation, no posterior convergence claim from bounded diagnostics alone, no final committee submission unless whole-report gates pass. |
| Preserving artifact | D435 plan, D435 readout/ledger, lane certificates, patched TeX, rebuilt PDF, refreshed PDF text. |

## Skeptical Plan Audit

Wrong-baseline risk: the main danger is treating package-local diagnostic
vectors as the published appendix posterior/output objects. D435 avoids this
by requiring a same-object target for each lane before any replication claim.

Proxy-metric risk: lprob improvements, finite clouds, or diagonal curvature
screens can nominate a route, but cannot prove same-object replication or
posterior convergence. The plan records them as explanatory unless a table,
figure, posterior, or certified blocker route exists.

Hidden-assumption risk: Appendix I-L variants may differ by sample, estimated
parameters, observables, or missing output scripts. Each lane must state the
variant contract in human terms before diagnosis.

Environment risk: pydsge diagnostics must use the known BGS environment
`/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python`; Dynare commands
must remain bounded. No source YAML/data/model edits are allowed.

Artifact-answer risk: a PDF build alone would not answer the scientific
question. The report patch must contain reader-facing scientific conclusions
for Appendix I-L, not only artifact names or governance text.

Audit verdict:

```text
D435_PLAN_AUDIT_PASS_VISIBLE_GATED_APPENDIX_I_L_CLOSURE
```

## Work Order

1. Integrate D434 into the committee report and rebuild the PDF/text extract.
2. Refresh the Appendix I-L route matrix after D434.
3. Reassess Appendix J from the source/code side: decide whether `rho_g`
   positive curvature is endpoint/sample ambiguity, prior-boundary geometry,
   or a true covariance no-go for the public route.
4. Reassess Appendix K only if there is source/code evidence that can change
   the D377 geometry certificate; otherwise write the blocker as a true
   nonidentification certificate rather than endlessly rerunning.
5. Reassess Appendix L from the recovered pydsge/public-source contract: if no
   same-object route exists, write the source-contract omission certificate in
   committee prose; if a legitimate approximation subnode exists, pursue it
   boundedly.
6. After all four lane statuses are updated, patch the final report section,
   rebuild PDF/text, write a D435 senior-PI readout, and list only exact
   remaining blockers.

## Allowed

- Package-local copies, variants, scripts, manifests, route matrices, and node
  cards.
- Bounded pydsge, Dynare, sampler-smoke, mode, likelihood, curvature, and
  figure/table diagnostics.
- Source/code/YAML/data/sampler/output inspection.
- Bounded public-source lookup if material.
- Claude read-only review if available, with Codex fallback if Claude fails.

## Forbidden

- Source YAML/data/model edits.
- Destructive git operations.
- Broad unbounded posterior or MCMC.
- Paper-error accusations without source/derivation evidence.
- Appendix I-L same-object replication claims unless same-object gates pass.
- Treating a report patch, PDF build, or one lane result as overall goal
  completion.

## Lane Closure Conditions

- `replicated`: same-object model, sample, posterior/output object, extraction
  route, and table/figure route are all present and checked.
- `partial`: source/code-backed finite candidate exists, but one or more
  same-object objects are missing or uncertified.
- `true_blocked`: the missing object, source ambiguity, geometry failure, or
  public-route omission has been inspected and documented in committee prose.
- `senior_pi_decision_required`: the next valid move would require source-file
  edits, unbounded posterior/MCMC, private/paywalled access, author contact,
  publication-level accusation, or a scientific judgment boundary not encoded
  in the plan.

## Stop Conditions

Stop only if:

- all four Appendix I-L lanes are replicated or true-blocked with
  committee-readable certificates;
- a senior-PI decision is genuinely required;
- the current 8-hour execution frontier is reached, in which case write the
  report patch, exact remaining blockers, and next justified nodes.

Do not stop because one local diagnostic succeeds, one lane blocks, the PDF
build succeeds, or a phase report exists.
