# BGS D136 B16 Strong-Tau Continuation Plan

Date: 2026-06-28

Protocol: `SUPERVISED_TIMED_WORKER_EXECUTION_PROTOCOL`

## Objective

Continue after D135 without misreporting the limited B16 endpoint as full BGS
completion. D136 asks whether the strongest current B16 full/shock candidate
can be upgraded from "report candidate with limits" to a stronger
posterior-diagnostic candidate by extending the two D132 B16 chains under the
same repaired D117 ensemble diagnostic contract.

The endpoint is one of:

```text
D136_B16_STRONG_TAU_DIAGNOSTIC_SUPPORT_WITH_LIMITS
D136_B16_REMAINS_REPORT_CANDIDATE_BUT_STRONG_TAU_BLOCKED
D136_RUNTIME_OR_EVIDENCE_CONTRACT_BLOCKED
```

D136 is not an active `lamb_cbl` repair, not a shock extraction/counterfactual
authorization, and not a unique BGS truth claim.

## Entry Conditions

- D132 completed two independent B16 `64 x 12288 x 45` long replicates.
- D132 passed finite/moving, acceptance, reportable tau, best-log-prob spread,
  and watched-spread gates.
- D132 failed the stronger tau/convergence language because the minimum
  `nsteps/(50*tau)` ratios were `0.8176` and `0.8725`, below the predeclared
  strong threshold `1.0`.
- D134/D135 validated a final readable B16-with-limits report and limited
  code/doc gate only.
- The active project goal remains stronger than the limited endpoint.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the current B16 full/shock candidate survive a bounded tau-budget continuation strongly enough to improve the posterior-diagnostic gate, or do the existing limits remain? |
| baseline/comparator | D132 two-replicate B16 result and D125/D127 restricted fallback |
| primary criterion | Two package-local D136 continuations, one for each D132 seed, append enough samples so the combined per-seed chain is finite/moving, acceptance remains above floor, best-log-prob spread remains within threshold, watched-parameter spread remains within threshold, and every combined seed has `min_nsteps/(50*tau) >= 1.0` |
| diagnostics that can veto | source YAML/data/model edits, continuation from wrong backend or wrong seed, nonfinite log probabilities, zero movement, artifact overwrite ambiguity, treating append-only evidence as independent new replicates, or claiming active-CBL/full-BGS/shock/counterfactual results |
| explanatory diagnostics | per-seed old/new/combined tau, acceptance, log-prob quantiles, watched-parameter median spread, and comparison against D132/D125 |
| not concluded | posterior convergence in a publication-grade sense, posterior moments/economic interpretation, active `lamb_cbl` repair, full Section 5/full-54 BGS truth, shock extraction, counterfactual readiness, QE/CBL headline replication, source YAML/data/model edits, or unique BGS truth |
| artifact | D136 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d136_b16_strong_tau_continuation_2026_06_28/` |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| continue D132 B16 chains instead of fresh chains | D132 already has two independent seeds and near-strong tau ratios | avoids discarding about 4.5 hours per seed of valid finite samples | continuation can be mistaken for independent replication | keep seed identity and combined-chain labels explicit | reviewed default |
| use D132 target map and center reconstruction | D132 validated setup under D117 contract | preserves model/target comparability | hidden drift if D132 inputs changed | required-input hash/existence and dimension checks | baseline |
| strong tau threshold `>=1.0` | D132 pass thresholds | directly addresses the remaining D132 posterior-diagnostic limit | proxy metric could be overpromoted | nonclaims forbid publication-grade convergence and moments | reviewed diagnostic |
| append 4096 steps per seed first | D132 rough tau max implies 12288 was close to strong gate | gives combined 16384 steps, likely enough if tau is stable | tau may increase with longer chain | combined-chain recomputation, not forecast | hypothesis |
| same DIME move/threads | D132/D125 runtime protocol | keeps backend and performance comparable | method-specific bias or poor exploration | replicate spread and log-prob neighborhood checks | baseline |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D132 B16 and D125 restricted fallback remain explicit comparators; D136 does not restart from failed active-CBL branches. |
| proxy metric drift | PASS: strong tau is a posterior-diagnostic improvement only, not posterior convergence, economic interpretation, or final truth. |
| missing stop conditions | PASS: stop on wrong-backend/seed mismatch, nonfinite logs, zero movement, overwrite ambiguity, source file edits, or if both combined chains pass/fail the declared gate. |
| unfair comparison | PASS: both D132 seeds receive the same append budget and are combined only with their own prior samples. |
| hidden assumptions | PASS: continuation is labeled append-only and not a new independent replicate; active CBL remains a separate model-design blocker. |
| stale context | PASS: D132/D134/D135 entry conditions and nonclaims are embedded. |
| artifact irrelevance | PASS: every artifact must answer whether the D132 tau-strong limitation is narrowed, passed, or remains. |

Audit verdict:

```text
D136_PLAN_AUDIT_PASS_APPEND_ONLY_STRONG_TAU_CONTINUATION
```

## Work Order

1. Patch the master program so D135 is recorded as limited endpoint gate pass
   and D136 is an active stronger-claim continuation, not overall completion.
2. Write a package-local D136 continuation runner that:
   - imports the D132 setup helpers;
   - reads each D132 HDF backend read-only;
   - starts from `HDFBackend.get_last_sample()`;
   - writes new append-only D136 HDF backends;
   - analyzes old + appended samples as one combined seed-specific chain.
3. Run a tiny smoke continuation if needed to validate the append contract.
4. Run the first 4096-step continuation for seed `13221`.
5. Run the second 4096-step continuation for seed `13222`.
6. Recompute combined diagnostics and decide whether the strong-tau gate passes.
7. If the strong-tau gate remains narrowly blocked and runtime budget remains,
   extend both seeds again with a declared addendum rather than stopping after a
   small failure.
8. Write a D136 phase close record, gap ledger update, and senior-PI readout.

## Allowed

- Package-local scripts and HDF/TSV/JSON/MD artifacts under D136.
- Bounded pydsge/emcee/DIME diagnostics using the existing B16 target.
- Copying or read-only access to D132 HDF backends.
- Claude read-only review if a material scientific ambiguity appears.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactual runtime.
- Final BGS truth claims unless their separate gates pass.
- Treating D136 as active `lamb_cbl` repair or full Section 5 truth.
- Treating append-only continuations as new independent replicates.

## Closure Rule

D136 closes only after both seed-specific continuations are analyzed, or after a
real runtime/evidence-contract blocker is preserved. A report candidate,
stronger diagnostic candidate, or blocked phase report is still not overall BGS
completion unless the final claim-class code/doc gates pass.
