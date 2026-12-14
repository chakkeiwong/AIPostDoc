# BGS D117 Ensemble Diagnostic Contract And Independent-Replicate Preflight Plan

Date: 2026-06-27

## Phase Objective

D117 continues the active D115 supervised debugging goal after D116-A3. The
specific bug is diagnostic-contract validity: D115/D116 repeatedly blocked on
split R-hat computed by treating ensemble walkers as independent chains. Local
`pydsge` and `emcwrap` code instead report integrated autocorrelation time for
the emcee ensemble and `DIMEMove` couples walkers through differential-evolution
and adaptive independence proposals.

D117 asks whether the previous walker-wise R-hat gate is a valid primary
posterior/method blocker. If it is not, D117 must replace it with a bounded,
honest diagnostic contract before any more Lane-A or Lane-B posterior runtime.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Did D115/D116 use a semantically valid primary convergence/blocking gate for pydsge/emcee DIME, or did walker-wise split R-hat overclaim a method-geometry blocker? |
| baseline/comparator | D115 Lane A restricted backend, D115 Lane B16 backend, D116-A3 preflight, and local installed `pydsge`, `emcwrap`, and `emcee` sampler code. |
| primary criterion | No-new-MCMC source/code audit plus backend diagnostics classify walker-wise R-hat as authoritative, explanatory-only, or invalid as a primary gate. |
| veto diagnostics | missing D115/D116 artifacts, inability to inspect local sampler code, backend dimension/finiteness mismatch, source YAML/data/model edits, or treating a replacement diagnostic as posterior validity without its own gate. |
| explanatory diagnostics | code-source excerpts/locations, finite/movement status, walker-wise split R-hat, emcee integrated autocorrelation time, pydsge-style `nsteps / (50 * tau)` adequacy ratios, acceptance, log-probability range, and short-run posterior summary stability. |
| not concluded | No posterior validity, final BGS code/doc, active `lamb_cbl` repair, full-54 model truth, shock extraction, counterfactual readiness, or final BGS truth. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| silently moving goalposts after failed R-hat | PASS: D117 audits the diagnostic contract and records nonclaims; it does not promote posterior validity. |
| replacing one proxy with another proxy | PASS: autocorrelation time and independent-replicate stability are diagnostic preflights only unless a later plan declares stronger gates. |
| ignoring Lane A first ordering | PASS: D117-A1 audits both artifacts because the diagnostic bug spans both lanes; any new runtime starts with Lane A restricted candidate before Lane B16. |
| using source-code inspection as proof of convergence | PASS: code inspection can demote an invalid gate, but cannot certify posterior convergence. |
| source/model edits | PASS: D117 uses package-local scripts and existing/package-local copies only; no source YAML/data/model edits. |
| external disclosure | PASS: no web or external disclosure is needed for A1; Claude review, if used, is read-only and bounded. |

Audit verdict:

```text
D117_PLAN_AUDITED_DIAGNOSTIC_CONTRACT_REPAIR_ONLY
```

## D117-A1 No-New-MCMC Diagnostic-Contract Audit

Work order:

1. Inspect installed local `pydsge.mcmc`, `emcwrap.sampler`, `emcwrap.moves.DIMEMove`, and emcee backend conventions.
2. Recompute no-new-MCMC diagnostics on D115 Lane A and D115 B16 backends.
3. Classify the old walker-wise split R-hat gate as authoritative, explanatory-only, or invalid as a primary blocker.
4. Decide whether a bounded Lane-A independent-replicate preflight is justified.

Pass/route rule:

```text
if walker-wise R-hat is authoritative and artifacts still fail:
  close D117 as method-geometry blocked
elif walker-wise R-hat is explanatory-only or invalid as a primary gate:
  run D117-A2 Lane-A independent-replicate preflight under a patched plan section
else:
  write exact blocker and stop only if no meaningful safe node remains
```

## D117-A2 Lane-A Independent-Replicate Preflight

This node is authorized only if D117-A1 demotes the old walker-wise R-hat gate.
It is a bounded replacement-diagnostic preflight, not posterior certification.

Evidence contract:

| field | contract |
| --- | --- |
| question | Do independent short DIME ensembles for the Lane-A restricted candidate land in mutually compatible posterior neighborhoods under a replacement diagnostic contract? |
| baseline/comparator | Existing D115 Lane A 96x512 backend and D117-A1 diagnostic-contract audit. |
| primary criterion | Three or four package-local independent DIME ensembles from the same Lane-A setup show finite/moving behavior, reasonable pydsge-style autocorrelation adequacy for a preflight, and no large replicate-level disagreement in log-probability and watched-parameter summaries. |
| veto diagnostics | missing Lane-A inputs, setup dimension mismatch, nonfinite log probabilities, zero movement, artifact overwrite ambiguity, source YAML/data/model edits, or treating short independent ensembles as convergence. |
| explanatory diagnostics | per-replicate acceptance, log-probability quantiles, autocorrelation time, `nsteps/(50*tau)` ratios, watched-parameter posterior summary spread, and comparison with D115 Lane A. |
| not concluded | No posterior validity, no final code/doc, no active `lamb_cbl` repair, no full-54 truth, no shock extraction, and no counterfactual readiness. |

If D117-A2 passes as a preflight only, the next lane is D117-B1 applying the
same repaired diagnostic contract to B16. If it fails, D117 must close with an
exact Lane-A blocker and preserve the old R-hat gate demotion if warranted.

## D117-B1 B16 Repaired-Contract Existing-Backend Audit

D117-A2 passed the Lane-A replacement-diagnostic preflight. B1 is the Lane-B
handoff step. It must not jump directly to another active-`lamb_cbl` scalar
branch because D117's immediate bug is diagnostic-contract validity. B1 first
reuses the existing B16 backend and D117-A2 comparator to decide whether B16
needs an independent-replicate preflight, a model-design source node, or a
method/computational blocker.

Evidence contract:

| field | contract |
| --- | --- |
| question | Under the repaired diagnostic contract, is the existing B16 backend good enough to justify bounded Lane-B independent-replicate preflight, or does it still show an exact Lane-B blocker? |
| baseline/comparator | D117-A2 Lane-A four-replicate preflight, D115 B16 recentered backend, D116-A1/A2/A3 B16 localization, and D117-A1 diagnostic-contract audit. |
| primary criterion | No-new-MCMC B16 finite/movement, tau, log-probability, and watched-parameter summary comparison against Lane-A repaired-contract preflight behavior. |
| veto diagnostics | missing B16 backend/result, missing D117-A2 result, backend dimension/finiteness mismatch, source YAML/data/model edits, or treating existing-backend audit as posterior validity. |
| explanatory diagnostics | B16 rough tau range, `nsteps/(50*tau)` ratio, acceptance, best log probability, watched parameter summaries, comparison to Lane-A preflight ranges, and active `lamb_cbl` boundary evidence from D115. |
| not concluded | No posterior validity, no final BGS code/doc, no active `lamb_cbl` repair, no full-54 truth, no shock extraction, and no counterfactual readiness. |

Route rule:

```text
if B16 repaired-contract diagnostics are comparable to Lane A:
  patch and run D117-B2 bounded B16 independent-replicate preflight
elif B16 is dominated by active lamb_cbl/model-design evidence:
  close D117 with Lane-B model-design blocker and next source-backed node
else:
  close D117 with exact method/computational blocker and nonclaims
```

## D117-B2 B16 Independent-Replicate Preflight

D117-B1 nominated B16 for bounded replicate confirmation. B2 uses the B16 best
sampled coordinate center and runs two independent short DIME ensembles. Two
replicates are sufficient for this node because B2 is a Lane-B preflight after
A2's four-replicate Lane-A replacement-diagnostic validation, not a posterior
convergence protocol.

Evidence contract:

| field | contract |
| --- | --- |
| question | Do independent short B16 DIME ensembles land in mutually compatible neighborhoods under the repaired diagnostic contract? |
| baseline/comparator | Existing D115 B16 backend, D117-B1 repaired-contract audit, and D117-A2 Lane-A replicate preflight. |
| primary criterion | Two package-local B16 DIME ensembles are finite/moving, have interpretable rough tau ratios for a preflight, and show no large watched-parameter median incompatibility. |
| veto diagnostics | missing B16 backend/result, setup dimension mismatch, nonfinite log probabilities, zero movement, artifact overwrite ambiguity, source YAML/data/model edits, or treating two short replicates as convergence. |
| explanatory diagnostics | per-replicate acceptance, log-probability quantiles, rough tau, `nsteps/(50*tau)`, watched-parameter median spread, and comparison with D117-B1. |
| not concluded | No posterior validity, no final BGS code/doc, no active `lamb_cbl` repair, no full-54 truth, no shock extraction, and no counterfactual readiness. |

If B2 passes, D117 should close with a repaired diagnostic-contract result:
Lane A and B16 nominate longer replacement posterior protocols, while active
`lamb_cbl` remains a separate model-design/source-backed blocker. If B2 fails,
D117 closes with the exact B16 replicate blocker and next source-backed node.

## Stop And Nonclaim Rules

D117 may retire or demote the previous walker-wise R-hat gate only with
source-code and backend evidence. D117 may not claim posterior convergence,
final code, final document, active `lamb_cbl` repair, full-54 BGS truth, shock
extraction, or counterfactual readiness unless a later declared gate passes.
