# BGS D293 15-Hour Final Committee Closure Run Plan

Date: 2026-07-02

## Objective

Produce a committee-submission BGS scientific report and code package if all
final gates pass, or a resolved-or-blocked final committee report if any final
gate remains blocked. D293 must not mark the overall BGS replication complete
unless the final report and code gates pass.

Endpoint:

```text
D293_FINAL_COMMITTEE_SUBMISSION_GATE_PASS
D293_RESOLVED_OR_BLOCKED_FINAL_COMMITTEE_REPORT
D293_BLOCKED_PENDING_SENIOR_PI_DECISION
```

## Final Gates

| gate | pass condition | allowed blocked closure |
| --- | --- | --- |
| final surface authority | one selected surface has source-backed model semantics, parameter/observable/data contract, and matched runnable code | state active-lambda paper-shadow is restricted only; final full-BGS remains blocked |
| pydsge/Dynare code package | package-local code paths, model/data paths, bridge evidence, and reproducible commands are documented | state exact missing command/artifact and next build step |
| exact OBC or accepted approximation | official masks pass exact replay/comparator or accepted quantitative approximation-error bound | preserve OBC nonacceptance boundary with reopening conditions |
| structural QE/CBL effect sizes | headline effects regenerated on accepted regime/approximation and mapped to economic interpretation | separate stored-output/runtime replay from structural effect-size validation |
| posterior/convergence | selected surface has accepted posterior/convergence evidence for claim class | certify only diagnostic/sampler-backed evidence; block publication-grade posterior |
| validation on selected surface | synthetic/known-truth or equivalent validation appropriate to final claim | accept only scoped restricted validation; block full final-BGS validation |
| Appendix I--L same-object route | same-object model/sample/posterior/output artifacts exist or variants are built and checked | classify as current public-route blocker with no paper-error claim |
| report readability | final verdict chapter is human-readable, claim-bounded, and not artifact/governance prose | rewrite before PDF close |
| PDF artifact | report compiles; extracted text verifies key claims/nonclaims | stop and repair TeX/build |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current evidence support a final committee-submission BGS replication report, or only a resolved-or-blocked committee report? |
| baseline/comparator | D270-D308 evidence, current monograph, active-lambda surface-of-record, D285 bridge, D289 posterior/convergence dossier, D290 OBC boundary certificate, D292 Appendix I--L public route freshness, D304 Appendix I--L constructibility, D305 Appendix I source seed, D306 Appendix K and initial J seed preflight, D307 Appendix L no-run constructibility certificate, and D308 Appendix J strict prior-scope repair. |
| primary criterion | Every final report claim must be backed by a passing gate or explicitly downgraded to a nonclaim/blocker. |
| veto diagnostics | exact-OBC remains failed; final surface remains restricted; publication-grade posterior unsupported; Appendix I--L same-object route absent; report claims final replication or paper error without gate pass. |
| explanatory diagnostics | bridge residuals, sampler structure and diagnostics, public-route hashes, OBC zero-exact counts, final blocker matrix, code/package path inventory. |
| not concluded | No final BGS truth, no paper-error claim, no private-material absence claim, no publication-grade posterior, no structural QE/CBL effect-size validation unless gates pass. |
| artifact | D293 package, final blocker matrix, code package index, final verdict patch, rebuilt PDF and extracted text. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D293 starts from D293 live state after D290-D292, not old D246-only state. |
| proxy promotion | PASS: bridge, replay, graph generation, sampler IAT, and public-route absence are not promoted beyond their claim class. |
| stale context | PASS: D291 fixed active-lambda surface-of-record language; D292 refreshed public Appendix I--L route on 2026-07-02; D305, D306, and D308 are included only as seed/preflight evidence and not as posterior or output replication; D307 is included only as an Appendix L no-run source/code constructibility certificate. |
| hidden assumption | PASS: final committee report may be resolved-or-blocked; it need not falsely become final replication. |
| unfair comparison | PASS: baseline sampler is not used for Appendix I--L same-object variants; stored author output is not used as independent structural validation. |
| artifact irrelevance | PASS: final artifacts must be reader-facing report/code package index plus gate matrix, not just governance notes. |
| stop condition | PASS: stop only when final gates pass or every blocked gate has exact evidence, nonclaim, and next action. |

Audit verdict:

```text
D293_PLAN_AUDIT_PASS_FINAL_COMMITTEE_CLOSURE
```

## Work Order

1. Build a current final gate matrix from D270-D308 evidence.
2. Audit final surface authority and OBC/effect-size gates.
3. Audit posterior/convergence, validation, and code-package reproducibility gates.
4. Patch the final verdict chapter into a human-readable committee conclusion.
5. Rebuild the PDF and refresh extracted text.
6. Write D293 phase result, senior-PI readout, code package index, and final blocker matrix.

## Allowed

- Package-local evidence aggregation scripts.
- Bounded source/code inspection.
- Bounded public source freshness checks only if needed for a material current-source question.
- Bounded pydsge/Dynare diagnostics only if they directly target a final gate and have a pre-run evidence contract.
- TeX/report edits, PDF rebuilds, extracted-text checks.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion or destructive repository operations.
- Unbounded posterior/MCMC/optimizer work.
- Final BGS truth claims unless every final gate passes.
- Paper-error claims unless the report fairly reconstructs the paper's claim and a gate-level contradiction is proven.
- Treating a resolved-or-blocked phase report as final replication.
