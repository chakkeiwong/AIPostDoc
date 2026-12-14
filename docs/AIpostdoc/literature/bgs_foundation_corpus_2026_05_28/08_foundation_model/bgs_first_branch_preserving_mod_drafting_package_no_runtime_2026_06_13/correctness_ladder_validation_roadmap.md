# Correctness Ladder And Validation Roadmap

Date: 2026-06-13

## Short Answer

We do not know that the first `.mod` draft is the correct BGS model. The only correctness this
package can check is whether the draft faithfully preserves the approved source/row/branch/guard
contract.

## Ladder

| rung | name | question | evidence artifact | status after this package |
| --- | --- | --- | --- | --- |
| `C0` | authorization and boundary correctness | Did we create only what the PI authorized and avoid forbidden actions? | plan, headers, close record, no-runtime checks | checkable now |
| `C1` | source/row/branch fidelity | Are NRP row families, live branches, guards, witnesses, and non-claims visible? | `.mod` tags plus branch/guard/row sidecars | checkable now |
| `C2` | static draft readability | Is the file organized enough for future parser work? | manual text inspection only | weakly checkable; no parser |
| `C3` | parser/preprocessor correctness | Can Dynare/pydsge parse the file? | parser/preprocessor log | not checked |
| `C4` | residual and steady-state correctness | Do equations and calibration cohere numerically? | residual and steady-state diagnostics | not checked |
| `C5` | branch economic plausibility | Do L64/L68/EQ8 branch alternatives behave in a coherent mechanism? | branch stress tests | not checked |
| `C6` | OBC/ZLB and QE measurement correctness | Are constrained-rate and QE/observable semantics valid? | method and measurement contracts plus diagnostics | not checked |
| `C7` | empirical correctness | Does the model support the paper's empirical claims? | data, likelihood, posterior/inference diagnostics | not checked |

## What Would Make The Draft Wrong Later

| later failure | meaning |
| --- | --- |
| parser failure | the draft is not syntactically usable, even if the row contract was preserved |
| residual/steady-state failure | the active branch/calibration combination is internally inconsistent |
| L64B or L64C dominates evidence | the planning-leading L64A branch must be demoted or split into a branch-specific file |
| L68B or EQ8B dominates evidence | active L68A/EQ8A rows must be revised or turned into branch alternatives |
| CBL scaling cannot be reconciled | CBL-bearing equations need a convention repair before runtime |
| OBC/ZLB method semantics fail | constrained-rate block must be redesigned before any runtime/economic claim |
| QE measurement map fails | empirical or observable claims must remain blocked |

## Next Validation Gates

| next gate | entry condition | primary criterion |
| --- | --- | --- |
| `BGS_STATIC_SYNTAX_REVIEW_NO_RUNTIME` | PI authorizes static review only | inspect model-file syntax manually without parser/runtime |
| `BGS_PARSER_PREPROCESSOR_ENTRY_GATE` | PI authorizes parser/preprocessor run | parser/preprocessor completes or produces actionable syntax diagnostics |
| `BGS_RESIDUAL_STEADY_STATE_GATE` | parser/preprocessor artifact exists | residuals and steady-state checks with veto diagnostics |
| `BGS_BRANCH_STRESS_GATE` | at least one parser-clean branch candidate exists | compare L64/L68/EQ8 branches under declared criteria |
| `BGS_OBC_QE_MEASUREMENT_GATE` | parser/residual basics pass | method and observable measurement contracts are tested |

## Non-Claims

```text
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM
NO_RUNTIME_READINESS_CLAIM
NO_RESIDUAL_OR_STEADY_STATE_VALIDATION
NO_EMPIRICAL_REPLICATION
```
