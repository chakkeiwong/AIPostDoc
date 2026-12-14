# BGS D306 Appendix J/K Sample-Variant Seed Preflight Plan

Date: 2026-07-02

## Objective

Continue closing the Appendix I--L same-object blocker after D305 by testing
the next two locally constructible robustness lanes at the smallest legitimate
runtime frontier:

- Appendix J pre-crisis estimation seed, preserving the paper's 1983Q1--2008Q3
  prose window and the 1983Q1--2008Q2 table-label ambiguity.
- Appendix K extended-sample benchmark seed, using the 1983Q1--2019Q4 window.

D306 is not a posterior run. It does not reproduce Tables J.4--J.5 or
K.6--K.7, and it does not reproduce Figures J.11--J.12 or K.13--K.15. It only
asks whether package-local pydsge parse/setup/finite-probability seeds can be
constructed for those Appendix J/K routes.

Endpoint:

```text
D306_APPENDIX_J_K_SEED_PREFLIGHT_PASS
D306_APPENDIX_J_K_PARTIAL_SEED_PREFLIGHT
D306_APPENDIX_J_K_SEED_PREFLIGHT_BLOCKED
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can Appendices J and K advance from paper-level/data-window constructibility to package-local parse/setup/finite-probability seeds without pretending to have same-variant posterior/output objects? |
| baseline/comparator | Official Appendix J/K text, captured `bgs_rnk_exo.yaml`, captured `BGS_est_data.csv`, D304 constructibility matrix, D305 source-seed method. |
| primary criterion | Package-local seeds parse in pydsge, load the declared data windows, prepare estimation routines, and return finite prior/likelihood/probability at declared local prior-mean test vectors. |
| Appendix J criterion | Build a stricter Appendix-J estimation seed from source text: remove Fed balance-sheet observables from estimation, remove associated prior rows, set CBL inactive, fix purchase roots at `0.95` and `0.85`, and test both 2008Q2 and 2008Q3 endpoints. |
| Appendix K criterion | Build an extended-sample benchmark seed using the captured benchmark YAML and data from 1983Q1 through 2019Q4. |
| veto diagnostics | Treating D131 as identical to Appendix J without checking QE observables; ignoring the 2008Q2/2008Q3 ambiguity; treating setup pass as posterior/table/figure replication; source YAML/data edits in place; MCMC or unbounded optimization. |
| explanatory diagnostics | YAML/data diffs, observable lists, prior counts, dropped columns/priors, data windows, finite lprior/llike/lprob, and exact remaining posterior/output blockers. |
| not concluded | No Appendix J/K posterior, no table replication, no figure replication, no OBC validation, no structural QE effect-size validation, no paper-error claim. |
| artifact | D306 package with local YAML/data copies, preflight script, route matrix, result JSON, phase result, and senior-PI readout. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Treat Appendix J as stricter than D131 | Official Appendix J says balance-sheet shock processes and observables are removed; D131 keeps QE observables | Prevents using a nearby robustness branch as same-object evidence | Variant may fail setup because source text is incomplete about exact implementation | Test both strict J endpoints and record failure exactly | reviewed source default |
| Use 1983Q1--2008Q3 and 1983Q1--2008Q2 for J | Appendix J prose says 2008Q3; tables label 2008Q2 | Preserves the official source ambiguity | Choosing one silently could misstate the object | Run both windows and label them | reviewed source ambiguity |
| Use 1983Q1--2019Q4 for K | Appendix K title/text/table notes | Direct extended-sample seed frontier | Current public script starts 1998Q1, so package-local route may differ from captured script | Record source/code delta and data rows | reviewed source default |
| Evaluate at prior means | D305 method and no-posterior boundary | Smallest finite-probability test vector without optimizer/MCMC | Prior mean may be finite but poor likelihood | Nonclaim and later mode/posterior frontier | convenience diagnostic |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: J uses official Appendix J text and records the D131 difference; K uses benchmark source YAML with the extended sample. |
| proxy promotion | PASS: parse/setup/finite probability only creates seeds; no posterior/table/figure claim follows. |
| hidden assumptions | PASS: J end-date ambiguity and removed-observable policy are explicit. |
| stale context | PASS: starts after D304/D305 and uses current D293 gate status. |
| artifact irrelevance | PASS: outputs directly target the Appendix I--L route blocker. |
| stop condition | PASS: stop after both seeds pass, partial pass, or exact blocker with next diagnostic. |

Audit verdict:

```text
D306_PLAN_AUDIT_PASS_APPENDIX_J_K_SEED_PREFLIGHT
```

## Work Order

1. Create package-local D306 local inputs from captured source YAML/data.
2. Build strict Appendix-J estimation YAML/data variants for 2008Q2 and 2008Q3.
3. Build Appendix-K extended-sample benchmark YAML/data variant.
4. Run bounded pydsge parse/setup/data-window/finite-probability diagnostics.
5. Write result JSON, route matrix, phase result, and senior-PI readout.
6. Patch D293/monograph only if the Appendix I--L gate language materially changes.

## Allowed

- Package-local copies/variants/scripts.
- Bounded pydsge parse/setup/finite-likelihood diagnostics.
- Source/code inspection and report/gate patches if material.

## Forbidden

- Source YAML/data/model edits.
- MCMC, posterior sampling, or unbounded optimization.
- Treating setup success as Appendix J/K posterior/table/figure replication.
- Final BGS truth claims, paper-error claims, or structural QE effect-size claims.
