# BGS D246 Paper-Shadow-Omission Bounded Runtime Preflight Plan

Date: 2026-06-30

## Objective

Run the first bounded runtime preflight for the D245 paper-shadow-omission
candidate. The goal is to test whether the source-backed candidate can enter a
package-local pydsge/Dynare bridge without breaking the five-object CBL
contract.

D246 is not posterior/MCMC, not optimizer work, and not final BGS. It may only
run parse/setup/log-likelihood and selected one-point bridge diagnostics.

## Entry Conditions

- D242 defines the active-CBL five-object contract.
- D244 ranks the paper-shadow-omission branch as the best next model-design
  candidate, with `PASS_WITH_LIMITS`.
- D245 builds exact no-runtime YAML/MOD candidate deltas and passes local
  validation.
- D245 corrected Claude review returns `PASS`.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: runtime baseline is D139A limited-B16 same-surface bridge; candidate delta is D245 paper-shadow-omission only. |
| proxy metric | PASS: parse/setup/loglike can nominate a candidate for further validation but cannot prove active-CBL repair or final BGS correctness. |
| hidden assumption | PASS: `NU_CBL=0` remains an interpretive paper-shadow hypothesis, not a source-truth claim. |
| stale environment | PASS: pydsge runtime must use the historical `bgs-pydsge-py38` environment with the existing D91 import shims; environment failure is recorded explicitly. |
| artifact mismatch | PASS: D245 no-runtime files stay no-runtime; D246 creates a separate package-local runtime copy derived from D139A and patched with the same D245 deltas. |
| missing stop condition | PASS: stop on pydsge import/setup failure, parser failure, nonfinite loglike/prior, Dynare objective failure, broken five-object validator, or likelihood residual above tolerance. |

Audit verdict: proceed. D246 can run bounded runtime preflight only.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Can the D245 paper-shadow-omission candidate parse/setup and evaluate at the declared D139A B16 mode point in both pydsge and Dynare? |
| baseline | D139A limited-B16 pydsge/Dynare bridge and D245 candidate deltas. |
| primary criterion | pydsge setup and one-point likelihood are finite; Dynare parser and one-point estimation replay run far enough to report an initial objective; five-object CBL contract still validates. |
| pass threshold | pydsge finite components; Dynare parser return code `0`; Dynare likelihood/objective available; pydsge-Dynare likelihood residual below `1.0` log unit if Dynare prior probe succeeds. |
| veto diagnostics | source YAML/data/model edit; D245 no-runtime files mutated; `lamb_cbl` prior silently reactivated; CBL cashflow/state/observable removed; posterior/MCMC launched; Dynare estimation command uses `mh_replic>0`; nonfinite pydsge components; Dynare parser failure. |
| explanatory diagnostics | SHA256 manifest, pydsge component table, Dynare replay summary, residue scan, five-object validation, environment manifest. |
| nonclaims | no active-CBL repair, no final BGS, no posterior validity, no exact OBC, no structural effect-size validation, no synthetic/known-truth validation, no paper-error accusation. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d246_paper_shadow_omission_bounded_runtime_preflight_2026_06_30/` |

## Planned Actions

1. Copy the D245 candidate YAML/data/mode into D246 local inputs.
2. Build a separate D246 runtime `.mod` from the D139A runtime bridge by
   applying the exact D245 paper-shadow-omission deltas and keeping bounded
   `mode_compute=0`, `mh_replic=0`, `cova_compute=0`.
3. Validate that the D246 runtime copy preserves CBL cashflow, CBL state,
   CBL observable, fixed `lamb_cbl=0.149`, and no active `lamb_cbl` prior.
4. Run pydsge setup/loglike in the pydsge-capable py38 environment using the
   existing D91 compatibility shims.
5. Run Dynare parser and one-point replay on the D246 runtime `.mod`.
6. Write result, node card, gap ledger, and senior-PI readout.
7. Update the master program with the D246 result and the next source-backed
   frontier.

## Closure Rule

D246 closes as one of:

- `D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_PASS_LIMITED_BRIDGE_NOMINATED`;
- `D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_PYDSGE`;
- `D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_BLOCKED_DYNARE`;
- `D246_PAPER_SHADOW_RUNTIME_PREFLIGHT_FAILS_SAME_SURFACE_RESIDUAL`;
- `D246_OVERCLAIM_OR_CONTRACT_VETO_FAILED`.
