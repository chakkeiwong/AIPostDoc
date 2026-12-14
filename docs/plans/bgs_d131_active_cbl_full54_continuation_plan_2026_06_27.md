# BGS D131 Active-CBL And Full-54 Continuation Plan

Date: 2026-06-27

## Objective

Continue the supervised BGS debugging campaign after D127-D130 without
misreporting the validated restricted endpoint as full BGS completion. D131
works backward from the final code/doc gate and attacks the remaining nonclaims:
active `lamb_cbl`, full 54-row restoration, and whether a source-backed
robustness branch can replace the current restricted endpoint for some claim
class.

The endpoint is one of:

```text
D131_FINAL_CODE_DOC_GATE_PASSED
D131_RESTRICTED_ENDPOINT_STRENGTHENED_ALL_ACTIVE_PATHS_BLOCKED
D131_PHASE_BLOCKED_BY_GENUINE_SENIOR_PI_DECISION
```

## Entry Conditions

- D127 produced a senior-PI-readable restricted resolved-or-blocked report.
- D128 validated the restricted package.
- D129 recommended accepting the restricted endpoint unless the desired claim
  class changes.
- D130 packaged the restricted endpoint for senior-PI acceptance.
- The user asked to continue debugging toward project completion.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Is there a source-backed, package-local continuation that can retire the active `lamb_cbl` or full-54 blockers, or should the restricted endpoint remain the honest final state? |
| baseline/comparator | D75-D/D76 restricted 45-dimensional candidate with D125 two-replicate posterior diagnostics and D127/D128/D130 report package |
| primary promotion criterion | A candidate continuation must have source/code rationale, explicit five-object CBL or row-restoration contract, runnable package-local code, finite/PD or clearly justified alternative diagnostic, and a senior-PI-readable report with nonclaims |
| veto diagnostics | blind sampler/runtime branching; source YAML/data/model edits; active-CBL claims without all five CBL objects; full-54 claims without all nine removed-row dispositions; posterior/economic/shock claims without corresponding gates |
| explanatory diagnostics | conditional profiles, code diff checks, setup/loglike probes, source/code anchor tables, covariance/eigendirection audits |
| not concluded | unique BGS truth, active QE/CBL headline replication, posterior strong convergence, shock/counterfactual readiness, or exact pydsge-Dynare identity unless their gates pass |
| artifact | D131 package under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d131_active_cbl_full54_continuation_2026_06_27/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | baseline is D75-D/D76/D125/D127, not the source YAML alone or a failed H2/H3 branch |
| proxy metric drift | short runtime/profile diagnostics may nominate or veto nodes only; they cannot certify posterior validity |
| missing stop conditions | stop if no source-backed delta exists, if a branch changes empirical target and needs PI decision, if runtime requires unbounded posterior/MCMC, or if final gates pass |
| unfair comparison | every continuation is compared against the validated restricted endpoint and D115/D120 failed active evidence |
| hidden assumption | CBL observation-state repair is treated as a target-class change unless source evidence proves it is the Section 5 main model |
| stale context | D118-D130 are entry conditions and must be inspected before runtime |
| artifact irrelevance | D131 artifacts must either retire a named blocker, sharpen a named blocker, or produce a runnable source-backed branch; artifact count alone is not progress |

Audit verdict:

```text
D131_PLAN_AUDIT_PASS_WITH_STRICT_NONCLAIMS
```

## Work Order

1. Build a source/code anchor refresh for active `lamb_cbl`, Appendix-J CBL
   removal, `NU_CBL` coupling, and the nine D76 removed rows.
2. Create a five-object CBL node table:
   - contemporaneous bank-incentive CBL effect;
   - lagged old-bank CBL cashflow;
   - CBL AR(1) state;
   - CBL observable/measurement equation;
   - `NU_CBL`/shadow-value recursion and prior/support contract.
3. Test whether a package-local Appendix-J-style no-CBL-observable robustness
   branch is mechanically constructible. Treat it as a robustness branch unless
   senior PI redefines the main endpoint.
4. Test whether a joint `lamb_cbl`/`NU_CBL` reparameterization is algebraically
   equivalent or a model change. Do not run posterior diagnostics unless the
   algebra produces a concrete source-backed delta.
5. Reconcile the nine removed full-surface rows against D115 profiles and
   classify each as source-fixed, source-comparator update, active restoration
   candidate, or blocked.
6. Run bounded setup/loglike or short mechanics diagnostics only for branches
   that survive source/code rationale.
7. Write a D131 result, gap ledger update, and senior-PI readout.

## Allowed

- Package-local copies/variants/scripts under D131.
- Source/code inspection and source-backed hypothesis node cards.
- Bounded pydsge/Dynare setup/loglike/short-runtime diagnostics.
- Claude read-only review if a material scientific or plan ambiguity remains.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion.
- External disclosure.
- Unbounded posterior/MCMC.
- Shock extraction or counterfactuals.
- Final BGS truth claims unless final code/doc gates pass.
- Treating a resolved-or-blocked phase report as overall project completion.
- Blind optimizer or sampler branching without source/code repair rationale.

## Final Code Gate

- Runnable package-local Dynare or pydsge/Dynare matching code.
- Finite/PD mode/covariance or clearly justified alternative gate.
- Bounded mechanics diagnostic.
- Parameter/observable/data mapping documented.
- Exact remaining nonclaims stated.

## Final Doc Gate

- Senior-PI-readable report.
- Current best code artifact paths.
- Source/code delta reasoning for each repaired or blocked dimension.
- Table of remaining blockers, if any.
- No governance-only or artifact-count-only progress claims.

## Closure Rule

At phase close, produce either:

```text
A. final code/doc candidate if gates pass; or
B. D131 phase report with exact remaining blockers and next source-backed nodes.
```

Do not call B overall goal achieved.
