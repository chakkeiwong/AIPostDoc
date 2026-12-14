# D56F-NODE-001 Dynamic Bridge Timeout And Boundary Repair

Date: 2026-06-20

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | `run/logs/d56f_dynamic_mode5_dynare_stdout.log`, `run/logs/d56f_dynamic_mode5_dynare_stderr.log` |
| exact anchor | Dynamic full-surface mode5 run timed out after parser pass and likelihood smoke pass. The partial optimizer log reached `FVAL 1018.6804` and again pushed `rho_g` near the upper bound and `lamb_cbl` to the lower bound. |
| command | `python3 .../run/d56f_run_dynare_stage.py d56f_dynamic_parafunc_mode5.mod --label d56f_dynamic_mode5 --dynare --dynare-timeout 900` |

## Node

| field | value |
| --- | --- |
| node title | Dynamic parafunc bridge improves/changes the surface but does not remove boundary timeout under full 52-parameter mode search. |
| affected area | Full-surface Dynare mode/covariance gate, especially `rho_g` and `lamb_cbl`. |
| why it matters | D56F repaired the suspected frozen-derived-parameter semantics enough to parser-pass and evaluate likelihood, but the full surface still cannot produce a completed `_mode.mat` under the existing bound. |
| branch options | `H1`: dynamic bridge plus freezing both localized boundary rows can produce a completed reduced-surface mode/covariance. `H2`: dynamic bridge plus only `lamb_cbl` freeze or only `rho_g` freeze identifies which boundary row is the dominant blocker. `H3`: even the dynamic reduced surfaces time out, implying broader optimizer/identification problems. |
| smallest diagnostic | Generate package-local dynamic `freeze_both`, `freeze_rho_g`, and `freeze_lamb_cbl` variants; parser-check all; run `freeze_both` first under bounded mode/covariance. |

## Disposition

```text
APPROVE_EXPAND_NOW_WITHIN_D56F
```

This is within the user-authorized five-hour D56F debugging envelope, is
package-local, and directly tests the remaining blocker after dynamic
recomputation.

## Non-Claims

This node does not authorize source edits, production posterior inference,
counterfactuals, shock extraction, branch truth, or final BGS model claims.
