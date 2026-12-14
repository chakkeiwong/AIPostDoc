# D93 Gap Ledger

Date: 2026-06-26

## Closed Or Narrowed

| gap | D93 status |
| --- | --- |
| D92 broad-start ambiguity | narrowed: mode-centered starts improve smoke behavior materially |
| reconstructed transform mechanics | preserved: round-trip error about `1.1e-16` |
| local transformed DIME movement | pass for diagnostic: all three variants finite and moving |
| no-Jacobian vs Jacobian diagnostic | Jacobian branches are preferred; medium-radius Jacobian has best smoke max R-hat |

## Still Open

| blocker | evidence | next action |
| --- | --- | --- |
| posterior convergence/validity | all D93 variants have `45/45` smoke R-hats above `1.1` | D94 longer mode-centered Jacobian transformed-DIME preflight |
| exact author-transform parity | local pydsge object lacks native `bptrans` | keep reconstructed-transform nonclaim unless source/package evidence changes |
| full active 54-row BGS | current leading surface is D75-D 45-active-row with fixed `lamb_cbl=0.149` | deferred until restricted posterior lane is understood |
| active `lamb_cbl` posterior | D75/D80 classified active `lamb_cbl` as boundary/nonfinite | no active-`lamb_cbl` claim from D93 |
| shock/counterfactual analysis | posterior gate not passed | forbidden until posterior gate passes |
| final report/doc gate | no final posterior-valid code | update report only after D94 or a blocker close |

## Controller Note

D93 exists because stopping at D92 was a phase-close/controller error. Future
debugging phases must immediately open the next source-backed node when the
overall final code/doc gate is still open and safe work remains.
