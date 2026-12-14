# D56D-NODE-002 Parafunc Dynare Bridge Semantics

Date: 2026-06-20

Work order ID: `BGS-D56D-D57-SUPERVISED-PRIOR-IDENTIFICATION-MATCHING-REPORT`

Node proposal ID: `D56D-NODE-002`

Worker: Codex local bounded worker

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | D56-C `.mod`, pydsge L68-A YAML, D56D-A matching harness |
| exact line/equation/code anchor | pydsge `calibration: parafunc:` block versus D56-C derived calibration assignments before `model(linear);`; examples include `beta`, `gamma`, `NU_CBL`, `K_Y`, `QB`, `rho_qe_b1`, and `rho_qe_k1` |
| command or reading step that found it | Inspection while comparing `estimated_params` rows to pydsge calibration and observables |

## Proposed Node

| field | value |
| --- | --- |
| node title | pydsge `parafunc`-style derived quantities may be fixed in the Dynare estimation bridge |
| affected model/equation/code area | Parameter recomputation semantics for derived calibration quantities that depend on estimated parameters |
| why it matters for the current endpoint | If derived quantities are fixed at initial assignments in Dynare while pydsge recomputes them for each parameter vector, then the Dynare likelihood/mode surface is not the same surface as pydsge even when variables, shocks, observables, and data columns match. |
| branch options or hypotheses | `H1`: current Dynare bridge intentionally estimates only direct parameters with derived quantities fixed; then D57 must label it a non-equivalent diagnostic bridge. `H2`: current bridge should recompute derived quantities during likelihood; then a package-local bridge repair is needed before posterior matching claims. |
| current evidence for each branch | D56-C `.mod` assigns derived quantities before the model block; `estimated_params` changes include inputs to those derived quantities; no explicit same-run recomputation block has been found yet. |
| smallest diagnostic or derivation needed | Record a bridge-semantics blocker in D57 and, if later authorized, build a package-local dynamic-parafunc bridge or no-equivalence certificate. Do not promote boundary-prior repair to pydsge-Dynare equivalence until this is resolved. |

## Relevance Gate

| gate question | answer |
| --- | --- |
| directly blocks current work-order objective? | `yes` |
| affects L64/L68/EQ8/OBC/QE/CBL or other named live branch/guard? | `yes`: affects all estimated-surface interpretation and CBL through `NU_CBL` |
| can falsify or repair the current active branch? | `yes`: can prevent a false Dynare-pydsge matching claim even if a covariance diagnostic passes |
| requires source/model edit, external disclosure, or PI judgment? | `no` for recording/blocking; `yes` for production bridge authoring or scientific promotion |

## Worker Recommendation

```text
EXPAND_NOW
```

Worker rationale: within this work order, expansion means adding this blocker to
the matching harness/report and treating boundary-prior variants as diagnostics
only. Building a production dynamic-parafunc bridge is out of scope unless a
later node is explicitly authorized.

## Supervisor Disposition

```text
APPROVE_EXPAND_NOW
```

Supervisor rationale: D57 must carry this as a live bridge-semantics blocker.
D56D may still run `rho_g`/`lamb_cbl` repair diagnostics, but a repaired
covariance cannot certify pydsge-Dynare equivalence unless this node is resolved.

## Non-Claims

This node card does not establish branch truth, final-model status, posterior
validity, model correctness, or permission to edit source/model files.
