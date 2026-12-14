# D86 Gap Ledger

Date: 2026-06-24

| gap | status after D86 | evidence | next action |
| --- | --- | --- | --- |
| H2/H3 replay/results artifact blocker | closed | D85 `lyapunov_db` repair carried forward; D86 fresh replay and MH artifacts write standard MAT files | keep `lyapunov_db` backend and freshness checks in H2/H3 package-local variants |
| H2/H3 finite MH mechanics | closed with limits | D86/D86B/D86C/D86F all produced finite chain/log-kernel artifacts for H2/H3 | mechanics success can support further diagnostics, not posterior claims |
| proposal scale `0.05` | superseded | D86B showed `0.15` materially improved R-hat relative to `0.05` while remaining finite | use `0.15` only as a diagnostic baseline, not as a certified default |
| burn-in/startup explanation | rejected | D86E tail-only R-hat at 25/50/75 percent drops remained worse, not better | do not solve the D86 block by post-hoc burn-in accounting |
| posterior convergence/readiness | blocked | D86F MH4000 still has H2 max R-hat `1.8773` with `26/45` above `1.1`; H3 max R-hat `1.8769` with `27/45` above `1.1` | inspect proposal covariance scaling, transformed-parameter geometry, parameter blocking, or source-backed sampler protocol |
| H2 versus H3 posterior model choice | blocked | both candidates are finite but both fail convergence vetoes | no model-choice/economic analysis until convergence protocol passes |
| shock/counterfactual readiness | still blocked | no posterior validity or model choice | requires later explicit authorization and passed posterior/economic gates |
| full 54-row BGS surface | still open | D86 works on restricted 45-estimated-row paper-zero H2/H3 variants | defer until restricted family and sampler protocol are stable |
| final BGS truth/final model | still blocked | D86 is a posterior-readiness preflight only | final report must preserve nonclaims |

## Recommended Next Nodes

1. `D87_PROPOSAL_COVARIANCE_AND_TRANSFORMED_PARAMETER_GEOMETRY_AUDIT`: explain
   why the finite random-walk MH chains remain broadly nonconverged despite
   reasonable acceptance.
2. `D87B_PARAMETER_BLOCKING_OR_SAMPLER_PROTOCOL_SOURCE_AUDIT`: inspect Dynare
   estimation practice, closest SW/GK/BGS-like Dynare implementations, and
   source code for parameter blocking, transformed proposals, or tuning.
3. `D88_BOUNDED_REPAIRED_CONVERGENCE_PROTOCOL`: only after D87 finds a
   justified sampler/proposal repair, rerun bounded H2/H3 convergence
   diagnostics.
