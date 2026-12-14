# BGS D248 Paper-Shadow Zero-Shock Synthetic Known-Truth Preflight Plan

Date: 2026-06-30

## Objective

Run the smallest independent synthetic known-truth preflight for the D247
promoted D246 paper-shadow candidate: generate a zero-shock synthetic
observable path from the D246 pydsge surface and replay the same synthetic CSV
in the D246 Dynare surface.

This does not close publication-grade known-truth validation or posterior
recovery. It is a same-object cross-implementation preflight.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: candidate is D246 paper-shadow, promoted by D247; limited B16 is only a comparator. |
| proxy metric | PASS: zero-shock parity cannot certify posterior recovery or final BGS; it can only check basic synthetic generation/evaluation consistency. |
| hidden assumption | PASS: fixed `lamb_cbl=0.149` and D246 `NU_CBL=0` remain candidate assumptions, not final truth. |
| environment mismatch | PASS: pydsge leg uses the py38 pydsge environment and D91/D139A shims. |
| artifact mismatch | PASS: output is a preflight result and blocker update, not a final report. |
| stop condition | PASS: stop on pydsge generation failure, nonfinite evaluation, Dynare parser/objective failure, or residual above tolerance. |

Audit verdict: proceed.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can D246 generate and evaluate a zero-shock synthetic known-truth path, and can Dynare evaluate the same synthetic CSV to bridge-scale likelihood parity? |
| baseline | D246 paper-shadow pydsge/Dynare same-surface preflight. |
| primary criterion | finite pydsge generation/evaluation, Dynare parser/objective/prior probe, and pydsge-Dynare implied likelihood residual below `1.0` log unit. |
| veto diagnostics | nonfinite observations, pydsge simulation flags, parser failure, missing Dynare prior, residual above tolerance, source YAML/data/model edit, posterior/MCMC. |
| explanatory diagnostics | observable summaries, true vector, pydsge evaluation, Dynare replay row, hashes. |
| nonclaims | no posterior recovery, no publication-grade synthetic validation, no final BGS, no exact OBC, no effect-size validation, no paper-error accusation. |

## Closure Rule

D248 closes as one of:

- `D248_D246_ZERO_SHOCK_SYNTHETIC_PREFLIGHT_PASS_WITH_LIMITS`;
- `D248_D246_ZERO_SHOCK_SYNTHETIC_BLOCKED_PYDSGE`;
- `D248_D246_ZERO_SHOCK_SYNTHETIC_BLOCKED_DYNARE`;
- `D248_D246_ZERO_SHOCK_SYNTHETIC_PARITY_FAIL`;
- `D248_OVERCLAIM_VETO_FAILED`.
