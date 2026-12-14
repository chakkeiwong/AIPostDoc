# Hansen Fresh-Paper Pilot Close And Failure-Derived Backlog

Date: 2026-07-13

Status: `PILOT_REVIEWED_COMPLETE_WITH_LIMITS`

Milestone: `arc_milestone_05_fresh_small_paper_pilot`

## Close Verdict

The first fresh non-BGS Audit-Replicate pilot is closed as:

```text
BEST_AVAILABLE_RECONSTRUCTION_WITH_SAME_OBJECT_SUPPORT
```

The primary scientific result is that paper-timed production capital matches
Hansen's reported output-capital correlations materially better than current
end-of-period code capital under identical modern first-order paths and
measurement. The reviewed report and package preserve the source, derivation,
timing map, fixed-shock comparisons, uncertainty, numerical vetoes, exact
reproduction entry points, and scientific limits.

This is not exact replication. Hansen's original finite-neighborhood solution,
random stream, initialization, and author runtime remain unrecovered.

## Evidence Ladder

| Ledger | Closed evidence | Limit |
| --- | --- | --- |
| source and provenance | durable paper/method/code corpus with hashes and technical reading | public model is a third-party witness, not author code |
| mathematical alignment | source-led equations, labor mechanism, capital timing map, and technology-law boundary | modern local equivalence is not stochastic-law identity |
| independent implementation | reviewed Python first-order reconstruction, 10 focused tests, fixed paired uncertainty | not Hansen's finite-neighborhood algorithm |
| same-source-object execution | reviewed generated-copy Dynare 5 run, 14 focused tests, deterministic rerun, all ten timing contrasts negative | not author runtime or Dynare 7.1 identity |
| reader report/package | six-page PDF, readback, 31-entry manifest, strict verifier, independent `AGREE` | one case cannot establish universal capability or portability |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| close Hansen pilot | source-led report and verifiable package independently accepted | all planned scientific and package vetoes clear | original method/runtime unavailable | preserve package and move to a different second case | exact replication |
| retain timing interpretation | two independent modern first-order paths plus same-source-object evidence | determinacy, path parity, HP, pairing, counts, rerun, and hashes pass | common approximation may explain cross-path agreement | keep falsifier explicit | paper/code error as final truth |
| defer product hardening | no deployment or malicious-local-user trigger occurred | shared-worktree and provenance controls held | broader-use reliability untested | select a scientifically different generalization case | product readiness |

## Failure-Derived Controller Backlog

These items come from observed pilot friction. They are ordered by scientific
payoff, not by governance visibility.

| Priority | Observed failure | Smallest reusable repair | Promotion condition | Current disposition |
| ---: | --- | --- | --- | --- |
| 1 | numerical verifier prose and `math.isclose` semantics diverged | require declared `rel_tol`/`abs_tol`, observed max drift, and an out-of-contract probe in generated validators | passes on a second package without hand repair | carry into next package template |
| 2 | the first report omitted material source calibration | derive a report coverage checklist from accepted reading/equation/calibration rows | second report renders every required source-model field | carry into next report plan |
| 3 | adjacent timing windows were described as volatility-identical | generate paired endpoint/window diagnostics whenever variable timing changes | timing reports expose path identity, retained indices, and measured moment deltas | carry when timing is material |
| 4 | raw PDF layout line breaks defeated literal anchor matching | normalize extracted whitespace before phrase checks while retaining exact value anchors | second rendered report passes without weakening anchors | implemented locally; generalization pending |
| 5 | pinned helper failed on Dynare 5 version-string comparison | classify helper/runtime compatibility separately from direct scientific execution and record version evidence | reproduced on another helper/version boundary or fixed upstream | backlog only, not a Hansen veto |
| 6 | local report paths may not transfer across checkouts | add environment/path portability smoke only when a second package justifies the abstraction | clean verification from a fresh checkout/environment | defer until observed or second-package evidence |

## Hardening Trigger Audit

No observed failure justifies reviving V39 Phase 3B product-grade definition
evolution or proposal-promotion hardening. Reopen that branch only for a
documented integrity failure involving untrusted local mutation, concurrent
writer corruption, deployment to less-trusted users, or a product-readiness
decision. Report coverage, tolerance semantics, timing diagnostics, and
rendered-readback repairs belong in the scientific package workflow, not in a
generic security program.

## Post-Close Red Team

- Strongest alternative explanation: the two paths agree because they share a
  modern first-order approximation rather than because the 1985 algorithm was
  recovered.
- Result that would overturn the interpretation: a valid source-faithful
  original-method or author-runtime reconstruction where production-period
  capital does not improve the fixed paired target-band loss.
- Weakest evidence: original method, RNG, initialization, and runtime identity.
- Generalization risk: Hansen is compact and canonical; a second case must test
  a different mechanism and failure topology before broader controller claims.

## Handoff

The next scientific frontier is a bounded second-pilot target-selection audit.
Schmitt-Grohe and Uribe (2003) is the inherited candidate, not an automatic
selection; Gali and Monacelli (2005) and at least one tractable alternative
must be compared on source/code identity, mechanism diversity, exact output
target, runtime scope, and information gain over Hansen.

Product-readiness review remains planned and inactive. No numerical sweep,
package install, GPU use, paid model call, publication, commit/push,
destructive action, or cross-lane mutation is authorized by this close.
