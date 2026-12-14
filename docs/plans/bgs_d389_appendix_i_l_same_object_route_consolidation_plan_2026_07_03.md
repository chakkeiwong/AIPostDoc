# BGS D389 Appendix I--L Same-Object Route Consolidation Plan

Date: 2026-07-03 HKT

## Phase Objective

D389 continues after D388. Since the OBC/effect-size runtime lane is exhausted
under current evidence, D389 consolidates the Appendix I--L same-object
replication lane into a committee-readable route map. The goal is to decide,
for each Appendix I, J, K, and L object, whether there is a legitimate
source-backed next action or whether the route should be carried as a blocker
certificate.

This is a deterministic evidence-consolidation phase. It does not run new
optimizers, samplers, counterfactuals, Dynare, or pydsge. It can authorize a
future runtime plan only if the route map identifies a specific source-backed
object whose next diagnostic has not already been exhausted.

## Starting Evidence

- D292: public Appendix I--L route freshness remains blocked.
- D304: Appendix I/J/K have partial constructibility; Appendix L is a larger
  borrower-household model-building task.
- D305: Appendix I endogenous-QE source seed parses and has finite probability.
- D306: Appendix J strict-sample and Appendix K extended-sample seeds parse and
  have finite probability.
- D307: Appendix L has no legitimate pydsge runtime seed without source-led
  borrower-model construction.
- D341: Appendix I/J/K mode continuation remains pre-sampler partial.
- D351: Appendix J late-stage continuation remains partial and is not a
  posterior/covariance/sampler result.
- D352--D358: Appendix I/K source-anchor evidence is integrated into the report.
- D359--D377: Appendix K is runnable but same-object posterior replication is
  blocked by source-supported geometry, weak identification, and coordinate
  support issues.
- D388: OBC/effect-size route exhausted, so the next live scientific blocker is
  Appendix I--L.

## Evidence Contract

Question: what is the current same-object replication status for Appendix I,
J, K, and L, and which source-backed next action, if any, is legitimate?

Baseline/comparator:

- official published appendix text as already captured in the project corpus;
- captured public YAML/data/code route;
- D292/D304-D377 phase results and route matrices;
- current D176 committee report after D388.

Primary criterion:

- Produce one route row per Appendix I/J/K/L object with:
  source object, executable seed status, posterior/output route status, current
  blocker, legitimate next action, and nonclaim.
- Do not nominate runtime unless the next action is source-backed and not
  already exhausted by D341-D377.

Veto diagnostics:

- baseline sampler/output substituted for Appendix I--L same-object posterior;
- finite seed or finite bounded chain promoted to posterior replication;
- Appendix L runtime nominated before borrower-model derivation and observable
  contract;
- public-route absence treated as proof private materials do not exist;
- Appendix K full-54 weak chains promoted despite D377 source-geometry blocker.

Explanatory diagnostics:

- compact I--L route matrix;
- "ready for runtime" table;
- committee report coverage check;
- next-node handoff.

Nonclaims:

- no Appendix I--L same-object replication;
- no Appendix I/J/K posterior convergence;
- no Appendix L executable readiness;
- no paper-error accusation;
- no final full-BGS replication;
- no overall committee-submission completion.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D389 starts from the official appendix lane evidence D292/D304-D377, not old candidate trees. |
| proxy promotion | PASS: finite seed, bounded mode continuation, and weak chain movement are explicitly not posterior replication. |
| missing stop condition | PASS: stop after route matrix, certificate, phase result, and handoff are written. |
| unfair comparison | PASS: Appendix I/J/K/L are separated because their source objects and missing artifacts differ. |
| hidden assumption | PASS: public-route absence is a blocker for public same-object replication only, not a private-material absence claim. |
| stale context | PASS: includes D377 and D388. |
| artifact irrelevance | PASS: output directly determines whether Appendix I--L runtime is justified or blocker language is sufficient. |

Audit verdict:

```text
D389_PLAN_AUDIT_PASS_APPENDIX_I_L_ROUTE_CONSOLIDATION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Treat Appendix I/J/K as seed-constructible but posterior-blocked | D304-D306, D341-D377 | Seeds exist, but posterior/output route does not. | Might understate future runtime potential. | next-action column names exact source-backed future action. | reviewed default |
| Treat Appendix K as runnable but geometry-blocked | D361-D377 | K has the richest runtime evidence and the clearest blocker certificate. | Could overstate finality if a new source object appears. | nonclaim says current public/package-local route only. | reviewed default |
| Treat Appendix L as no-run model construction | D307 | Runtime seed would require invented borrower contracts. | Could delay a valid model-build. | next action is source-led derivation package, not runtime. | reviewed default |
| Use report coverage but patch only if needed | D358/D377/D388 | Avoid unnecessary PDF churn. | Report may be unclear. | coverage phrase checks and reader-facing certificate. | reviewed default |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python \
  docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d389_appendix_i_l_same_object_route_consolidation_2026_07_03/run/d389_appendix_i_l_same_object_route_consolidation.py
```

If report coverage fails materially, patch the committee report and rebuild the
PDF before closing D389.

## Stop Conditions

- Stop this phase after D389 route matrix, certificate, phase result, and
  senior-PI readout are written.
- If a source-backed runtime route remains legitimate, write the next bounded
  runtime plan; do not start runtime inside D389.
- If no source-backed runtime route remains, hand off to final blocker-led
  report consolidation.
- Do not mark the overall BGS committee-submission goal complete.
