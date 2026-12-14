# D120 Hypothesis Node Table

Date: 2026-06-27

## Classification Vocabulary

| classification | meaning |
| --- | --- |
| `runtime_nominated` | A later bounded package-local runtime node is justified because source/code/math evidence identifies an explicit delta and nonclaim boundary. |
| `source_blocked` | Current source/code evidence rules out the hypothesis as a valid next repair. |
| `record_and_defer` | The hypothesis is plausible but not needed before the D119 restricted-lane result or lacks enough detail for runtime. |
| `requires_PI_decision` | The hypothesis changes the scientific estimand or published-replication target and needs senior-PI choice before runtime. |

## Nodes

| node id | hypothesis | source/code evidence | classification | reason |
| --- | --- | --- | --- | --- |
| D120-H1 | Estimate active `lamb_cbl` as an ordinary interior parameter in the main posterior lane. | D115-B1/B2/B6b profiles and Hessian evidence; D118 lane decision. | `source_blocked` | Repeated evidence supports boundary/weak identification, and D118 already rejected this from the main lane. |
| D120-H2 | Treat `lamb_cbl` as boundary-aware, with mass or constrained support near zero, while retaining the BGS CBL process/observable. | BGS low-estimate discussion; D115 profiles; YAML `cbl` state/observable. | `record_and_defer` | This is plausible as an estimation-design hypothesis, but it changes the posterior interpretation and cannot be tested until the restricted D119 lane is classified and a prior/boundary likelihood contract is written. |
| D120-H3 | Fix `lamb_cbl` at the paper-reported low value `0.149` and present it as a restricted sensitivity, not active restoration. | BGS reports `0.149`; D75-D/D76/D114/D118 select fixed-low restricted lane; D119 tests that lane. | `runtime_nominated` | This is already the main D119 lane. It supports a restricted-candidate report if D119 passes, but it is not an active/full-54 repair. |
| D120-H4 | Paper-zero bank-incentive effect only: set `lamb_cbl + NU_CBL = 0` while retaining lagged CBL cashflow, CBL AR(1), and CBL observable. | D83 derivation note lines 84-99 define H2; D83-D86 report lines 41-78 says H2 is source-backed but blocked before usable mode/replay; D89 H2 branch; YAML rows 56, 66, 133, 155. | `source_blocked` | D83-D86 did not produce a usable H2 artifact, and D89 showed H2 leaves CBL state/observable and lagged cashflow active, so it does not solve the observation/state identification problem. |
| D120-H5 | Paper-zero full bank-effect rows: zero contemporaneous CBL incentive effect and lagged CBL cashflow, but retain CBL AR(1) and observable. | D83 derivation note lines 84-99 define H3; D83-D86 report lines 41-78 says H3 is source-backed but blocked before usable mode/replay; D89 H3 branch; YAML rows 56, 66, 133, 155. | `source_blocked` | D83-D86 did not produce a usable H3 artifact, and D89 showed CBL process/observable remains active and still creates identification geometry; this is not a complete source-backed CBL-zero repair. |
| D120-H6 | Revised CBL observation/state contract: if a zero/boundary CBL effect is imposed, also remove or reinterpret CBL state/process/observable from the estimation target. | BGS robustness appendix excludes balance-sheet processes and `lambda_cbl`; D89 warning; D34 local sign limitations. | `requires_PI_decision` | This changes the empirical target because BGS Section 5 uses CBL data; it may be source-backed for a robustness/no-CBL target but not for the main replication without PI choice. |
| D120-H7 | Joint `lamb_cbl`/`NU_CBL` algebra repair: rederive the shadow-value recursion and avoid double counting/singularity from `(lamb_cbl+NU_CBL)*cbl`. | BGS Appendix C.71-C.75; YAML `NU_CBL` formula. | `record_and_defer` | Worth deriving before any new active branch, but no concrete algebraic contradiction has yet been found. Needs a focused derivation note, not runtime. |
| D120-H8 | Use D34 direct CBL sign checks as evidence that active `lamb_cbl` is repaired. | D34 direct shock/proxy-sign table and close record. | `source_blocked` | D34 is local mechanism sanity evidence only and explicitly forbids CBL policy validation, posterior validity, branch truth, or final model claims. |

## D120 Interim Decision

The only currently runtime-nominated node is the already-running restricted
fixed-low D119 lane, classified as a restricted sensitivity, not active
restoration. No new active-`lamb_cbl` runtime branch is justified from D120
source evidence yet.

The next legitimate active-`lamb_cbl` work is a same-package derivation note for
D120-H6/H7:

```text
Map each candidate CBL repair to five objects:
1. contemporaneous bank-incentive CBL effect;
2. lagged old-bank CBL cashflow;
3. CBL AR(1) state process;
4. CBL observable/measurement equation;
5. `NU_CBL`/shadow-value recursion and prior/support contract.
```

Only after that map produces a concrete, source-backed delta should a bounded
runtime branch be created.
