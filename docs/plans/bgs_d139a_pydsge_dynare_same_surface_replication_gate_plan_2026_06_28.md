# BGS D139A Pydsge-Dynare Same-Surface Replication Gate Plan

Date: 2026-06-28

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

D139A is the first goal before any published-result challenge. It asks whether
we can put pydsge and Dynare on the same BGS replication surface and show
cross-implementation consistency, or else identify the precise reason the
same-surface bridge is blocked.

The endpoint is one of:

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
D139A_SAME_SURFACE_PYDSGE_DYNARE_BLOCKED_WITH_EXACT_REASON
```

D139A is not allowed to accuse the published BGS result of being wrong. Its job
is to determine whether our own implementation surface is internally consistent
enough to become evidence for the later D139B challenge gate.

## Baseline And Starting Evidence

Current evidence:

- D74/D76 show restricted pydsge/Dynare objective-accounting consistency for
  earlier bridge surfaces.
- D138 accepts the B16 strong-tau-with-limits pydsge-led endpoint.
- D138 does not prove exact final B16 pydsge-Dynare identity.
- Active `lamb_cbl`, full Section 5/full-54 truth, shock extraction,
  counterfactual readiness, QE/CBL headline replication, posterior moments, and
  unique BGS truth remain outside the accepted endpoint.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current leading BGS candidate be represented in both pydsge and Dynare on the same parameter, data, observable, measurement, prior, and mode surface closely enough to establish cross-implementation consistency? |
| baseline/comparator | D138 B16 pydsge endpoint; D74/D76 restricted pydsge-Dynare bridge; D127 restricted fallback; source BGS YAML/data/code witnesses. |
| primary criterion | Same-surface pydsge and Dynare runs agree under a predeclared objective/accounting tolerance, or the remaining discrepancy is decomposed into a named non-equivalence that blocks consistency. |
| promotion/pass | A pass requires exact artifact paths, parameter/observable/data mapping, mode/prior/measurement mapping, pydsge objective/loglike result, Dynare objective/loglike result, discrepancy decomposition, and nonclaims. |
| veto diagnostics | undocumented parameter mismatch; different data window; different observables; different measurement covariance; different prior normalization; different transform/support; incompatible mode artifact; missing Dynare `.mod` or pydsge YAML/data/mode; nonfinite objective; unexplained objective gap; source YAML/data/model edit. |
| explanatory diagnostics | D74/D76 residual scale; B16 posterior-diagnostic status; mode/Hessian/covariance diagnostics; parameter rows not present in one implementation; likelihood versus prior-accounting split. |
| not concluded | No published-paper replication, no published-error claim, no active-CBL truth, no full-54 truth, no posterior economic interpretation, no shock/counterfactual readiness, no exact author-code parity unless separately proven. |
| artifact | D139A package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/`. |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D139A does not start from the published headline; it starts from the leading local B16/D138 endpoint and D74/D76 bridge discipline. |
| proxy metric drift | PASS: posterior tau and objective residuals are not paper replication; they only test cross-implementation consistency. |
| missing stop condition | PASS: close only with same-surface pass or named cross-implementation blocker. |
| unfair comparison | PASS: restricted/fixed-`lamb_cbl` and active-CBL/full-54 surfaces must not be conflated. |
| hidden assumptions | PASS: the run must list parameter, data, observable, measurement, prior, transform, mode, and normalization assumptions before runtime. |
| stale context | PASS: D139A must cite D74/D76/D127/D138 and live B16 code/data/mode artifacts. |
| artifact irrelevance | PASS: file existence does not pass; numerical cross-implementation accounting or exact blocker is required. |

Audit verdict:

```text
D139A_PLAN_AUDIT_PASS_SAME_SURFACE_CONSISTENCY_BEFORE_CHALLENGE_GATE
```

## Work Order

1. Create the D139A package directory.
2. Build a same-surface mapping table:
   - pydsge YAML/data/mode artifacts;
   - Dynare `.mod` candidate artifact;
   - parameter rows and transformations;
   - observables and data window;
   - measurement covariance;
   - prior/support/normalization;
   - objective/loglike accounting.
3. Decide the exact target surface:
   - primary: D138/D136 B16 if a Dynare representation exists or can be built
     package-locally from prior bridge files;
   - fallback: D75-D/D76 restricted surface if B16 Dynare mapping is blocked,
     with explicit nonclaim that this is not final B16 consistency.
4. Inspect D74/D76 bridge scripts and Dynare files to identify the reusable
   mapping route.
5. Inspect B16 YAML/data/mode artifacts and current Dynare candidates.
6. Build only package-local matching scripts or `.mod` variants justified by the
   mapping table.
7. Run bounded pydsge and Dynare objective/loglike diagnostics after the mapping
   table exists.
8. If the objective differs, decompose the difference into likelihood,
   measurement covariance, prior normalization, transform/support, data window,
   or mode/parameter mismatch.
9. Continue along safe source-backed diagnostics until either the pass criterion
   is met or every remaining mismatch is a named blocker.
10. Write D139A phase result, gap ledger, artifact table, and senior-PI readout.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Published-paper error claims.
- Treating a restricted fallback bridge as final B16 consistency.
- Treating D139A as D139B challenge evidence unless the claim class is stated
  exactly.

## Close Conditions

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
D139A_SAME_SURFACE_PYDSGE_DYNARE_BLOCKED_WITH_EXACT_REASON
```

## Execution Result

Completed 2026-06-28 with:

```text
D139A_SAME_SURFACE_PYDSGE_DYNARE_CONSISTENCY_PASS
```

Result package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d139a_pydsge_dynare_same_surface_replication_gate_2026_06_28/
```

Key passed row: `d139a_m`, the B16 raw/mode surface.

| component | value |
| --- | ---: |
| pydsge raw `lprob` | -992.0206707582074 |
| Dynare objective | -993.8438 |
| pydsge `llike` | -952.7910998947327 |
| Dynare implied likelihood | -952.8445861069526 |
| likelihood residual | 0.05348621221992289 |
| prior-normalization residual | 1.7696430295727268 |

The stronger B16 HDF backend-best transformed point remains a separate
stronger-surface gap. D139A does not claim published-paper replication or a
published-result error.
