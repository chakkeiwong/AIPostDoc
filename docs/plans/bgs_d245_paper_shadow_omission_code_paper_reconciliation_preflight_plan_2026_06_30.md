# BGS D245 Paper-Shadow-Omission Code-Paper Reconciliation Preflight Plan

Date: 2026-06-30

## Objective

Create a package-local preflight for the D244 paper-shadow-omission branch. The
preflight must translate the source interpretation into exact pydsge YAML and
Dynare `.mod` deltas while preserving the five-object CBL contract:

1. direct CBL incentive effect uses `lamb_cbl` only;
2. lagged old-bank CBL cashflow remains active;
3. CBL AR(1) state remains active;
4. CBL observable remains active;
5. `NU_CBL` is non-propagating in equilibrium dynamics. The inherited limited
   B16 surface keeps `lamb_cbl` fixed at `0.149`; active estimation of
   `lamb_cbl` and its prior/support would require a separate plan.

D245 is not runtime. It must not run pydsge, Dynare, posterior, optimizer, or
MCMC. It must not edit source YAML/data/model files.

## Entry Conditions

- D242 validates the active-CBL five-object contract.
- D244 ranks paper-shadow-omission as the best next model-design candidate with
  Claude `PASS_WITH_LIMITS`.
- D139A preserves the current limited-B16 pydsge/Dynare same-surface artifacts.
- D139A YAML and MOD both use `(lamb_cbl+NU_CBL)*cbl` in the CBL incentive row.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: baseline is D139A limited-B16 package-local surface plus D244 source interpretation. |
| proxy metric | PASS: copied files and diffs do not prove model correctness or runtime feasibility. |
| hidden assumption | PASS: `NU_CBL=0`/non-propagating is an interpretive hypothesis pending runtime and review, not source truth. |
| stale context | PASS: uses D242-D244 and the current D139A code surface, not older active-CBL attempts. |
| artifact mismatch | PASS: output must be exact candidate files, diffs, ledger, and validator; not prose alone. |
| missing stop condition | PASS: stop if the delta touches CBL cashflow, state, observable, data, source files, or downstream runtime. |

Audit verdict: proceed. D245 can produce a clean runtime-preflight package. It
cannot close active-CBL/full-BGS or authorize runtime.

## Evidence Contract

| field | contract |
| --- | --- |
| question | What exact package-local pydsge/Dynare deltas implement the paper-shadow-omission design hypothesis while preserving cashflow/state/observable objects? |
| baseline | D139A YAML/MOD/data/mode plus D244 paper-shadow-omission decision. |
| primary criterion | Create package-local YAML/MOD candidate files; generate diffs and a five-object delta ledger; validate that only direct incentive and `NU_CBL` propagation are changed. |
| veto diagnostics | source file modification; CBL cashflow removed; CBL AR(1) removed; CBL observable removed; `lamb_cbl` prior/support silently changed; runtime command launched; no diff or ledger. |
| explanatory diagnostics | diff counts, line anchors, SHA256 of copied inputs, validator result. |
| nonclaims | no runtime, no active-CBL repair, no final-BGS code, no posterior validity, no synthetic validation, no paper-error accusation. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d245_paper_shadow_omission_code_paper_reconciliation_preflight_2026_06_30/` |

## Planned Actions

1. Copy D139A YAML, MOD, data, and mode objects into a D245 package-local
   directory.
2. Create paper-shadow-omission candidate YAML/MOD files by changing only:
   - YAML direct incentive row from `(lamb_cbl+NU_CBL)*cbl` to `lamb_cbl*cbl`;
   - YAML `NU_CBL` derived parameter to `0`;
   - MOD global `NU_CBL` and model-local `DYN_NU_CBL` derived quantities to
     `0`;
   - MOD incentive row from `(lamb_cbl+DYN_NU_CBL)*cbl` to `lamb_cbl*cbl`;
   - inherited MOD `estimation(...)` command and runtime-authorization comments
     removed from the D245 copies.
3. Preserve CBL lagged cashflow, process, observable, and inherited fixed
   `lamb_cbl=0.149` support; do not reactivate active `lamb_cbl` estimation.
4. Generate diff files and a five-object delta ledger.
5. Run local validators; optionally request Claude read-only review if the
   package passes local checks.
6. Write result/readout and update master program.

## Closure Rule

D245 closes as one of:

- `D245_PAPER_SHADOW_OMISSION_PREFLIGHT_BUILT_NO_RUNTIME`;
- `D245_PREFLIGHT_BLOCKED_DELTA_NOT_LOCALIZED`;
- `D245_OVERCLAIM_OR_RUNTIME_VETO_FAILED`.
