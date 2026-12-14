# BGS D132 B16 Full/Shock Long-Replicate Protocol Plan

Date: 2026-06-27

## Objective

Continue the BGS campaign after D131 without treating the restricted endpoint
as full BGS completion. D132 tests the strongest surviving full/shock
candidate, D115-B16, under the repaired D117 ensemble diagnostic contract and a
D125-style long-replicate protocol.

D132 is not an active-CBL repair. It asks whether the source/comparator-backed
shock update plus B8/B11/B16 active-mode adjustments can become a stronger
report candidate than the validated restricted endpoint.

The endpoint is one of:

```text
D132_B16_LONG_REPLICATE_REPORT_CANDIDATE
D132_B16_LONG_REPLICATE_BLOCKED_KEEP_RESTRICTED_ENDPOINT
D132_RUNTIME_BLOCKED_WITH_EXACT_REASON
```

## Entry Conditions

- D127-D130 validated the restricted endpoint.
- D131 found no ordinary source-backed active `lamb_cbl` restoration.
- D131 upgraded the Appendix-J-style no-CBL branch to runnable robustness
  mechanics only.
- D117 demoted walker-wise split R-hat to explanatory-only for the local
  `emcee`/DIME backends.
- D117-B2 nominated B16 for a longer replacement protocol under the repaired
  diagnostic contract.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can D115-B16, the strongest surviving source/comparator-backed full/shock candidate, survive a D125-style long-replicate diagnostic strongly enough to become a final report candidate or does the validated restricted endpoint remain the honest endpoint? |
| baseline/comparator | D125 two-replicate restricted endpoint and D117-B2 short B16 preflight |
| primary criterion | Two independent package-local B16 long replicates, finite and moving, acceptance above floor, tau-reportable, best-log-prob spread within threshold, watched-parameter spread within threshold |
| veto diagnostics | source YAML/data/model edits; active `lamb_cbl` truth claims; CBL/full-54 claims without five-object CBL contract; artifact overwrite ambiguity; nonfinite log probabilities; zero movement; treating one replicate as final |
| explanatory diagnostics | rough tau tables, watched parameter medians, log-prob quantiles, backend file manifests, comparison against D125 restricted endpoint |
| not concluded | unique BGS truth, active `lamb_cbl` repair, full-54 Section 5 truth, posterior convergence, shock/counterfactual readiness, QE/CBL headline replication |
| artifact | D132 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d132_b16_full_shock_long_replicate_protocol_2026_06_27/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: compare B16 against D125 restricted endpoint, not against failed pre-D117 R-hat gates |
| proxy metric drift | PASS: finite/tau/spread diagnostics can support report-readiness with limits, not posterior convergence |
| missing stop conditions | PASS: stop on overwrite ambiguity, nonfinite chain, zero movement, runtime failure, or two-replicate failure; do not stop after a single passing smoke |
| unfair comparison | PASS: B16 gets the same repaired diagnostic class as the restricted endpoint but remains active-CBL nonclaim |
| hidden assumption | PASS: B16 is source/comparator-backed shock/full candidate, not ordinary active `lamb_cbl` restoration |
| stale context | PASS: D117-B2 and D125/D127-D130 are explicit entry conditions |
| artifact irrelevance | PASS: every D132 artifact must answer long-replicate viability or close the full/shock branch |

Audit verdict:

```text
D132_PLAN_AUDIT_PASS_BOUNDED_LONG_REPLICATE_PROTOCOL
```

## Work Order

1. Create a package-local D132 runner that reuses the D117-B2 B16 setup and the
   D125 thread-limited long-replicate pattern.
2. Run a bounded smoke check to verify setup, center reconstruction,
   multiprocessing, and output contracts.
3. If the smoke passes, run the first 64-walker x 8192-step B16 long replicate.
4. If the first long replicate is reportable, run an independent second long
   replicate.
5. Compare the two B16 replicates against D125 restricted evidence.
6. Write a D132 result, gap ledger update, and senior-PI readout.

## D132-A1 Result And Tau-Budget Repair

The first 64-walker x 8192-step B16 long replicate completed cleanly:

| diagnostic | value |
| --- | --- |
| seed | `13211` |
| finite log probabilities | `true` |
| acceptance fraction | `0.19083213806152344` |
| best log probability | `-1028.6665535355833` |
| rough tau max | `391.9750841558986` |
| minimum `nsteps/(50*tau)` | `0.4179857511934013` |
| tau bottleneck | `phiss`, then `rho_p` |

This is coherent runtime evidence, but it does **not** pass the D132
tau-reportable primary gate. The original runner verdict that said
`D132_FIRST_B16_LONG_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED` is
superseded by this plan repair:

```text
D132_A1_COHERENT_BUT_TAU_REPORTABILITY_BLOCKED_AT_8192
```

The next bounded node is a tau-budget extension, not a second 8192-step
replicate. The extension is allowed because the first failure is not nonfinite
or zero-movement; it is a known budget ratio failure. The extension remains
diagnostic only and cannot certify posterior convergence.

## D132-A2 Tau-Budget Extension

Evidence contract:

| field | contract |
| --- | --- |
| question | Does the B16 full/shock candidate become tau-reportable under a predeclared longer budget, or is it materially slower than the restricted endpoint under comparable diagnostics? |
| baseline/comparator | D132-A1 8192-step B16 replicate and D125 restricted 8192-step two-replicate endpoint |
| primary criterion | One 64-walker x 12288-step B16 replicate finite/moving, acceptance above floor, and minimum `nsteps/(50*tau) >= 0.50`; a second independent 12288-step replicate is required before report-candidate promotion |
| veto diagnostics | nonfinite log probabilities, zero movement, artifact overwrite ambiguity, source YAML/data/model edits, treating the extended single replicate as final |
| explanatory diagnostics | tau bottleneck parameters, log-probability quantiles, comparison of runtime cost and tau ratios against D125 |
| not concluded | posterior convergence, active `lamb_cbl` repair, full Section 5 truth, shock/counterfactual readiness |

Skeptical audit:

```text
D132_A2_AUDIT_PASS_TAU_EXTENSION_NOT_PROMOTION
```

## Allowed

- Package-local scripts and HDF outputs under D132.
- Bounded pydsge/emcee/DIME diagnostics.
- Source/code inspection and comparison against existing D115-D131 artifacts.
- Claude read-only review only if a material scientific ambiguity remains.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth claims unless final code/doc gates pass.
- Treating a single passing long replicate as final.

## Closure Rule

D132 may nominate a stronger report candidate only after two independent long
replicates pass the D132 evidence contract. Otherwise it must close with exact
remaining blockers and the validated restricted endpoint remains the current
honest final report candidate.

## D132-A3 Interim-Close Guard

During the second 64-walker x 12288-step extension, the package-local close
writer may be run as a staging check. If the live result JSON still contains
only one replicate and the first extension requires a second independent
replicate, the writer must emit:

```text
D132_IN_PROGRESS_SECOND_REPLICATE_RUNNING_OR_REQUIRED
```

with:

```text
close_status = interim_not_phase_close
```

This prevents a one-replicate staging readout from being mistaken for a final
D132 blocked or passed phase close while seed `13222` is still running. The
authoritative D132 close can be written only after the second replicate exits
and the merged result JSON is inspected against the full two-replicate gate.
