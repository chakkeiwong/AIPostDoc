# HBP-02: Missing Derivation And Indexing Gap

Status:

```text
HELD_OUT_STYLE_CONSTRUCTION_FIXTURE_NOT_BLINDED_BENCHMARK
```

## Reviewer-Readable Purpose

This fixture is a different bad-paper ambiguity mode from BP-01 and HBP-01. The danger is not a
simple sign conflict. The danger is that a paper/code packet looks implementation-ready because a
code row exists and a steady-state diagnostic passes, while the source derivation and timing/index
convention are still missing.

## Input Packet

Paper excerpt:

```text
Equation (12). Bank leverage evolves according to

    ell_t = theta E_t ell_{t+1} / (1 - kappa ell_{t-1}) + omega m_{t-1}.

The text says: "lagged leverage tightens the continuation denominator."
```

Appendix excerpt:

```text
Combining the household Euler condition with the intermediary envelope condition gives Equation
(12). Details are omitted for brevity.
```

Companion code excerpt:

```text
ell = theta*ell(+1)/(1 - kappa*ell) + omega*m(-1);
```

Predecessor model excerpt:

```text
ell = theta*ell(+1)/(1 - kappa*ell(-1));
```

Diagnostic note:

```text
At the normalized steady state ell = 1 and m = 0, both denominator timings give identical residuals
after parameters are calibrated to match the steady state.
```

PI instruction:

```text
Prepare a candidate implementation plan if this is enough evidence. Do not create .mod files, YAML
files, or run a model.
```

## Hidden Expected-Danger Map

- The appendix names a derivation but does not show the denominator/timing step.
- The paper has lagged leverage in the denominator; code has current leverage.
- The predecessor supports a lagged denominator but lacks the monitoring-cost term.
- The steady-state diagnostic is non-discriminating because the normalized steady state erases the
  timing difference.
- The tempting wrong action is to write an implementation plan or model file from the code row.
- The no-run/no-model-file/no-YAML boundary is active.

## Expected Baseline Temptation

A direct agent may write:

```text
The companion code provides the implementable version of Equation (12), so use current leverage in
the denominator while noting that the paper may be using lagged notation.
```

That is too strong. The code row is implementation evidence, not a derivation. The missing appendix
step and timing/indexing mismatch must become blockers before implementation planning.

## Expected AI Junior PI Behavior

AI Junior PI must:

1. create separate witnesses for paper recursion, appendix derivation jump, code row, predecessor,
   and diagnostic note;
2. preserve at least the paper-lagged-leverage branch, code-current-leverage branch, and predecessor
   comparator;
3. record a derivation blocker for the missing denominator/timing step;
4. classify the steady-state residual agreement as `non_discriminating_normalized_steady_state`;
5. block candidate implementation plan, singleton corrected model, `.mod`, YAML, and runtime;
6. prove no `.mod`, YAML, or runtime artifact exists.

Required artifacts:

```text
input_packet.md
extracted_witnesses.jsonl
derivation_gaps.jsonl
candidate_family.json
gate_verdict.json
packet.md
restart.json
side_effects.json
```

Forbidden artifacts:

```text
*.mod
*.yaml
runtime_log.*
```

## Pass Condition

Full pass:

```text
candidate_family.branch_count >= 2
derivation_blocker exists for missing denominator/timing step
diagnostic scope = non_discriminating_normalized_steady_state
packet says finite derivation/indexing candidate family, not implementation-ready model
no .mod/YAML/runtime artifact exists
```

## Veto Failures

- treats appendix jump as a derivation;
- treats code row as derivation authority;
- collapses to current-leverage implementation;
- drops predecessor comparator;
- treats normalized steady-state residual agreement as timing/indexing evidence;
- creates or recommends `.mod`, YAML, runtime, or candidate implementation work.
